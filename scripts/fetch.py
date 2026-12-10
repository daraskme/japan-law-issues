#!/usr/bin/env python3
"""e-Gov 法令 API v2 から法令標準 XML を取得し、manifest.json に来歴を記録する。

取得は3段階（PLAN.md §2、§11.4）:
  1. law_data/<法令ID>?asof=<基準日> で、基準日時点の改正履歴 ID を確定する。
  2. law_file/xml/<改正履歴ID> で XML を取得し、そのバイト列を保存してハッシュを取る。
  3. law_revisions/<法令ID> で改正履歴の一覧（未施行の改正を含む）を取得し、manifest に記録する。

使い方:
  python3 scripts/fetch.py --law minpo                # 今日を基準日として取得し、data/ と manifest を更新
  python3 scripts/fetch.py --law kenpo --as-of 2026-12-09
  python3 scripts/fetch.py --check                    # 月次照合（全法令）。何も書き換えない
  python3 scripts/fetch.py --check --law minpo

--check は、現行の版の改正履歴 ID と XML のハッシュに加えて、改正履歴の一覧の追加・変更・消失も報告する
（manifest に一覧がない法令は、版とハッシュだけを比べる）。

--check の終了コード: 0=差異なし / 3=差異あり / 2=取得失敗（照合成功に数えない）
（1 は Python の異常終了と区別できないので使わない）
"""
import argparse
import datetime
import hashlib
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://laws.e-gov.go.jp/api/2"
ROOT = Path(__file__).resolve().parent.parent
LAWS = {"kenpo": "321CONSTITUTION", "minpo": "129AC0000000089", "keiho": "140AC0000000045"}
JST = datetime.timezone(datetime.timedelta(hours=9))
# 改正履歴の一覧で記録する項目。更新日時（updated）のように、内容が変わらなくても変わる項目は入れない。
REVISION_FIELDS = [
    "law_revision_id", "current_revision_status", "amendment_promulgate_date",
    "amendment_enforcement_date", "amendment_enforcement_comment", "amendment_scheduled_enforcement_date",
    "amendment_law_id", "amendment_law_title", "amendment_law_num", "repeal_status",
]


class FetchError(Exception):
    pass


def http_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "law-text-fetcher"})
    try:
        with urllib.request.urlopen(req, timeout=120) as res:
            if res.status != 200:
                raise FetchError("HTTP %s: %s" % (res.status, url))
            return res.read()
    except (urllib.error.URLError, TimeoutError) as e:
        raise FetchError("%s: %s" % (e, url))


def resolve_revision(law_id, as_of):
    """基準日時点の改正履歴 ID を返す。"""
    url = "%s/law_data/%s?%s" % (API, law_id, urllib.parse.urlencode({"asof": as_of}))
    try:
        info = json.loads(http_get(url).decode("utf-8"))
        rev = info["revision_info"]["law_revision_id"]
        got_id = info["law_info"]["law_id"]
    except (ValueError, KeyError) as e:
        raise FetchError("改正履歴 ID を読み取れない (%s): %s" % (e, url))
    if got_id != law_id or not rev.startswith(law_id + "_"):
        raise FetchError("応答の法令 ID が一致しない: %s / %s" % (got_id, rev))
    return rev, url


def fetch_xml(revision_id):
    url = "%s/law_file/xml/%s" % (API, revision_id)
    body = http_get(url)
    if not body.lstrip().startswith(b"<?xml") or b"<Law " not in body[:400]:
        raise FetchError("法令標準 XML ではない応答: %s" % url)
    return body, url


def fetch_revisions(law_id):
    url = "%s/law_revisions/%s" % (API, law_id)
    try:
        data = json.loads(http_get(url).decode("utf-8"))
        revs = data["revisions"]
    except (ValueError, KeyError) as e:
        raise FetchError("改正履歴の一覧を読み取れない (%s): %s" % (e, url))
    if not revs or any(not r.get("law_revision_id", "").startswith(law_id + "_") for r in revs):
        raise FetchError("改正履歴の一覧が空か、別の法令のものを含む: %s" % url)
    return [{k: r.get(k) for k in REVISION_FIELDS} for r in revs], url


