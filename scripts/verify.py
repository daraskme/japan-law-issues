#!/usr/bin/env python3
"""生成した条文を、入力 XML と別経路で照合する（PLAN.md §6 A 群 1〜5）。

このファイルは scripts/build.py を import しない。XML の読み方も出力の読み方も
変換器とは別に書いてある。変換器が毎回同じ欠落を出しても、ここで落ちるようにするため。

検査の内容:
  1. 構造の照合   前文の段落、章名、条名、項、号名、号の本文を所属先・出現順つきで比べる
  2. 本文の一致   段落・項・号を単位に文字列を比べる（出力側は pnum 要素だけを除く）
  3. 自己試験     わざと壊した出力が不合格になることを確かめる
  4. 期待値       tests/expected/kenpo.json に固定した値と比べる
  5. 形式         ファイルの過不足、参照キーの重複、未知の XML 要素、スキーマ適合
  +  再生成       build をやり直して差分がないこと（laws/ が手で編集されていないこと）

使い方:
  python3 scripts/verify.py
  python3 scripts/verify.py --skip-regen     # build をまだ書いていないとき

憲法の検査に続けて、民法など（scripts/build_law.py で生成する法令）を scripts/verify_law.py で検査する。
"""
import argparse
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAW = "kenpo"
LAW_TITLE = "日本国憲法"
FWSP = "　"
KNOWN_TAGS = {
    "Law", "LawNum", "LawBody", "LawTitle", "Preamble", "MainProvision",
    "Chapter", "ChapterTitle", "Article", "ArticleTitle",
    "Paragraph", "ParagraphNum", "ParagraphSentence", "Sentence",
    "Item", "ItemTitle", "ItemSentence",
}


def circled(n):
    return chr(0x2460 + n - 1)


# ---------------------------------------------------------------- XML 側

def read_xml(xml_path, errors):
    root = ET.parse(str(xml_path)).getroot()
    unknown = sorted({e.tag for e in root.iter()} - KNOWN_TAGS)
    if unknown:
        errors.append("XML: 未知の要素 %s" % ", ".join(unknown))
    seen_sentences = [0]

    def joined(parent, wrapper, where):
        ws = parent.findall(wrapper)
        if len(ws) != 1:
            errors.append("XML: %s の %s が %d 個" % (where, wrapper, len(ws)))
            return ""
        ss = ws[0].findall("Sentence")
        seen_sentences[0] += len(ss)
        for s in ss:
            if len(s):
                errors.append("XML: %s の Sentence に子要素がある" % where)
        return "".join(s.text or "" for s in ss)

    def paragraphs(parent, where):
        out = []
        for n, p in enumerate(parent.findall("Paragraph"), 1):
            if p.get("Num") != str(n):
                errors.append("XML: %s の Paragraph Num が連番でない" % where)
            if (p.findtext("ParagraphNum") or "").strip():
                errors.append("XML: %s 第%d項に原文の項番号がある（憲法では想定外）" % (where, n))
            items = []
            for m, it in enumerate(p.findall("Item"), 1):
                w = "%s 第%d項 第%d号" % (where, n, m)
                items.append((it.findtext("ItemTitle") or "", joined(it, "ItemSentence", w)))
            out.append({"text": joined(p, "ParagraphSentence", "%s 第%d項" % (where, n)), "items": items})
        return out

    body = root.find("LawBody")
    model = {
        "law_title": body.findtext("LawTitle"),
        "preamble": paragraphs(body.find("Preamble"), "前文"),
        "chapters": [],
        "articles": {},
        "order": [],
    }
    for ch in body.find("MainProvision").findall("Chapter"):
        title = ch.findtext("ChapterTitle")
        nums = []
        for a in ch.findall("Article"):
            num = a.get("Num")
            if num in model["articles"]:
                errors.append("XML: 条番号 %s が重複" % num)
            nums.append(num)
            model["order"].append(num)
            model["articles"][num] = {
                "title": a.findtext("ArticleTitle"),
                "chapter": title,
                "paras": paragraphs(a, "第%s条" % num),
            }
        model["chapters"].append((title, nums))

    counts = {
        "preamble_paragraphs": len(model["preamble"]),
        "chapters": len(model["chapters"]),
        "articles": len(model["articles"]),
        "main_paragraphs": sum(len(a["paras"]) for a in model["articles"].values()),
        "items": sum(len(p["items"]) for a in model["articles"].values() for p in a["paras"])
        + sum(len(p["items"]) for p in model["preamble"]),
        "sentences": seen_sentences[0],
    }
    # 取りこぼしの検出: 木全体を数えた値と、上でたどって集めた値が一致すること
    whole = {
        "articles": sum(1 for _ in root.iter("Article")),
        "items": sum(1 for _ in root.iter("Item")),
        "sentences": sum(1 for _ in root.iter("Sentence")),
        "paragraphs": sum(1 for _ in root.iter("Paragraph")),
    }
    collected = dict(counts, paragraphs=counts["preamble_paragraphs"] + counts["main_paragraphs"])
    for k, v in whole.items():
        if collected[k] != v:
            errors.append("XML: %s は木全体で %d 件だが、構造をたどると %d 件" % (k, v, collected[k]))
    if model["order"] != [str(i) for i in range(1, len(model["order"]) + 1)]:
        errors.append("XML: 条番号が 1 からの連番でない")
    return model, counts


