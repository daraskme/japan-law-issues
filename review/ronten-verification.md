# 論点の照合チェックリスト

論点の下書き（AI が書いたもの）を、人が原典で照合するためのリストです。

## 使い方

1. リンクを開く。判決の PDF は該当の頁が開く。国会会議録は該当の発言が開く。
2. 「」内の語句を、ブラウザの検索（Cmd+F / Ctrl+F）で探す。
   - 判決の PDF は旧仮名づかい（「あつて」など）のまま。改行をまたぐと検索に当たらないことがあるので、そのときは語句の前半だけで探す。
3. 前後を読み、論点のファイルの記述が原典と合っているかを確かめる。合っていればチェックを付ける。
   - 合っていなければ、論点のファイルを直すか、その記述を削る。
4. 論点ごとに全部チェックが付いたら、その論点のファイルの front matter を次のように書き換える。
   - `author`: 執筆者の GitHub アカウント
   - `verified_by`: 照合した人の GitHub アカウント
   - `last_verified`: 照合した日（YYYY-MM-DD）
   - `authorship`: `ai-draft-human-verified`
   - `status`: `self-checked`（執筆者と照合者が別の人なら `reviewed`）
5. 各ファイル冒頭のコメント「確認の記録」を、照合の結果に合わせて書き直す（未確認のまま残す点は残す）。
6. `site/` で `npm run build` を実行すると、論点がサイトに出る。

このリストの語句がその頁・発言に実際にあることは、作成時（2026-12-12）に機械的に確かめてある。論点12本を載せている。
ただし「（自動の確認なし）」と書いた項目（外国の法令・判決）は、サイトの仕組み上、機械的には確かめていない。原文を開いて「」内の語句を探すこと。
確かめたのは語句の所在だけで、論点の記述が原典の趣旨に合っているかは確かめていない。それを確かめるのが照合である。
論点ごとの最後の「原典で確かめていないもの」は、論点のファイルの「確認の記録」から写した未確認の点で、引くべきだがまだ引いていない判決・資料を含む。末尾の「PDF の文字抽出の記録」は、文字検索の前提になる抽出の成否の記録である。

## 前文の裁判規範性

論点のファイル: [ronten/kenpo/zenbun-saiban-kihansei.md](../ronten/kenpo/zenbun-saiban-kihansei.md)


### 百里基地 最判平成元年

最三小判平成元年6月20日（百里基地訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52161/detail2/index.html)で確認する。

- [ ] 法廷意見は前文を9条とまとめて扱っている — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=4) で「前文を含む。以下同じ。」
- [ ] 「平和」は抽象的概念で、私法上の行為の効力の判断基準にならない — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=6) で「理念ないし目的としての抽象的概念」
- [ ] 9条を離れて民法90条の公序を形成しない — [9頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=9) で「憲法九条をはなれてこれとは別に」
- [ ] 伊藤正己裁判官の補足意見 — [14頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=14) で「訴訟における違法性の判断基準として」

### 長沼 最判昭和57年

最一小判昭和57年9月9日（長沼事件・上告審）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55157/detail2/index.html)で確認する。

- [ ] 訴えの利益の消滅で却下を是認 — [9頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55157.pdf#page=9) で「訴えの利益は失われたものというべき」
- [ ] 平和的生存権についての上告理由を退けた — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55157.pdf#page=11) で「原判決の右結論に影響のない点」

### 長沼 札幌高判

札幌高判昭和51年8月5日（長沼事件・控訴審。82頁以降に第一審判決）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/17841/detail5/index.html)で確認する。

- [ ] 前文は法的性質を有する — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=7) で「形式上憲法典の一部であつて」
- [ ] 第1段落の国民主権・代表民主制 — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=7) で「法的拘束力は絶対的なもの」
- [ ] 平和のうちに生存する権利は裁判規範として具体化されていない — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=7) で「現実的、個別的内容をもつものとして具体化」
- [ ] 9条は国家機関に対する一般的な禁止命令 — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=7) で「一般禁止命令」
- [ ] 訴え却下 — [23頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=23) で「当事者適格又は訴えの利益を欠き」

### 長沼 第一審

札幌高判昭和51年8月5日（長沼事件・控訴審。82頁以降に第一審判決）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/17841/detail5/index.html)で確認する。

- [ ] 保安林制度は平和的生存権を保護する — [87頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=87) で「平和的生存権を保護しようとしているもの」
- [ ] 平和的生存権は基本的人権そのもの — [94頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=94) で「基本的人権そのものであることを宣言するもの」
- [ ] 処分を取り消した（主文） — [82頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=82) で「指定を解除する旨の処分を取消す」

### イラク派遣 名古屋高判

名古屋高判平成20年4月17日（イラク派遣）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/36333/detail4/index.html)で確認する。

- [ ] 前文は法規範性を有する — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=22) で「法規範性を有するというべき憲法前文」
- [ ] 具体的権利性が肯定される場合がある — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=22) で「具体的権利性が肯定される場合がある」
- [ ] 抽象性を理由とする否定説への反論 — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=22) で「ひとり平和的生存権のみ」
- [ ] この事件では侵害は認められない — [24頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=24) で「具体的権利としての平和的生存権が侵害されたとまでは認められない」
- [ ] 控訴棄却 — [25頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=25) で「本件控訴をいずれも棄却する」

### 政府見解

- [ ] 大出内閣法制局長官（平成7年） — [1995-10-11 大出峻郎 発言番号143](https://kokkai.ndl.go.jp/txt/113405261X00219951011/143) で「それ自体として裁判規範として考えられているものではない」
- [ ] 前文は条文解釈の基準 — [1995-10-11 大出峻郎 発言番号143](https://kokkai.ndl.go.jp/txt/113405261X00219951011/143) で「解釈基準」

### 国会での発言（政府以外）

- [ ] 棟居快行（平成16年） — [2004-04-21 棟居快行 発言番号33](https://kokkai.ndl.go.jp/txt/115914184X00620040421/33) で「直接に効力を有する裁判規範ではない」
- [ ] 前文は解釈の指針 — [2004-04-21 棟居快行 発言番号33](https://kokkai.ndl.go.jp/txt/115914184X00620040421/33) で「解釈の指針」
- [ ] 鈴木安蔵（昭和29年） — [1954-03-22 鈴木安蔵 発言番号2](https://kokkai.ndl.go.jp/txt/101903981X00119540322/2) で「これは誤解である」

### 外国の制度

- [ ] 前文は実体的権限の源ではない — [アメリカ Jacobson 判決](https://www.law.cornell.edu/supremecourt/text/197/11)（自動の確認なし） で「substantive power」
- [ ] 結社の自由と前文 — [フランス 71-44 DC](https://www.conseil-constitutionnel.fr/decision/1971/7144DC.htm)（自動の確認なし） で「principes fondamentaux reconnus」
- [ ] 前文の法的内容 — [ドイツ BVerfGE 36, 1](https://www.servat.unibe.ch/dfr/bv036001.html)（自動の確認なし） で「rechtlichen Gehalt」
- [ ] 前文からの国の義務と却下 — [韓国 2004헌마859](https://www.law.go.kr/헌재결정례/(2004헌마859))（自動の確認なし） で「법통」
- [ ] 違憲とされた規定の内容 — [フランス 71-44 DC 理由第3項](https://www.conseil-constitutionnel.fr/decision/1971/7144DC.htm)（自動の確認なし） で「contrôle préalable par l'autorité judiciaire」

### 平成17年大法廷判決

最大判平成17年9月14日（在外選挙権）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52338/detail2/index.html)で確認する。

- [ ] 前文と1条で国民主権 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52338.pdf#page=4) で「前文及び１条において，主権が国民に存することを宣言し」
- [ ] 反対意見も前文から — [14頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52338.pdf#page=14) で「その前文において」

### 平成8年大法廷判決

最大判平成8年8月28日（沖縄代理署名訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52606/detail2/index.html)で確認する。

- [ ] 上告理由の平和的生存権 — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52606.pdf#page=7) で「憲法前文、九条、一三条に基づき保障された平和的生存権」

### 仙台高判令和5年

仙台高判令和5年12月5日（平和安全法制）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/92596/detail4/index.html)で確認する。

- [ ] 判断の冒頭で前文を引く — [10頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=10) で「前文第２段」

### 名古屋高判令和8年

名古屋高判令和8年8月5日（平和安全法制）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/97481/detail4/index.html)で確認する。

- [ ] 平和的生存権の抽象度 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-97481.pdf#page=8) で「その抽象度が高く」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 長沼事件の第一審判決の裁判年月日と事件番号（上の PDF に記載がない）。
- [ ] 各判決の判例集・判例誌での頁（民集の頁以外）。
- [ ] 名古屋高判平成20年4月17日が確定したかどうか。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 砂川事件の大法廷判決など、前文を条文解釈の手がかりにした判決。この下書きでは扱っていない。
- [ ] 「改正・立法の動向」は未調査。

## 生存権の法的性格

論点のファイル: [ronten/kenpo/25jo-seizonken-seikaku.md](../ronten/kenpo/25jo-seizonken-seikaku.md)


### 食糧管理法違反 最大判昭和23年

最大判昭和23年9月29日（食糧管理法違反事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/56515/detail2/index.html)で確認する。

- [ ] 25条2項 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=1) で「国家の任務の一つとして宣言したもの」
- [ ] 25条1項 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=2) で「国家の責務として宣言したもの」
- [ ] 具体的・現実的な権利ではない — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=2) で「個々の国民に対して具体的、現実的にかかる義務を有するのではない」
- [ ] 社会的立法によって生活権が設定充実される — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=2) で「生活権は設定充実せられてゆく」
- [ ] 食糧管理法は25条の趣旨に適合 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=3) で「五条の趣旨に適合する立法」
- [ ] 個別意見の所在 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf#page=3) で「裁判官沢田竹治郎の意見」

### 朝日訴訟 最大判昭和42年

最大判昭和42年5月24日（朝日訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54970/detail2/index.html)で確認する。

