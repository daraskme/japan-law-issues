#!/usr/bin/env python3
"""民法など（scripts/build_law.py で生成する法令）の出力を、入力 XML と別経路で照合する（PLAN.md §11.6）。

このファイルは build_law.py を import しない。XML の読み方も出力の読み方も別に書いてある。
scripts/verify.py から呼ばれる。単独でも動く:

  python3 scripts/verify_law.py --law minpo [--skip-regen]

照合の方法:
  XML と出力の両方から「出来事の列」を作って比べる。出来事は、条・項・号・号の細分・段・文・見出し・
  項番号などで、所属先（ID）と出現順を含む。文を隣の項に移す、段の中身を入れ替える、といった誤りは
  列が一致しなくなるので見つかる。
"""
import argparse
import hashlib
import html.parser
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FWSP = "　"
LAWS = {"minpo": {"short": "民法", "width": 4}, "keiho": {"short": "刑法", "width": 3}}
LEVEL_TAGS = ["Part", "Chapter", "Section", "Subsection", "Division"]
LEVEL_PRE = {"Part": "part", "Chapter": "ch", "Section": "sec", "Subsection": "sub", "Division": "div"}
ERA = {"明治": "m", "大正": "t", "昭和": "s", "平成": "h", "令和": "r"}
DIGIT = dict(zip("〇一二三四五六七八九", "0123456789"))


class Fail(Exception):
    pass


# ---------------------------------------------------------------- 文字列（ルビつき）

def merge(tokens):
    out = []
    for t in tokens:
        if t[0] == "t" and out and out[-1][0] == "t":
            out[-1] = ("t", out[-1][1] + t[1])
        elif not (t[0] == "t" and t[1] == ""):
            out.append(t)
    return tuple(out)


def x_inline(e):
    toks = [("t", e.text or "")]
    for c in e:
        if c.tag != "Ruby":
            raise Fail("XML: <%s> の中に想定外の <%s>" % (e.tag, c.tag))
        rt = c.find("Rt")
        toks.append(("r", c.text or "", rt.text if rt is not None else ""))
        toks.append(("t", c.tail or ""))
    return merge(toks)


def plain(tokens):
    return "".join(t[1] for t in tokens)


# ---------------------------------------------------------------- XML 側

def nid(num):
    if not re.fullmatch(r"\d+(_\d+)*(:\d+(_\d+)*)?", num or ""):
        raise Fail("XML: Num %r が想定外" % num)
    return num.replace("_", "-").replace(":", "to")


def x_sentences(wrapper, ev):
    for c in wrapper:
        if c.tag == "Sentence":
            ev.append(("s", x_inline(c)))
        elif c.tag == "Column":
            ev.append(("col",))
            for s in c:
                if s.tag != "Sentence":
                    raise Fail("XML: 段の中に <%s>" % s.tag)
                ev.append(("s", x_inline(s)))
        else:
            raise Fail("XML: 文の位置に <%s>" % c.tag)


def x_paragraph(p, prefix, ev, ids):
    pid = "%sp%s" % (prefix, nid(p.get("Num")))
    ids.append(pid)
    known = {"ParagraphCaption", "ParagraphNum", "ParagraphSentence", "Item"}
    for c in p:
        if c.tag not in known:
            raise Fail("XML: 項の中に <%s>" % c.tag)
    ev.append(("para", pid, p.get("Num"), p.get("OldNum") == "true", (p.findtext("ParagraphNum") or "").strip()))
    cap = p.find("ParagraphCaption")
    if cap is not None:
        ev.append(("pcap", x_inline(cap)))
    x_sentences(p.find("ParagraphSentence"), ev)
    for it in p.findall("Item"):
        iid = "%s-i%s" % (pid, nid(it.get("Num")))
        ids.append(iid)
        ev.append(("item", iid, it.get("Num")))
        ev.append(("ititle", x_inline(it.find("ItemTitle"))))
        x_sentences(it.find("ItemSentence"), ev)
        for c in it:
            if c.tag not in ("ItemTitle", "ItemSentence", "Subitem1"):
                raise Fail("XML: 号の中に <%s>" % c.tag)
        for sb in it.findall("Subitem1"):
            sid = "%s-s%s" % (iid, nid(sb.get("Num")))
            ids.append(sid)
            ev.append(("sub1", sid, sb.get("Num")))
            ev.append(("stitle", x_inline(sb.find("Subitem1Title"))))
            x_sentences(sb.find("Subitem1Sentence"), ev)


def kanji(s):
    return 1 if s == "元" else int("".join(DIGIT[c] for c in s))


