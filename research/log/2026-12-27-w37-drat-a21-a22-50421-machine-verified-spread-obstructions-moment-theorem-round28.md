# log: DRATをa21/a22全33,614 tupleへ拡張→a21–a23全50,421 tuple個別機械検証、known10080内部spread分解0、既知a24 tradesはspread completion不能、S0-contained extendable tradeの7|a rigorous theorem — 2026-12-27 round28

開始時 main632d37684a。Round28新規 **K3525**（known10080全件の誘導
line-intersection graphがconnected simple8-regular triangle-free odd girth5⇒
spread分解可能0・内部spread0）、**K3526**（既知explicit a24 first/second全4 sides
full spread completion不能、volume25..49 trade/c0 2cover0）、**K3527**
（S0-contained extendable tradeは7|aの紙上algebra theorem、a28は126 histograms
まで縮約・未決、unqualified partial-spread版はfalse）、**K3528**（a21/a22各全
16,807 tupleのDRAT machine verification、K3524 a23と合わせ50,421 tuple）。
Teammate/AIはcommitせずrootが検証・curate。a22 workerはTRANSPORT failureしたが
rootがproof run resumed/summarized/reverifiedしdurable docs作成。

## 1. K3528: DRATをtarget21・target22へ一般化、50,421 tuple machine-checked

- Round27 tracked `w37-lrat-a23-round27` encoder/runnerを一般化。Fixed tuple K8、
  x_l over343 Skew0=P\{line0}、y_l overC12 m=N_extra。A Z0 exact-one x、
  B Σx=a−1、C outside336点AMO/互含意（Yp空はunit¬x）、D ¬(x∧y)、E Σy=a−8。
  **a21** Σx20,Σy13。**a22** Σx21,Σy14。General correspondence soundness/
  completenessはround27 proofと同型、finite controls/identity監査。
- Both CNF totals variables84,698,737/base69,495,861、nv4,985..5,317、m分布
  {96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}。
  Clauses a21611,666,783、a22611,662,247（base各205,193,024）。
- **a21**: fresh single clean run17:27:24→18:12:12、12workers chunk300 retry2、
  57 pool gens、elapsed **2,687.4976秒**、verified16,807 bad0 missing[]、
  xz407,253,428B/raw1,720,181,349B。All **16,807 UNSAT_VERIFIED・drat VERIFIED
  exit0、RAT core0**。solve sum3,517.4025秒、conflicts23,231,358、
  decisions27,019,291/propagations6,240,194,824/restarts199,454、
  proof trace147,199,744 lines(add69,719,565/del77,480,179)、
  drat time8,403.383秒、core lemmas16,019,944、res steps634,849,627。
  Heavy idx9219 solve33.3474秒/conflicts216,241/xz3,948,192B/drat41.532秒。
  Integrity226.71秒 checked16,807 bad0。Fresh sample204/204 VERIFIED bad0
  92.59秒。Postaudit16807 rows/preflight CNF snapshot184/metadata per m OK。
  sorted ledger SHA9f2672a0…0139d。
  Controls/preflight: target23 generalized encoder22/22 CNF SHA一致、m10値で
  x count20(19/20/21 UNSAT/SAT/UNSAT)・y count13(12/13/14)semantic tests、
  target24 idx7890 SAT decoded fresh P/N24 tracked verify合格、forced tracked
  witness SAT・target21ではUNSAT、all16807 tuple map一致。
- **a22**: worker subagent proof run開始17:22頃、12workers chunk300。
  17:33頃subagent TRANSPORT failureしたが**4,088 verified rows/proofs survived**。
  Rootがunmodified runnerを17:33:23 detached `--resume`、残り**12,719件を
  2,116.1366秒**で完遂（bad0/missing[]）。4,088+12,719=16,807。
  All **16,807 UNSAT_VERIFIED・drat VERIFIED exit0、0 SAT/fail/missing、RAT
  core0**。solve3,133.0025秒、conflicts20,124,285、decisions24,549,324/
  propagations5,551,139,161/restarts467,318、proof trace145,525,833 lines
  (add66,753,929/del78,771,904)、xz344,657,648B/raw1,464,129,199B、
  drat8,551.312秒、core lemmas15,979,640、res steps628,444,441。
  Heavy idx9219 solve35.3782秒/conflicts225,003/xz4,373,464B/drat49.582秒。
  Root summarize integrity286.04秒 checked16,807 bad0。Root fresh reverify
  **206/206 VERIFIED bad0**95.48秒（CNF再生成SHA/xz/raw一致）。sorted SHA
  c5e74b75…8e9ac。Controls target24 idx7890 SAT0.2968s/4566conflicts decoded
  valid、forced tracked witness accepted、target23 byte regression identical、
  target22 metadata10 m値、CONTROL AUDIT OK16checks、tuple map round24/25一致。
  a22 root-authored tracked README（subagentはreport未作成で失敗）。