- [ ] 保護受給権は法的権利 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=1) で「保護受給権とも称すべきもの」
- [ ] 一身専属 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=1) で「一身専属の権利」
- [ ] 訴訟の終了 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=2) で「上告人の死亡と同時に終了し」
- [ ] 付け加えた意見の始まり — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=2) で「なお、念のために」
- [ ] 25条1項の性格 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=2) で「直接個々の国民に対して具体的権利を賦与したものではない」
- [ ] 厚生大臣の裁量 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=3) で「厚生大臣の合目的的な裁量に委されており」
- [ ] 逸脱・濫用なら司法審査の対象 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=3) で「裁量権の限界をこえた場合または裁量権を濫用した場合」
- [ ] この事件の基準は違法と断定できない — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=5) で「とうてい断定することができない」
- [ ] 奥野健一裁判官の補足意見 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=8) で「適正な保護基準による保護を受け得る権利」
- [ ] 田中二郎裁判官の反対意見 — [10頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=10) で「この考え方には賛成しがたい」
- [ ] 田中反対意見の25条の理解 — [15頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=15) で「直接具体的な請求権としての権利を付与したものでない」
- [ ] 田中反対意見の結論 — [23頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=23) で「直ちに違憲又は違法とし」
- [ ] 松田・岩田反対意見（草鹿同調） — [26頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=26) で「法律的には意味を有し得ない」

### 堀木訴訟 最大判昭和57年

最大判昭和57年7月7日（堀木訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55154/detail2/index.html)で確認する。

- [ ] 25条1項の性格 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=2) で「具体的・現実的に右のような義務を有することを規定したものではなく」
- [ ] 抽象的・相対的な概念 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=2) で「きわめて抽象的・相対的な概念」
- [ ] 立法府の広い裁量 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=3) で「立法府の広い裁量にゆだねられており」
- [ ] 審査の基準 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=3) で「著しく合理性を欠き明らかに裁量の逸脱・濫用」
- [ ] 併給調整は立法府の裁量 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=4) で「立法府の裁量の範囲に属する事柄」
- [ ] 14条・13条の問題 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=4) で「憲法一四条及び一三条違反の問題を生じうる」
- [ ] 個別意見なし — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf#page=5) で「裁判官全員一致の意見」

### 政府見解

- [ ] 大森内閣法制局長官（平成8年） — [1996-02-06 大森政輔 発言番号348](https://kokkai.ndl.go.jp/txt/113605261X00719960206/348) で「生活保障に関する具体的権利を認めたものではない」
- [ ] 津野内閣法制局長官（平成12年） — [2000-03-02 津野修 発言番号83](https://kokkai.ndl.go.jp/txt/114715261X00320000302/83) で「最終的な有権解釈」
- [ ] 渡辺年金局長（平成16年） — [2004-11-19 渡辺芳樹 発言番号19](https://kokkai.ndl.go.jp/txt/116104260X00920041119/19) で「特定の学説を採用して施策を進めているというものではございません」

### 国会での発言（政府以外）

- [ ] 中村睦男（平成15年） — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「プログラム規定説」
- [ ] 具体的権利説は少数説 — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「少数説にとどまって」
- [ ] 朝日訴訟の最高裁判決について — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「二十五条の中身に入らない」

### 外国の制度

- [ ] 最低限度の生活の基本権と審査 — [ドイツ 1 BvL 1/09](https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/2010/02/ls20100209_1bvl000109.html)（自動の確認なし） で「evident unzureichend」
- [ ] 行為規範と統制規範 — [韓国 94헌마33](https://www.law.go.kr/헌재결정례/(94헌마33))（自動の確認なし） で「통제규범」
- [ ] 合理性の審査 — [南アフリカ Grootboom](https://www.saflii.org/za/cases/ZACC/2000/19.html)（自動の確認なし） で「reasonable」
- [ ] 合理的根拠の審査 — [アメリカ Dandridge](https://www.law.cornell.edu/supremecourt/text/397/471)（自動の確認なし） で「second-guess」
- [ ] 本件では情報が不十分という留保 — [南アフリカ Grootboom 第33段落](https://www.saflii.org/za/cases/ZACC/2000/19.html)（自動の確認なし） で「we do not have sufficient information」

### 生活保護基準の改定

最三小判平成24年2月28日（老齢加算）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/82037/detail2/index.html)で確認する。

- [ ] 平成24年2月28日（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82037/detail2/index.html) で「生活保護法３条又は８条２項の規定に違反しない」
- [ ] 平成24年4月2日（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82172/detail2/index.html) で「原審の判断には，違法がある」
- [ ] 令和7年 改定の内容 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「物価変動率のみを直接の指標として」
- [ ] 令和7年 生活保護法違反 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「生活保護法３条、８条２項に違反して違法である」
- [ ] 令和7年 国賠法上の違法は否定 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「国家賠償法１条１項にいう違法があったということはできない」
- [ ] 個別意見 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「１につき補足意見、１、２につき反対意見」
- [ ] 同日の判決 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94226/detail2/index.html) で「令和6(行ヒ)170」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 昭和23年判決の4つの個別意見（沢田、井上、栗山、齋藤の各裁判官）の内容。所在だけ確認した。
- [ ] 朝日訴訟の第一審判決と控訴審判決の内容。本文では扱っていない。
- [ ] 堀木訴訟の控訴審判決の内容。
- [ ] 昭和57年判決より後の最高裁判決（学生無年金訴訟、老齢加算の廃止、生活保護基準の引下げに関するものなど）。この下書きでは扱っていない。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 「改正・立法の動向」は未調査。

## 9条と自衛隊について裁判所が判断した範囲

論点のファイル: [ronten/kenpo/9jo-jieitai-shiho-handan.md](../ronten/kenpo/9jo-jieitai-shiho-handan.md)


### 砂川事件 最大判昭和34年

最大判昭和34年12月16日（砂川事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55816/detail2/index.html)で確認する。

- [ ] 原判決の判断（最高裁による要約） — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=1) で「憲法三一条に違反し無効」
- [ ] 自衛権は否定されていない — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=1) で「無防備、無抵抗を定めたものではない」
- [ ] 自衛のための措置 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=2) で「国家固有の権能の行使として当然のこと」
- [ ] 自衛のための戦力についての留保 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=2) で「保持をも禁じたものであるか否かは別として」
- [ ] 外国軍隊は戦力に当たらない — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=2) で「結局わが国自体の戦力を指し」
- [ ] 司法審査の範囲 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=4) で「一見極めて明白に違憲無効であると認められない限りは」
- [ ] 終局的には国民の政治的批判 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=4) で「主権を有する国民の政治的批判」
- [ ] 米軍の駐留は一見極めて明白に違憲とはいえない — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=5) で「到底認められない」
- [ ] 結論は自衛のための戦力の問題にかかわらない — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=5) で「許さない趣旨のものであると否とにかかわらない」
- [ ] 補足意見7人・意見3人 — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=6) で「同奥野健一、同高橋潔の意見があるほか」
- [ ] 小谷勝重裁判官の意見 — [35頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=35) で「違憲審査権は及ばない」との趣旨の一連の部分につき反対する」
- [ ] 奥野・高橋裁判官の意見 — [47頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf#page=47) で「論理の一貫性を欠く」

### 長沼 第一審

札幌高判昭和51年8月5日（長沼事件・控訴審。82頁以降に第一審判決）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/17841/detail5/index.html)で確認する。

- [ ] 国の主張 — [88頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=88) で「司法権の審査の範囲には属さない」
- [ ] 憲法判断を回避しない — [88頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=88) で「違憲審査権を積極的に行使すべき場合に該当」
- [ ] 自衛隊は軍隊 — [116頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=116) で「外敵に対する実力的な戦闘行動を目的とする人的、物的手段としての組織体」
- [ ] 9条2項の戦力に当たる — [116頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=116) で「「陸海空軍」という「戦力」に該当」
- [ ] 防衛庁設置法・自衛隊法は効力を有しない — [116頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=116) で「その効力を有しえない」
- [ ] 森林法の公益上の理由に当たらない — [116頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=116) で「公益性をもつことはできない」

### 長沼 札幌高判

札幌高判昭和51年8月5日（長沼事件・控訴審。82頁以降に第一審判決）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/17841/detail5/index.html)で確認する。

- [ ] 結論とは別に見解を付加 — [19頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=19) で「見解を付加することとする」
- [ ] 統治行為の例外 — [21頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=21) で「一見極めて明白に違憲、違法と認められる場合」
- [ ] 9条2項前段は一義的に明確でない — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=22) で「一義的に明確な規定と解することができない」
- [ ] 一義的に禁じるのは侵略的な戦力だけ — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=22) で「侵略を企図し」
- [ ] 自衛隊は一見極めて明白に侵略的ではない — [23頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=23) で「一見極めて明白に侵略的なものであるとはいい得ない」
- [ ] 裁判所が判断すべきでない — [23頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf#page=23) で「統治行為に関する判断であり」

### 長沼 最判昭和57年

最一小判昭和57年9月9日（長沼事件・上告審）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55157/detail2/index.html)で確認する。

- [ ] 裁判要旨三（裁判例結果詳細のページで確認） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/55157/detail2/index.html) で「代替施設」

