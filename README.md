# 日本国憲法の条文と論点（仮称）

日本国憲法の条文を機械可読な形で保持し、条文に紐づく論点を出典つきで整理するプロジェクトです。
最初の対象は憲法だけです。他の法律と条例は、[計画](PLAN.md)の §9 にある条件を満たしてから着手します。

**これは法的助言ではありません。** 条文は e-Gov 法令検索のデータを加工して作成したもので、正本の代わりにはなりません。

## 現在の状態

| 段階 | 内容 | 状態 |
|---|---|---|
| P0-a | 条文（前文と第1条〜第103条） | 公開中: https://daraskme.github.io/japan-law-issues/ |
| P1 | 民法（本則1173条・附則67件） | 取り込み・検査・サイトのビルドは完了（ブランチ feat/minpo）。論点3本（94条2項の類推適用、177条の第三者と背信的悪意者、900条4号ただし書と憲法14条）は AI による下書きまで |
| P2 | 刑法（本則301条・附則36件） | 取り込み・検査・サイトのビルドは完了（ブランチ feat/minpo）。論点1本（175条とモザイク処理）は AI による下書きまで |
| P0-b | 論点3本 | 3本（前文の裁判規範性、生存権の法的性格、9条と自衛隊について裁判所が判断した範囲）とも AI による下書きまで。人による原典との照合はまだで、サイトには出していない。照合には [review/ronten-verification.md](review/ronten-verification.md) を使う |

## 読み方

- 条文の目次: [laws/kenpo/index.md](laws/kenpo/index.md)
- 収録範囲は、e-Gov 法令検索が収録する前文と本則103条です。上諭は収録していません。
- 原文に項番号と条の見出しはありません。第2項以降の丸数字は閲覧の便宜のために付したものです。

## 構成

```
data/<法令>/     e-Gov から取得した XML と、取得の記録（manifest.json）。手で編集しない
laws/<法令>/     XML から生成した条文。手で編集しない（kenpo: 日本国憲法、minpo: 民法、keiho: 刑法）
ronten/<法令>/   論点。人が責任を持つ
schema/          生成ページの front matter の定義
scripts/         fetch（取得）、build（変換。民法は build_law）、verify（検査。民法は verify_law）
tests/expected/  人が原資料と照合する期待値
site/            公開用サイト（Astro Starlight）。原稿は laws/ と ronten/ から毎回作り直す
```

参照キーは「法令／部／番号」です。例: `kenpo/preamble`、`kenpo/main/9`、項まで指すときは `kenpo/main/9#p2`。

## 使い方

Python 3.9 以上で動きます。追加のパッケージは要りません。

```bash
python3 scripts/fetch.py
```

```bash
python3 scripts/build.py
```

```bash
python3 scripts/verify.py
```

`fetch.py --check` は、現在の版を e-Gov から引き直して `manifest.json` と比べます（何も書き換えません）。

## サイト

Node.js 22.23 以上で動きます（Astro 7 の要件）。`site/` で実行します。

```bash
npm ci
```

```bash
npm run build
```

```bash
npm run preview
```

```bash
npm test
```

- `npm run build` は、`laws/` と `ronten/` からサイトの原稿を作り直してからビルドします。`status: draft` の論点はサイトに出ません。
- `npm test` は、検査用の見本を入れて本番と同じ形（ベースパスつき）でビルドし、リンク、項の ID、下書きの除外、検索を確かめます。
- GitHub Pages のプロジェクトサイトとして公開するときは、`SITE_BASE=/<リポジトリ名>/` と `SITE_URL=https://<ユーザー名>.github.io` を渡します。

### 検索

- 検索窓に条番号を入れると、検索結果の上に「条文へ移動」のリンクが出ます（`民法94条`、`憲法第九条`、`民法398条の22`、`刑法175条`、`第九条` など。算用数字・漢数字・全角、法令名の有無を問いません）。法令名がなければ、該当する法令のすべての条を出します（憲法が先）。
- 全文検索の順位だけでは、条番号の検索で目的の条が最上位に来ないことがあります（語を分けて数えるため）。検査では、憲法の算用数字の条番号（全103条 × 8 形式）が最上位に来ること、民法の法令名つきの条番号で最上位に来る割合が95%以上であることを確かめています（実測 2480/2562）。漢数字の条番号は、民法を加えてから全文検索の順位では当たりにくくなりました（実測 `第○条` 22/103、`○条` 12/103）。

## 検査していること

`verify.py` は変換器とは別のコードで、次を確かめます。

- 前文の段落、章名、条名、項、号名、号の本文が、所属先と順序を含めて XML と一致する
- わざと壊した出力（号名の入れ替え、段落の境界のずれ、条の欠落など7種）が不合格になる
- [tests/expected/kenpo.json](tests/expected/kenpo.json) の期待値と一致する
- ファイルの過不足、参照キーの重複、未知の XML 要素がなく、front matter が定義に合う
- 変換をやり直しても同じ結果になる（`laws/` が手で編集されていない）

期待値のファイルは、まだ人が原資料と照合していません（`human_verified: false`）。

## 出典と権利

- 条文の出典: [e-Gov 法令検索](https://laws.e-gov.go.jp/law/321CONSTITUTION)。取得した版と日時は [data/kenpo/manifest.json](data/kenpo/manifest.json) にあります。
- 法令は著作権法13条により著作権の目的となりません。`data/` と `laws/` に権利は主張しません。
- スクリプトは [MIT License](LICENSE)、論点本文は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) です。詳しくは [LICENSE-CONTENT](LICENSE-CONTENT) を参照してください。

## 連絡先

誤りの報告と論点の提案は Issue で受け付けます。**Issue に個人情報を書かないでください。**

削除依頼と、個人情報を含む報告のための非公開の連絡先: **未定（決まり次第ここに記載します）**

それまでの間、削除の依頼は、Issue に対象の場所（ファイル名や URL）だけを書いてください。理由や個人情報は書かないでください。

## 計画とレビューの記録

- [PLAN.md](PLAN.md)
- [review/](review/)
