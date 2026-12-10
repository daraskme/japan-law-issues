#!/usr/bin/env python3
"""data/<法令> の法令標準 XML から laws/<法令> の条文 Markdown を生成する。

憲法はこのファイルの専用の変換器で、民法などは scripts/build_law.py で生成する（PLAN.md §11）。

憲法:

- 1条＝1ファイル。前文は preamble.md、本則は main/art-NNN.md、目次は index.md。
- 想定していない XML 要素や構造が出たら、黙って捨てずに失敗する。
- 同じパスに2回書こうとしたら失敗する。
- 出力は入力だけで決まる（何度実行しても同じバイト列になる）。

使い方:
  python3 scripts/build.py                         # 全法令の laws/<法令> を作り直す
  python3 scripts/build.py --law minpo             # 民法だけ
  python3 scripts/build.py --law kenpo --out DIR   # 別の場所に生成する（検査用）
"""
import argparse
import hashlib
import html
import json
import shutil
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import build_law

VERSION = "0.3.0"
ROOT = Path(__file__).resolve().parent.parent
LAW = "kenpo"
PROCESSING = "e-Gov 法令検索のデータを加工して作成"
ORIGINAL_URL = "https://www.digital.archives.go.jp/file/142415"
ERAS = {"Meiji": "明治", "Taisho": "大正", "Showa": "昭和", "Heisei": "平成", "Reiwa": "令和"}
FWSP = "　"


class BuildError(Exception):
    pass


def children(elem, allowed, where):
    """子要素を返す。allowed にない要素があれば失敗する。"""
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


def plain(elem, where):
    if len(elem):
        raise BuildError("%s に子要素がある" % where)
    return elem.text or ""


def sentences(wrapper, where):
    return "".join(plain(s, where) for s in children(wrapper, {"Sentence"}, where))


def read_paragraphs(parent, where):
    out = []
    for p in parent.findall("Paragraph"):
        w = "%s 第%s項" % (where, p.get("Num"))
        children(p, {"ParagraphNum", "ParagraphSentence", "Item"}, w)
        if plain(only(p, "ParagraphNum", w), w).strip():
            raise BuildError("%s に原文の項番号がある。憲法用の変換器は対応していない" % w)
        items = []
        for it in p.findall("Item"):
            wi = "%s 第%s号" % (w, it.get("Num"))
            children(it, {"ItemTitle", "ItemSentence"}, wi)
            items.append((plain(only(it, "ItemTitle", wi), wi), sentences(only(it, "ItemSentence", wi), wi)))
        out.append((sentences(only(p, "ParagraphSentence", w), w), items))
    return out


def article_aliases(num):
    """検索用の別表記。半角と全角の算用数字で引けるようにする（日本語入力では全角の数字が多い）。"""
    wide = num.translate(str.maketrans("0123456789", "０１２３４５６７８９"))
    forms = ["%s条", "第%s条", "憲法%s条", "憲法第%s条"]
    return [f % n for n in (num, wide) for f in forms]


def front_matter(pairs):
    return "---\n" + "".join("%s: %s\n" % (k, json.dumps(v, ensure_ascii=False)) for k, v in pairs) + "---\n"


def render_paragraphs(paras, numbered):
    blocks = []
    for n, (text, items) in enumerate(paras, 1):
        pnum = '<span class="pnum">%s%s</span>' % (chr(0x2460 + n - 1), FWSP) if (numbered and n >= 2) else ""
        blocks.append('<a id="p%d"></a>\n%s%s' % (n, pnum, html.escape(text, quote=False)))
        for m, (title, body) in enumerate(items, 1):
            blocks.append('<a id="p%d-i%d"></a>\n<span class="item-title">%s</span><span class="item-sep">%s</span>%s' % (
                n, m, html.escape(title, quote=False), FWSP, html.escape(body, quote=False)))
    return "\n\n".join(blocks)


def build(out_dir):
    return write_out(out_dir, build_kenpo_files())