### 百里基地 最判平成元年

最三小判平成元年6月20日（百里基地訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52161/detail2/index.html)で確認する。

- [ ] 9条適合性を判断して決すべきでない — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=8) で「直接憲法九条の趣旨に適合するか否かを判断することによつて」
- [ ] 自衛隊法・防衛庁設置法の前提 — [9頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=9) で「実力組織の保持は禁止されないとの解釈」
- [ ] 反社会的との認識は確立していなかった — [9頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf#page=9) で「社会の一般的な観念として確立していたということはできない」

### イラク派遣 名古屋高判

名古屋高判平成20年4月17日（イラク派遣）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/36333/detail4/index.html)で確認する。

- [ ] 空輸活動の一部は一体化 — [21頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=21) で「他国による武力行使と一体化した行動」
- [ ] 平成9年の答弁を参照 — [21頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=21) で「大森内閣法制局長官の答弁」
- [ ] 9条1項違反の活動を含む — [21頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf#page=21) で「憲法９条１項に違反する活動を含んでいる」

### 政府見解

- [ ] 近藤内閣法制局長官（令和3年） — [2021-05-18 近藤正春 発言番号116](https://kokkai.ndl.go.jp/txt/120413950X01220210518/116) で「戦力には該当しない」
- [ ] 横畠内閣法制局長官（平成27年） — [2015-06-10 横畠裕介 発言番号55](https://kokkai.ndl.go.jp/txt/118903929X00820150610/55) で「伝統的に多かったというのは、これは紛れもない事実」
- [ ] 昭和47年見解と砂川判決 — [2015-06-10 横畠裕介 発言番号55](https://kokkai.ndl.go.jp/txt/118903929X00820150610/55) で「砂川判決で示されているとおり」
- [ ] 大森内閣法制局長官（平成9年） — [1997-02-13 大森政輔 発言番号110](https://kokkai.ndl.go.jp/txt/114005261X01219970213/110) で「一体となるような行動」
- [ ] 始関法務省審議官（平成20年） — [2008-04-25 始関正光 発言番号25](https://kokkai.ndl.go.jp/txt/116903815X00620080425/25) で「いわゆる傍論と言われるもの」
- [ ] 名古屋高判の違憲判断の部分は傍論 — [答弁書 内閣参質169第141号](https://www.sangiin.go.jp/japanese/joho1/kousei/syuisyo/169/touh/t169141.htm)（自動の確認なし） で「結論を導くのに必要のない傍論」
- [ ] 安倍内閣総理大臣（平成27年） — [2015-07-27 安倍晋三 発言番号14](https://kokkai.ndl.go.jp/txt/118915254X03420150727/14) で「個別的自衛権、集団的自衛権の区別を付けずに」

### 国会での発言（政府以外）

- [ ] 増田稔（平成13年） — [2001-11-21 増田稔 発言番号40](https://kokkai.ndl.go.jp/txt/115314184X00320011121/40) で「この二件のみ」
- [ ] 増田稔（平成13年） — [2001-11-21 増田稔 発言番号58](https://kokkai.ndl.go.jp/txt/115314184X00320011121/58) で「苫米地事件の場合とはまた違った判断基準」
- [ ] 水島朝穂（平成27年） — [2015-03-04 水島朝穂 発言番号44](https://kokkai.ndl.go.jp/txt/118914183X00220150304/44) で「疑似統治行為論」
- [ ] 坂元一哉（平成27年） — [2015-09-15 坂元一哉 発言番号171](https://kokkai.ndl.go.jp/txt/118913930X00120150915/171) で「判断は留保している」
- [ ] 広渡清吾（平成27年） — [2015-09-17 広渡清吾 発言番号26](https://kokkai.ndl.go.jp/txt/118913929X02120150917/26) で「援用はまさに曲解」

### 外国の制度

- [ ] 政治問題の指標 — [アメリカ Baker v. Carr](https://www.law.cornell.edu/supremecourt/text/369/186)（自動の確認なし） で「textually demonstrable」
- [ ] 連邦議会の事前の同意 — [ドイツ BVerfGE 90, 286](https://www.servat.unibe.ch/dfr/bv090286.html)（自動の確認なし） で「Zustimmung」
- [ ] 高度の政治的決断と却下 — [韓国 2003헌마814](https://www.law.go.kr/헌재결정례/(2003헌마814))（自動の確認なし） で「각하」
- [ ] 常設の軍隊の禁止 — [コスタリカ憲法12条](https://www.tse.go.cr/pdf/normativa/constitucion.pdf)（自動の確認なし） で「Se proscribe el Ejército」
- [ ] 戦争の否認 — [イタリア憲法11条](https://www.governo.it/it/costituzione-italiana/principi-fondamentali/2839)（自動の確認なし） で「ripudia la guerra」

### 令和元年判決

最一小判令和元年7月22日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/88816/detail2/index.html)で確認する。

- [ ] 令和元年7月22日（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/88816/detail2/index.html) で「蓋然性があること」を満たさない場合には，不適法」
- [ ] 破棄差戻し — [裁判例結果詳細](https://www.courts.go.jp/hanrei/88816/detail2/index.html) で「破棄差戻」

### 平成8年大法廷判決

最大判平成8年8月28日（沖縄代理署名訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52606/detail2/index.html)で確認する。

- [ ] 条約を合憲として審査（砂川判決を参照） — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52606.pdf#page=7) で「違憲無効であることが一見極めて明白でない以上」
- [ ] 駐留軍用地特措法は違憲でない — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52606.pdf#page=8) で「憲法前文、九条、一三条、二九条三項に違反するものということはできない」

### 仙台高判令和5年

仙台高判令和5年12月5日（平和安全法制）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/92596/detail4/index.html)で確認する。

- [ ] 危険性の高まりは一般的抽象的な可能性 — [19頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=19) で「一般的抽象的な可能性として否定できない」
- [ ] 違憲性が明白なら違法になり得る — [20頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=20) で「違法な権利利益の侵害になり得ると解する」
- [ ] 明白に違反するとまではいえない — [24頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=24) で「明白に違反するとまではいえないというべきである」
- [ ] 限界を超えると解する余地 — [21頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=21) で「限界を超えると解する余地もある」
- [ ] 仮定の条件 — [22頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=22) で「仮にそれが憲法解釈において許される範囲であるとすれば」
- [ ] 国会答弁が守られることが前提 — [23頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=23) で「前提とすれば」
- [ ] 危険性の高まり（限定なし） — [19頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=19) で「テロの対象とされたりする危険性が高まることは否定できない」
- [ ] 憲法改正決定権・国民投票権 — [24頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf#page=24) で「主張自体において理由がない」

### 名古屋高判令和8年

名古屋高判令和8年8月5日（平和安全法制）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/97481/detail4/index.html)で確認する。

- [ ] 平和的生存権の抽象度 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-97481.pdf#page=8) で「社会的な共通認識が形成されるに至っているとは認められない」
- [ ] 侵害を問わない憲法判断は付随的審査制に反する — [10頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-97481.pdf#page=10) で「付随的違憲審査制を採用していることに反する」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 安保法制違憲訴訟について最高裁が判断を示したかどうか。調査（review/research-codex.md、review/research-fable.md）では、少なくとも東京国賠訴訟（令和5年9月6日、第二小法廷）など複数の事件で上告棄却・上告不受理の決定があり、憲法判断を示したものは見当たらないとされた。ただし AI が確かめたのは、国会会議録にこれに触れた発言がないことだけで、決定書と、裁判所・法務省の資料は開いていない。仙台高判は、原告が上告を断念したと報道されている（確定日は未確認）。
- [ ] 砂川事件の原審（東京地方裁判所昭和34年3月30日判決）の全文。本文の原審の説明は、最高裁判決の要約（PDF 1頁）による。
- [ ] 砂川事件の補足意見（田中耕太郎、島保、藤田八郎・入江俊郎、垂水克己、河村大助、石坂修一の各裁判官）の内容。
- [ ] 長沼事件の第一審判決の裁判年月日と事件番号。
- [ ] 百里基地訴訟の第一審・控訴審の内容。
- [ ] 名古屋高判平成20年4月17日が確定したかどうか。
- [ ] ほかに自衛隊や9条の憲法適合性が争われた事件（恵庭事件など）。この下書きでは扱っていない。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 「改正・立法の動向」は未調査。

## 94条2項の類推適用

論点のファイル: [ronten/minpo/94jo-2ko-ruisui.md](../ronten/minpo/94jo-2ko-ruisui.md)


### 最判昭和29年8月20日

最二小判昭和29年8月20日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/57213/detail2/index.html)で確認する。

- [ ] 通謀した虚偽の移転登記と選ぶところがない — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-57213.pdf#page=1) で「何等えらぶところがない」
- [ ] 94条2項を類推 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-57213.pdf#page=1) で「民法九四条二項を類推し」
- [ ] 藤田八郎裁判官の少数意見 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-57213.pdf#page=2) で「藤田裁判官の少数意見」
- [ ] 少数意見の理由 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-57213.pdf#page=2) で「その法理上の根拠を詳にしない」

### 最判昭和45年9月22日

最三小判昭和45年9月22日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54141/detail2/index.html)で確認する。

- [ ] 承認していたときは類推適用 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54141.pdf#page=1) で「明示または黙示に承認していたとき」
- [ ] 承認の前後で差を設けない — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54141.pdf#page=1) で「保護に差等を設けるべき理由はない」
- [ ] この事件のあてはめ — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54141.pdf#page=2) で「承認のもとに存続せしめられていた」

### 最判平成18年2月23日

最一小判平成18年2月23日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52380/detail2/index.html)で確認する。

- [ ] 売買契約書への署名押印（事案） — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=2) で「売却する意思がないのに甲から言われるままに署名押印」
- [ ] 所有者の不注意 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「余りにも不注意な行為」
- [ ] 帰責性の程度 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「あえて放置した場合と同視し得るほど重い」
- [ ] 94条2項・110条の類推適用 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「９４条２項，１１０条の類推適用」
- [ ] 個別意見なし — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「裁判官全員一致」

### 第三者の無過失

最一小判昭和43年10月17日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54020/detail2/index.html)で確認する。

- [ ] 昭和43年10月17日判決（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/54020/detail2/index.html) で「善意無過失の第三者に対抗することができない」
- [ ] 参照法条に110条 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/54020/detail2/index.html) で「民法110条」
- [ ] 昭和45年11月19日判決（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53178/detail2/index.html) で「善意無過失であるかぎり」
- [ ] 平成15年6月13日判決（判示事項） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/62528/detail2/index.html) で「原審の判断に違法があるとされた事例」

### 政府見解

- [ ] 藤井民事局長（昭和63年） — [1988-04-22 藤井正雄 発言番号111](https://kokkai.ndl.go.jp/txt/111205206X01119880422/111) で「九十四条二項の類推適用という判例理論」

### 国会での発言（政府以外）

- [ ] 川井健（昭和63年） — [1988-05-17 川井健 発言番号38](https://kokkai.ndl.go.jp/txt/111215206X00619880517/38) で「学界でも見解が分かれて」
- [ ] 判例の積み重ね — [1988-05-17 川井健 発言番号38](https://kokkai.ndl.go.jp/txt/111215206X00619880517/38) で「九十四条二項の類推適用などの判例も積み重ね」

### 外国の制度

- [ ] 登記の公信力 — [ドイツ民法典892条](https://www.gesetze-im-internet.de/bgb/__892.html)（自動の確認なし） で「Öffentlicher Glaube」
- [ ] 善意の取得者の保護 — [スイス民法典973条](https://www.fedlex.admin.ch/eli/cc/24/233_245_233/de#art_973)（自動の確認なし） で「guten Glauben」
- [ ] 登記の公信力の否定 — [韓国 2018다205209](https://www.law.go.kr/판례/(2018다205209))（自動の確認なし） で「공신력을 인정하지 않고」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 昭和45年判決が引用する最一小判昭和45年4月16日（民集24巻4号）の内容。
- [ ] そのほかの94条2項類推適用の判決。上の注意に挙げた3件は裁判要旨だけを読んだ。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 平成29年の民法（債権関係）改正の審議で、この判例法理が議論されたかどうか。「改正・立法の動向」は未調査。

## 177条の「第三者」と背信的悪意者

論点のファイル: [ronten/minpo/177jo-haishinteki-akuisha.md](../ronten/minpo/177jo-haishinteki-akuisha.md)


### 最判昭和43年8月2日

最二小判昭和43年8月2日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54084/detail2/index.html)で確認する。

- [ ] 事案 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54084.pdf#page=1) で「高値でこれを売りつけて利益を得る目的」
- [ ] 背信的悪意者は第三者に当たらない — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54084.pdf#page=2) で「かかる背信的悪意者は」
- [ ] 個別意見なし — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54084.pdf#page=2) で「裁判官全員の一致」

### 最判平成18年1月17日

最三小判平成18年1月17日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52426/detail2/index.html)で確認する。

- [ ] 時効完成後の譲受人には対抗できない — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf#page=5) で「特段の事情のない限り，これを対抗することができない」
- [ ] 第三者は善意悪意を問わない — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf#page=6) で「一般的にはその善意・悪意を問わない」
- [ ] 多年の占有の認識 — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf#page=6) で「多年にわたり当該不動産を占有している事実を認識」
- [ ] 要件の充足の認識は不要 — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf#page=7) で「すべて具体的に認識していなくても」
- [ ] 破棄差戻し — [7頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf#page=7) で「更に審理を尽くさせるため」

### 関連する判決

最三小判平成8年10月29日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52520/detail2/index.html)で確認する。

- [ ] 平成8年10月29日判決（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52520/detail2/index.html) で「丁自身が背信的悪意者と評価されるのでない限り」
- [ ] 平成10年2月13日判決（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52815/detail2/index.html) で「認識することが可能であったとき」
- [ ] 設定を知らなくても第三者に当たらない — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52815/detail2/index.html) で「知らなかったとしても」

### 外国の制度

- [ ] 先に公示した善意の取得者 — [フランス民法典1198条（英訳）](https://www.justice.gouv.fr/sites/default/files/migrations/textes/art_pix/Translationrevised2018final.pdf)（自動の確認なし） で「good faith」
- [ ] 積極的加担 — [韓国 93다55289](https://www.law.go.kr/판례/(93다55289))（自動の確認なし） で「적극 가담」
- [ ] 二重売買と背任罪 — [韓国 2017도4027](https://www.law.go.kr/판례/(2017도4027))（自動の確認なし） で「배임죄」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 両判決が引用する先例（最三小判昭和31年4月24日、最三小判昭和40年12月21日、最二小判昭和43年11月15日、最一小判昭和44年1月16日）の内容。
- [ ] 大審院の判例（177条の「第三者」の範囲を限定したもの）。裁判所ウェブサイトに全文がないため扱っていない。
- [ ] 平成18年判決の差戻し後の結論。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 国会会議録では、この論点についての政府見解や研究者の発言を見つけられなかった。
- [ ] 「改正・立法の動向」は未調査。

## 嫡出でない子の相続分

論点のファイル: [ronten/minpo/900jo-hichakushutsushi-sozokubun.md](../ronten/minpo/900jo-hichakushutsushi-sozokubun.md)


### 最大決平成7年7月5日

最大決平成7年7月5日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55859/detail2/index.html)で確認する。

- [ ] 14条1項の趣旨 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=1) で「合理的理由のない差別を禁止する趣旨」
- [ ] 補充的な規定 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=4) で「補充的に機能する規定」
- [ ] 審査の基準 — [4頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=4) で「立法府に与えられた合理的な裁量判断の限界を超えていない」
- [ ] 立法理由 — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=5) で「法律婚の尊重と非嫡出子の保護の調整」
- [ ] 補足意見と反対意見の所在 — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=6) で「同遠藤光男の反対意見があるほか」
- [ ] 反対意見の結論 — [14頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=14) で「一四条一項に違反して無効」
- [ ] 反対意見: 過去の裁判・合意の効力 — [17頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=17) で「合意の効力を維持すべき」

### 最大決平成25年9月4日

最大決平成25年9月4日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/83520/detail2/index.html)で確認する。

- [ ] 事件番号の併記 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=1) で「第９８５号」
- [ ] ドイツ1998年法・フランス2001年法 — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=5) で「非嫡出子の相続法上の平等化に関する法律」
- [ ] 「辛うじて」維持 — [9頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=9) で「辛うじて」
- [ ] 事情の総合的考察 — [10頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=10) で「総合的に考察」
- [ ] 子を個人として尊重 — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「子を個人として尊重」
- [ ] 合理的な根拠は失われていた — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「合理的な根拠は失われていた」
- [ ] 平成7年決定を変更しない — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「判断を変更するものではない」
- [ ] 確定した法律関係には及ばない — [12頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=12) で「確定的なものとなった」
- [ ] 可分債権・可分債務 — [12頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=12) で「可分債権」
- [ ] 全員一致 — [13頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=13) で「裁判官全員一致」
- [ ] 補足意見3人 — [13頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=13) で「同岡部喜代子の各補足意見」

### 政府見解

- [ ] 谷垣法務大臣（平成25年） — [2013-11-05 谷垣禎一 発言番号192](https://kokkai.ndl.go.jp/txt/118515206X00220131105/192) で「速やかに違憲状態を解消」
- [ ] 他の事項は併せて行わない — [2013-11-05 谷垣禎一 発言番号192](https://kokkai.ndl.go.jp/txt/118515206X00220131105/192) で「その他の事項を併せて行うことは今考えてございません」

### 外国の制度

- [ ] 14条と8条の違反 — [欧州人権裁判所 Marckx](https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=001-57534)（自動の確認なし） で「Article 14」
- [ ] 14条と8条の違反 — [欧州人権裁判所 Brauer](https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=001-92752)（自動の確認なし） で「Article 14」
- [ ] フランスの2001年の法律 — [閣僚委員会決議 ResDH(2005)25](https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=001-68980)（自動の確認なし） で「2001-1135」
- [ ] 均等の相続分 — [韓国民法1009条](https://www.law.go.kr/법령/민법/제1009조)（自動の確認なし） で「법정상속분」

### その後の最高裁判決

最一小判平成25年9月26日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/83587/detail2/index.html)で確認する。

- [ ] 平成25年9月26日（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/83587/detail2/index.html) で「憲法１４条１項に違反しない」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 平成7年決定の補足意見5人分と、反対意見の理由の全体。
- [ ] 平成25年決定が違憲判断の根拠として挙げた事情（PDF 6〜11頁）の個別の内容。本文では、事情を列挙した10頁の結論部分、9頁の「辛うじて」、5頁の諸外国の説明、12頁の可分債権・可分債務の部分だけを読んで書いた（2026-12-10、レビューの指摘を受けて追記）。
- [ ] 平成25年決定のあいだに出た小法廷の判決・決定（平成25年決定の 3(3)キ が挙げるもの）。
- [ ] 平成25年の改正法（平成25年法律第94号）の国会審議の全体。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。

## わいせつ物頒布等罪（刑法175条）とモザイク処理

論点のファイル: [ronten/keiho/175jo-waisetsu-mosaic.md](../ronten/keiho/175jo-waisetsu-mosaic.md)


### チャタレー事件

最大判昭和32年3月13日（チャタレー事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/51271/detail2/index.html)で確認する。

- [ ] わいせつの定義 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf#page=2) で「徒らに性欲を興奮」
- [ ] 社会通念の判断は裁判官に — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf#page=5) で「裁判官に委ねられている」
- [ ] 性行為の非公然性の原則 — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf#page=6) で「性行為の非公然性の原則」
- [ ] 公共の福祉の内容 — [10頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf#page=10) で「最少限度の性道徳を維持する」
- [ ] 検閲の禁止との関係 — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf#page=11) で「禁止できなくなつたと推論することはできない」

### 悪徳の栄え事件

最大判昭和44年10月15日（悪徳の栄え事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/50747/detail2/index.html)で確認する。

- [ ] 反対意見5人 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50747.pdf#page=8) で「同大隅健一郎の反対意見があるほか」

### 修正のある写真誌

最三小判昭和58年3月8日（昭和54年（あ）第1358号）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/50207/detail2/index.html)で確認する。

- [ ] 昭和58年3月8日判決（裁判要旨二） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/50207/detail2/index.html) で「黒く塗りつぶして修正してあるが」
- [ ] 修正が不十分 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/50207/detail2/index.html) で「修正の範囲が狭く」
- [ ] 同日の判決（判示事項） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/58249/detail2/index.html) で「憲法一九条、二一条、三一条に違反しない」