- **三target総括**:
  ```
    target  tuples  solve_s sum conflicts sum raw proof B xz B drat_s
    a21     16807   3517.4025   23,231,358    1,720,181,349 407,253,428 8403.383
    a22     16807   3133.0025   20,124,285    1,464,129,199 344,657,648 8551.312
    a23     16807   2873.5125   21,999,482    1,627,356,324 375,222,968 6560.811
    合計    50421   9523.9175   65,355,125    4,811,666,872 1,127,134,044 23515.506
  ```
  K3524 a23と合わせ**partial-spread a21/a22/a23全50,421 tupleが個別drat-trim
  VERIFIED**、RAT core0全件。Round26–27 full別C++ enumerator一致と二系統。
  a20は独立full再現済みだがDRAT未実施、nonpartialはCP-SAT依存。Encoding/WLOG/
  tuple生成/checker trustedでLean end-to-end formal proofでない。
  Proof bodies計1.05GiB xzはintegrity後scratch削除、compact ledger/hashes/
  sources/controls/reverifyのみtracked（a2114.94MB,a2214.79MB,a23 20.9MB）。
- tracked `w37-drat-a21-round28-20261227` README19KB/REPORT35KB/provenance/
  results_summary/postaudit/full ledger+summary+reverify/scripts/logs、
  `w37-drat-a22-round28-20261227` README/ledger+summary+reverify/scripts/logs。

## 2. K3525: known10080内部spread分解exhaustive negative

- Worker spread-pairs28がtracked known10080各cover sの内部50-line spread Sを
  判定。S⊂sがspread⇔S independent in induced line-intersection G_s。sは
  点load2なので各点の2本は必ず異色、G_s bipartite⇔spread分解可能。
  Component二色class(a_i,b_i)からorientation subset-sum [x^50]Π(x^ai+x^bi)。
- **全10080/10080**: G_sはsimple8-regular（1,008,000 vertices全degree8）、
  edges each400、connected1成分size100、triangle-free、explicit odd5-cycle
  witness保持、odd girth5。Nonbip10080⇒**bipartite0・decomposable0・
  internal spread S0・unordered spread pairs0**。Orientation DP branch到達0。
  Profiles H_A4032/H_B3024/Y0_type3024全nonbip、old1428/new8652 both全nonbip。
- 独立verify.py（line-meeting matrix→bitset flood fill/独立2-color conflict→
  triangle-free/stored witness geometry→networkx全10080）33.83秒、first census
  15.49秒、全counts一致。Sample cover0 cycle lines[84,7,5,138,302] points
  [99,0,86,146,300]等。
- S0なのでdisjoint partner spread T列挙分岐は適用不能、新cover候補0。
  Literal known10080内negativeでありnonBfixed transports/orbit外cover/
  新2cover非存在の証明でない。Tracked `w37-spread-pairs-round28`4.31MB。

## 3. K3526: 既知a24 trade全4 sidesのspread completion不能

- Worker spread-completion28。Tracked first/second explicit a24 partial-spread
  trades A,R各24本同一192点。Full50-line spread completionには残208点を覆う26本
  が24本側全linesとskew必要。A/R同一supportゆえcandidate sets同一。
- **first A/R各**: candidates16本 `61,72,74,81,114,127,204,206,214,246,261,
  279,317,327,360,398`。Remaining208点のうちcandidate-covered112点のみ、
  **96点degree0**、candidate degree hist{0:96,1:96,2:16}、16vertices16edges。
  Candidate skew subsets全16,576通り列挙、最大skew subset14本（unique）
  でも112点≤不可、26本必要→**completion0 both A/R**。
- **second A/R各**: candidates `{257,263}`のみ2本、covers16/208点、
  **192点degree0**、最大skew subset2本≤16点→**completion0 both**。
  DLX/bitmaskともにcomplete root-only nodes1 solution0、CP-SAT degree-zero
  column INFEASIBLE、独立C++17実装も全candidate/hist/profile一致。
- 帰結: completions0→pairs0→volume25..49 spread-difference trades0・c=0
  spread-pair2cover0。Both explicit trades再検証disjoint24+24、partial spread、
  hist{0:208,1:192}、signed incidence L1=0、bip graph8-reg192edges connected。
  Opposite-side lines given sideと各8回intersect（{8:24}）ゆえcandidate外、
  pairsあればc≤26/volume≥24。
- Controls: tracked full spreads host indices231,816,327,1089から取った
  deterministic base24 subsets（candidate counts26,28,30,32）は各**unique
  completion**でhost spreadをDLX/bitmask/C++が復元。列挙健全性確認。