# ---------------------------------------------------------------- 出力側

def parse_front_matter(text, rel, errors):
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        errors.append("%s: front matter がない" % rel)
        return {}, ""
    end = text.index("\n---\n", 4)
    fm = {}
    for line in text[4:end].split("\n"):
        key, sep, val = line.partition(": ")
        if not sep:
            errors.append("%s: front matter の行を読めない: %r" % (rel, line))
            continue
        if key in fm:
            errors.append("%s: front matter のキー %s が重複" % (rel, key))
        try:
            fm[key] = json.loads(val)
        except ValueError:
            errors.append("%s: front matter の値を読めない: %r" % (rel, line))
    return fm, text[end + 5:]


PARA_RE = re.compile(r'(?:<span class="pnum">([^<]*)</span>)?([^<]*)')
ITEM_RE = re.compile(r'<span class="item-title">([^<]*)</span><span class="item-sep">%s</span>([^<]*)' % FWSP)
ANCHOR_RE = re.compile(r'<a id="(p([0-9]+)(?:-i([0-9]+))?)"></a>')


def parse_provision_body(body, title, rel, errors):
    """本文を [{'text', 'pnum', 'items': [(号名, 本文)]}] に読む。書式が違えばエラーにする。"""
    if not body.endswith("\n") or body.endswith("\n\n"):
        errors.append("%s: 末尾の改行が不正" % rel)
    blocks = body.strip("\n").split("\n\n")
    if not blocks or blocks[0] != "# " + title:
        errors.append("%s: 見出しが title と一致しない" % rel)
    paras = []
    for b in blocks[1:]:
        lines = b.split("\n")
        m = ANCHOR_RE.fullmatch(lines[0]) if len(lines) == 2 else None
        if not m:
            errors.append("%s: 読めないブロック: %r" % (rel, b[:40]))
            continue
        pn, inum = int(m.group(2)), m.group(3)
        if inum is None:
            if pn != len(paras) + 1:
                errors.append("%s: 項の ID %s が連番でない" % (rel, m.group(1)))
            pm = PARA_RE.fullmatch(lines[1])
            if not pm:
                errors.append("%s: %s の本文に想定外の要素がある" % (rel, m.group(1)))
                continue
            paras.append({"pnum": pm.group(1), "text": html.unescape(pm.group(2)), "items": []})
        else:
            if not paras or pn != len(paras) or int(inum) != len(paras[-1]["items"]) + 1:
                errors.append("%s: 号の ID %s の位置が不正" % (rel, m.group(1)))
                continue
            im = ITEM_RE.fullmatch(lines[1])
            if not im:
                errors.append("%s: %s の書式が不正" % (rel, m.group(1)))
                continue
            paras[-1]["items"].append((html.unescape(im.group(1)), html.unescape(im.group(2))))
    return paras


LINK_RE = re.compile(r"- \[([^\]]+)\]\(([^)]+)\)")


def parse_index_body(body, rel, errors):
    """目次を [('link', 文字列, パス) | ('chapter', 章名)] の列に読む。凡例の節より前だけを対象にする。"""
    lines = body.split("\n")
    if not lines or lines[0] != "# " + LAW_TITLE:
        errors.append("%s: 見出しが法令名と一致しない" % rel)
    seq = []
    for line in lines[1:]:
        if line.startswith("## 収録範囲"):
            break
        if line.startswith("## "):
            seq.append(("chapter", line[3:]))
        else:
            m = LINK_RE.fullmatch(line)
            if m:
                seq.append(("link", m.group(1), m.group(2)))
    return seq


def art_path(num):
    return "main/art-%03d.md" % int(num)


# ---------------------------------------------------------------- スキーマ

