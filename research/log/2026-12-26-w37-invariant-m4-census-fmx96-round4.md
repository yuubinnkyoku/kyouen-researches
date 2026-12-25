# log: 対称m4国勢調査 p5完全872・36 profiles、FMX96不変解全数、ゼロ固定対合parent — 2026-12-26 round4

開始時 main 0e8865cc76（round3出版済、クリーン・同期）。round4新規 K は
**K3313**（FMX位数96不変Q点m-ovoid全数）と **K3314**（対称m4大規模国勢調査）。
K3310は同じ命題の証拠追加なので更新（初期4証人→p5完全族872・36 profiles・
zero-fixed新parent等）。K3311/K3312は不変。新規実験は全て新ディレクトリ。
全teammate commitせず、rootが検証・統合・出版。

## 1. p5_02不変直線m4族の完全全数（K3314, m4-census teammate）

- 軌道商C列挙 `quotient_search` が **1.20秒でexhausted、872解**（92,191 nodes）。
  独立OR-Tools CP-SAT全解列挙もOPTIMAL・872、mask集合完全一致。872個の相異なる
  200直線集合、436補集合対。全872で200等方直線・loads{4:400}・直接g不変を検証。
- 厳密skew common-neighborヒストグラムは **36類**、粗スペクトルも36類で1:1。
  クラスサイズ `3×4 +23×20 +10×40=872`。サイズ4の3類12個だけがSinger3型histに一致。
  保存known48 line setとは872個どれも一致しない。残り860個・33類は非Singer
  profileで、厳密グラフ不変量が違うので**少なくとも33の新射影軌道**。
  K3310のp5証人はidx449。overlapY0は29..71の43値。
- 全872（complements内包）をHiGHS 0/1・CaDiCaL direct CNFで分割検査:
  872 infeasible・872 UNSAT、witness0。**p5不変m4は全872個分割不能**。
- p5内379,756対の点別交差は436相補対r=0のみ定数、r=1,2,3は0。
  union/差/対称差から新定数coverなし。
- 我々のround3 K3310は「p5に1解、C/D非分割」だったが、round4でp5全体が
  872個・36 profileと完全確定。新profile数は4→少なくとも33へ大幅拡大。

## 2. p3_00/p3_01部分列挙、B疑似/C外部MILP発見、全分割否定（K3314）

- p3_00/p3_01のC列挙は12分で手動打切（ログにexhaustedなし）。killで途切れた
  最終行を除く有効C数 **2683**（12非Singer profiles）、**10583**（317非Singer profiles）。
  下界であり全数ではない。補集合は列挙されていないので明示追加し、closed
  5366・21166個を全て分割検査: 全件HiGHS infeasible+CaDiCaL UNSAT、不一致0。
- closed対交差: p3_00全14,394,295対、p3_01全223,989,195対。定数は各2683/10583の
  相補対r=0のみ、r=1,2,3は0。
- B疑似・C外部は600秒HiGHS no-good-cut走査。Bは5 unique C発見（tracked idx0＋
  新4, overlap33/41/52/53）、補集合込みclosed10・10 profiles・全分割不能。
  C外部は9 unique C発見（全て非tracked）、補集合込みclosed12・8 profiles・
  全分割不能。exhaustion false / time budgetであり部分発見。
- A内部2代表・D第4類はC12分0解、MILP600秒0解limit。**timeoutであり非存在でない**。
- closed sources重複0、合計 **27,426個**。全376,079,025対の点別交差:
  376,065,312非定数、13,713定数=全て相補対r=0。r=1/2/3は0。
  よって検査closed集合内のintersection/union/difference/symmetric difference等から
  新m2等は出ない。候補/witnessなし。全m4分類ではない。
- 成果物3.84MB。巨大detail TSVはgz圧縮、scratch/cache削除。p5 410個は650秒MILP
  副次列挙もC全872に含まれる整合性確認。

## 3. FMX位数96群のQ点m-ovoid全数（K3313, fmx96 teammate）

- 追跡K1692の明示FMX模型・H(24)・σ・τ・A(96)を再利用。Q(4,7)400点/400直線・
  GQ(7,7)・Aの全96 isometry・点軌道13（[2,6,8,24^4,48^6]）・直線軌道6を検証。
- 全2^13=8192点軌道合併列挙（ソルバなし）:
  m=0..8個数 **1,1,0,4,0,4,0,1,1**、合計12。全解size50m・loads{m:400}。
  HiGHS13変数軌道商MILPも m=2,4,6 が INFEASIBLE、他は一致。
  **A不変な点側m2/m4/m6は存在しない** → FMX群からW直線側2/4coverは出ない。
- A不変m3は4個: M0=[1,3,6,8,11]（追跡FMX a=1）、M1=[1,3,5,8,11]（FMX a=6）、
  M2=[1,3,5,7,11]、M3=[1,3,6,7,11]。後2個はA不変だがFMX(2.1)パラメータsweep外。
  m5は補集合4個。FMX(2.1)許容(a,d,μ)32通り全て3-ovoidだが点集合はa=1/−1の2個のみ。
