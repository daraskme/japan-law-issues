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

このリストの語句がその頁・発言に実際にあることは、作成時（2026-12-10）に機械的に確かめてある。憲法の論点3本と民法の論点3本を載せている。
ただし「（自動の確認なし）」と書いた項目（外国の法令・判決）は、サイトの仕組み上、機械的には確かめていない。原文を開いて「」内の語句を探すこと。
確かめたのは語句の所在だけで、論点の記述が原典の趣旨に合っているかは確かめていない。それを確かめるのが照合である。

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

### 学説

- [ ] 棟居快行（平成16年） — [2004-04-21 棟居快行 発言番号33](https://kokkai.ndl.go.jp/txt/115914184X00620040421/33) で「直接に効力を有する裁判規範ではない」
- [ ] 前文は解釈の指針 — [2004-04-21 棟居快行 発言番号33](https://kokkai.ndl.go.jp/txt/115914184X00620040421/33) で「解釈の指針」
- [ ] 鈴木安蔵（昭和29年） — [1954-03-22 鈴木安蔵 発言番号2](https://kokkai.ndl.go.jp/txt/101903981X00119540322/2) で「これは誤解である」

### 外国の制度

- [ ] 前文は実体的権限の源ではない — [アメリカ Jacobson 判決](https://www.law.cornell.edu/supremecourt/text/197/11)（自動の確認なし） で「substantive power」
- [ ] 結社の自由と前文 — [フランス 71-44 DC](https://www.conseil-constitutionnel.fr/decision/1971/7144DC.htm)（自動の確認なし） で「principes fondamentaux reconnus」
- [ ] 前文の法的内容 — [ドイツ BVerfGE 36, 1](https://www.servat.unibe.ch/dfr/bv036001.html)（自動の確認なし） で「rechtlichen Gehalt」
- [ ] 前文からの国の義務と却下 — [韓国 2004헌마859](https://www.law.go.kr/헌재결정례/(2004헌마859))（自動の確認なし） で「법통」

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

### 学説

- [ ] 中村睦男（平成15年） — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「プログラム規定説」
- [ ] 具体的権利説は少数説 — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「少数説にとどまって」
- [ ] 朝日訴訟の最高裁判決について — [2003-07-10 中村睦男 発言番号2](https://kokkai.ndl.go.jp/txt/115604186X00520030710/2) で「二十五条の中身に入らない」

### 外国の制度

- [ ] 最低限度の生活の基本権と審査 — [ドイツ 1 BvL 1/09](https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/2010/02/ls20100209_1bvl000109.html)（自動の確認なし） で「evident unzureichend」
- [ ] 行為規範と統制規範 — [韓国 94헌마33](https://www.law.go.kr/헌재결정례/(94헌마33))（自動の確認なし） で「통제규범」
- [ ] 合理性の審査 — [南アフリカ Grootboom](https://www.saflii.org/za/cases/ZACC/2000/19.html)（自動の確認なし） で「reasonable」
- [ ] 合理的根拠の審査 — [アメリカ Dandridge](https://www.law.cornell.edu/supremecourt/text/397/471)（自動の確認なし） で「second-guess」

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
- [ ] 安倍内閣総理大臣（平成27年） — [2015-07-27 安倍晋三 発言番号14](https://kokkai.ndl.go.jp/txt/118915254X03420150727/14) で「個別的自衛権、集団的自衛権の区別を付けずに」

### 研究者などの発言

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

- [ ] 所有者の不注意 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「余りにも不注意な行為」
- [ ] 帰責性の程度 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「あえて放置した場合と同視し得るほど重い」
- [ ] 94条2項・110条の類推適用 — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「９４条２項，１１０条の類推適用」
- [ ] 個別意見なし — [3頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-52380.pdf#page=3) で「裁判官全員一致」

### 政府見解

- [ ] 藤井民事局長（昭和63年） — [1988-04-22 藤井正雄 発言番号111](https://kokkai.ndl.go.jp/txt/111205206X01119880422/111) で「九十四条二項の類推適用という判例理論」

### 研究者などの発言

- [ ] 川井健（昭和63年） — [1988-05-17 川井健 発言番号38](https://kokkai.ndl.go.jp/txt/111215206X00619880517/38) で「学界でも見解が分かれて」
- [ ] 判例の積み重ね — [1988-05-17 川井健 発言番号38](https://kokkai.ndl.go.jp/txt/111215206X00619880517/38) で「九十四条二項の類推適用などの判例も積み重ね」

### 外国の制度

- [ ] 登記の公信力 — [ドイツ民法典892条](https://www.gesetze-im-internet.de/bgb/__892.html)（自動の確認なし） で「Öffentlicher Glaube」
- [ ] 善意の取得者の保護 — [スイス民法典973条](https://www.fedlex.admin.ch/eli/cc/24/233_245_233/de#art_973)（自動の確認なし） で「guten Glauben」
- [ ] 登記の公信力の否定 — [韓国 2018다205209](https://www.law.go.kr/판례/(2018다205209))（自動の確認なし） で「공신력을 인정하지 않고」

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

### 外国の制度

- [ ] 先に公示した善意の取得者 — [フランス民法典1198条（英訳）](https://www.justice.gouv.fr/sites/default/files/migrations/textes/art_pix/Translationrevised2018final.pdf)（自動の確認なし） で「good faith」
- [ ] 積極的加担 — [韓国 93다55289](https://www.law.go.kr/판례/(93다55289))（自動の確認なし） で「적극 가담」
- [ ] 二重売買と背任罪 — [韓国 2017도4027](https://www.law.go.kr/판례/(2017도4027))（自動の確認なし） で「배임죄」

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

- [ ] 子を個人として尊重 — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「子を個人として尊重」
- [ ] 合理的な根拠は失われていた — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「合理的な根拠は失われていた」
- [ ] 平成7年決定を変更しない — [11頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=11) で「判断を変更するものではない」
- [ ] 確定した法律関係には及ばない — [12頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-83520.pdf#page=12) で「確定的なものとなった」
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

### メイプルソープ写真集事件

最判平成20年2月19日（メイプルソープ写真集事件）。事件番号・日付・判例集は[裁判例結果詳細](https://www.courts.go.jp/hanrei/35764/detail2/index.html)で確認する。

- [ ] 性器を強調する写真 — [5頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=5) で「性器そのものを強調し」
- [ ] 通知処分の取消し — [6頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=6) で「取消しを免れない」
- [ ] 堀籠裁判官の反対意見 — [8頁](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-35764.pdf#page=8) で「刑事裁判実務において確立された運用」

### 政府見解

- [ ] 警察庁（平成7年） — [1995-02-21 中田恒夫 発言番号59](https://kokkai.ndl.go.jp/txt/113205266X00219950221/59) で「検挙基準を示すというようなことはやっておりません」
- [ ] 刑事局長（平成23年） — [2011-06-09 西川克行 発言番号52](https://kokkai.ndl.go.jp/txt/117715206X01520110609/52) で「電磁的記録、これもわいせつ物の中に明記」
- [ ] 発議者（平成26年） — [2014-06-17 西田譲 発言番号64](https://kokkai.ndl.go.jp/txt/118615206X02420140617/64) で「モザイクのきめの細かさや粗さ」

### 国会での発言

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