def validate(value, schema, where, errors):
    t = schema.get("type")
    ok = {"string": isinstance(value, str), "array": isinstance(value, list), "object": isinstance(value, dict),
          "integer": isinstance(value, int) and not isinstance(value, bool)}.get(t, True)
    if not ok:
        errors.append("%s: 型が %s でない" % (where, t))
        return
    if "const" in schema and value != schema["const"]:
        errors.append("%s: %r であるべきところ %r" % (where, schema["const"], value))
    if "enum" in schema and value not in schema["enum"]:
        errors.append("%s: %r は許可された値でない" % (where, value))
    if "pattern" in schema and not re.search(schema["pattern"], value):
        errors.append("%s: %r が書式 %s に合わない" % (where, value, schema["pattern"]))
    if "minimum" in schema and value < schema["minimum"]:
        errors.append("%s: %r が最小値 %r 未満" % (where, value, schema["minimum"]))
    if t == "array":
        if len(value) < schema.get("minItems", 0):
            errors.append("%s: 要素が少ない" % where)
        for i, v in enumerate(value):
            validate(v, schema.get("items", {}), "%s[%d]" % (where, i), errors)
    if t == "object":
        for k in schema.get("required", []):
            if k not in value:
                errors.append("%s: 必須項目 %s がない" % (where, k))
        props = schema.get("properties", {})
        for k, v in value.items():
            if k in props:
                validate(v, props[k], "%s.%s" % (where, k), errors)
            elif schema.get("additionalProperties") is False:
                errors.append("%s: 定義にない項目 %s" % (where, k))


def schema_for(schemas, part):
    c, s = schemas["common"], schemas[part]
    return {"type": "object", "required": c["required"] + s["required"],
            "properties": dict(c["properties"], **s["properties"]), "additionalProperties": False}


# ---------------------------------------------------------------- 照合

def compare_paras(xml_paras, out_paras, numbered, where, errors):
    if len(xml_paras) != len(out_paras):
        errors.append("%s: 項（段落）の数が XML %d / 出力 %d" % (where, len(xml_paras), len(out_paras)))
        return
    for n, (xp, op) in enumerate(zip(xml_paras, out_paras), 1):
        w = "%s p%d" % (where, n)
        if xp["text"] != op["text"]:
            errors.append("%s: 本文が XML と一致しない" % w)
        want = circled(n) + FWSP if (numbered and n >= 2) else None
        if op["pnum"] != want:
            errors.append("%s: 便宜上の項番号が %r（期待 %r）" % (w, op["pnum"], want))
        if len(xp["items"]) != len(op["items"]):
            errors.append("%s: 号の数が XML %d / 出力 %d" % (w, len(xp["items"]), len(op["items"])))
            continue
        for m, (xi, oi) in enumerate(zip(xp["items"], op["items"]), 1):
            if xi[0] != oi[0]:
                errors.append("%s 第%d号: 号名が XML %r / 出力 %r" % (w, m, xi[0], oi[0]))
            if xi[1] != oi[1]:
                errors.append("%s 第%d号: 号の本文が XML と一致しない" % (w, m))