def build_kenpo_files():
    manifest = json.loads((ROOT / "data" / LAW / "manifest.json").read_text(encoding="utf-8"))
    xml_bytes = (ROOT / "data" / LAW / manifest["file"]).read_bytes()
    if hashlib.sha256(xml_bytes).hexdigest() != manifest["sha256"]:
        raise BuildError("XML のハッシュが manifest と一致しない")
    root = ET.fromstring(xml_bytes)
    if root.tag != "Law" or root.get("LawType") != "Constitution":
        raise BuildError("憲法の XML ではない")
    children(root, {"LawNum", "LawBody"}, "Law")
    body = only(root, "LawBody", "Law")
    children(body, {"LawTitle", "Preamble", "MainProvision"}, "LawBody")
    law_title = plain(only(body, "LawTitle", "LawBody"), "LawTitle")
    law_num = plain(only(root, "LawNum", "Law"), "LawNum")

    common = [
        ("law_id", manifest["law_id"]),
        ("law_revision_id", manifest["law_revision_id"]),
    ]
    tail = [
        ("source_url", manifest["source_url"]),
        ("as_of", manifest["as_of"]),
        ("fetched_at", manifest["fetched_at"]),
        ("processing", PROCESSING),
        ("generator", "scripts/build.py %s" % VERSION),
    ]
    files = {}

    def emit(rel, text):
        if rel in files:
            raise BuildError("出力パスが衝突: %s" % rel)
        files[rel] = text

    # 前文
    pre = only(body, "Preamble", "LawBody")
    children(pre, {"Paragraph"}, "前文")
    pre_paras = read_paragraphs(pre, "前文")
    title = "%s 前文" % law_title
    emit("preamble.md", front_matter(
        [("ref", "%s/preamble" % LAW)] + common + [
            ("title", title), ("part", "preamble"), ("order", 1),
            ("paragraphs", len(pre_paras)), ("paragraph_numbers", "none"),
            ("search_aliases", ["前文", "憲法前文"]),
        ] + tail) + "# %s\n\n%s\n" % (title, render_paragraphs(pre_paras, False)))

    # 本則
    main = only(body, "MainProvision", "LawBody")
    children(main, {"Chapter"}, "本則")
    toc = ["- [前文](preamble.md)"]
    order = 1
    for ch in main.findall("Chapter"):
        children(ch, {"ChapterTitle", "Article"}, "章")
        ch_title = plain(only(ch, "ChapterTitle", "章"), "章名")
        toc += ["", "## %s" % ch_title, ""]
        for a in ch.findall("Article"):
            num = a.get("Num") or ""
            if not num.isdigit():
                raise BuildError("条番号 %r は憲法用の変換器が扱える書式ではない" % num)
            w = "第%s条" % num
            children(a, {"ArticleTitle", "Paragraph"}, w)
            a_title = plain(only(a, "ArticleTitle", w), w)
            paras = read_paragraphs(a, w)
            if not paras:
                raise BuildError("%s に項がない" % w)
            order += 1
            title = "%s %s" % (law_title, a_title)
            rel = "main/art-%03d.md" % int(num)
            emit(rel, front_matter(
                [("ref", "%s/main/%s" % (LAW, num))] + common + [
                    ("title", title), ("part", "main"), ("num", num), ("chapter", ch_title),
                    ("order", order), ("paragraphs", len(paras)),
                    ("paragraph_numbers", "editorial" if len(paras) > 1 else "none"),
                    ("search_aliases", article_aliases(num)),
                ] + tail) + "# %s\n\n%s\n" % (title, render_paragraphs(paras, True)))
            toc.append("- [%s](%s)" % (a_title, rel))

    # 目次
    era = ERAS[root.get("Era")]
    promulgated = "%s%d年%d月%d日" % (era, int(root.get("Year")), int(root.get("PromulgateMonth")), int(root.get("PromulgateDay")))
    notes = [
        "## 収録範囲と凡例",
        "",
        "- 収録しているのは、e-Gov 法令検索が収録する前文と本則%d条です。上諭・御名御璽・大臣の副署は e-Gov のデータに含まれないため、収録していません。[国立公文書館デジタルアーカイブの御署名原本](%s)で確認できます。" % (order - 1, ORIGINAL_URL),
        "- 原文に項番号はありません。第2項以降の丸数字（②、③…）は、閲覧の便宜のために付したものです。",
        "- 原文に条の見出しはありません。",
        "- 出典: [e-Gov 法令検索](%s)。基準日 %s、取得日時 %s、改正履歴 ID `%s`。%s。" % (
            manifest["source_url"], manifest["as_of"], manifest["fetched_at"], manifest["law_revision_id"], PROCESSING),
        "- これは法的助言ではありません。公布は%sの官報です。" % promulgated,
    ]
    emit("index.md", front_matter(
        [("ref", LAW)] + common + [("title", law_title), ("part", "index"),
                                   ("law_num", law_num), ("promulgated", promulgated)] + tail)
        + "# %s\n\n%s。%s公布。\n\n%s\n\n%s\n" % (law_title, law_num, promulgated, "\n".join(toc), "\n".join(notes)))

    return files


def write_out(out_dir, files):
    """途中で失敗しても既存の出力を壊さないよう、別の場所に作ってから入れ替える。"""
    out_dir = Path(out_dir)
    if out_dir.exists():
        strangers = [p for p in out_dir.rglob("*") if p.is_file() and p.suffix != ".md"]
        if strangers:
            raise BuildError("出力先に生成物でないファイルがある: %s" % strangers[0])
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=".build-", dir=str(out_dir.parent)))
    try:
        for rel, text in files.items():
            p = tmp / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        if out_dir.exists():
            shutil.rmtree(str(out_dir))
        tmp.rename(out_dir)
    finally:
        if tmp.exists():
            shutil.rmtree(str(tmp))
    return len(files)


LAW_NAMES = ["kenpo"] + sorted(build_law.LAWS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--law", choices=LAW_NAMES + ["all"], default="all")
    ap.add_argument("--out", default=None, help="出力先（--law で法令を1つ指定したときだけ）")
    args = ap.parse_args()
    laws = LAW_NAMES if args.law == "all" else [args.law]
    if args.out and len(laws) != 1:
        ap.error("--out は --law で法令を1つ指定したときだけ使える")
    for law in laws:
        out = args.out or str(ROOT / "laws" / law)
        try:
            files = build_kenpo_files() if law == "kenpo" else build_law.build_files(ROOT, law)
            n = write_out(out, files)
        except (BuildError, build_law.BuildError) as e:
            print("変換失敗（%s）: %s" % (law, e), file=sys.stderr)
            return 1
        print("生成: %d ファイル -> %s" % (n, out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