- **Muse caveat**: controlsはa24・7∤24のgenuine extendable ordinary partial
  spreads。Unqualified「extendable partial spread⇒7|a」はFALSE。Spread
  completion negative自体は7|aに依存しない。Tracked
  `w37-spread-completion-round28`132.6KB。

## 4. K3527: S0-contained extendable tradeの7|a rigorous restricted theorem

- Muse round28 item1をworker extendable-moments28が独立導出。Unqualified
  partial-spread版はfalseだが、**genuine trade restricted theoremは有効**。
- Standard Desarguesian S0={graphs y=t x:t∈F49}∪{vertical}、tracked pack
  index8。F49=F7[w]/(w²−3)、μ8 norm-one=sixth powers、self-adjoint maps
  φ_{a,b}(x)=a x+b x^7 (a∈F49,b∈F7)343本exact determinant audit：
  nonsingular294（b=0,a≠0:48；b≠0各41×6）、singular49。
  Nonsingular graphs=tracked lines skew both L0,L∞と一致。
- **Theorem**: R⊂S0、|R|=a、L0,L∞∈S0\R選択、Aは|A|=a partial spreadで
  Rとdisjointかつsame point incidence vector⇒**7|a**。
  Proof: A linesはL0,L∞避ける→φ_i=φ_{a_i,b_i} nonsingular graph。
  各x∈F49*でmultiset `{φ_i(x)}={t x:t∈T}`。j=1..6 power sum：
  Σ_iφ_i(x)^j−p_j(T)x^jは次数≤42で48個のx≠0に消える⇒恒等0。
  coefficient比較k=j⇒Σ_i b_i^j=0 inF7 j1..6。n_s=#{i:b_i=s}とすると
  Σ_{s≠0}n_s s^j=0、6×6 generalized Vandermonde非特異⇒**n_s≡0 mod7
  (s≠0)**、n0≡a。b_i=0ならS0-lineでRとdisjointな限りincidence矛盾⇒
  genuine trade n0=0⇒a≡0 mod7。∎
  Mixed moments Σa_i^{j−k}b_i^k=0等も得られる。Rot bound等elementary paper proof。
- 帰結: S0-contained extendable tradeはa≡0 mod7のみ。a25,26,27,29,30,31,
  32,33,34,36..等（明示a≤48）をこのクラスで排除。a24は7∤24でS0含有側なし
  （tracked genuine a24 trade sides first/second/min_trade_cpsat/A,Rは全1176
  tracked spreadsに不含、partial spreadではあるが延長不能と整合）。
  **a28はn0=0,n_s=7m_s,Σm_s=4→126 b-histogramsに縮約するも存在未決**。
  Mixed moments/形状制約でさらに絞れる可能性あるが分類完了でない。
- Unqualified counterexample: tracked spread#231=base24+extra26 valid spread
  （base24 `[1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]`、
  extra26 `[12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]`）
  は7∤24 extendable ordinary partial spreadだがtrade sideでないのでtheorem
  反例にならない。Unqualified statementとrestricted theoremを混同しない。
  Finite certificate exact F49/wplane/counts/containment全1176。定理本体は
  algebraic proofでSAT/DRAT不使用。Tracked
  `w37-extendable-moments-round28`27.1KB certificate.py/json/REPORT。

## 5. AI・検証・容量

- AI round28: Muse成功 attempt1 **163.68秒・312語**、exit0/one text。
  DeepSeek attempt1 240.72秒timeout（textなし）、single retry8.37秒で
  Transport ETIMEDOUT、両answer空・raw/meta保持。No third attempt。
  Muse提案: (1) extendable moments→K3527で検証、restricted theorem有効。
  (2) full spread-orbit disjoint pairs（未実装、既存spread-pairsと隣接）、
  (3) Lean kernel replay a23 DRAT rows（heavy formalization、未着手）、
  (4) symmetric-map clique census through fixed L0,L∞（48-cliques among294
  self-adjoint maps、未実装）。Scout assessments README。Tracked
  `w37-ai-scouting-round28-20261227`31KB。
- K3524/K3525/K3526/K3527/K3528 validation err0/warn0 artifact欠落0。
  K3527 kind proposition status proved; K3528 kind verification status verified。
- Round28主成果: **a21/a22/a23全50,421 normalized tuple DRAT機械検証**、
  known10080内部spread分解0、既知a24全4 sides completion不能のexact
  negative、S0-contained extendable tradesの7|a rigorous paper theorem・a28
  126 histograms縮約。新非対称2cover・固定Y0 E0は依然未取得。
- 全worker停止・scratch/cache削除後commit/push。Final commit/pushは下記。