def check_output(laws_dir, xml_model, xml_counts, manifest, schemas, expected):
    """出力ディレクトリを検査し、エラーの一覧を返す。"""
    errors = []
    laws_dir = Path(laws_dir)
    want_files = {"index.md", "preamble.md"} | {art_path(n) for n in xml_model["order"]}
    have_files = {p.relative_to(laws_dir).as_posix() for p in laws_dir.rglob("*") if p.is_file()}
    for f in sorted(want_files - have_files):
        errors.append("ファイルがない: %s" % f)
    for f in sorted(have_files - want_files):
        errors.append("余分なファイル: %s" % f)

    pages = {}  # ref -> {'part', 'paras'}
    seen_refs = {}

    def load(rel, part):
        path = laws_dir / rel
        if not path.is_file():
            return None, None
        fm, body = parse_front_matter(path.read_text(encoding="utf-8"), rel, errors)
        validate(fm, schema_for(schemas, part), rel, errors)
        for k in ("law_revision_id", "as_of", "fetched_at"):
            if fm.get(k) != manifest[k]:
                errors.append("%s: %s が manifest と一致しない" % (rel, k))
        ref = fm.get("ref")
        if ref in seen_refs:
            errors.append("参照キー %s が重複: %s と %s" % (ref, seen_refs[ref], rel))
        seen_refs[ref] = rel
        return fm, body

    # 前文
    fm, body = load("preamble.md", "preamble")
    if fm is not None:
        paras = parse_provision_body(body, fm.get("title", ""), "preamble.md", errors)
        compare_paras(xml_model["preamble"], paras, False, "前文", errors)
        if fm.get("paragraphs") != len(xml_model["preamble"]):
            errors.append("preamble.md: paragraphs が段落数と一致しない")
        pages["kenpo/preamble"] = {"paras": paras}

    # 本則
    out_counts = {"preamble_paragraphs": len(pages.get("kenpo/preamble", {"paras": []})["paras"]),
                  "articles": 0, "main_paragraphs": 0, "items": 0}
    for idx, num in enumerate(xml_model["order"]):
        rel = art_path(num)
        xa = xml_model["articles"][num]
        fm, body = load(rel, "article")
        if fm is None:
            continue
        title = "%s %s" % (LAW_TITLE, xa["title"])
        want = {"ref": "kenpo/main/%s" % num, "num": num, "title": title, "chapter": xa["chapter"],
                "order": idx + 2, "paragraphs": len(xa["paras"]),
                "paragraph_numbers": "editorial" if len(xa["paras"]) > 1 else "none"}
        for k, v in want.items():
            if fm.get(k) != v:
                errors.append("%s: %s が %r（期待 %r）" % (rel, k, fm.get(k), v))
        paras = parse_provision_body(body, title, rel, errors)
        compare_paras(xa["paras"], paras, True, "第%s条" % num, errors)
        pages[want["ref"]] = {"paras": paras}
        out_counts["articles"] += 1
        out_counts["main_paragraphs"] += len(paras)
        out_counts["items"] += sum(len(p["items"]) for p in paras)

    # 目次（章名と条の並び）
    fm, body = load("index.md", "index")
    if fm is not None:
        want_seq = [("link", "前文", "preamble.md")]
        for title, nums in xml_model["chapters"]:
            want_seq.append(("chapter", title))
            want_seq += [("link", xml_model["articles"][n]["title"], art_path(n)) for n in nums]
        got_seq = parse_index_body(body, "index.md", errors)
        if got_seq != want_seq:
            for i, (g, w) in enumerate(zip(got_seq, want_seq)):
                if g != w:
                    errors.append("index.md: 目次の %d 番目が %r（期待 %r）" % (i + 1, g, w))
                    break
            else:
                errors.append("index.md: 目次の項目数が %d（期待 %d）" % (len(got_seq), len(want_seq)))

    # 件数（XML 側・出力側・期待値の三者）
    for k, v in expected["counts"].items():
        if xml_counts.get(k) != v:
            errors.append("件数 %s: XML %r / 期待値 %r" % (k, xml_counts.get(k), v))
        if k in out_counts and out_counts[k] != v:
            errors.append("件数 %s: 出力 %r / 期待値 %r" % (k, out_counts[k], v))

    # 人が照合する期待値
    for c in expected["checks"]:
        page = pages.get(c["ref"])
        if page is None:
            errors.append("期待値: %s のページがない" % c["ref"])
            continue
        if "paragraph_count" in c and len(page["paras"]) != c["paragraph_count"]:
            errors.append("期待値: %s の項数が %d（期待 %d）" % (c["ref"], len(page["paras"]), c["paragraph_count"]))
        if "anchor" not in c:
            continue
        w = "期待値: %s#%s" % (c["ref"], c["anchor"])
        n = int(c["anchor"][1:])
        if n > len(page["paras"]):
            errors.append("%s がない" % w)
            continue
        p = page["paras"][n - 1]
        if "equals" in c and p["text"] != c["equals"]:
            errors.append("%s: 本文が期待値と一致しない" % w)
        if "startswith" in c and not p["text"].startswith(c["startswith"]):
            errors.append("%s: 書き出しが期待値と一致しない" % w)
        if "pnum" in c and (p["pnum"].rstrip(FWSP) if p["pnum"] else None) != c["pnum"]:
            errors.append("%s: 項番号の表示が %r（期待 %r）" % (w, p["pnum"], c["pnum"]))
        if "items" in c and [list(i) for i in p["items"]] != c["items"]:
            errors.append("%s: 号が期待値と一致しない" % w)
    return errors


# ---------------------------------------------------------------- 自己試験

def _edit(path, fn):
    text = path.read_text(encoding="utf-8")
    new = fn(text)
    if new == text:
        raise AssertionError("自己試験の改変が当たらなかった: %s" % path.name)
    path.write_text(new, encoding="utf-8")


def _swap_item_titles(text):
    a, b, tmp = '<span class="item-title">一</span>', '<span class="item-title">二</span>', "\0"
    return text.replace(a, tmp).replace(b, a).replace(tmp, b)