### メイプルソープ写真集事件

最判平成20年2月19日（メイプルソープ写真集事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/35764/detail2/index.html)で確認する。

- [ ] 性器を強調する写真 — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=5) で「性器そのものを強調し」
- [ ] 通知処分の取消し — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=6) で「取消しを免れない」
- [ ] 堀籠裁判官の反対意見 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=8) で「刑事裁判実務において確立された運用」

### 政府見解

- [ ] 警察庁（平成7年） — [1995-02-21 中田恒夫 発言番号59](https://kokkai.ndl.go.jp/txt/113205266X00219950221/59) で「検挙基準を示すというようなことはやっておりません」
- [ ] 刑事局長（平成23年） — [2011-06-09 西川克行 発言番号52](https://kokkai.ndl.go.jp/txt/117715206X01520110609/52) で「電磁的記録、これもわいせつ物の中に明記」

### モザイク処理の位置づけ

- [ ] 発議者の議員（平成26年。政府の答弁ではない） — [2014-06-17 西田譲 発言番号64](https://kokkai.ndl.go.jp/txt/118615206X02420140617/64) で「モザイクのきめの細かさや粗さ」

### 国会での発言（政府以外）

- [ ] 堀昌雄議員（昭和55年） — [1980-02-20 堀昌雄 発言番号36](https://kokkai.ndl.go.jp/txt/109104629X00819800220/36) で「これほど消す必要があるのか」

### 外国の制度

- [ ] わいせつ物の頒布等 — [韓国刑法243条・244条](https://www.law.go.kr/법령/형법/제243조)（自動の確認なし） で「음화반포」
- [ ] わいせつの定義 — [韓国 2006도3558](https://www.law.go.kr/판례/(2006도3558))（自動の確認なし） で「음란」
- [ ] 243条・244条の合憲 — [韓国 2011헌바176](https://www.law.go.kr/헌재결정례/(2011헌바176))（自動の確認なし） で「명확성원칙」
- [ ] 保護領域に入る — [韓国 2006헌바109](https://www.law.go.kr/헌재결정례/(2006헌바109))（自動の確認なし） で「음란표현」
- [ ] 性器の露出の放送禁止 — [韓国の放送審議規定](https://www.law.go.kr/행정규칙/방송심의에관한규정)（自動の確認なし） で「성기」
- [ ] 現行の条文 — [台湾刑法235条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=C0000001&flno=235)（自動の確認なし） で「猥褻」
- [ ] 削除されていないこと — [台湾刑法の改正経過](https://law.moj.gov.tw/LawClass/LawHistory.aspx?pcode=C0000001)（自動の確認なし） で「235」
- [ ] 限制級の基準と陳列 — [台湾 出版品及錄影節目帶分級管理辦法](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=P0030009)（自動の確認なし） で「裸露人體性器官」
- [ ] 報道の内容 — [2026年の無罪判決の報道](https://www.taipeitimes.com/News/taiwan/archives/2026/04/21/2003855974)（自動の確認なし） で「adequate safeguards」
- [ ] 限定解釈で合憲 — [台湾 釈字第617号](https://www.president.gov.tw/File/Doc/631d35b0-43fd-402e-a077-fccf9268986f)（自動の確認なし） で「安全隔絕措施」
- [ ] 三つの基準 — [アメリカ Miller 判決](https://www.law.cornell.edu/supremecourt/text/413/15)（自動の確認なし） で「prurient interest」
- [ ] 18歳未満への提供など — [ドイツ刑法典184条](https://www.gesetze-im-internet.de/stgb/__184.html)（自動の確認なし） で「achtzehn Jahren」
- [ ] わいせつの定義 — [イギリス わいせつ出版物法1条](https://www.legislation.gov.uk/ukpga/Eliz2/7-8/66/section/1)（自動の確認なし） で「deprave and corrupt」
- [ ] 隔離措置がなかったことの立証がない（理由四） — [台湾高等法院114年度上易字第2352号](https://judgment.judicial.gov.tw/FJUD/printData.aspx?id=TPHM%2C114%2C%E4%B8%8A%E6%98%93%2C2352%2C20260326%2C1)（自動の確認なし） で「並未舉證證明」

### モザイク処理の位置づけ

- [ ] 4.1〜4.3 の処理の定め — [EJCS 成人用映像ソフト審査基準](https://www.ej-cs.org/contents04-01.html)（自動の確認なし） で「技術的な隠蔽処理」

### 平成23年改正後の判決

最三小決平成26年11月25日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/84650/detail2/index.html)で確認する。

- [ ] 「頒布」の意味（平成26年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/84650/detail2/index.html) で「存在するに至らしめることをいう」
- [ ] 視覚化したものだけで判断（令和2年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/89579/detail2/index.html) で「同記録を視覚化したもののみを見て」
- [ ] 違法性阻却の否定（令和2年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/89579/detail2/index.html) で「正当行為として違法性が阻却されるものではない」

### 先行する事件

最三小判平成11年2月23日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/62810/detail2/index.html)で確認する。

- [ ] 平成11年2月23日（裁判要旨） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/62810/detail2/index.html) で「性器そのものを強調し性器の描写に重きが置かれている」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 刑法175条や関係法令に、性器を隠す処理（いわゆるモザイク）を求める規定がないこと。AI が確認した範囲（刑法、上の判決、国会での発言）では見当たらなかったが、すべての法令・通達を調べたわけではない。
- [ ] 成人向け映像の業界団体の自主規制の基準。映倫と EJCS 以外は調べていない。EJCS 以外の団体があるか、加盟していない制作者がどうしているかも調べていない。
- [ ] 東京地方裁判所昭和54年10月19日判決（いわゆる「愛のコリーダ」事件）の本文。国会での議員の発言で言及されているだけ。
- [ ] 教科書・論文での学説の分布。原典を開いていないので本文に書いていない。
- [ ] 外国の制度（2026-12-10 に追記）: 外国の法令・判決は、AI（調査用の別の AI を含む）が公式のサイトで本文を開いて確かめた。韓国刑法243条・244条・175条、台湾刑法235条、韓国憲法裁判所2011헌바176、ドイツ刑法典184条、イギリスのわいせつ出版物法は、本文の作成者（Claude）も開いて確かめた。機械的な抽出と翻訳を経ているので、人が原文（現地語）で照合すること。
- [ ] 台湾の釈字第407号の本文は、司法院のサイトに接続できず確認できていない（定義は釈字第617号の引用による）。
- [ ] 釈字第617号は、総統府公報（第6667号、Word 形式のファイル）で解釈文・解釈理由書と個別意見を読んだ。
- [ ] 台湾の2026年の無罪判決は、判決書の本文を読んだ（最初の検索では見つけられず、レビュー（Codex）が特定した）。判決書は被告の実名を載せているが、この論点では事件番号だけで引く。第一審判決は高等法院の判決書に添付されているが、通読していない。
- [ ] 台湾の2020年の起訴は報道（Taipei Times）によるもので、起訴状と起訴後の結論は確認できていない。
- [ ] 台湾の憲法法廷の判決と立法院の法案は、キーワード検索で見つからなかったというだけで、存在しないことを証明したものではない。
- [ ] 韓国の憲法裁判所の決定は、国家法令情報センター（法制処）で読んだ。憲法裁判所のサイトでは確認していない。

## 生活保護基準の改定と司法審査

論点のファイル: [ronten/kenpo/25jo-seikatsuhogo-kijun-shinsa.md](../ronten/kenpo/25jo-seikatsuhogo-kijun-shinsa.md)


### 朝日訴訟 最大判昭和42年

最大判昭和42年5月24日（朝日訴訟）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54970/detail2/index.html)で確認する。

- [ ] 付け加えた意見の始まり — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=2) で「なお、念のために」
- [ ] 大臣の裁量 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf#page=3) で「合目的的な裁量に委されて」

### 平成24年2月28日判決

最三小判平成24年2月28日（老齢加算）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/82037/detail2/index.html)で確認する。

- [ ] 老齢加算の廃止は違法でない — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82037/detail2/index.html) で「生活保護法３条又は８条２項の規定に違反しない」

### 平成24年4月2日判決

最二小判平成24年4月2日（老齢加算）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/82172/detail2/index.html)で確認する。

- [ ] 審理すべき事項 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82172/detail2/index.html) で「統計等の客観的な数値等との合理的関連性」

### 令和7年6月27日判決

最三小判令和7年6月27日（令和5年（行ヒ）第397号）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html)で確認する。

- [ ] デフレ調整 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「物価変動率のみを直接の指標として」
- [ ] 生活保護法違反 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「生活保護法３条、８条２項に違反して違法である」
- [ ] 国賠法上の違法は否定 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94225/detail2/index.html) で「国家賠償法１条１項にいう違法があったということはできない」
- [ ] 同日の判決 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/94226/detail2/index.html) で「令和6(行ヒ)170」

### 判決の後の政府の対応

- [ ] 厚労省の説明 — [厚生労働省 最高裁判決への対応](https://www.mhlw.go.jp/stf/newpage_68902.html)（自動の確認なし） で「過誤、欠落があった」

### 政府見解

- [ ] 上野厚労大臣（令和7年） — [2025-11-27 上野賢一郎 発言番号193](https://kokkai.ndl.go.jp/txt/121914260X00320251127/193) で「マイナス二・四九％が適当」
- [ ] 鹿沼局長（令和7年） — [2025-12-02 鹿沼均 発言番号73](https://kokkai.ndl.go.jp/txt/121914260X00420251202/73) で「判決による形成力」
- [ ] 高市首相（参・本会議） — [2025-12-03 高市早苗 発言番号42](https://kokkai.ndl.go.jp/txt/121915254X00720251203/42) で「最高裁判決の趣旨及び内容を踏まえたもの」
- [ ] 高市首相（衆・予算委） — [2025-12-10 高市早苗 発言番号365](https://kokkai.ndl.go.jp/txt/121905261X00720251210/365) で「引下げの判断自体は、最高裁判決では違法とはされておりません」

### 国会での発言（政府以外）

- [ ] 白川容子議員 — [2025-11-27 白川容子 発言番号188](https://kokkai.ndl.go.jp/txt/121914260X00320251127/188) で「最高裁判決を軽んじる」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 平成24年の2判決と令和7年の2判決の全文（理由、補足意見・反対意見の内容、朝日訴訟を引用しているか）。
- [ ] 令和7年判決の名古屋事件（令和6年（行ヒ）第170号）の判例集の巻・頁。
- [ ] 専門委員会の報告書、令和8年厚生労働省告示第43号、特別給付金の通知の本文（厚生労働省のページの説明だけを読んだ）。
- [ ] 追加給付の実施状況（支給件数など）。
- [ ] 平成24年4月2日判決の差戻し後の結論。
- [ ] 保護の基準（昭和38年厚生省告示第158号）の本文。
- [ ] 教科書・論文での学説。

## 違憲判断の時間的な効力

論点のファイル: [ronten/kenpo/81jo-iken-handan-jikanteki-koryoku.md](../ronten/kenpo/81jo-iken-handan-jikanteki-koryoku.md)


### 平成25年決定

最大決平成25年9月4日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/83520/detail2/index.html)で確認する。

- [ ] 項目の見出し — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「先例としての事実上の拘束性について」
- [ ] 法的安定性 — [12頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=12) で「著しく法的安定性を害する」
- [ ] 確定した法律関係は覆さない — [12頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=12) で「確定的なものとなったといえる法律関係までをも現時点で覆すことは相当ではない」

### 平成7年決定

最大決平成7年7月5日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/55859/detail2/index.html)で確認する。

- [ ] 反対意見の項目 — [17頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf#page=17) で「違憲判断の不遡及的効力」

### 平成20年判決

最大判平成20年6月4日（平成18年（行ツ）第135号）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/36415/detail2/index.html)で確認する。

- [ ] 違憲の基準時（平成15年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/36415/detail2/index.html) で「平成１５年当時において」
- [ ] 違憲の基準時（平成17年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/36416/detail2/index.html) で「平成１７年当時において」

### 平成27年判決

最大判平成27年12月16日（再婚禁止期間）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/85547/detail2/index.html)で確認する。

- [ ] 違憲の基準時（平成20年） — [裁判例結果詳細](https://www.courts.go.jp/hanrei/85547/detail2/index.html) で「平成２０年当時において」
- [ ] 国賠は否定 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/85547/detail2/index.html) で「国家賠償法１条１項の適用上違法の評価を受けるものではない」

### 立法による経過規定

- [ ] 平成15年以後の届出は遡及 — [国籍法改正 附則2〜4条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/17020081212088.htm)（自動の確認なし） で「当該従前の届出の時にさかのぼって日本の国籍を取得する」
- [ ] 倉吉民事局長（平成20年） — [2008-11-27 倉吉敬 発言番号217](https://kokkai.ndl.go.jp/txt/117015206X00520081127/217) で「当該従前の届出のときにさかのぼって」

### 政府見解

- [ ] 谷垣法務大臣（平成25年） — [2013-11-20 谷垣禎一 発言番号80](https://kokkai.ndl.go.jp/txt/118505206X00920131120/80) で「事実上の拘束力を持つ」

### 外国の制度

- [ ] 過去の行為を再開する義務を免れる — [Marckx §58](https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=001-57534)（自動の確認なし） で「dispenses the Belgian State」
- [ ] 正当な期待は平等に劣後 — [Fabris §68](https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=001-116716)（自動の確認なし） で「must be subordinate to the imperative of equal treatment」
- [ ] 確定した裁判は影響を受けない — [連邦憲法裁判所法79条](https://www.gesetze-im-internet.de/bverfgg/__79.html)（自動の確認なし） で「unberührt」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 平成20年の2判決と平成27年判決の全文（補足意見・意見・反対意見の内容）。
- [ ] 再婚禁止期間の判決の後、法改正前に、法務省が100日を超える期間の再婚の届出をどう扱ったか（通知の本文）。
- [ ] 平成28年法律第71号と令和4年法律第102号の附則（経過措置）の条文。
- [ ] 刑事事件で法令が違憲とされた場合の扱い（最大判昭和48年4月4日など）。この下書きでは扱っていない。
- [ ] 教科書・論文での学説（いわゆる個別的効力説・一般的効力説、将来効判決など）。

## 相続と登記――対抗要件と申請義務

論点のファイル: [ronten/minpo/899-2jo-sozoku-to-toki.md](../ronten/minpo/899-2jo-sozoku-to-toki.md)


### 共同相続と登記

最二小判昭和38年2月22日（共同相続と登記）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/53697/detail2/index.html)で確認する。

- [ ] 昭和38年 自己の持分は登記なしに対抗できる — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53697/detail2/index.html) で「自己の持分を登記なくして対抗できる」
- [ ] 昭和38年 一部抹消（更正）にとどまる — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53697/detail2/index.html) で「各登記の全部抹消を求めることは許されない」

### 遺産分割と登記

最三小判昭和46年1月26日（遺産分割と登記）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/53191/detail2/index.html)で確認する。

- [ ] 昭和46年 法定相続分を超える部分 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53191/detail2/index.html) で「法定相続分をこえる権利の取得を対抗することができない」

### 相続放棄と登記

最二小判昭和42年1月20日（相続放棄と登記）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/54027/detail2/index.html)で確認する。

