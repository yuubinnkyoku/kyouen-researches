---
id: K1973
title: "K1956正誤: 主張4「Pell(10)族k=5のpos像 (12498330,−39480499) はbox内だがcensus不在=master阻害」は誤り。真のk=5 pos像は (w,r)=(12484830,−39480499) で、その円はcensusに実在（8行: R1・鏡映・rフリップ・フリップ鏡映、span 39,480,499と141,385,148）。master阻害は存在せず、族のcensus実現はpos側ちょうどk=0..5・neg側k=0..4。原因はK1956キット e2_collision_census.js 539行目のハードコード定数の桁誤り（12484830→12498330、39480499²−10·12498330²=−3,372,726,599,999≠1）。副次: キットのcensus入力はK1947正本と末尾改行1バイルのみ異なる（sha256 88071f03 vs ef6249ba、「同一bytes」主張も誤り）。さらに検証中にK1947分岐表 e2_branch_table_16m.log のpos(823021,1537) M:N列の1桁データ誤りを発見（印刷5679135036、真値5679135076）。K1956の他の結果（衝突28/28・5点円108/108・220/668・前像全射）は全て不影響"
kind: erratum
status: machine-verified
topics: [circle-4, census, erratum, pell-equation, master-equation, branch-structure, quartet, data-integrity]
aliases: [K1956 erratum, Pell(10) k=5 pos image, master obstruction retraction, census byte difference, branch table M:N typo]
relations:
- type: corrects
  target: K1956
  note: 主張4・表題該当句・K1954関係note「族quartetのcensus足跡k≤4」・次課題(2)を修正。主張4は撤回（master阻害はpos(2,1)では空集合、K1974系1）。K1956 item本体に正誤セクション追加済み
- type: related
  target: K1974
  note: 本正誤の肯定的側面が定理化: 統一master-validity判定により、pos(2,1)のPell(10)全解は無条件にmaster-valid。k=5不在の真の原因は常にgrid除外（k=6以降）であり構造的阻害ではない
- type: related
  target: K1947
  note: 分岐表 e2_branch_table_16m.log（およびコピーbranches_110.txt）のpos(823021,1537) M:N列1桁誤りを報告。分岐キー・方程式・#ptsへの影響なし（M:N列は行自身の(w,r)から再計算すれば正しく、還元比はp²:q²を保つ）
- type: related
  target: K1952
  note: 族k=5のneg側box外（w=−3d=−118,441,497）とpos側census実在により、族quartetのcensus足跡は「neg側k=0..4・pos側k=0..5」が正しい全貌
artifacts:
- path: research/experiments/e2-master-validity-criterion-20261209/scripts/master_validity_criterion.js
  role: verifier
  note: S5が本正誤の機械コア（ε⁵導出・印刷値の方程式失敗の正確な差・正しい8行のcensus実在・|w|=12498330不在・k=6 grid外）。S1が分岐表M:N誤りの検出。9211アサーション ALL PASS・2回実行byte-identical
- path: research/experiments/e2-master-validity-criterion-20261209/output/run1.log
  role: log
- path: research/experiments/e2-collision-census-20261209/scripts/e2_collision_census.js
  role: erratum-source
  note: 539行目 `const n2 = 12498330n, d2 = 39480499n;` が誤りの起点。実行ログ746-753行が誤った観察を含む
---

# K1956正誤: Pell(10) k=5 pos像とmaster阻害（K1973）

## 誤り（K1956主張4・表題・関係note・次課題(2)）

K1956は「R₁=(n₁n₂,−n₁d₂)=(12498330,−39480499) はpos(2,1)の分岐方程式 r²=10w²+1（Pell(10) k=5解）を満たしbox内だがcensusに存在しない（master阻害）。Pell(10)族のcensus実現はpos側ちょうどk=0..4」と主張した。

**撤回・修正**:

