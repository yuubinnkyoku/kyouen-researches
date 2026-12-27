---
id: K3553
title: "EXACT spread-exchange classification of restricted S0-contained trades: nonempty R⊂S0 partial-spread equal-incidence tradeは必ずa∈{42,49}。S0\\R=D8ならV=A∪Dがtracked50-spread、K3536のspread交差1/8よりconverse。Tracked1176 pair全走査: intersection8 pairs→a42 trades ordered1,029,000/unordered514,500/distinct sides411,600、intersection1 pairs→a49 trades ordered352,800/unordered176,400/distinct sides58,800。両volume explicit common.verify validで存在。固定R(D0)ではtracked spread[2,4,8,13]→3 A solutions c5,c2,c0、CP-SAT全解列挙OPTIMAL exactly3・own exact-cover DFS also3。よってrestricted trade volumeはexactly42または49のみ（一般trade最小24は不変）、K3527/K3530/K3534の下界は構造的に説明されa49も実在"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- exact classification restricted trades a42 a49
- a49 restricted spread-exchange trade exists
- all restricted trades are spread-exchange complements
- 514500 a42 trades and176400 a49 trades
relations:
- type: depends_on
  target: K3536
  note: "Global classification: all W(3,7) spreads are tracked1176 and any pair intersects exactly1 or8 lines. Classification converse maps trade to spread A∪D, hence only a=50−|D|=49/42"
- type: generalizes
  target: K3541
  note: "Round31 analytic c0,2,5 a42 family is the fixed-R(D0) instance; its three A are V2\\S0,V4\\S0,V13\\S0 from tracked spreads. All875 a42 sides for fixed baseS are spread-exchange"
- type: related
  target: K3534
  note: "Round30 a35 computational exclusion and a≥42 bound: classification gives stronger structural reason no a<42, and shows bound sharp at42; a49 also exists, not covered by K3527 axis-choice theorem"
- type: related
  target: K3390
  note: "General trade minimum24 conditional computational unaffected. Restricted S0-contained partial-spread trades classified exactly volumes42 and49; a25/a28 general trades outside R⊂S0 model"
- type: related
  target: K3554
  note: "Round33 full PSp orbits: spreads single orbit1176; ordered a42 trades3 orbits411600x2+205800,a49 one352800; all exchange sides pulled to anchored UNSAT anchors => no2cover contains any"
artifacts:
- path: research/experiments/w37-spread-exchange-round32-20261227/root_exchange_census.py
  role: solver
  note: "Root independent enumerate all tracked spread ordered pairs, split intersection8/1, construct R=U-D,A=V-D, set counts/uniqueness, fixed-U0 grouping, assert counts and explicit a49 example"
- path: research/experiments/w37-spread-exchange-round32-20261227/root_exchange_census.json
  role: certificate
  note: "Pair hist{1:176400,8:514500}; size8 a42 ordered1,029,000/unordered514,500/sides411,600,fixedU0 350D8 multiplicity{2:175,3:175}; size1 a49 ordered352,800/unordered176,400/sides58,800,fixedU0 50 sharedlines each6 partners; explicit a49 R/A lists; converse theorem"
- path: research/experiments/w37-spread-exchange-round32-20261227/root_a49_common_verify.json
  role: certificate
  note: "Tracked common.verify rerun explicit a49 U0,V25 sharedline0 A,R: a49 sizes49/49 ok distinct disjoint equal_incidence hist{0:8,1:392} partial_spreadtrue n20 edges392 component[49,49] indecomposable"
- path: research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json
  role: data
  note: "Complete tracked1176 spreads list used; SHA1a9720d0…11d9; K3536独立監査でclean-room unrestricted DFS再現。全pair intersection1/8"
- path: research/experiments/w37-a42-classify-round32-20261227/README.md
  role: source
  note: "Worker task155 summary: tracked spreads containingD=[2,4,8,13], V2→c5,V4→c2,V13→c0; CP-SAT all-solutions OPTIMAL exactly3 seeds1..8 same; independent purePython exactcover DFS194nodes same3; D350 classes{2:175,3:175}, intersection1 adds50 singleton classes"
- path: research/experiments/w37-a42-classify-round32-20261227/REPORT.md
  role: source
  note: "Full classification/report methods, tables,independent enumeration, scope/limits"
- path: research/experiments/w37-a42-classify-round32-20261227/results/cpsat_enumeration.json
  role: certificate
  note: "Fixed y=T42 corrected model246 bools,6 class rows,384 rows;SearchForAllSolutions COMPLETE OPTIMAL exactly3 solutions c5,c2,c0 extras0,all valid;0.08s,conflicts1,branches1852"
- path: research/experiments/w37-a42-classify-round32-20261227/results/independent_enumeration.json
  role: certificate
  note: "Independent purePython F49 exactcover DFS no ORTools:246→120 forcedzero→126 vars,384→336 rows,194 nodes exactly3 same solutions all equations valid"
