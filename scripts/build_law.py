#!/usr/bin/env python3
"""編章節款目と条見出しを持つ法律（民法など）の法令標準 XML から、laws/<法令>/ の Markdown を生成する。

憲法は scripts/build.py の専用の変換器で生成し、こちらは使わない（憲法の出力を変えないため。PLAN.md §11）。

- 本則は1条＝1ファイル（main/art-NNNN[-枝番].md、範囲の条は main/art-NNNNtoNNNN.md）。
- 附則は改正法ごとに1ファイル（suppl/<元号1字><年2桁>-<号3桁>.md）。
- 目次は index.md（制定文、本則の目次、附則の一覧、未施行の改正、凡例）。
- 本文は1つの HTML ブロックで書き、ページ内の ID は XML の各階層の Num から作る（PLAN.md §11.2）。
- 想定していない XML 要素や構造が出たら、黙って捨てずに失敗する。
- 出力は入力だけで決まる。
"""
import hashlib
import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

VERSION = "0.1.0"
GENERATOR = "scripts/build_law.py %s" % VERSION
PROCESSING = "e-Gov 法令検索のデータを加工して作成"
ERAS = {"Meiji": "明治", "Taisho": "大正", "Showa": "昭和", "Heisei": "平成", "Reiwa": "令和"}
ERA_LETTER = {"明治": "m", "大正": "t", "昭和": "s", "平成": "h", "令和": "r"}
FWSP = "　"
KANJI_DIGIT = {"〇": "0", "一": "1", "二": "2", "三": "3", "四": "4", "五": "5", "六": "6", "七": "7", "八": "8", "九": "9"}
# 階層: (要素名, 題名の要素名, ID の接頭辞)
LEVELS = [("Part", "PartTitle", "part"), ("Chapter", "ChapterTitle", "ch"), ("Section", "SectionTitle", "sec"),
          ("Subsection", "SubsectionTitle", "sub"), ("Division", "DivisionTitle", "div")]
LAWS = {
    "minpo": {"short": "民法", "width": 4},
    "keiho": {"short": "刑法", "width": 3},
}


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- XML の読み方

def children(elem, allowed, where):
    kids = list(elem)
    for k in kids:
        if k.tag not in allowed:
            raise BuildError("%s に想定外の要素 <%s>" % (where, k.tag))
    return kids


def only(elem, tag, where):
    found = elem.findall(tag)
    if len(found) != 1:
        raise BuildError("%s の <%s> が %d 個" % (where, tag, len(found)))
    return found[0]


def opt(elem, tag, where):
    found = elem.findall(tag)
    if len(found) > 1:
        raise BuildError("%s の <%s> が %d 個" % (where, tag, len(found)))
    return found[0] if found else None


def inline(elem, where):
    """文字列とルビだけを含む要素を (HTML, 親文字だけの文字列) にする。"""
    h, t = [html.escape(elem.text or "", quote=False)], [elem.text or ""]
    for c in elem:
        if c.tag != "Ruby":
            raise BuildError("%s に想定外の要素 <%s>" % (where, c.tag))
        rts = children(c, {"Rt"}, where + " のルビ")
        if len(rts) != 1 or len(rts[0]) or (rts[0].tail or "").strip():
            raise BuildError("%s のルビの形が想定外" % where)
        base, reading = c.text or "", rts[0].text or ""
        h.append("<ruby>%s<rt>%s</rt></ruby>" % (html.escape(base, quote=False), html.escape(reading, quote=False)))
        t.append(base)
        h.append(html.escape(c.tail or "", quote=False))
        t.append(c.tail or "")
    return "".join(h), "".join(t)


def num_id(num, where):
    """XML の Num を ID の部品にする（1 → 1、398_22 → 398-22、1:4 → 1to4）。"""
    if not num or not re.fullmatch(r"[1-9][0-9]*(_[1-9][0-9]*)*(:[1-9][0-9]*(_[1-9][0-9]*)*)?", num):
        raise BuildError("%s の Num %r は想定外の書式" % (where, num))
    return num.replace("_", "-").replace(":", "to")