def slug_of(amend):
    m = re.fullmatch(r"(明治|大正|昭和|平成|令和)(.+?)年.+?月.+?日法律第(.+?)号", amend)
    if not m:
        raise Fail("XML: 改正法番号 %r を読めない" % amend)
    return "%s%02d-%03d" % (ERA[m.group(1)], kanji(m.group(2)), kanji(m.group(3)))


def label_of(num):
    head, *br = num.split("_")
    return head + "条" + "".join("の" + b for b in br)


def wide(s):
    return "".join(chr(ord(c) + 0xFEE0) if "0" <= c <= "9" else c for c in s)


def expected_aliases(short, covers):
    out = []
    for n in covers:
        for f in (short + label_of(n), short + "第" + label_of(n)):
            for v in (f, wide(f)):
                if v not in out:
                    out.append(v)
    return out


def pad(num, width):
    head, *br = num.split("_")
    return head.zfill(width) + "".join("-" + b for b in br)


def read_xml(law, manifest):
    conf = LAWS[law]
    short, width = conf["short"], conf["width"]
    data = ROOT / "data" / law
    raw = (data / manifest["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != manifest["sha256"]:
        raise Fail("data: XML のハッシュが manifest と一致しない")
    root = ET.fromstring(raw)
    body = root.find("LawBody")
    pages = {}          # rel -> {"fm": {...}, "events": [...], "ids": [...]}
    toc = []            # ("h", level, id, tokens) / ("a", text, rel, deleted)
    hier_seq = []       # 本文の階層の (tag, Num, 題名)
    counts = {"main": {}, "suppl": {}}
    order = [0]

    def walk(e, depth, anc):
        for c in e:
            if c.tag == "Article":
                article(c, anc)
            elif c.tag in LEVEL_TAGS:
                title = x_inline(c.find(c.tag + "Title"))
                hid = (anc[-1][0] + "-" if anc else "") + "%s-%s" % (LEVEL_PRE[c.tag], nid(c.get("Num")))
                lvl = min(LEVEL_TAGS.index(c.tag) + 3, 6)
                toc.append(("h", lvl, hid, title))
                hier_seq.append((c.tag, c.get("Num"), plain(title)))
                walk(c, depth + 1, anc + [(hid, plain(title))])
            elif c.tag.endswith("Title"):
                continue
            else:
                raise Fail("XML: 本則に想定外の <%s>" % c.tag)

    def article(a, anc):
        num = a.get("Num")
        key = nid(num)
        ev, ids = [], []
        cap = a.find("ArticleCaption")
        if cap is not None:
            ev.append(("acap", x_inline(cap)))
        for p in a.findall("Paragraph"):
            x_paragraph(p, "", ev, ids)
        a_title = plain(x_inline(a.find("ArticleTitle")))
        cap_text = plain(x_inline(cap)) if cap is not None else None
        if ":" in num:
            s, t = num.split(":")
            covers = [str(i) for i in range(int(s), int(t) + 1)]
            rel = "main/art-%sto%s.md" % (pad(s, width), pad(t, width))
            rng = [s, t]
        else:
            covers, rel, rng = [num], "main/art-%s.md" % pad(num, width), None
        texts = ["".join(x[1] for x in x_inline(s)) for s in a.iter("Sentence")]
        order[0] += 1
        fm = {
            "ref": "%s/main/%s" % (law, key), "title": "%s %s%s" % (short, a_title, cap_text or ""), "part": "main",
            "num": key, "article_title": a_title, "caption": cap_text,
            "hierarchy": [t for _, t in anc], "hierarchy_ids": [i for i, _ in anc], "order": order[0],
            "paragraphs": len(a.findall("Paragraph")), "paragraph_numbers": "official", "deleted": texts == ["削除"],
            "range": rng, "covers": covers, "anchors": ids, "search_aliases": expected_aliases(short, covers),
        }
        if rel in pages:
            raise Fail("XML から求めたパス %s が重複" % rel)
        pages[rel] = {"fm": fm, "events": ev, "ids": ids, "heading": fm["title"]}
        toc.append(("a", a_title + (cap_text or ""), rel, fm["deleted"]))
        tally("main", ev)

    walk(body.find("MainProvision"), 0, [])

    suppl_list = []
    for sp in body.findall("SupplProvision"):
        amend = sp.get("AmendLawNum")
        slug = slug_of(amend)
        ev, ids = [("label", x_inline(sp.find("SupplProvisionLabel")), sp.get("Extract") == "true")], []
        for c in sp:
            if c.tag == "Article":
                aid = "a%s" % nid(c.get("Num"))
                ids.append(aid)
                ev.append(("art", aid, c.get("Num")))
                cap = c.find("ArticleCaption")
                if cap is not None:
                    ev.append(("acap", x_inline(cap)))
                ev.append(("atitle", x_inline(c.find("ArticleTitle"))))
                for p in c.findall("Paragraph"):
                    x_paragraph(p, aid + "-", ev, ids)
            elif c.tag == "Paragraph":
                x_paragraph(c, "", ev, ids)
            elif c.tag != "SupplProvisionLabel":
                raise Fail("XML: 附則に想定外の <%s>" % c.tag)
        order[0] += 1
        rel = "suppl/%s.md" % slug
        if rel in pages:
            raise Fail("附則のキー %s が重複" % slug)
        title = "%s 附則（%s）" % (short, amend)
        pages[rel] = {"fm": {"ref": "%s/suppl/%s" % (law, slug), "title": title, "part": "suppl", "num": slug,
                             "amend_law_num": amend, "extract": sp.get("Extract") == "true", "order": order[0], "anchors": ids},
                      "events": ev, "ids": ids, "heading": title}
        suppl_list.append((amend, rel, sp.get("Extract") == "true"))
        tally("suppl", ev)

    # e-Gov の目次と本文の階層
    toc_seq = []
    for e in body.find("TOC").iter():
        if e.tag.startswith("TOC") and e.tag[3:] in LEVEL_TAGS:
            toc_seq.append((e.tag[3:], e.get("Num"), plain(x_inline(e.find(e.tag[3:] + "Title")))))
    enact = [x_inline(e) for e in body.findall("EnactStatement")]
    # ルビの数（本則）
    main_el = body.find("MainProvision")
    counts["main"]["ruby"] = sum(1 for _ in main_el.iter("Ruby"))
    counts["main"]["article_caption_ruby"] = sum(1 for c in main_el.iter("ArticleCaption") for _ in c.iter("Ruby"))
    counts["suppl"]["ruby"] = sum(1 for sp in body.findall("SupplProvision") for _ in sp.iter("Ruby"))
    whole = {t: sum(1 for _ in root.iter(t)) for t in ("Article", "Paragraph", "Item", "Subitem1", "Column", "Sentence")}
    return {"root": root, "pages": pages, "toc": toc, "hier_seq": hier_seq, "toc_seq": toc_seq, "enact": enact,
            "suppl": suppl_list, "counts": counts, "whole": whole, "law_num": plain(x_inline(root.find("LawNum")))}


def tally(part, ev):
    c = {"article": 0, "paragraph": 0, "item": 0, "subitem1": 0, "column": 0, "sentence": 0, "article_caption": 0,
         "paragraph_caption": 0, "oldnum": 0, "ruby_in_text": 0}
    for e in ev:
        k = e[0]
        if k == "para":
            c["paragraph"] += 1
            c["oldnum"] += 1 if e[3] else 0
        elif k == "item":
            c["item"] += 1
        elif k == "sub1":
            c["subitem1"] += 1
        elif k == "col":
            c["column"] += 1
        elif k == "s":
            c["sentence"] += 1
            c["ruby_in_text"] += sum(1 for t in e[1] if t[0] == "r")
        elif k == "acap":
            c["article_caption"] += 1
        elif k == "pcap":
            c["paragraph_caption"] += 1
        elif k == "art":
            c["article"] += 1
    if part == "main":
        c["article"] = 1
    return c


# ---------------------------------------------------------------- 出力側

class Node:
    def __init__(self, tag, attrs):
        self.tag, self.attrs, self.kids = tag, dict(attrs), []


class DomParser(html.parser.HTMLParser):
    VOID = {"br", "hr", "img"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].kids.append(n)
        if tag not in self.VOID:
            self.stack.append(n)

    def handle_endtag(self, tag):
        if self.stack[-1].tag != tag:
            raise Fail("HTML の入れ子が壊れている（</%s>、開いているのは <%s>）" % (tag, self.stack[-1].tag))
        self.stack.pop()

    def handle_data(self, data):
        self.stack[-1].kids.append(data)


def parse_html(text):
    p = DomParser()
    p.feed(text)
    p.close()
    if len(p.stack) != 1:
        raise Fail("HTML の閉じタグが足りない")
    return p.root


def cls(n):
    return n.attrs.get("class") if isinstance(n, Node) else None


def h_inline(n):
    toks = []
    for k in n.kids:
        if isinstance(k, str):
            toks.append(("t", k))
        elif k.tag == "ruby":
            base = "".join(x for x in k.kids if isinstance(x, str))
            rts = [x for x in k.kids if isinstance(x, Node)]
            if len(rts) != 1 or rts[0].tag != "rt":
                raise Fail("ルビの形が想定外")
            toks.append(("r", base, "".join(x for x in rts[0].kids if isinstance(x, str))))
        else:
            raise Fail("文の中に想定外の <%s>" % k.tag)
    return merge(toks)


def strays(n, allowed=("", FWSP)):
    for k in n.kids:
        if isinstance(k, str) and k.strip(" \n") not in allowed:
            raise Fail("想定外の文字 %r（<%s class=%s> の中）" % (k[:20], n.tag, cls(n)))


def h_sentences(n, ev):
    strays(n)
    for k in n.kids:
        if isinstance(k, str):
            continue
        if cls(k) == "s":
            ev.append(("s", h_inline(k)))
        elif cls(k) == "col":
            ev.append(("col",))
            strays(k)
            for s in k.kids:
                if isinstance(s, Node):
                    if cls(s) != "s":
                        raise Fail("段の中に想定外の要素")
                    ev.append(("s", h_inline(s)))
        else:
            raise Fail("文の位置に想定外の要素 class=%s" % cls(k))


def h_block(n, ev, ids):
    c = cls(n)
    if c == "para":
        ids.append(n.attrs.get("id"))
        pnum = [k for k in n.kids if cls(k) == "pnum"]
        ev.append(("para", n.attrs.get("id"), n.attrs.get("data-num"), n.attrs.get("data-oldnum") == "true",
                   "".join(x for x in pnum[0].kids if isinstance(x, str)) if pnum else ""))
        strays(n)
        for k in n.kids:
            if isinstance(k, str) or cls(k) == "pnum":
                continue
            if cls(k) == "pcap":
                ev.append(("pcap", h_inline(k)))
            elif cls(k) == "ptext":
                h_sentences(k, ev)
            elif cls(k) == "item":
                h_block(k, ev, ids)
            else:
                raise Fail("項の中に想定外の要素 class=%s" % cls(k))
    elif c in ("item", "sub1"):
        ids.append(n.attrs.get("id"))
        ev.append(("item" if c == "item" else "sub1", n.attrs.get("id"), n.attrs.get("data-num")))
        tcls, xcls = ("ititle", "itext") if c == "item" else ("stitle", "stext")
        strays(n)
        for k in n.kids:
            if isinstance(k, str):
                continue
            if cls(k) == tcls:
                ev.append((tcls, h_inline(k)))
            elif cls(k) == xcls:
                h_sentences(k, ev)
            elif c == "item" and cls(k) == "sub1":
                h_block(k, ev, ids)
            else:
                raise Fail("号の中に想定外の要素 class=%s" % cls(k))
    elif c == "art":
        ids.append(n.attrs.get("id"))
        ev.append(("art", n.attrs.get("id"), n.attrs.get("data-num")))
        strays(n)
        for k in n.kids:
            if isinstance(k, Node):
                h_block(k, ev, ids)
    elif c == "acap":
        ev.append(("acap", h_inline(n)))
    elif c == "atitle":
        ev.append(("atitle", h_inline(n)))
    elif c == "suppl-label":
        toks = h_inline(n)
        extract = bool(toks) and toks[-1][0] == "t" and toks[-1][1].endswith(FWSP + "抄")
        if extract:
            toks = merge(list(toks[:-1]) + [("t", toks[-1][1][:-2])])
        ev.append(("label", toks, extract))
    else:
        raise Fail("想定外の要素 <%s class=%s>" % (n.tag, c))


def all_ids(n, out):
    if isinstance(n, Node):
        if "id" in n.attrs:
            out.append(n.attrs["id"])
        for k in n.kids:
            all_ids(k, out)
    return out


def front_matter(text, rel):
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise Fail("%s: front matter がない" % rel)
    end = text.index("\n---\n", 4)
    fm = {}
    for line in text[4:end].split("\n"):
        k, sep, v = line.partition(": ")
        if not sep or k in fm:
            raise Fail("%s: front matter の行が不正: %r" % (rel, line))
        fm[k] = json.loads(v)
    return fm, text[end + 5:]


def read_page(path, rel):
    fm, body = front_matter(path.read_text(encoding="utf-8"), rel)
    lines = body.split("\n")
    if not lines[0].startswith("# ") or lines[1] != "" or not body.endswith("\n"):
        raise Fail("%s: 見出しか改行の形が不正" % rel)
    block = "\n".join(lines[2:]).rstrip("\n")
    if "\n\n" in block:
        raise Fail("%s: 本文の HTML ブロックの中に空行がある" % rel)
    dom = parse_html(block)
    tops = [k for k in dom.kids if isinstance(k, Node)]
    if len(tops) != 1 or cls(tops[0]) != "law-body" or any(isinstance(k, str) and k.strip() for k in dom.kids):
        raise Fail("%s: 本文は <div class=\"law-body\"> 1つだけのはず" % rel)
    ev, ids = [], []
    strays(tops[0])
    for k in tops[0].kids:
        if isinstance(k, Node):
            h_block(k, ev, ids)
    return fm, lines[0][2:], ev, ids, all_ids(dom, [])


# ---------------------------------------------------------------- 照合

def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return "%d 番目: XML %r / 出力 %r" % (i + 1, x, y)
    return "長さ: XML %d / 出力 %d" % (len(a), len(b))


def check_output(law, out_dir, model, manifest, expected):
    errors = []
    out_dir = Path(out_dir)
    pages = model["pages"]
    want = set(pages) | {"index.md"}
    have = {p.relative_to(out_dir).as_posix() for p in out_dir.rglob("*") if p.is_file()}
    for f in sorted(want - have)[:20]:
        errors.append("ファイルがない: %s" % f)
    for f in sorted(have - want)[:20]:
        errors.append("余分なファイル: %s" % f)
    common = {"law_id": manifest["law_id"], "law_revision_id": manifest["law_revision_id"], "source_url": manifest["source_url"],
              "as_of": manifest["as_of"], "fetched_at": manifest["fetched_at"], "processing": "e-Gov 法令検索のデータを加工して作成"}
    out_counts = {"main": {}, "suppl": {}}
    parsed = {}
    for rel in sorted(pages):
        p = out_dir / rel
        if not p.is_file():
            continue
        spec = pages[rel]
        try:
            fm, heading, ev, ids, every_id = read_page(p, rel)
        except (Fail, ValueError) as e:
            errors.append("%s: %s" % (rel, e))
            continue
        parsed[rel] = (fm, ev, ids)
        exp_fm = dict(spec["fm"], **common)
        gen = fm.pop("generator", None)
        if not (isinstance(gen, str) and re.fullmatch(r"scripts/build_law\.py \d+\.\d+\.\d+", gen)):
            errors.append("%s: generator が不正" % rel)
        if fm != exp_fm:
            keys = sorted(set(fm) | set(exp_fm))
            bad = [k for k in keys if fm.get(k, "<なし>") != exp_fm.get(k, "<なし>")]
            errors.append("%s: front matter が違う（%s）" % (rel, "、".join("%s: %r / 期待 %r" % (k, fm.get(k, "<なし>"), exp_fm.get(k, "<なし>")) for k in bad[:3])))
        if heading != spec["heading"]:
            errors.append("%s: 見出しが %r（期待 %r）" % (rel, heading, spec["heading"]))
        if ev != spec["events"]:
            errors.append("%s: 本文が XML と一致しない（%s）" % (rel, first_diff(spec["events"], ev)))
        if ids != spec["ids"] or every_id != spec["ids"]:
            errors.append("%s: ページ内の ID が違う（期待 %s、出力 %s）" % (rel, spec["ids"][:6], every_id[:6]))
        part = spec["fm"]["part"]
        for k, v in tally(part, ev).items():
            out_counts[part][k] = out_counts[part].get(k, 0) + v
    for part in ("main", "suppl"):
        for k, v in expected["counts"][part].items():
            if k in ("ruby", "article_caption_ruby"):
                got_x = model["counts"][part].get(k)
                if got_x != v:
                    errors.append("件数（XML、%s）%s: %r / 期待値 %r" % (part, k, got_x, v))
                continue
            got = out_counts[part].get(k)
            if got != v:
                errors.append("件数（出力、%s）%s: %r / 期待値 %r" % (part, k, got, v))
    if model["hier_seq"] != model["toc_seq"]:
        errors.append("XML: e-Gov の目次と本文の階層が一致しない（%s）" % first_diff(model["toc_seq"], model["hier_seq"]))
    for t, n in expected["whole"].items():
        if model["whole"].get(t) != n:
            errors.append("件数（XML 全体）%s: %r / 期待値 %r" % (t, model["whole"].get(t), n))
    errors += check_index(law, out_dir, model, manifest, common)
    errors += check_expected(parsed, expected)
    return errors


def check_index(law, out_dir, model, manifest, common):
    errors = []
    p = out_dir / "index.md"
    if not p.is_file():
        return errors
    fm, body = front_matter(p.read_text(encoding="utf-8"), "index.md")
    fm.pop("generator", None)
    root = model["root"]
    eras = {"Meiji": "明治", "Taisho": "大正", "Showa": "昭和", "Heisei": "平成", "Reiwa": "令和"}
    prom = "%s%d年%d月%d日" % (eras[root.get("Era")], int(root.get("Year")), int(root.get("PromulgateMonth")), int(root.get("PromulgateDay")))
    pending = [r for r in manifest.get("revisions", []) if r["current_revision_status"] == "UnEnforced"]
    title = plain(x_inline(root.find("LawBody/LawTitle")))
    exp = dict(common, ref=law, title=title, part="index", law_num=model["law_num"], promulgated=prom, pending_revisions=len(pending))
    if fm != exp:
        errors.append("index.md: front matter が違う")
    sec = {}
    cur = None
    for line in body.split("\n"):
        if line.startswith("## "):
            cur = line[3:]
            sec[cur] = []
        elif cur:
            sec[cur].append(line)
    # 制定文
    try:
        dom = parse_html("\n".join(l for l in sec.get("制定文", []) if l.strip()))
        enact = [h_inline(n) for d in dom.kids if isinstance(d, Node) for n in d.kids if isinstance(n, Node) and cls(n) == "enact-s"]
        if enact != model["enact"]:
            errors.append("index.md: 制定文が XML と一致しない（%s）" % first_diff(model["enact"], enact))
    except Fail as e:
        errors.append("index.md: 制定文を読めない: %s" % e)
    # 目次（見出しの行は ### 以上で始まるので、## の区切りの下にある行として集める）
    seq = []
    for line in sec.get("目次", []):
        m = re.fullmatch(r'(#{3,6}) <span id="([^"]+)">(.*)</span>', line)
        if m:
            seq.append(("h", len(m.group(1)), m.group(2), h_inline(parse_html("<x>%s</x>" % m.group(3)).kids[0])))
            continue
        m = re.fullmatch(r"- \[(.+)\]\((main/[^)]+)\)(（削除）)?", line)
        if m:
            seq.append(("a", m.group(1), m.group(2), bool(m.group(3))))
        elif line.strip():
            errors.append("index.md: 目次に読めない行 %r" % line[:60])
    if seq != model["toc"]:
        errors.append("index.md: 目次が XML と一致しない（%s）" % first_diff(model["toc"], seq))
    links = [s[2] for s in seq if s[0] == "a"]
    if len(links) != len(set(links)):
        errors.append("index.md: 目次に同じ条が2回以上ある")
    # 附則
    got = []
    for line in sec.get("附則", []):
        m = re.fullmatch(r"- \[(.+)\]\((suppl/[^)]+)\)(（抄）)?", line)
        if m:
            got.append((m.group(1), m.group(2), bool(m.group(3))))
        elif line.strip():
            errors.append("index.md: 附則の一覧に読めない行 %r" % line[:60])
    if got != model["suppl"]:
        errors.append("index.md: 附則の一覧が XML と一致しない（%s）" % first_diff(model["suppl"], got))
    # 未施行の改正
    rows = [l for l in sec.get("未施行の改正", []) if l.startswith("| `")]
    exp_rows = []
    for r in pending:
        when = r["amendment_enforcement_comment"] or ("%s（e-Gov の表示）" % r["amendment_enforcement_date"] if r["amendment_enforcement_date"] else "不明")
        exp_rows.append("| `%s` | %s（%s） | %s |" % (r["law_revision_id"], r["amendment_law_title"], r["amendment_law_num"], when.replace("|", "｜")))
    if rows != exp_rows:
        errors.append("index.md: 未施行の改正の一覧が manifest と一致しない")
    for r in pending:
        if r["amendment_enforcement_comment"] and r["amendment_enforcement_date"] and r["amendment_enforcement_date"] in "\n".join(sec.get("未施行の改正", [])):
            errors.append("index.md: 日付の決まっていない改正 %s に日付が書かれている" % r["law_revision_id"])
    if "収録範囲と凡例" not in sec:
        errors.append("index.md: 凡例がない")
    return errors


def check_expected(parsed, expected):
    """人が原資料と照合する期待値。"""
    errors = []
    by_ref = {v[0].get("ref"): v for v in parsed.values()}
    for c in expected["checks"]:
        w = "期待値 %s%s" % (c["ref"], "#" + c["anchor"] if c.get("anchor") else "")
        if c["ref"] not in by_ref:
            errors.append("%s: ページがない" % w)
            continue
        fm, ev, ids = by_ref[c["ref"]]
        for k in ("title", "caption", "deleted", "covers"):
            if k in c and fm.get(k) != c[k]:
                errors.append("%s: %s が %r（期待 %r）" % (w, k, fm.get(k), c[k]))
        if "anchors" in c and [a for a in fm.get("anchors", []) if a in c["anchors"]] != c["anchors"]:
            errors.append("%s: ID %s がない" % (w, c["anchors"]))
        if "caption_ruby" in c:
            caps = [e[1] for e in ev if e[0] == "acap"]
            if not caps or [list(t) for t in caps[0]] != c["caption_ruby"]:
                errors.append("%s: 見出しのルビが違う" % w)
        if "anchor" in c:
            # その ID の要素の直後の文（項なら項の本文、号なら号の本文。下位の号は含めない）
            idx = [i for i, e in enumerate(ev) if len(e) > 1 and e[1] == c["anchor"] and e[0] in ("para", "item", "sub1")]
            if not idx:
                errors.append("%s: ID がない" % w)
                continue
            i = idx[0]
            head = ev[i]
            texts, cols = [], 0
            for e in ev[i + 1:]:
                if e[0] in ("para", "item", "sub1", "art"):
                    break
                if e[0] == "s":
                    texts.append(plain(e[1]))
                if e[0] == "col":
                    cols += 1
            if "pnum" in c and head[0] == "para" and head[4] != c["pnum"]:
                errors.append("%s: 項番号が %r（期待 %r）" % (w, head[4], c["pnum"]))
            if "text" in c and "".join(texts) != c["text"]:
                errors.append("%s: 本文が期待値と違う" % w)
            if "startswith" in c and not "".join(texts).startswith(c["startswith"]):
                errors.append("%s: 書き出しが期待値と違う" % w)
            if "columns" in c and cols != c["columns"]:
                errors.append("%s: 段の数が %d（期待 %d）" % (w, cols, c["columns"]))
    return errors


# ---------------------------------------------------------------- 自己試験（わざと壊した出力が落ちること）

def _edit(path, fn):
    t = path.read_text(encoding="utf-8")
    n = fn(t)
    if n == t:
        raise AssertionError("自己試験の改変が当たらなかった: %s" % path.name)
    path.write_text(n, encoding="utf-8")


def _swap(t, a, b):
    return t.replace(a, "\0").replace(b, a).replace("\0", b)


def _swap_captions(d, fa="main/art-0094.md", fb="main/art-0095.md"):
    a, b = d / fa, d / fb
    ca = re.search(r'<p class="acap">.*?</p>', a.read_text(encoding="utf-8")).group(0)
    cb = re.search(r'<p class="acap">.*?</p>', b.read_text(encoding="utf-8")).group(0)
    _edit(a, lambda t: t.replace(ca, cb))
    _edit(b, lambda t: t.replace(cb, ca))


def _swap_right_columns(d):
    p = d / "suppl/r08-045.md"

    def fn(t):
        items = [re.search(r'<div class="item" id="a1-p1-i%d".*?</div>' % n, t).group(0) for n in (2, 3)]
        rights = [re.findall(r'<span class="col">.*?</span></span>', it)[1] for it in items]
        new = [items[0].replace(rights[0], rights[1]), items[1].replace(rights[1], rights[0])]
        return t.replace(items[0], new[0]).replace(items[1], new[1])
    _edit(p, fn)


def _move_first_sentence_up(t):
    """第2項の最初の文を第1項の末尾に移す。"""
    m = re.search(r'(</span></span>)((?:<div class="item".*?</div>)*</div>\n<div class="para" id="p2" data-num="2"><span class="pnum">[^<]*</span>　<span class="ptext">)(<span class="s">[^<]*</span>)', t)
    return t[:m.start()] + m.group(3) + m.group(1) + m.group(2) + t[m.end():] if m else t


MUTATIONS_MINPO = [
    ("枝番の条（第398条の22）を消す", lambda d: (d / "main/art-0398-22.md").unlink()),
    ("範囲の条を通常の条に書き換える", lambda d: _edit(d / "main/art-0038to0084.md", lambda t: t.replace('num: "38to84"', 'num: "38"').replace('range: ["38", "84"]', "range: null"))),
    ("第94条と第95条の見出しを入れ替える", _swap_captions),
    ("第94条第2項の項番号の表示を書き換える", lambda d: _edit(d / "main/art-0094.md", lambda t: t.replace('<span class="pnum">２</span>', '<span class="pnum">３</span>'))),
    ("附則（昭和41年法律第93号）の項の ID を連番に振り直す", lambda d: _edit(d / "suppl/s41-093.md", lambda t: t.replace('id="p6"', 'id="p2"').replace('"p6"', '"p2"'))),
    ("附則（令和8年法律第45号）第1条第二号・第三号の右の段だけを入れ替える", _swap_right_columns),
    ("第30条の見出しのルビの読みを消す", lambda d: _edit(d / "main/art-0030.md", lambda t: t.replace("<rt>そう</rt>", "<rt></rt>", 1))),
    ("制定文の「（別冊）」を落とす", lambda d: _edit(d / "index.md", lambda t: t.replace('\n<p class="enact-s">（別冊）</p>', ""))),
    ("第94条第2項の文を第1項に移す", lambda d: _edit(d / "main/art-0094.md", lambda t: re.sub(
        r'(<span class="s">相手方と通じてした虚偽の意思表示は、無効とする。</span>)(</span></div>\n<div class="para" id="p2" data-num="2"><span class="pnum">２</span>　<span class="ptext">)(<span class="s">[^<]*</span>)',
        r"\1\3\2", t))),
    ("目次から第1条を消す", lambda d: _edit(d / "index.md", lambda t: t.replace("- [第一条（基本原則）](main/art-0001.md)\n", ""))),
]

MUTATIONS_KEIHO = [
    ("枝番の条（第19条の2）を消す", lambda d: (d / "main/art-019-2.md").unlink()),
    ("範囲の条を通常の条に書き換える", lambda d: _edit(d / "main/art-073to076.md", lambda t: t.replace('num: "73to76"', 'num: "73"').replace('range: ["73", "76"]', "range: null"))),
    ("第175条と第176条の見出しを入れ替える", lambda d: _swap_captions(d, "main/art-175.md", "main/art-176.md")),
    ("第175条第2項の項番号の表示を書き換える", lambda d: _edit(d / "main/art-175.md", lambda t: t.replace('<span class="pnum">２</span>', '<span class="pnum">３</span>'))),
    ("第175条第2項の文を第1項に移す", lambda d: _edit(d / "main/art-175.md", _move_first_sentence_up)),
    ("第21条の見出しのルビの読みを消す", lambda d: _edit(d / "main/art-021.md", lambda t: re.sub(r"<rt>[^<]+</rt>", "<rt></rt>", t, count=1))),
    ("制定文の「（別冊）」を落とす", lambda d: _edit(d / "index.md", lambda t: t.replace('\n<p class="enact-s">（別冊）</p>', ""))),
    ("目次から第1条を消す", lambda d: _edit(d / "index.md", lambda t: re.sub(r"- \[第一条[^\n]*\]\(main/art-001\.md\)\n", "", t, count=1))),
    ("附則の範囲の号の ID を書き換える", lambda d: _edit(d / "suppl/h30-072.md", lambda t: t.replace("i2to3", "i2", 1))),
]

MUTATIONS = {"minpo": MUTATIONS_MINPO, "keiho": MUTATIONS_KEIHO}


def self_test(law, out_dir, args):
    wrongly = []
    for name, mutate in MUTATIONS[law]:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / law
            shutil.copytree(str(out_dir), str(d))
            mutate(d)
            if not check_output(law, d, *args):
                wrongly.append(name)
    return wrongly


# ---------------------------------------------------------------- main

def verify(law, skip_regen=False, laws_dir=None):
    out_dir = Path(laws_dir or ROOT / "laws" / law)
    manifest = json.loads((ROOT / "data" / law / "manifest.json").read_text(encoding="utf-8"))
    expected = json.loads((ROOT / "tests" / "expected" / ("%s.json" % law)).read_text(encoding="utf-8"))
    try:
        model = read_xml(law, manifest)
    except Fail as e:
        return ["%s: %s" % (law, e)], None
    args = (model, manifest, expected)
    errors = check_output(law, out_dir, *args)
    if not errors:
        for name in self_test(law, out_dir, args):
            errors.append("自己試験: 壊した出力が合格してしまった（%s）" % name)
    if not errors and not skip_regen:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / law
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--law", law, "--out", str(out)],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if r.returncode != 0:
                errors.append("再生成: build が失敗した\n%s" % r.stdout.decode("utf-8", "replace"))
            else:
                a = {p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()}
                b = {p.relative_to(out_dir).as_posix(): p.read_bytes() for p in out_dir.rglob("*") if p.is_file()}
                for f in sorted(set(a) | set(b)):
                    if a.get(f) != b.get(f):
                        errors.append("再生成: %s が生成結果と違う（手で編集されている）" % f)
    summary = None
    if not errors:
        m = expected["counts"]["main"]
        summary = "%s: 合格。本則 %d 条（項 %d、号 %d）、附則 %d 件。壊した出力 %d 種はすべて不合格。" % (
            law, m["article"], m["paragraph"], m["item"], len(model["suppl"]), len(MUTATIONS[law]))
        if not expected.get("human_verified"):
            summary += "\n注意: tests/expected/%s.json はまだ人が原資料と照合していない（human_verified: false）。" % law
    return errors, summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--law", choices=sorted(LAWS), required=True)
    ap.add_argument("--skip-regen", action="store_true")
    args = ap.parse_args()
    errors, summary = verify(args.law, args.skip_regen)
    if errors:
        print("不合格: %d 件" % len(errors))
        for e in errors[:60]:
            print("  - " + e)
        return 1
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