- path: research/experiments/w37-a42-classify-round32-20261227/results/tracked_classification.json
  role: certificate
  note: "Tracked pack classification/geometry reconstruction/A_c∪D tracked/multiplicity counts/global counts; root census independently agrees"
- path: research/experiments/w37-a42-classify-round32-20261227/results/cpsat_seed_stability.json
  role: certificate
  note: "Seeds1..8 complete all exactly3 same unordered x sets hashes; branches1852,conflicts1..2"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json
  role: data
  note: "Round31 canonical R42=T42 subsetS0index8, CP A(c2),HiGHS A(c5),A_pairs,T,highs_A"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.json
  role: certificate
  note: "Analytic c0,2,5 A sets/R, common_verify valid; now shown equal tracked V13,V4,V2 differences from S0"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/README.md
  role: source
  note: "Independent worker task151 reproduction: all875 a42/all300 a49 common.verify ok; global counts; analytic matches V2/V4/V13; known-orbit containment0; anchored residual UNSAT all350 R42/all50 R49"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/exchange_results.json
  role: certificate
  note: "Global pair hist/ordered/unordered/sides both volumes; all fixedS0 partners checks; counts350D8{2:175,3:175},50 singleton×6; analytic matches"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/partner_witness_lists.json
  role: data
  note: "All875 a42 records(T,R,A,D) and300 a49 records verified partner lists"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/known_containment_scan.json
  role: certificate
  note: "Known-orbit containment both orientations hits0 (see K3551)"
- path: research/experiments/w37-audit-exchange-round33-20261227/README.md
  role: verifier
  note: "Independent adversarial audit VALID: line-by-line theorem review, own clean-room census all690900 pairs/constructs all1381800 exchanges, common.verify a49, fixedR solver-free exact cover exactly3, extra multiplicity m2→2 and a49 R→6 predicted sides, no gap/counterexample"
- path: research/experiments/w37-audit-exchange-round33-20261227/REPORT.md
  role: verifier
  note: "Full independent proof audit, tables, attempted counterexamples, two packaging caveats (tracked worker scripts assume scratch depth; structural proof independent)"
- path: research/experiments/w37-audit-exchange-round33-20261227/census_results.json
  role: certificate
  note: "Independent census reproduces every K3553 count, all exchange sides direct validity, explicit a49 union tracked spread25, common verify"
- path: research/experiments/w37-audit-exchange-round33-20261227/direct_fixedR_results.json
  role: certificate
  note: "Model-free direct geometry exact cover fixedR over126 candidate lines inside336 support: exactly3 solutions in150 DFS nodes=V2,V4,V13 differences; second engine incidence CP-SAT OPTIMAL same3"
- path: research/experiments/w37-audit-exchange-round33-20261227/boundary_a42_m2_results.json
  role: certificate
  note: "Extra a42 D-class m2 direct-geometry CP-SAT exactly2 predicted tracked sides, extras0"
- path: research/experiments/w37-audit-exchange-round33-20261227/boundary_a49_results.json
  role: certificate
  note: "Explicit a49 R direct-geometry CP-SAT exactly6 predicted tracked sides, extras0"