def sentences_html(wrapper, where):
    """ParagraphSentence / ItemSentence / Subitem1Sentence の中身。段（Column）は境界を保つ。"""
    kids = children(wrapper, {"Sentence", "Column"}, where)
    tags = {k.tag for k in kids}
    if not kids or len(tags) != 1:
        raise BuildError("%s の中身が想定外（%s）" % (where, sorted(tags)))
    if "Sentence" in tags:
        return "".join('<span class="s">%s</span>' % inline(s, where)[0] for s in kids)
    cols = []
    for n, col in enumerate(kids, 1):
        if col.get("Num") != str(n):
            raise BuildError("%s の段の Num が連番でない" % where)
        ss = children(col, {"Sentence"}, where + " の段")
        if not ss:
            raise BuildError("%s の段が空" % where)
        cols.append('<span class="col">%s</span>' % "".join('<span class="s">%s</span>' % inline(s, where)[0] for s in ss))
    return FWSP.join(cols)


def render_subitem(sub, prefix, where):
    w = "%s 細分%s" % (where, sub.get("Num"))
    children(sub, {"Subitem1Title", "Subitem1Sentence"}, w)
    sid = "%s-s%s" % (prefix, num_id(sub.get("Num"), w))
    title = inline(only(sub, "Subitem1Title", w), w)[0]
    return sid, '<div class="sub1" id="%s" data-num="%s"><span class="stitle">%s</span>%s<span class="stext">%s</span></div>' % (
        sid, sub.get("Num"), title, FWSP, sentences_html(only(sub, "Subitem1Sentence", w), w))


def render_item(item, prefix, where):
    w = "%s 第%s号" % (where, item.get("Num"))
    children(item, {"ItemTitle", "ItemSentence", "Subitem1"}, w)
    iid = "%s-i%s" % (prefix, num_id(item.get("Num"), w))
    ids = [iid]
    subs = []
    for s in item.findall("Subitem1"):
        sid, h = render_subitem(s, iid, w)
        ids.append(sid)
        subs.append(h)
    title = inline(only(item, "ItemTitle", w), w)[0]
    return ids, '<div class="item" id="%s" data-num="%s"><span class="ititle">%s</span>%s<span class="itext">%s</span>%s</div>' % (
        iid, item.get("Num"), title, FWSP, sentences_html(only(item, "ItemSentence", w), w), "".join(subs))


def render_paragraph(p, prefix, where):
    w = "%s 第%s項" % (where, p.get("Num"))
    children(p, {"ParagraphCaption", "ParagraphNum", "ParagraphSentence", "Item"}, w)
    if p.get("OldStyle") not in (None, "false"):
        raise BuildError("%s の OldStyle=%r は想定外" % (w, p.get("OldStyle")))
    pid = "%sp%s" % (prefix, num_id(p.get("Num"), w))
    ids = [pid]
    attrs = ' data-num="%s"' % p.get("Num")
    if p.get("OldNum") is not None:
        if p.get("OldNum") != "true":
            raise BuildError("%s の OldNum=%r は想定外" % (w, p.get("OldNum")))
        attrs += ' data-oldnum="true"'
    parts = []
    cap = opt(p, "ParagraphCaption", w)
    if cap is not None:
        parts.append('<span class="pcap">%s</span>' % inline(cap, w)[0])
    pnum = only(p, "ParagraphNum", w)
    if len(pnum):
        raise BuildError("%s の項番号に子要素がある" % w)
    if (pnum.text or "").strip():
        parts.append('<span class="pnum">%s</span>%s' % (html.escape(pnum.text.strip(), quote=False), FWSP))
    parts.append('<span class="ptext">%s</span>' % sentences_html(only(p, "ParagraphSentence", w), w))
    for it in p.findall("Item"):
        i_ids, h = render_item(it, pid, w)
        ids += i_ids
        parts.append(h)
    return ids, '<div class="para" id="%s"%s>%s</div>' % (pid, attrs, "".join(parts))


def paragraphs_html(parent, prefix, where):
    ids, out = [], []
    for p in parent.findall("Paragraph"):
        i, h = render_paragraph(p, prefix, where)
        ids += i
        out.append(h)
    if not out:
        raise BuildError("%s に項がない" % where)
    return ids, out


