# log: 固定 Y0 の対称性排除・擬対合不変2-cover・trade下界・F7 Booleanゲート — 2026-12-26 round2 (約04:00–04:30 JST)

開始時 `origin/main` は a365/8bfde（K3290–3292 public済み）から7 commits先行。
同rateで他人の K3273–3276 が増えていたため、新規は K3293–K3296 を使用。
全 subagent は書き込み範囲を分離し commit しない。root が検証・出版した。

## 1. 発見の入口: K1749 の未実行セル

K1749 は「直線側 m=2 は位数3,5,7のどの元でも不変解0、ただし位数2は未実行」と
明記していた。K3290 の overlap-2 証人 M2 は PSp 元。Aut(W(3,7)) の対合4類
（K1770）で Y0 と素な不変2-coverを強制素で調べる新しい問いを立てた。

- 既存 C 全数器 `w37-quotient-exact-20261206/quotient_search.c` を scratch でコンパイルし、
  `quotient.model_for(..., m=2, side="lines")` の軌道商を実行。
- Y0 の直線を含む直線軌道を全て0に強制した系は全14代表元で exhausted0。
- 未強制では：
  - 疑似対合 B は240sで1428解（timeout、下界）。全件独立検証、overlap Y0 min9。
  - 外部対合 C は26.6sで exhaustive0。
  - A内部,D第4類は45s程度では解なしだったが全数未了。
- そこで C に依存しない NumPy/SciPy HiGHS 0/1 監査を新規作成し、14代表元の
  M^T J M=cJ・射影位数・直線軌道を再計算。強制素で
  A×2, B, C, D, p3×2 は MILP infeasible、p5×1,p7×6 は明示的根容量矛盾。
  p=2の4類＋p=3の2類、計6セルがHiGHS infeasible、8セル根矛盾。全件0。
- 群論: Aut=PGSp、|Aut|=276,595,200=2^9·3^2·5^2·7^4。非自明安定化群は
  Cauchyで素数位数元を持つ。奇数位数元はPSp→Spに持ち上がり K1735の9クラス。
  p=2はK1770の4クラス。全代表で素な不変解0 ⇒ 素なZは **Stab=1**、存在すれば
  軌道は276,595,200個。K3293（kind proposition, status computed、条件付き）。

## 2. 擬対合不変の直線側2-cover（K3294）

- B疑似対合 g=[[0,0,6,0],[0,0,0,6],[1,0,0,0],[0,1,0,0]]、g²=−I、行列位数4、
  射影位数2、g^T J g=J。直線軌道は固定8本＋2元196個。
- 未強制240秒: nodes10,980,138、solutions1428、capped0、timeout1。
- `analyze_pseudo_enumeration.py`: 全1428解を独立展開、100直線・全点荷重2・g不変・
  相異なることを全件確認。Y0重なりは9..45、最小9が2解（共有9直線）。
- 素なものは強制素で全数0（上記）。外側対合不変は全数0。
- K1749の位数3,5,7の0と合わせ、現在の正例はB疑似対合族のみ。全数個数は未決なので
  K3294は status observed。DeepSeek/Museの「不変解はない」系の推測を避けられた。
- **教訓**: Y0の安定化群16（K3290）は任意のZの対称性ではない。固定H軌道カウント
  整数緩和はDeepSeek scoutの小pilotでfeasibleとなり盲目（scratch記録参照）。

## 3. 大域攻撃・trade下界（K3296, global-disjoint）

候補なし。既知の厳密境界は K3290（射影像）と K3292（最良seed距離≤40 DRAT）のまま。

- LP: 300自由直線の exact-2 polytope は大幅に分数。min-edit LP optimum30.000、
  頑健頂点 `x*=(6/7)Zfree+(2/7)B`。BはUの56直線、荷重{1:384,4:16}、
  `3·load_A+load_B=7`。整数変数は無く下界30はLPのみ。DRAT整数下界は42のまま。
- LNS: LP support154本だけならUNSAT0.015s。B外からランダムTを加えた64試行で
  0 SAT/55 UNSAT/9 timeout（1s/instance）。k≥24未実行。個別の有界観測。
- **trade**: d=+A−R、互いに素、各a本、各点incidence等値。exact unary counter +
  totalizer、43,552 vars/442,356節、cadical195。a=3..7 全てUNSAT
  (39.5/57.9/68.6/74.8/233.1s)。初期片方向符号化は不正モデルを許し破棄→exact版。
  a=8以上、a=1,2は未検査。DRAT未保存なのでcomputedの有限下界。
- CP-SAT hint Zfree: direct 180.13s UNKNOWN（2369 conflicts,3.58M branches）。
  L1 residual minimize180.08s FEASIBLE best16 bound0.0、唯一解はhint自身。改善なし。
  最適性・非存在の証明ではない。
- random full400直線 sampling10回×2sは0 SAT/10 timeout、不決着。
- 結論: 新しい証人なし。trade a=3..7排除をK3296として出版、他は有界負として記録。

## 4. F7 Boolean Macaulayゲート（K3295, f7-macaulay）