scope: "Restricted model: standard Desarguesian/spread subset side R⊂S0, |R|=a>0, A disjoint partial spread sizea equal 400-point incidence, and R side partial spread (all subset spread automatically). Requires K3536 global computation that all spreads are tracked1176 and pair intersections only1/8; then exact structural theorem all nonempty trades a∈{42,49}, no solver statuses/exclusions needed. Explicit tracked witnesses both volumes unconditional. FixedR(D0) all-solution enumeration covers canonical T only; general classification proof covers all. General trade min24 / non-S0 partial spreads / new2cover/Y0 unaffected."
evidence: |
  **(1) Pure structural proof: trade → spread V=A∪D**
  Let S0 be any tracked50-line spread. Suppose R⊂S0, |R|=a>0, and A is a
  disjoint partial spread sizea with same point-incidence vector。R linesは
  pairwise skewなので|suppR|=8a、各点R-load1。Equal incidence⇒Aも同じ8a点を
  各1回被覆しsupport(A)=suppR、outside supportR load0。
  D=S0\R size50−a、D lines pairwise skew、support(D)=W-points\\suppR
  size8(50−a)=400−8a。
  任意L∈A,M∈D：points(L)⊂suppR、points(M)⊂complement⇒points(L)∩points(M)=∅。
  Projective spaceの直線は交わるかskewなのでL,Mはskew。A内部もD内部も
  pairwise skew。よって **V=A∪D** は50本のpairwise skew lines、
  被覆点数50×8=400（重複なし）で全点を覆う⇒**spread**。
  A∩R=∅（disjoint sides）かつA lineはD点を含めないのでA∩S0=∅、
  従って **V∩S0=D exactly**, |V∩S0|=50−a。V≠S0（a>0）。
  K3536（global spread classification）より全spreadはtracked1176のみで、
  異なる2 spreadsの交差line数は必ず**1または8**。ゆえに50−a∈{1,8}、
  **a∈{42,49}**。a=50ならD=∅、V=A spread would intersectS0 zero lines,
  tracked pair histに0なし⇒不可能。a=0 trivial empty。∎
  
  **(2) Converse: spread pair → trade**
  Tracked spreads U,V, D=U∩V size k∈{1,8}、R=U\D、A=V\D sizea=50−k。
  U,V各々はspreadなので各点を1回ずつ被覆。Dに含まれる点はU,V両方で同じ
  k本のD lineを共有し、それらの点上の寄与は等しい。残り点（D non-incident
  points数=400−8k=8a）ではRが各点1回、Aが各点1回被覆。よってR,Aは
  disjoint partial spreads sizea、support共通8a点、incidence hist
  `{0:8k,1:8a}`。k=8→a42 hist{0:64,1:336}、k=1→a49 hist{0:8,1:392}。
  従って **(U,V) ordered intersectionk pairs ↔ oriented restricted trades (R,A)**
  が全tracked pairから構成され、上記converseで全restricted tradeがここから来る。
  
  **(3) Root exhaustive tracked pair census（独立再現、2.2–2.8秒）**
  Tracked pack1176 SHA1a972…全ordered pairs走査。Pair intersection hist
  unordered `{1:176400,8:514500}` total690,900 K3536一致。
  - **a=42 (k=8)**：ordered spread pairs **1,029,000**（各U875 partners）。
    Constructed oriented `(R,A)` distinct **1,029,000**、unordered trade
    `{R,A}` distinct **514,500**、distinct42-line trade side masks **411,600**。
    Ordered→unorderedの重複・別spread pair間のtrade重複なしをset cardinality
    で全数確認。各Uの875 partnersをD=U∩Vでgroupすると**350 distinct D8**、
    class size hist **`{2:175,3:175}`**（fixedDのspread全体ではS0自身を足し
    class size3が175、4が175）。
  - **a=49 (k=1)**：ordered pairs **352,800**（各U300 partners）。
    Distinct oriented trades **352,800**、unordered **176,400**、
    distinct49-line sides **58,800**。各Uの300 partnersは50 shared singleton
    linesに6ずつグループ（class size6が50個）。All counts root
    `root_exchange_census.json`に保存。
  
  **(4) Explicit a49 example・common.verify**
  U=tracked spread index0、V=index25、shared line ℓ=0。R=U\{0}49 lines：
  `[57,65,73,81,89,97,105,107,115,123,131,139,147,148,157,165,173,181,189,190,198,207,215,223,231,232,240,248,257,265,273,274,282,290,298,307,315,316,324,332,340,348,357,358,366,374,382,390,398]`
  A=V\{0}49 lines：
  `[58,66,74,82,90,98,99,108,116,124,132,140,141,149,158,166,174,182,183,191,199,208,216,224,225,233,241,249,258,266,267,275,283,291,299,308,309,317,325,333,341,349,351,359,367,375,383,391,399]`
  Tracked common.verify root再実行：a49,sizes[49,49],oktrue,distinct_each,
  disjoint,equal_incidence,incidence_hist`{0:8,1:392}`,partial_spreadtrue,
  n2=0,bipartite_edges392,component[49,49],indecomposabletrue。
  K3527の`7|a`はa49=7²も含み整合するが、同定理はL0,L∞∉Rの2軸選択を
  仮定するためa49（S0\R singleton）には直接適用不能だった。本classificationは
  R⊂S0任意・軸選択不要でa49を明示的に含む。
  
  **(5) Fixed-R(D0) all-solution enumeration・analytic familyの正体**
  Round31 canonical a42 instance R=T42 subset S0 index8、
  D0=S0\R=`[0,57,126,188,250,263,325,387]`。Tracked packでD0を含むspreadsは
  **[2,4,8,13]**（8=S0）。各V≠S0:
  - **V2→A=V2\S0 = c5 = HiGHS witness**
  - **V4→A=V4\S0 = c2 = CP-SAT canonical witness**
  - **V13→A=V13\S0 = c0 = analytic third**
  各A_c∪D0 tracked spread exact一致、common.verify valid。
  Corrected direct modelでy=T42固定（246 x BoolVars,6 class sums7,384 t,u rows）を
  **CP-SAT SearchForAllSolutions**：**status OPTIMAL, COMPLETE, exactly3 x
  solutions, 0 extras**（0.08秒solver wall, conflicts1, branches1852）。Seeds1..8
  全て同じ3 unordered sets。独立pure-Python exact-cover DFS（OR-Tools不使用、
  own F49 arithmetic）も246 vars→120 forcedzero→126 vars,384 rows→336
  exact-one rows, exhaustive194 nodesで同じ3 solutions・全384eq valid。
  固定D0 classの全tracked completions [2,4,13]と完全一致。一般Dでclass size
  m=2/3/6の各Rについても定理(1)(2)が全A solutionsをtracked spreads containingD
  とexact対応させる（fixedR D0はその明示全解列挙corroboration）。
  
  **(6) 帰結・trust base**
  Restricted S0-contained partial-spread equal-incidence nonempty tradeのvolumeは
  **exactly42または49のみ**、両方実在。Fixed base spreadS0では875 a42-oriented
  trades（D classes multiplicity{2:175,3:175}）、300 a49-oriented trades
  （shared-line classes50×6）。全体でa42 unordered514,500、a49 unordered176,400。
  K3527/K3530/K3534のa<42排除は本構造定理から直ちに従い、K3541 analytic familyは
  tracked spread exchangesの特別例であった。General trade minimum24 conditional
  computationalは別（a42/a49はrestricted partial-spread exchange family）。
  Trust base：K3536 tracked1176完全列挙・intersection{1,8}のcomputational global
  censusにconditionalするstructural theorem。個別witness existenceはtracked
  line lists/common.verifyでunconditional。Solver all-solutions/独立DFSは固定R
  corroboration。New2cover/Y0非存在、他spread orbits/general tradesは対象外。
  Tracked root `w37-spread-exchange-round32-20261227`、worker
  `w37-a42-classify-round32-20261227`341KB README/REPORT/results/scripts。
  Independent worker `a42-exchange32`もroot census全countsを再現：
  all875 a42 partners・all300 a49 partnersが直接incidence/pairwise skew/
  common.verify全ok、fixedS0 a42 distinct R350/A875、a49 distinct R50/A300。
  これらを用いたknown-orbit containment0・anchored residual UNSATはK3551参照。
  **Independent adversarial audit（audit-exchange33）: VALID、gap/counterexampleなし**。
  定理をline-by-line精査、clean-room geometryで全690,900 pairs独立再計算・
  constructed all1,381,800 exchanges直接validity確認、a49 common.verify再実行。
  Canonical fixedR=T42ではモデル/ヒストグラム仮定なしの**direct geometry
  exact cover**（336点support内の126候補isotropic lines）が150 DFS nodesで
  **exactly3 solutions**を返し、tracked V2,V4,V13の差と一致。Second engine
  direct point-line-incidence CP-SATも同3。Extra multiplicity classesも
  a42 m2→predicted tracked sides exactly2、a49 explicit R→exactly6、extras0。
  これらは一般定理を独立に補強。Packaging caveat：workerのtracked
  round32 scriptsは旧scratch深さを仮定し直接trackedから実行するとROOT解決に
  失敗するが、監査者がverbatim copyを正しい深さに置き再実行成功。Rootの
  `w37-spread-exchange-round32-20261227/root_exchange_census.py`は直接実行成功。