def sentence_texts(elem):
    return ["".join(inline(s, "")[1]) for s in elem.iter("Sentence")]


# ---------------------------------------------------------------- 番号と別表記

def kanji_num(s, where):
    if s == "元":
        return 1
    if not s or any(c not in KANJI_DIGIT for c in s):
        raise BuildError("%s の数字 %r を読めない" % (where, s))
    return int("".join(KANJI_DIGIT[c] for c in s))


def suppl_slug(amend):
    m = re.fullmatch(r"(明治|大正|昭和|平成|令和)(.+?)年(.+?)月(.+?)日法律第(.+?)号", amend or "")
    if not m:
        raise BuildError("附則の改正法番号 %r を読めない" % amend)
    year, number = kanji_num(m.group(2), amend), kanji_num(m.group(5), amend)
    return "%s%02d-%03d" % (ERA_LETTER[m.group(1)], year, number)


def wide(s):
    return s.translate(str.maketrans("0123456789", "０１２３４５６７８９"))


def number_label(num):
    """398_22 → 398条の22"""
    head, *branches = num.split("_")
    return head + "条" + "".join("の" + b for b in branches)


def aliases(short, nums):
    out = []
    for n in nums:
        lab = number_label(n)
        for form in (short + lab, short + "第" + lab):
            for v in (form, wide(form)):
                if v not in out:
                    out.append(v)
    return out


def path_part(num, width):
    head, *branches = num.split("_")
    return ("%0*d" % (width, int(head))) + "".join("-" + b for b in branches)


# ---------------------------------------------------------------- 生成

def front_matter(pairs):
    return "---\n" + "".join("%s: %s\n" % (k, json.dumps(v, ensure_ascii=False)) for k, v in pairs) + "---\n"