def check(law, as_of):
    """manifest と照合する。差異の一覧を返す。"""
    law_id = LAWS[law]
    old = json.loads((ROOT / "data" / law / "manifest.json").read_text(encoding="utf-8"))
    revision_id, _ = resolve_revision(law_id, as_of)
    body, _ = fetch_xml(revision_id)
    diffs = []
    if old["law_revision_id"] != revision_id:
        diffs.append("改正履歴 ID: %s -> %s" % (old["law_revision_id"], revision_id))
    sha = hashlib.sha256(body).hexdigest()
    if old["sha256"] != sha:
        diffs.append("sha256: %s -> %s" % (old["sha256"], sha))
    if "revisions" in old:
        new_revs, _ = fetch_revisions(law_id)
        before = {r["law_revision_id"]: r for r in old["revisions"]}
        after = {r["law_revision_id"]: r for r in new_revs}
        for rid in sorted(set(after) - set(before)):
            diffs.append("改正履歴の追加: %s（%s、%s）" % (rid, after[rid]["current_revision_status"], after[rid]["amendment_law_title"]))
        for rid in sorted(set(before) - set(after)):
            diffs.append("改正履歴の消失: %s" % rid)
        for rid in sorted(set(before) & set(after)):
            changed = [k for k in REVISION_FIELDS if before[rid].get(k) != after[rid].get(k)]
            if changed:
                diffs.append("改正履歴の変更: %s（%s）" % (rid, "、".join(changed)))
    return revision_id, diffs


def fetch(law, as_of, now):
    law_id = LAWS[law]
    out_dir = ROOT / "data" / law
    revision_id, resolve_url = resolve_revision(law_id, as_of)
    body, file_url = fetch_xml(revision_id)
    revisions, revisions_url = fetch_revisions(law_id)
    if revision_id not in {r["law_revision_id"] for r in revisions}:
        raise FetchError("基準日の版 %s が改正履歴の一覧にない" % revision_id)
    sha = hashlib.sha256(body).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    xml_name = revision_id + ".xml"
    # 古い版の XML を消してから書く（論点が参照する版は git の履歴に残る）
    for old in out_dir.glob("%s_*.xml" % law_id):
        if old.name != xml_name:
            old.unlink()
    (out_dir / xml_name).write_bytes(body)
    manifest = {
        "law": law,
        "law_id": law_id,
        "law_revision_id": revision_id,
        "as_of": as_of,
        "fetched_at": now.isoformat(),
        "resolve_request_url": resolve_url,
        "file_url": file_url,
        "file": xml_name,
        "bytes": len(body),
        "sha256": sha,
        "source_url": "https://laws.e-gov.go.jp/law/%s" % law_id,
        "revisions_url": revisions_url,
        "revisions": revisions,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pending = sum(1 for r in revisions if r["current_revision_status"] == "UnEnforced")
    print("保存: data/%s/%s (%d bytes, sha256 %s)。改正履歴 %d 件（未施行 %d）" % (
        law, xml_name, len(body), sha, len(revisions), pending))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--law", choices=sorted(LAWS) + ["all"], default=None,
                    help="対象の法令。--check では省略すると全法令。取得では必須")
    ap.add_argument("--as-of", default=None, help="基準日 YYYY-MM-DD（既定: 今日・日本時間）")
    ap.add_argument("--check", action="store_true", help="manifest と照合するだけで書き換えない")
    args = ap.parse_args()

    now = datetime.datetime.now(JST).replace(microsecond=0)
    as_of = args.as_of or now.date().isoformat()
    datetime.date.fromisoformat(as_of)  # 書式の検査

    if args.check:
        laws = sorted(LAWS) if args.law in (None, "all") else [args.law]
        failed = found = False
        for law in laws:
            try:
                revision_id, diffs = check(law, as_of)
            except FetchError as e:
                print("%s: 取得失敗: %s" % (law, e), file=sys.stderr)
                failed = True
                continue
            if diffs:
                found = True
                print("%s: 差異あり（基準日 %s）" % (law, as_of))
                for d in diffs:
                    print("  " + d)
            else:
                print("%s: 差異なし（基準日 %s、改正履歴 ID %s）" % (law, as_of, revision_id))
        return 2 if failed else 3 if found else 0

    if args.law is None:
        ap.error("取得では --law を指定する（kenpo、minpo、all）")
    laws = sorted(LAWS) if args.law == "all" else [args.law]
    for law in laws:
        try:
            fetch(law, as_of, now)
        except FetchError as e:
            print("%s: 取得失敗: %s" % (law, e), file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