- [ ] 昭和42年 放棄の効力 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/54027/detail2/index.html) で「登記等の有無を問わず、何人に対してもその効力を生ずべき」

### 遺贈と登記

最二小判昭和39年3月6日（遺贈と登記）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/53059/detail2/index.html)で確認する。

- [ ] 昭和39年 177条の第三者 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53059/detail2/index.html) で「民法第一七七条にいう第三者に該当する」

### 「相続させる」趣旨の遺言と登記

最二小判平成14年6月10日（「相続させる」趣旨の遺言と登記）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/62433/detail2/index.html)で確認する。

- [ ] 平成14年 登記なしに対抗できる — [裁判例結果詳細](https://www.courts.go.jp/hanrei/62433/detail2/index.html) で「登記なくして第三者に対抗することができる」

### 立法による変更

- [ ] 平成30年改正の施行日 — [法務省 相続法の改正](https://www.moj.go.jp/MINJI/minji07_00222.html)（自動の確認なし） で「７月１日」
- [ ] 施行日前の相続の期限 — [法務省 相続登記の申請義務化について](https://www.moj.go.jp/MINJI/minji05_00599.html)（自動の確認なし） で「令和９年３月３１日まで」
- [ ] 申請義務の条文 — [不動産登記法76条の2・附則](https://laws.e-gov.go.jp/law/416AC0000000123)（自動の確認なし） で「三年以内に、所有権の移転の登記を申請しなければならない」

### 政府見解

- [ ] 小出局長 研究会報告書の引用 — [2021-03-24 小出邦夫 発言番号198](https://kokkai.ndl.go.jp/txt/120405206X00720210324/198) で「私的自治の原則に従ってその利益を享受しようとする者が必要に応じてその登記を申請すればよい」
- [ ] 小出局長 台帳としての役割 — [2021-03-24 小出邦夫 発言番号200](https://kokkai.ndl.go.jp/txt/120405206X00720210324/200) で「対抗要件制度のためのみに存在するものでもございません」
- [ ] 小出局長 効力要件案 — [2021-03-24 小出邦夫 発言番号202](https://kokkai.ndl.go.jp/txt/120405206X00720210324/202) で「積極的に導入すべきとする意見はなかった」
- [ ] 小出局長 対抗要件の見直し案 — [2021-03-24 小出邦夫 発言番号202](https://kokkai.ndl.go.jp/txt/120405206X00720210324/202) で「採用しないといったことについて、おおむね異論はなかった」
- [ ] 上川法務大臣 — [2021-03-24 上川陽子 発言番号204](https://kokkai.ndl.go.jp/txt/120405206X00720210324/204) で「原則、違反があるとは考えておりません」
- [ ] 小出局長 未登記の理由と義務化 — [2021-03-24 小出邦夫 発言番号208](https://kokkai.ndl.go.jp/txt/120405206X00720210324/208) で「インセンティブが働きにくい」

### 国会での発言（政府以外）

- [ ] 吉田参考人（平成30年） — [2018-06-13 吉田克己 発言番号6](https://kokkai.ndl.go.jp/txt/119605206X02020180613/6) で「登記なくして第三者に対抗し得るとした判例理論」
- [ ] 吉田参考人 相続分の指定 — [2018-06-13 吉田克己 発言番号6](https://kokkai.ndl.go.jp/txt/119605206X02020180613/6) で「二重の登記を要求される」
- [ ] 山野目参考人（令和3年） — [2021-03-19 山野目章夫 発言番号70](https://kokkai.ndl.go.jp/txt/120405206X00520210319/70) で「対抗要件のみですかというと、そうではないんじゃないでしょうか」
- [ ] 藤野議員の質問 — [2021-03-24 藤野保史 発言番号199](https://kokkai.ndl.go.jp/txt/120405206X00720210324/199) で「八百九十九条の二とかが問題なんですから」

### 外国の制度

- [ ] 登記簿の外での移転と訂正の義務付け — [ドイツ GBO 82条](https://www.gesetze-im-internet.de/gbo/__82.html)（自動の確認なし） で「außerhalb des Grundbuchs」
- [ ] 職権での訂正 — [ドイツ GBO 82a条](https://www.gesetze-im-internet.de/gbo/__82a.html)（自動の確認なし） で「von Amts wegen」
- [ ] 2年以内の手数料免除 — [ドイツ GNotKG 別表1 14110番](https://www.gesetze-im-internet.de/gnotkg/anlage_1.html)（自動の確認なし） で「binnen zwei Jahren seit dem Erbfall」
- [ ] 登記簿の内容を正しいものとみなす — [ドイツ民法典892条](https://www.gesetze-im-internet.de/bgb/__892.html)（自動の確認なし） で「gilt der Inhalt des Grundbuchs als richtig」
- [ ] 登記しなければ処分できない — [韓国民法187条](https://www.law.go.kr/법령/민법/제187조)（自動の確認なし） で「등기를 하지 아니하면 이를 처분하지 못한다」
- [ ] 登記しなければ処分できない — [台湾民法759条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=B0000001&flno=759)（自動の確認なし） で「應經登記，始得處分其物權」
- [ ] 6か月以内の相続登記と過料 — [台湾土地法73条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=D0060001&flno=73)（自動の確認なし） で「六個月內」
- [ ] 列冊管理と公開の売却 — [台湾土地法73条の1](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=D0060001&flno=73-1)（自動の確認なし） で「列冊管理」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 5判決の全文（事案の詳しい事実、理由、個別意見の有無）。
- [ ] 平成30年改正の899条の2について、政府（法務大臣・民事局長）が国会でその趣旨を説明した答弁。国会会議録を語句で検索したが見つけられなかった。法制審議会の部会資料も開いていない。
- [ ] 899条の2の施行後に、最高裁判所が同条を解釈した判決。
- [ ] 相続放棄・遺贈・相続分の指定が899条の2の対象になるかについての政府の説明と判決。この下書きでは、条文の文言から言えることだけを書いた。
- [ ] 「土地制度、土地所有権の在り方に関する研究会」の報告書の本文。下の政府見解は、民事局長が国会で報告書を引用した部分による。
- [ ] 教科書・論文での学説の分布。
- [ ] ドイツで相続人が登記簿の訂正をしないまま土地を処分した場合の扱い、韓国・台湾の判例。条文の内容だけを書いた。
- [ ] 外国の法令は機械的な抽出を経ているので、人が原文で照合すること。

## インターネットとわいせつ物頒布等罪――「公然陳列」「頒布」と国内犯

論点のファイル: [ronten/keiho/175jo-net-hanpu-kokunaihan.md](../ronten/keiho/175jo-net-hanpu-kokunaihan.md)


### 平成13年決定

最三小決平成13年7月16日（パソコンネットのわいせつ画像）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/50011/detail2/index.html)で確認する。

- [ ] ハードディスクはわいせつ物 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50011.pdf#page=1) で「わいせつ物に当たるというべき」
- [ ] 「公然と陳列した」の意味 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50011.pdf#page=1) で「特段の行為を要することなく直ちに認識できる状態にするまでのことは必ずしも要しない」
- [ ] ダウンロードと再生は簡単な操作 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50011.pdf#page=2) で「通常必要とされる簡単な操作にすぎず」

### 平成24年決定

最三小決平成24年7月9日（児童ポルノの URL の掲載）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/82565/detail2/index.html)で確認する。

- [ ] 多数意見は上告理由に当たらないとした — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=1) で「量刑不当の主張であって」
- [ ] 反対意見 職権判断を示さないことへの不賛成 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=1) で「職権判断を示さない多数意見には賛成することができず」
- [ ] 反対意見 所在場所の情報だけでは足りない — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=2) で「単に情報として示すだけでは不十分」
- [ ] 反対意見 平成13年決定の射程 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=3) で「対象とするものではないと解される」
- [ ] 反対意見 罪刑法定主義 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=3) で「罪刑法定主義の原則をあまりにも踏み外す」
- [ ] 寺田裁判官の同調 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf#page=3) で「寺田逸郎は，裁判官大橋正春の反対意見に同調する」

### 平成26年決定

最三小決平成26年11月25日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/84650/detail2/index.html)で確認する。

- [ ] 米国内のサーバー — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=1) で「同国内に設置されたサーバコンピュータ」
- [ ] 国内での保管 — [1頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=1) で「バックアップ等のために」
- [ ] 弁護人の主張（国内犯） — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=2) で「刑法１条１項にいう「日本国内において罪を犯した」者に当たらない」
- [ ] 「頒布」の定義 — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=2) で「存在するに至らしめることをいう」
- [ ] 顧客の操作は契機にすぎない — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=2) で「契機となるものにすぎず」
- [ ] 国内犯は事実関係の下で明らか — [2頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf#page=2) で「前記の事実関係の下では」

### 政府見解

- [ ] 大林刑事局長（平成17年）公衆送信としない理由 — [2005-07-12 大林宏 発言番号44](https://kokkai.ndl.go.jp/txt/116205206X02620050712/44) で「送信の段階で犯罪の成立を認めることになります」
- [ ] 大林刑事局長 頒布の意味 — [2005-07-12 大林宏 発言番号44](https://kokkai.ndl.go.jp/txt/116205206X02620050712/44) で「不特定多数の者の記録媒体にわいせつな電磁的記録を存在するに至らしめることが必要」
- [ ] 西川刑事局長（平成23年） — [2011-06-09 西川克行 発言番号52](https://kokkai.ndl.go.jp/txt/117715206X01520110609/52) で「判例が分かれておりました」

### 国会での発言（政府以外）

- [ ] 今井参考人（平成23年） — [2011-05-31 今井猛嘉 発言番号4](https://kokkai.ndl.go.jp/txt/117705206X01520110531/4) で「下級審の裁判例でも判断が分かれている」
- [ ] 今井参考人 挙げた判決 — [2011-05-31 今井猛嘉 発言番号4](https://kokkai.ndl.go.jp/txt/117705206X01520110531/4) で「札幌高裁判決」
- [ ] 山下参考人（平成17年） — [2005-10-26 山下幸夫 発言番号27](https://kokkai.ndl.go.jp/txt/116305206X00820051026/27) で「サーバーの陳列」

### 外国の制度

- [ ] 「内容」の定義 — [ドイツ刑法11条3項](https://www.gesetze-im-internet.de/stgb/__11.html)（自動の確認なし） で「Datenspeichern」
- [ ] ポルノ的内容の頒布 — [ドイツ刑法184条](https://www.gesetze-im-internet.de/stgb/__184.html)（自動の確認なし） で「Verbreitung pornographischer Inhalte」
- [ ] 結果発生地も行為地 — [ドイツ刑法9条1項](https://www.gesetze-im-internet.de/stgb/__9.html)（自動の確認なし） で「Erfolg eingetreten ist」
- [ ] 散布・放送・公然陳列など — [台湾刑法235条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=C0000001&flno=235)（自動の確認なし） で「或以他法供人觀覽、聽聞者」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 平成23年改正の前に下級審の判断が分かれていたこと。今井参考人が挙げた横浜地裁川崎支部平成12年7月6日判決と札幌高裁平成21年6月16日判決は、裁判所の裁判例検索で見つけられなかった。
- [ ] 平成24年決定の原審（大阪高裁平成21年10月23日判決）の本文。原審の判断は、反対意見の紹介による。
- [ ] 平成17年の大林刑事局長の答弁の対象になった法律案が、その後どうなったか（廃案・再提出の経過）。175条の改正が成立したのは平成23年法律第74号である。
- [ ] サーバーも配信者も国外にあり、日本国内の利用者がダウンロードしただけの事案について、最高裁判所が判断した例。
- [ ] 平成26年決定・平成24年決定の後の下級審の判断、児童ポルノ法の現在の条番号での扱い。
- [ ] 教科書・論文での学説（「頒布」「公然陳列」の解釈、国内犯の判断の基準など）。
- [ ] 外国の判例。条文の内容だけを書いた。外国の法令は機械的な抽出を経ているので、人が原文で照合すること。

## 取得時効と登記

論点のファイル: [ronten/minpo/162jo-shutoku-jiko-to-toki.md](../ronten/minpo/162jo-shutoku-jiko-to-toki.md)


### 時効の進行中の譲受人

最三小判昭和41年11月22日（時効の進行中の譲受人）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/53871/detail2/index.html)で確認する。

- [ ] 昭和41年 登記なしに主張できる — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53871/detail2/index.html) で「登記がなくても、時効による所有権の取得を主張することができる」

### 時効の完成後の第三者

最一小判昭和33年8月28日（時効の完成後の第三者）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52825/detail2/index.html)で確認する。

- [ ] 昭和33年 善意・悪意を問わない — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52825/detail2/index.html) で「その善意であると否とを問わず、所有権の取得を対抗できない」

### 起算点

最一小判昭和35年7月27日（起算点）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/53585/detail2/index.html)で確認する。

- [ ] 昭和35年 起算点を選べない — [裁判例結果詳細](https://www.courts.go.jp/hanrei/53585/detail2/index.html) で「時効完成の時期を早めたり遅らせたりすることはできない」

### 第三者の登記の後の占有の継続

最一小判昭和36年7月20日（第三者の登記の後の占有の継続）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52985/detail2/index.html)で確認する。

- [ ] 昭和36年 再度の時効 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52985/detail2/index.html) で「登記を経由しなくとも時効取得をもつて対抗しうる」

### 二重売買と起算点

最二小判昭和46年11月5日（二重売買と起算点）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/51898/detail2/index.html)で確認する。

- [ ] 昭和46年 占有取得時から — [裁判例結果詳細](https://www.courts.go.jp/hanrei/51898/detail2/index.html) で「その占有を取得した時から起算すべき」

### 時効の完成後の第三者と背信的悪意者

最三小判平成18年1月17日。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/52426/detail2/index.html)で確認する。

- [ ] 平成18年 背信的悪意者 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/52426/detail2/index.html) で「乙は背信的悪意者に当たる」

### 登記のある時効取得者と抵当権

最二小判平成15年10月31日（登記のある時効取得者と抵当権）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/62466/detail2/index.html)で確認する。

- [ ] 平成15年 再度の時効は援用できない — [裁判例結果詳細](https://www.courts.go.jp/hanrei/62466/detail2/index.html) で「再度の取得時効の完成を主張し，援用をすることはできない」

### 登記のない時効取得者と抵当権

最二小判平成24年3月16日（登記のない時効取得者と抵当権）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/82128/detail2/index.html)で確認する。

- [ ] 平成24年 特段の事情 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82128/detail2/index.html) で「抵当権の消滅を妨げる特段の事情がない限り」
- [ ] 平成24年 抵当権の消滅 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82128/detail2/index.html) で「上記抵当権は消滅する」
- [ ] 平成24年 補足意見 — [裁判例結果詳細](https://www.courts.go.jp/hanrei/82128/detail2/index.html) で「補足意見がある」

### 政府見解

- [ ] 寺田民事局長（平成17年） — [2005-04-05 寺田逸郎 発言番号25](https://kokkai.ndl.go.jp/txt/116215206X00920050405/25) で「筆界と所有権の境の境界が一致しない」
- [ ] 小野瀬民事局長（平成31年） — [2019-04-26 小野瀬厚 発言番号32](https://kokkai.ndl.go.jp/txt/119805206X01320190426/32) で「時効取得をしているものと認められる場合」
- [ ] 小出民事局長（令和3年） — [2021-04-20 小出邦夫 発言番号146](https://kokkai.ndl.go.jp/txt/120415206X00920210420/146) で「改正が見送られた」

### 外国の制度

- [ ] 登記簿取得時効 — [ドイツ民法典900条](https://www.gesetze-im-internet.de/bgb/__900.html)（自動の確認なし） で「Buchersitzung」
- [ ] 公示催告による除権 — [ドイツ民法典927条](https://www.gesetze-im-internet.de/bgb/__927.html)（自動の確認なし） で「Aufgebotsverfahrens」
- [ ] 登記によって取得 — [韓国民法245条](https://www.law.go.kr/법령/민법/제245조)（自動の確認なし） で「등기함으로써 그 소유권을 취득한다」
- [ ] 未登記の不動産に限る — [台湾民法769条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=B0000001&flno=769)（自動の確認なし） で「他人未登記之不動產」
- [ ] 善意・無過失は10年 — [台湾民法770条](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=B0000001&flno=770)（自動の確認なし） で「十年間」

### 原典で確かめていないもの（引くべきだが引いていない判決・資料を含む）

論点のファイルの「確認の記録」から写したもの。照合のときに、確かめて本文に足すか、確かめないまま残すか（本文で触れない・未確認と書く）を決める。

- [ ] 7判決の全文（事案の詳しい事実、理由、個別意見）。平成24年判決の補足意見の内容。
- [ ] 大審院の判例（取得時効と登記についての判例の出発点とされるもの）。裁判所ウェブサイトに全文がないため扱っていない。
- [ ] 平成15年判決と平成24年判決の関係（どちらも時効完成後に設定された抵当権が問題になったが、結論が分かれた）について、最高裁判所自身の説明。裁判要旨から分かる事案の違いだけを書いた。
- [ ] 「表題部所有者不明土地の登記及び管理の適正化に関する法律」の条文。政府答弁の紹介にとどめた。
- [ ] 教科書・論文での学説の分布。
- [ ] 外国の判例。条文の内容だけを書いた。外国の法令は機械的な抽出を経ているので、人が原文で照合すること。

## PDF の文字抽出の記録

このリストで頁を指定している判決の PDF などから、機械的に取り出した文字の量（空白を除く）。最後の頁は裁判官の署名だけのことが多いので除いて、最も文字の少ない頁を示す。文字数が極端に少ない頁は、画像の頁で文字を取り出せていない可能性がある。「ない」と書いた記述（文字検索で見つからなかったことに基づくもの）は、この表で抽出の成否を確かめたうえで、人が PDF の画面で確かめる。

| 判決 | 頁数 | 文字数 | 最後の頁を除いて最少の頁（文字数） | 注意 |
|---|---|---|---|---|
| [仙台高判令和5年12月5日（平和安全法制）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92596.pdf) | 25 | 20985 | 24頁（543） |  |
| [名古屋高判令和8年8月5日（平和安全法制）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-97481.pdf) | 11 | 7765 | 5頁（718） |  |
| [名古屋高判平成20年4月17日（イラク派遣）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-36333.pdf) | 59 | 44004 | 25頁（254） |  |
| [最一小判平成18年2月23日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf) | 3 | 2223 | 1頁（685） |  |
| [最一小判昭和57年9月9日（長沼事件・上告審）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55157.pdf) | 13 | 10654 | 1頁（734） |  |
| [最三小判平成18年1月17日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52426.pdf) | 8 | 5641 | 1頁（583） |  |
| [最三小判平成元年6月20日（百里基地訴訟）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52161.pdf) | 16 | 12563 | 1頁（666） |  |
| [最三小判昭和45年9月22日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54141.pdf) | 4 | 2569 | 1頁（761） |  |
| [最三小決平成13年7月16日（パソコンネットのわいせつ画像）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50011.pdf) | 2 | 1090 | 1頁（734） |  |
| [最三小決平成24年7月9日（児童ポルノの URL の掲載）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-82565.pdf) | 3 | 2021 | 1頁（562） | 抽出で「決」「明」などの字が落ちている（例: 「原判決」が「原判」になる）。語句は PDF の画面で照合する |
| [最三小決平成26年11月25日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-84650.pdf) | 3 | 1505 | 1頁（605） |  |
| [最二小判昭和29年8月20日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-57213.pdf) | 3 | 1841 | 1頁（723） |  |
| [最二小判昭和43年8月2日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54084.pdf) | 2 | 1365 | 1頁（764） |  |
| [最判平成20年2月19日（メイプルソープ写真集事件）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf) | 11 | 7072 | 1頁（556） |  |
| [最大判平成17年9月14日（在外選挙権）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52338.pdf) | 21 | 16350 | 1頁（609） |  |
| [最大判平成8年8月28日（沖縄代理署名訴訟）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52606.pdf) | 22 | 17131 | 1頁（529） |  |
| [最大判昭和23年9月29日（食糧管理法違反事件）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-56515.pdf) | 17 | 13807 | 16頁（708） |  |
| [最大判昭和32年3月13日（チャタレー事件）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-51271.pdf) | 29 | 24246 | 11頁（746） |  |
| [最大判昭和34年12月16日（砂川事件）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55816.pdf) | 52 | 43399 | 51頁（669） |  |
| [最大判昭和42年5月24日（朝日訴訟）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-54970.pdf) | 26 | 21638 | 1頁（734） |  |
| [最大判昭和44年10月15日（悪徳の栄え事件）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-50747.pdf) | 46 | 38382 | 1頁（739） |  |
| [最大判昭和57年7月7日（堀木訴訟）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55154.pdf) | 6 | 3739 | 5頁（405） |  |
| [最大決平成25年9月4日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf) | 20 | 14947 | 1頁（552） |  |
| [最大決平成7年7月5日](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-55859.pdf) | 22 | 16872 | 21頁（469） |  |
| [札幌高判昭和51年8月5日（長沼事件・控訴審。82頁以降に第一審判決）](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-17841.pdf) | 117 | 231938 | 54頁（1598） |  |