def build_files(root_dir, law):
    conf = LAWS[law]
    short, width = conf["short"], conf["width"]
    data = Path(root_dir) / "data" / law
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    xml_bytes = (data / manifest["file"]).read_bytes()
    if hashlib.sha256(xml_bytes).hexdigest() != manifest["sha256"]:
        raise BuildError("XML のハッシュが manifest と一致しない")
    root = ET.fromstring(xml_bytes)
    if root.tag != "Law" or root.get("LawType") != "Act":
        raise BuildError("法律の XML ではない")
    children(root, {"LawNum", "LawBody"}, "Law")
    body = only(root, "LawBody", "Law")
    children(body, {"LawTitle", "EnactStatement", "TOC", "MainProvision", "SupplProvision"}, "LawBody")
    law_title = inline(only(body, "LawTitle", "LawBody"), "LawTitle")[1]
    law_num = inline(only(root, "LawNum", "Law"), "LawNum")[1]
    promulgated = "%s%d年%d月%d日" % (ERAS[root.get("Era")], int(root.get("Year")), int(root.get("PromulgateMonth")), int(root.get("PromulgateDay")))

    common = [("law_id", manifest["law_id"]), ("law_revision_id", manifest["law_revision_id"])]
    tail = [("source_url", manifest["source_url"]), ("as_of", manifest["as_of"]), ("fetched_at", manifest["fetched_at"]),
            ("processing", PROCESSING), ("generator", GENERATOR)]
    files = {}

    def emit(rel, text):
        if rel in files:
            raise BuildError("出力パスが衝突: %s" % rel)
        files[rel] = text

    refs = set()

    def claim(ref):
        if ref in refs:
            raise BuildError("参照キーが衝突: %s" % ref)
        refs.add(ref)

    # 本則
    main = only(body, "MainProvision", "LawBody")
    toc_lines = []
    order = [0]

    def walk(elem, level, ancestors):
        """elem の子（下の階層か条）を XML の順にたどる。"""
        allowed = {"Article"} | {t for t, _, _ in LEVELS[level:]} | ({LEVELS[level - 1][1]} if level > 0 else set())
        for c in children(elem, allowed, "本則"):
            if c.tag == "Article":
                render_article(c, ancestors)
                continue
            if c.tag.endswith("Title"):
                continue
            idx = [t for t, _, _ in LEVELS].index(c.tag)
            if idx < level:
                raise BuildError("%s の下に %s がある" % (elem.tag, c.tag))
            tag, title_tag, pre = LEVELS[idx]
            where = "%s %s" % (tag, c.get("Num"))
            t_html, t_text = inline(only(c, title_tag, where), where)
            hid = (ancestors[-1][0] + "-" if ancestors else "") + "%s-%s" % (pre, num_id(c.get("Num"), where))
            if toc_lines and toc_lines[-1] != "":
                toc_lines.append("")
            toc_lines.append('%s <span id="%s">%s</span>' % ("#" * min(idx + 3, 6), hid, t_html))
            toc_lines.append("")
            walk(c, idx + 1, ancestors + [(hid, t_text)])

    def render_article(a, ancestors):
        num = a.get("Num") or ""
        w = "本則 第%s条" % num
        children(a, {"ArticleCaption", "ArticleTitle", "Paragraph"}, w)
        key = num_id(num, w)
        a_title_html, a_title = inline(only(a, "ArticleTitle", w), w)
        cap = opt(a, "ArticleCaption", w)
        cap_html, cap_text = inline(cap, w) if cap is not None else (None, None)
        ids, paras = paragraphs_html(a, "", w)
        if ":" in num:
            start, end = num.split(":")
            if "_" in start or "_" in end:
                raise BuildError("%s: 枝番を含む範囲は未対応" % w)
            covers = [str(n) for n in range(int(start), int(end) + 1)]
            rel = "main/art-%s.md" % "to".join(path_part(x, width) for x in (start, end))
            rng = [start, end]
        else:
            covers = [num]
            rel = "main/art-%s.md" % path_part(num, width)
            rng = None
        texts = sentence_texts(a)
        deleted = texts == ["削除"]
        order[0] += 1
        ref = "%s/main/%s" % (law, key)
        claim(ref)
        title = "%s %s%s" % (short, a_title, cap_text or "")
        body_html = "\n".join(['<div class="law-body">'] + (['<p class="acap">%s</p>' % cap_html] if cap_html else []) + paras + ["</div>"])
        emit(rel, front_matter([("ref", ref)] + common + [
            ("title", title), ("part", "main"), ("num", key), ("article_title", a_title), ("caption", cap_text),
            ("hierarchy", [t for _, t in ancestors]), ("hierarchy_ids", [i for i, _ in ancestors]),
            ("order", order[0]), ("paragraphs", len(a.findall("Paragraph"))), ("paragraph_numbers", "official"),
            ("deleted", deleted), ("range", rng), ("covers", covers), ("anchors", ids),
            ("search_aliases", aliases(short, covers)),
        ] + tail) + "# %s\n\n%s\n" % (title, body_html))
        toc_lines.append("- [%s%s](%s)%s" % (a_title, cap_text or "", rel, "（削除）" if deleted else ""))

    walk(main, 0, [])

    # 附則
    suppl_lines = []
    for sp in body.findall("SupplProvision"):
        amend = sp.get("AmendLawNum")
        w = "附則（%s）" % amend
        children(sp, {"SupplProvisionLabel", "Article", "Paragraph"}, w)
        if sp.get("Extract") not in (None, "true"):
            raise BuildError("%s の Extract=%r は想定外" % (w, sp.get("Extract")))
        extract = sp.get("Extract") == "true"
        slug = suppl_slug(amend)
        ref = "%s/suppl/%s" % (law, slug)
        claim(ref)
        label_html, label = inline(only(sp, "SupplProvisionLabel", w), w)
        arts, paras = sp.findall("Article"), sp.findall("Paragraph")
        if bool(arts) == bool(paras):
            raise BuildError("%s は条と項のどちらか一方だけを持つはず" % w)
        blocks, ids = [], []
        for a in arts:
            aw = "%s 第%s条" % (w, a.get("Num"))
            children(a, {"ArticleCaption", "ArticleTitle", "Paragraph"}, aw)
            aid = "a%s" % num_id(a.get("Num"), aw)
            ids.append(aid)
            cap = opt(a, "ArticleCaption", aw)
            p_ids, p_html = paragraphs_html(a, aid + "-", aw)
            ids += p_ids
            head = (['<p class="acap">%s</p>' % inline(cap, aw)[0]] if cap is not None else []) + [
                '<p class="atitle">%s</p>' % inline(only(a, "ArticleTitle", aw), aw)[0]]
            blocks.append('<div class="art" id="%s" data-num="%s">\n%s\n</div>' % (aid, a.get("Num"), "\n".join(head + p_html)))
        if paras:
            p_ids, p_html = paragraphs_html(sp, "", w)
            ids += p_ids
            blocks += p_html
        title = "%s 附則（%s）" % (short, amend)
        label_line = '<p class="suppl-label">%s%s</p>' % (label_html, "%s抄" % FWSP if extract else "")
        order[0] += 1
        emit("suppl/%s.md" % slug, front_matter([("ref", ref)] + common + [
            ("title", title), ("part", "suppl"), ("num", slug), ("amend_law_num", amend), ("extract", extract),
            ("order", order[0]), ("anchors", ids),
        ] + tail) + "# %s\n\n%s\n" % (title, "\n".join(['<div class="law-body">', label_line] + blocks + ["</div>"])))
        suppl_lines.append("- [%s](suppl/%s.md)%s" % (amend, slug, "（抄）" if extract else ""))

    # 目次
    enact = ['<p class="enact-s">%s</p>' % inline(e, "制定文")[0] for e in body.findall("EnactStatement")]
    pending = [r for r in manifest.get("revisions", []) if r["current_revision_status"] == "UnEnforced"]
    pending_lines = []
    for r in pending:
        when = r["amendment_enforcement_comment"] or ("%s（e-Gov の表示）" % r["amendment_enforcement_date"] if r["amendment_enforcement_date"] else "不明")
        pending_lines.append("| `%s` | %s（%s） | %s |" % (
            r["law_revision_id"], r["amendment_law_title"], r["amendment_law_num"], when.replace("|", "｜")))
    n_main = order[0] - len(suppl_lines)
    n_extract = sum(1 for sp in body.findall("SupplProvision") if sp.get("Extract") == "true")
    parts = [
        "# %s" % law_title, "",
        "%s。e-Gov の公布日の表示は%s。" % (law_num, promulgated), "",
        "## 制定文", "",
        '<div class="enact">\n%s\n</div>' % "\n".join(enact), "",
        "## 目次", "",
    ] + toc_lines + [
        "", "## 附則", "",
    ] + suppl_lines + [
        "", "## 未施行の改正", "",
    ] + ([
        "公布されているが、まだ施行されていない改正があります。このサイトの条文は現行の版で、これらの改正は反映していません。", "",
        "| 改正履歴 ID | 改正法 | 施行日の扱い（e-Gov の表示） |", "|---|---|---|",
    ] + pending_lines if pending_lines else ["この版の取得時点で、未施行の改正はありません。"]) + [
        "", "## 収録範囲と凡例", "",
        "- 収録しているのは、e-Gov 法令検索が収録する本則（%d ページ）と、改正法の附則 %d 件（うち抄録 %d 件）です。" % (n_main, len(suppl_lines), n_extract),
        "- 条の見出しと項番号は原文のものです。",
        "- 附則は改正法ごとに1ページにまとめています。抄録の附則は、e-Gov 自体が一部の条だけを収録しています。",
        "- 出典: [e-Gov 法令検索](%s)。基準日 %s、取得日時 %s、改正履歴 ID `%s`。%s。" % (
            manifest["source_url"], manifest["as_of"], manifest["fetched_at"], manifest["law_revision_id"], PROCESSING),
        "- これは法的助言ではありません。条文は改正を反映した現行の版で、各改正の公布日は改正法ごとに異なります。",
    ]
    emit("index.md", front_matter([("ref", law)] + common + [
        ("title", law_title), ("part", "index"), ("law_num", law_num), ("promulgated", promulgated),
        ("pending_revisions", len(pending)),
    ] + tail) + "\n".join(parts) + "\n")
    return files