---

## 要約

Restricted S0-contained tradeを**完全分類**しました。任意の非空trade
（R⊂S0、|R|=|A|=a、A partial spread、disjoint equal incidence）に対し
D=S0\Rとすると、supportの補集合性からAの全lineはDの全lineとskew。
よって**V=A∪Dは50-line spread**、V∩S0=D。K3536の全spread分類により
tracked1176間の交差は1本か8本のみなので **50−a∈{1,8}、すなわちa∈{42,49}**。
逆にtracked spread pair U,Vの共通D（8本or1本）を除けば、R=U\D,A=V\Dが
それぞれa42/a49のrestricted tradeになります。全1176 pairをrootが独立全走査：
- **a=42**：oriented 1,029,000、unordered trades **514,500**、distinct sides411,600。
- **a=49**：oriented 352,800、unordered **176,400**、distinct sides58,800。
- FixedS0：a42は875 oriented（350 D8 classes, multiplicity `{2:175,3:175}`）、
  a49は300 oriented（50 shared lines×6）。

Explicit a49 witness（tracked spread index0,25からline0を除く49+49本）も
common.verify `ok:true, partial_spread:true, hist{0:8,1:392}`で検証。
Round31のanalytic family `c=0,2,5`はS0 index8とtracked spreads **V13,V4,V2**
のexchangeそのものでした。Fixed R(T42)ではCP-SAT全解列挙COMPLETE OPTIMALで
**exactly3**、独立pure-Python exact-cover DFSも同じ3解、0 extras。

したがってrestricted tradeは**volume42と49のみが存在**し、最小42は達成済み。
一般trade最小24やnon-S0/new2cover/Y0問題は不変です。Trust baseはK3536の
global spread census（computational）で、solverの下界証明には依存しません。