def _shift_preamble_boundary(text):
    lines = text.split("\n")
    i1, i2 = lines.index('<a id="p1"></a>') + 1, lines.index('<a id="p2"></a>') + 1
    lines[i1], lines[i2] = lines[i1] + lines[i2][:6], lines[i2][6:]
    return "\n".join(lines)


MUTATIONS = [
    ("第7条の第一号と第二号の号名を入れ替え", lambda d: _edit(d / "main/art-007.md", _swap_item_titles)),
    ("前文の段落の境界を1つずらす", lambda d: _edit(d / "preamble.md", _shift_preamble_boundary)),
    ("第50条のファイルを消す", lambda d: (d / "main/art-050.md").unlink()),
    ("第9条第2項の区切りの空白を pnum の外に出す",
     lambda d: _edit(d / "main/art-009.md", lambda t: t.replace("②" + FWSP + "</span>", "②</span>" + FWSP))),
    ("第9条の本文を1語書き換える",
     lambda d: _edit(d / "main/art-009.md", lambda t: t.replace("これを保持しない", "これを保持する"))),
    ("第1条を別名で複製する（参照キーの重複）",
     lambda d: shutil.copy(str(d / "main/art-001.md"), str(d / "main/art-104.md"))),
    ("第25条の第2項を消す",
     lambda d: _edit(d / "main/art-025.md", lambda t: t[:t.index('\n<a id="p2"></a>')])),
]


def self_test(laws_dir, args_for_check):
    """壊した出力がすべて不合格になることを確かめる。通ってしまった改変の名前を返す。"""
    passed_wrongly = []
    for name, mutate in MUTATIONS:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "kenpo"
            shutil.copytree(str(laws_dir), str(d))
            mutate(d)
            if not check_output(d, *args_for_check):
                passed_wrongly.append(name)
    return passed_wrongly


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--laws-dir", default=str(ROOT / "laws" / LAW))
    ap.add_argument("--skip-regen", action="store_true", help="再生成して差分を見る検査を省く")
    args = ap.parse_args()
    laws_dir = Path(args.laws_dir)

    manifest = json.loads((ROOT / "data" / LAW / "manifest.json").read_text(encoding="utf-8"))
    schemas = json.loads((ROOT / "schema" / "kenpo.json").read_text(encoding="utf-8"))
    expected = json.loads((ROOT / "tests" / "expected" / "kenpo.json").read_text(encoding="utf-8"))
    xml_path = ROOT / "data" / LAW / manifest["file"]

    errors = []
    if hashlib.sha256(xml_path.read_bytes()).hexdigest() != manifest["sha256"]:
        errors.append("data: XML のハッシュが manifest と一致しない")
    xml_model, xml_counts = read_xml(xml_path, errors)
    check_args = (xml_model, xml_counts, manifest, schemas, expected)
    errors += check_output(laws_dir, *check_args)

    if not errors:
        for name in self_test(laws_dir, check_args):
            errors.append("自己試験: 壊した出力が合格してしまった（%s）" % name)

    if not errors and not args.skip_regen:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "kenpo"
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--law", "kenpo", "--out", str(out)],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if r.returncode != 0:
                errors.append("再生成: build が失敗した\n%s" % r.stdout.decode("utf-8", "replace"))
            else:
                a = {p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()}
                b = {p.relative_to(laws_dir).as_posix(): p.read_bytes() for p in laws_dir.rglob("*") if p.is_file()}
                for f in sorted(set(a) | set(b)):
                    if a.get(f) != b.get(f):
                        errors.append("再生成: %s が生成結果と違う（手で編集されている）" % f)

    summaries = []
    if not errors:
        import verify_law
        for law in sorted(verify_law.LAWS):
            law_errors, summary = verify_law.verify(law, args.skip_regen)
            errors += law_errors
            summaries.append(summary)

    if errors:
        print("不合格: %d 件" % len(errors))
        for e in errors[:60]:
            print("  - " + e)
        if len(errors) > 60:
            print("  …ほか %d 件" % (len(errors) - 60))
        return 1
    print("合格: 前文 %d 段落、%d 章、%d 条、%d 項、%d 号、%d 文。壊した出力 %d 種はすべて不合格。" % (
        xml_counts["preamble_paragraphs"], xml_counts["chapters"], xml_counts["articles"],
        xml_counts["main_paragraphs"], xml_counts["items"], xml_counts["sentences"], len(MUTATIONS)))
    if not expected.get("human_verified"):
        print("注意: tests/expected/kenpo.json はまだ人が原資料と照合していない（human_verified: false）。")
    for summary in summaries:
        print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