DeepSeek round2の提案を実計算で検証。Q9.1 point-side m3:
`I=<Σx−3 (400), x²−x (400)> overF7`。行和整数0..8のmod7合同3は厳密3、
二次式の根は0,1のみで厳密。rank N225/nullity175、affine `x=3·1+Kz`、
400 quadrics `(u+3)(u+2)`。

- q7,m3,d≤2: 15,576×400 Macaulay matrix、F7 rank400 full、1は列空間外。
  9.1s。**次数3は未実行**、否定しない。
- 較正 q3,m3 overF5: rank N25/nullity15。
  d2 rank40/40、d3 rank625/640 (816×640)、d4 rank3740/5440 (3876×5440)、
  すべて1∉span。d4は237–279s、左零空間136、明示双対y（全5440列でA^T y=0、
  y·e_const=1）を独立再検証。よって **D3≥5**。d5未実行。15変数で既に5以上なので
  q7の次数3は支持されない。Reynolds次数3システムは構築せず（dense int16~45GB）。
- 正の対照: 既知解 q7m2/m4,q5m3×2,q3m2 は0/1・荷重再検証、全quadrics0。
  q5m1 overF7は既知UNSATだがd2 negativeで次数2盲目性の対照。
  q7m1 overF7は行和8≡1でall-ones解を持つため空対照に使わない。
- Singer count: g_std位数25、16点・16直線軌道。Burnside累積不変次数
  1,17,3,225,433,097。DeepSeekの436,321は+3,224過大（R_≤2^G−1の二重計数）。
- Q9.1は未決。K3295は負のゲート結果。DeepSeek提案の数式・次数・不変数の誤りも訂正。

## 5. GSp移送は新射影軌道ではない（K3291追記, nonsinger-m4）

- 12 Singer coverをcensus→wplaneへ明示移送し、{4:400}とSinger軌道を再確認。
- 外側GSp similitudes 3個で12×3=36の非S不変coverを明示構成。
  各々が明示g(C)なので同じGSp射影軌道。非分割性はg^{-1}で継承。
- 48=12+36を HiGHS presolve on/off 48/48 INFEASIBLE、CaDiCaL direct 48/48 UNSAT、
  timeout0・split witness0。Y0交差36で37–63、含む/素なし。
- 非自己同型 unfixed m4: Glucose4~619s、CaDiCaL totalizer~365s、seqcounter~364sは
  答なしkill、CP-SAT 30/210s UNKNOWN、HiGHS20s time limit、SA best f56–64。
  直接disjoint pair CP-SAT210s UNKNOWN。**新規非自己同型cover0、有界負のみ**。
- 「非S不変」と「新規射影軌道/非自己同型」を混同しないようK3291とREADMEを明記。

## 6. opencode round2（記録は w37-ai-scouting-round2-20261226）

- Muse `opencode/muse-ember-1.1-free#max`: brainstorm exit0 140s、critique exit0 116.5s。
  - A2-1 S-orbit profile分割: 有理nullspace basisのSNFが[1,1,1,5,5,5,5]、index625で
    飽和せず。未飽和basisの27,649は誤り。飽和LP box2.06e9、2M sample→
    feasible約12.34M±0.11M profilesと推定（推定）。DRAT-per-cellは断念。
  - 標準C5=<g1^5>不変disjoint Z: Y0外C5軌道21本から20本選ぶ21候補のみ、
    全て2-coverでなく最良L1欠損210。K3293がより強い全素数位数排除。
  - Q9.1新経路なしとMuse自身が結論。trade-walk等は完全性なしで不採用。
- DeepSeek `opencode/deepseek-v4.1-flash-free#max`: 1 call exit0 263.5s。
  - disjoint spreads、4-ovoid内1-ovoid分解は既知/空虚。部分群m4列挙はtask6と重複。
    4変数scalar-invariant idealは正しいF7有理点保証なしのmoonshot。
  - H=Stab_GSp(Y0)16の自由直線軌道カウント緩和はHiGHS feasible0.107s
    （H不変2-cover実在制限はinfeasible）→整数性緩和は盲目の負知見。
  - Macaulay提案は本round K3295で実検証・負。不変数436,321も誤りと判明。

## 7. 次の未決と判断

1. **任意の非射影2-cover Z**がY0と素に存在するかは依然未決。K3293により解は
   完全非対称（Stab自明）でなければならず、K3296のtrade最小a≥8（a3..7否定）と
   LP分数30。非対称解を直接探す新アルゴリズムか、大域非存在証明が必要。
2. 非自己同型な m=4 cover の生成・分類も未決。GSp移送36は新しくない。
3. Q9.1は未決。F7 Boolean低次数証明書はD3≥5で安価な道を閉じた。次数3 q7や
   高次数・別代数手法を試すなら専用sparse/Wiedemann等が必要。
4. 対称性は固定Y0の素な解には役立たないが、pseudo不変2-cover族のように
   「素でない」2-coverの構造としては豊か。Y1/seed族との関係は未研究。