- 4個のm3の6対すべて線別重なり非定数（交差78/102/126）。intersection/union/差/
  対称差30集合にm2/m4なし。
- 古典楕円ovoid1176個を全列挙。各M3との交差分布{3:8,10:105,17:684,24:349,31:24,38:6}、
  全て3 mod7で0/50なし→M3に含まれる/素な楕円ovoidなし。楕円ovoid同士は
  {1:176400,8:514500}で素な対0。
- HiGHS+OR-Tools CP-SAT二重obstruction: 各4個M3についてcontained_m1,m2と
  disjoint_m1,m3の16セル全てinfeasible、witness0・timeout0。よってM∈4個と
  任意の3-ovoid M'で定数重なりはM'=M（k≡3）のみ。k=0はdisjoint、k=1はM∩M'が
  m1、k=2はM∩M'がm2で全て排除。新m2/m4生成なし。Mを含むm4もない。
- 独立自己完結verifier33/33、main57/57、obstructions16/16。README・scripts・JSON/logs
  約0.37MB。
- 初期テストの期待値10は誤り（実12）とM1のorbit-id比較バグはworkerが修正し全PASS。
  tracked FMX MはM0と座標集合一致。

## 4. 対合反転ペアPhase0/1: zero-fixed疑似不変m4 parent（root, K3310追記・K3314）

Muse round4 Idea1をrootが実行。最初のroot試作で固定軌道を誤って「1選択」として
残差計算したため192/190直線の不正解を出したが、負荷検証で即検出し破棄。
正しい強制0（固定直線軌道の寄与は0）で再計算:
- **B疑似対合**: 固定直線8本[180,186,223,241,272,290,327,333]を全て避け、
  残り196本の2元軌道から100選ぶ **有効g不変m4 C** が存在（HiGHS optimal6.6s）。
  200直線・loads{4:400}・g不変・固定線0。Y0重なりC=59,D=41。
  C profile `{0:332,1:2034,2:4493,3:5256,4:3636,5:1442,6:291,7:16}` は
  K3310旧4個・p5 36類のどれとも異なる新profile。D `{301,1992,4651,5282,3489,1428,335,22}`
  もp5 36類になし。B MILP closed10のoverlap59 idx7とはprofileが異なり、
  MILP発見5個とは別の追加B疑似不変cover（C,D両方）。
- C,Dの通常分割はHiGHS infeasible+CaDiCaL UNSAT。さらに100変数・4000節direct CNF
  （各2元軌道から1本、全点C中2本）がUNSAT→`C=H⊔g(H)`の反転半分なし。
- A内部2代表: 固定直線64本を0にすると根矛盾→zero-fixed parentなし。
  D第4類: HiGHS infeasible→なし。C外部: 120秒limitで**不明**。
  Bも見つけた1個以外のzero-fixed parent全数は不明。よって反転ペア経路は
  A内部・Dで閉、B・C外部未決。この1個C自身が完全非分割であることは示したが、
  他のB/C parentの非分割性は未証明。
- 独立検証 `verify_zero_fixed_parent.py` exit0、output/verification.json。
  rootが読んだMILP/B系の既存profile比較と一致。

## 5. Muse round4・scout（tracked `w37-ai-scouting-round4-20261226`）

- Muse brainstorm exit0 177.95s/11.7KB、critique exit0 86.13s、両方ツールなし完走。
  提案: Involution-swapped pair、seed-and-repair、a=8 trade、B不変2-cover全数、
  free disjoint pair。rootは第一提案Phase0/1を実行しzero-fixed新coverを発見。
  scoutの20秒Phase0はAのみinfeasible・他limit、rootが正しく延長。
  Muse/Scoutの奇数位数片割れ議論の誤りは訂正済み（反転しない半分はrootの通常分割
  検査が包含）。Boolean combinations有界プローブ、seed欠損、固有値−8必要条件等は
  未確定観察としてREADMEにのみ保存。新2-cover/disjointはMuse経由では出ず。

## 6. 未決と次の一手

- **固定Y0のm4拡張**は依然未決。対称容器・既知Singer・近傍・対称Z・zero-fixed一部を
  閉じたが、非対称m4容器/非対称Zは残る。今回27,426+zero-fixed C,DのどれもY0を
  含まず（overlap範囲非100）、全て分割不能。素な2-coverの新規明示例は今回も0。
- 対称m4正例は膨大: p5 exact872（33新profile）、p3部分、B/C部分、zero-fixed新profile。
  次の自然な課題は (a) p3_00/p3_01/B/C/A/Dの対称族を別手法・より長い予算で完全化、
  (b) 新しいm4 cover同士のtrades/switchで非対称m4を生成し分割可能性・Y0重なりを調べる、
  (c) 新m4グラフのAut軌道分類・SRG/design構造の同定。
- Q9.1は未決。F7 Boolean低次数ゲート負・各種不変解0の状況変わらず。
- 新規K K3313/K3314とK3310更新はtargeted validate 0エラー・0警告。生成物は全体
  既存エラーで未更新（従来通り）。scratch削除・容量確認後出版。
