#!/usr/bin/env python3
"""e-Gov 法令 API v2 から法令標準 XML を取得し、manifest.json に来歴を記録する。

取得は2段階（PLAN.md §2）:
  1. law_data/<法令ID>?asof=<基準日> で、基準日時点の改正履歴 ID を確定する。
  2. law_file/xml/<改正履歴ID> で XML を取得し、そのバイト列を保存してハッシュを取る。

使い方:
  python3 scripts/fetch.py                 # 今日を基準日として取得し、data/ と manifest を更新
  python3 scripts/fetch.py --as-of 2026-12-09
  python3 scripts/fetch.py --check         # 月次照合。何も書き換えない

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
LAWS = {"kenpo": "321CONSTITUTION"}
JST = datetime.timezone(datetime.timedelta(hours=9))


class FetchError(Exception):
    pass


def http_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "law-text-fetcher"})
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--law", default="kenpo", choices=sorted(LAWS))
    ap.add_argument("--as-of", default=None, help="基準日 YYYY-MM-DD（既定: 今日・日本時間）")
    ap.add_argument("--check", action="store_true", help="manifest と照合するだけで書き換えない")
    args = ap.parse_args()

    now = datetime.datetime.now(JST).replace(microsecond=0)
    as_of = args.as_of or now.date().isoformat()
    datetime.date.fromisoformat(as_of)  # 書式の検査
    law_id = LAWS[args.law]
    out_dir = ROOT / "data" / args.law
    manifest_path = out_dir / "manifest.json"

    try:
        revision_id, resolve_url = resolve_revision(law_id, as_of)
        body, file_url = fetch_xml(revision_id)
    except FetchError as e:
        print("取得失敗: %s" % e, file=sys.stderr)
        return 2
    sha = hashlib.sha256(body).hexdigest()

    if args.check:
        old = json.loads(manifest_path.read_text(encoding="utf-8"))
        diffs = []
        if old["law_revision_id"] != revision_id:
            diffs.append("改正履歴 ID: %s -> %s" % (old["law_revision_id"], revision_id))
        if old["sha256"] != sha:
            diffs.append("sha256: %s -> %s" % (old["sha256"], sha))
        if diffs:
            print("差異あり（基準日 %s）" % as_of)
            for d in diffs:
                print("  " + d)
            return 3
        print("差異なし（基準日 %s、改正履歴 ID %s）" % (as_of, revision_id))
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    xml_name = revision_id + ".xml"
    (out_dir / xml_name).write_bytes(body)
    manifest = {
        "law": args.law,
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
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("保存: data/%s/%s (%d bytes, sha256 %s)" % (args.law, xml_name, len(body), sha))
    return 0


if __name__ == "__main__":
    sys.exit(main())