1. **印刷値12498330は分岐方程式を満たさない**: 39480499² = 1,558,709,801,289,001 に対し 10·12498330²+1 = 1,562,082,527,889,001（差 3,372,726,600,000）。よって 39480499²−10·12498330² = −3,372,726,599,999 ≠ 1。この値はどの分岐にも属さない（censusに|w|=12498330の行は0行）。
2. **真のPell(10) k=5解は (w,r)=(12484830, 39480499)**（ε⁵ = 39480499+12484830√10）。k=4解(328776, 1039681)にε=19+6√10を掛けた値であり、BigInt検証済み。
3. **正しいk=5 pos像はcensusに実在**: (w,r)=(12484830,−39480499) の円は (−16536848,−29021678,−39480499)・(−10458821,−22943651,−39480499)（span 39,480,499）、鏡映の2行、rフリップ(12484830,+39480499)の円 (141385148,128900318,39480499)・(−89419819,−101904649,39480499)（span 141,385,148）と鏡映の2行、計8行。span 39,480,499と128,900,318・141,385,148はK1947の144新spanリストに含まれる。
4. **master阻害は存在しない**: pos(2,1)はP−Q=1ゆえPell(10)全解が無条件master-valid（K1974系1）。k=6（w=474,094,764）以降のcensus不在はgrid除外であり、K1956の記載通り正しい。
5. **族のcensus実現の正しい全貌**: pos側k=0..5、neg側（w=3d）k=0..4（k=5は3d=118,441,497>W）。K1954関係noteの「族quartetのcensus足跡k≤4」は「neg側k≤4・pos側k≤5」に修正。

## 誤りの原因

K1956キット `research/experiments/e2-collision-census-20261209/scripts/e2_collision_census.js` 539行目のハードコード定数 `const n2 = 12498330n, d2 = 39480499n;` の桁誤り（正: 12484830）。実行ログ（run1/run2、sha256 469b4873...）の746-753行「family quartet k=5」セクションが誤った観察（「R1: NO census line」）を含む。S1-S3・S5・S5b・censusペアquartet列挙はこの定数を使用しないため不影響。族quartetのneg側box外判定（w=−3d、nに依存しない）も不影響。

## 副次の正誤（K1956 artifact note）

K1956はキットのcensus入力を「K1947 census正本と同一bytes（sha256 ef6249ba...）」と記したが、実際のキットのファイルは20145 bytes・sha256 88071f036357d80ae88f8b196a890905b74d142a1ebe3e7ef4cf0290791eaa38で、K1947正本（20146 bytes・ef6249ba...）と末尾改行1バイトのみ異なる。内容（668行）は同一。K1956 itemの該当artifact noteは修正済み。

## 追加発見（K1947分岐表のデータ誤り、本検証中）

K1947 `research/experiments/e2-wcensus-span16m-20261209/output/e2_branch_table_16m.log`（および同一bytesコピーのbranches_110.txt）のpos(823021,1537)行、M:N列の印刷値 5679135036 は誤り。min行 (w,r)=(−871926,−28600614) からキット自身のbuild_branch_table_16m.jsの式（M = r²−5w²+4−s）で再計算すると **5679135076**（1桁違い）。印刷値では還元比がp²:q²にならず（生成器ならnon-square ratioで棄却される行）、印刷桁のデータ誤りと確定。分岐キー・方程式・#pts=4・他109行は全て正しい（S1で109/110一致・110/110が再計算還元でp²:q²を確認）。影響: M:N列の参照利用のみ。

## 影響評価

- K1956の中心的結論「box内でsame-w衝突 ⟺ quartet（両方向）」は**不影響**（k=5点は衝突ではなく、非衝突の説明として誤引用されていたもの）。
- 「5点円108/108」「220/668」「61/61前像全射」も不影響。
- 失ったもの: 「master阻害」という現象の実例。K1974により、pos(2,1)では原理的に発生しないことが全称証明され、一般分岐でも判定は常に単一線形条件 C|(r+3w) に帰着する。

## エピステミック状態

- 正誤の数値はすべてBigInt機械検証（kit S5、9211アサーション ALL PASS、2回実行byte-identical）。
- 真値8行のcensus実在は行集合との一致で検証（有限だが、k=0..5のin-grid完全性は独立|r|≤R全掃引で確認）。
- check.py/build.py未実行（repo checkoutなし・パソコン到達不可・慣例開示）。
