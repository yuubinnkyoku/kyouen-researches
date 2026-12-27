---
id: K3475
title: "固定Y0残差のGLS動的penalty/多親探索はE16 support basinを脱出し新E24 plateauを発見: 2937 distinct E24 masks（2910新、loads{1:12,2:376,3:12}、1662 ordered defect supports、1835はdefect全てD外）・GLS alone2008 distinct E24。round21 exact CP-SAT局所再最適化はE16全4 masksでtouch k28（k≤68 neighborhoods含む）OPTIMAL16・E0 INFEASIBLE、E24 17 seeds touch OPTIMAL24、新E24 masks3個発見（≥2940観測）。E<16/E0は依然観測0、bounded/local-only"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- GLS on fixed-Y0 residual escapes D=L103 union H117 defect-support basin to new E24 plateau
- 2937 distinct residual E24 states validated, none below E16, no E0
relations:
- type: depends_on
  target: K3459
  note: "round18 tabu/SA/descentはE16観測min・D=L103∪H117 support同定。round19はそのbasinを脱出するGLS E24 plateauを発見したがE<16/E0なし。既知overlap2 seed近傍仮説を更新"
- type: related
  target: K3446
  note: "Y0-disjoint解は非対称でなければならない。round19局所探索もE0未到達で固定Y0は未解決。存在/非存在証明ではない"
- type: related
  target: K3458
  note: "一般2cover asymmetric-only random/SATは既知orbitのみ。固定Y0残差特化の本項はE16/E24 energy landscapeを記述するがdisjoint witnessなし"
artifacts:
- path: research/experiments/w37-y0-escape-round19-20261226/README.md
  role: source
  note: "round19 residual escape要約: noE0/E<16, E16 unchanged, GLS newE24 plateau, kicked/recombination/warmtabu結果"
- path: research/experiments/w37-y0-escape-round19-20261226/REPORT.md
  role: source
  note: "詳細報告: energy identity、engine审计、kopt2 2-swap、GLS plateau統計、recombination、限界"
- path: research/experiments/w37-y0-escape-round19-20261226/results_summary.json
  role: certificate
  note: "witness_found false,validated_E0 0,overall minE16; E24 2937 masks/1662 supports; recombination child count/minE etc"
- path: research/experiments/w37-y0-escape-round19-20261226/results.json
  role: data
  note: "per-run/TASK best詳細、E16/E24統計、新例低high点"
- path: research/experiments/w37-y0-escape-round19-20261226/escape.c
  role: solver
  note: "round18 ls.cから拡張したkicked/warm tabu/GLS動的point penalty engine"
- path: research/experiments/w37-y0-escape-round19-20261226/analyze.py
  role: verifier
  note: "全TASK best/VISIT masks独立再展開・Y0非共有・loads/E再計算、histogram集計"
- path: research/experiments/w37-y0-escape-round19-20261226/recombine.py
  role: solver
  note: "E16/E24/plateau parents240 children crossover + mutation/warm tabu"
- path: research/experiments/w37-y0-escape-round19-20261226/gls_main.tsv
  role: data
  note: "GLS main raw VISIT/TASK rows。2008 distinct E24 masks等の証拠"
- path: research/experiments/w37-y0-plateau-round21-20261227/results_summary.json
  role: certificate
  note: "round21 exact局所CP-SAT: E16 touch k28–68等OPTIMAL16、E0 INFEASIBLE4 seeds、E24 17 seeds OPTIMAL24、新E24 masks3・distinct≥2940、statuses/bounds/limits"
- path: research/experiments/w37-y0-plateau-round21-20261227/REPORT.md
  role: source
  note: "詳細: tangent linearization energy exact、fixedF/exchange neighborhoods、全46 valid rows、OPTIMAL/FEASIBLE/INFEASIBLE/UNKNOWN内訳、限界"
- path: research/experiments/w37-y0-plateau-round21-20261227/cpsat_local.py
  role: solver
  note: "E16/E24 fixedF/exchange局所再最適化CP-SAT、独立hex再計算検証"
- path: research/experiments/w37-y0-global-round23-20261227/REPORT.md
  role: source
  note: "round23 full global CP-SAT: compact chord model w16/seed1/1200秒 FEASIBLE E16(I408,Q8),bound I400/Q0/E0不変、no global proof、LP relaxation I400 attained x=1/3 integrality gap、audit"
- path: research/experiments/w37-y0-global-round23-20261227/main_compact_w16_seed1.json
  role: certificate
  note: "main global run status FEASIBLE, raw_objective408, raw_best_bound400→E lower0, E16/hex same hint, independent audit true, 1200.561秒"
- path: research/experiments/w37-y0-global-round23-20261227/results_summary.json
  role: data
  note: "LP probes全variant、worker stats38.0M branches/3.89M conflicts、bottom_line/honest_limits"
- path: research/experiments/w37-y0-global-round23-20261227/solve_full.py
  role: solver
  note: "300 free line Bool choose100全問題、loads/L_p, exact squared objective; hints from tracked E16/E24"
- path: research/experiments/w37-y0-global-round23-20261227/audit.txt
  role: log
  note: "独立geometry/hints/result hex roundtrip/E再計算audit"
- path: research/experiments/w37-y0-cover-round24-20261227/REPORT.md
  role: source
  note: "round24 independent exact Algorithm-X capacity2 cover C++ bounded portfolio:14 processes×99s、58,281,984 nodes/24,183,663 deadends/117,365,001 propagation failures/167 restarts/best depth40 of100、foundfalse・no proof"
- path: research/experiments/w37-y0-cover-round24-20261227/results_summary.json
  role: data
  note: "per-heuristic/restart busc counts, GF2/modp ranks225 nullity75, known masks全件Y0 overlap5..51でdisjoint0、validator controls"
- path: research/experiments/w37-y0-cover-round24-20261227/solve_cover.cpp
  role: solver
  note: "custom C++ generalized Algorithm-X capacity2: need/avail propagation、点need-subset branching、7heuristics×random restarts"
- path: research/experiments/w37-y0-cover-round24-20261227/REPORT.md
  role: source
  note: "round24 bounded search詳細、GF2/modp probe、表中 depths、limits。No E0 witness/no proof"
- path: research/experiments/w37-y0-orbital-round26-20261227/validation_python.json
  role: certificate
  note: "round26 orbital branching solver synthetic sympy/permutation group validation:12 instances brute solutions/orbits vs orbital leaves/orbits一致、E16 trace、C++ sat/unsat controls"
- path: research/experiments/w37-y0-orbital-round26-20261227/results_summary.json
  role: certificate
  note: "final18 runs: total nodes422,805,504 (orbital85+point422,805,401), maxdepth50, found0, status TIMEOUT18, validation Python12 synthetic+C++sat/unsat+E16 trace, invariant violations0"
- path: research/experiments/w37-y0-orbital-round26-20261227/orbital_cover.cpp
  role: solver
  note: "H=D16 orbital branching C++ exact cover: stabilizer-aware orbit branching + need/avail propagation、check invariant/validation modes"
- path: research/experiments/w37-y0-orbital-round26-20261227/runs/p1_m6_o0_c48_p1_s808.json
  role: log
  note: "round26 10-process360s portfolio代表（最大depth50）: nodes29,113,344, deadends11,052,969, prop failures39,670,919, foundfalse TIMEOUT。全runs JSON同dir"
- path: research/experiments/w37-y0-orbital-round26-20261227/run_portfolio.ps1
  role: log
  note: "orbital runs portfolio（p1 10×360秒、p2 8×240秒）。詳細はresults_summary/REPORT"
- path: research/experiments/w37-y0-highs-round27-20261227/results_summary.json
  role: certificate
  note: "round27 direct HiGHS MILP:11 direct production runs(all status1 time limit no incumbent)+smoke、elastic auxiliary fun62 near-solution101 lines loads{1:27,2:338,3:35} notE0。totals/E0witnessfalse/infeasibilityfalse"
- path: research/experiments/w37-y0-highs-round27-20261227/REPORT.md
  role: source
  note: "model300binary×400eq exact2、rank225/null75、LP fractional222、raw nodes/bounds、timeout not proof、elastic caveat、validation"
- path: research/experiments/w37-y0-highs-round27-20261227/cover_milp.py
  role: solver
  note: "scipy.optimize.milp HiGHS1.12.0 sparse400×300 CSC2400nnz、zero/ones/weights1 objectives、logs/runs raw、elastic別script"
scope: "round19有界heuristic＋round21限定近傍exact CP-SAT＋round23 full global CP-SAT1200秒＋round24 capacity2 exact cover branching＋round26 H=D16 orbital branching bounded portfolio＋round27 direct HiGHS MILP bounded portfolio。E0 witnessなし、観測最低E16。Round23 global run FEASIBLE E16・dual bound自明I400/Q0/E0止まり、round24/26/27はtime-truncated非網羅・UNSAT証明なし。LP relaxation minI400(Q0) attained x=1/3でintegrality gap。HiGHS LPもfractional vertex222、elastic fun62はnear-solutionでE0 witnessでない。E24 plateauは有限sample。固定Y0存在/非存在は未決。"
evidence: |
  **(1) 独立監査**
  Worker y0-escape19がtracked round18 `ls.c`/raw TSVs/geometryから再出発。
  全536 audited TASK best rowsと3409 distinct VISIT masks（高E task best含め
  3424 masks）をtracked frame_dataから独立再展開し、全件100 distinct free lines・
  Y0非共有・再計算E一致。kopt2 scan除外accepted moves **10,832,124**、
  合計wall約140秒（16threads、runs wall sum1835秒等価）。**HIT rows0、
  E=0 mask0、E<16観測0**。Overall observed minimum E=16。

  **(2) E16 basinは不変**
  Round18 raw TSVのE16 rows6は重複を除くとdistinct4 masks。Round19の
  E16 task-best/VISITは全てこの旧4 masksのexact copyで新support0。
  loads全て `{1:8,2:384,3:8}`、3 forward (low=L103,high=H117)・1 reverse。
  `kopt2` exhaustive best 2-swap scan: E16はstrict 2-opt local minima、
  best 2-swap ΔE=**+16**（改善2-swap0）。Round18/19局所単swap/2-swapでは
  D=L103∪H117 supportから出られない。

  **(3) GLSが新E24 plateauへ脱出**
  Dynamic point penalties λ=1 GLS（breaks D basin）:
  - GLS main/smoke 2008 distinct E24 masks（1981新 beyond round18の27）、
    このうち **1253 masksは24 defect points全てがD外**。
  - Overall（task best/VISIT GLS等） **2937 distinct E24 masks**（round18
    best27は全て含む、2910新）。全件loads `{1:12,2:376,3:12}`。
  - **1662 distinct ordered defect supports**（E24のload1点12個・load3点12個のordered pair）。
    **1835 masks**は全defect pointsがD外。
  - 新例（GLS main task0 iteration1 VISIT）:
    hex `8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250`
    low points `[2,57,65,73,89,105,351,353,354,355,356,357]`
    high points `[47,78,79,80,82,83,84,129,168,249,281,320]`
    両方Dとdisjoint。D欠損supportを共有しない新basin。
  - E24は2-swap plateau local minima（best ΔE=0、zero-delta moves）。
    E16は上記の通り+16 minima。E24 plateauはE16より高い別basin。

  **(4) Kicked ILS / recombination / warm tabuもE<16に届かず**
  - Mild kicks6–18:96 tasks×5秒、4.80M swaps。94 tasksはE24のみ、
    2 tasks旧E16へ戻った、segment min<16なし。
  - Strong kicks20–50:64 tasks×4秒、2.48M swaps。全task/segment min E24、
    E16/E<24出現0。
  - Recombination: E16×E16 64、E16×E24 64、E24×E24 112 =240 children。
    minE16、E<16 child0。child E hist E16:12,E24:18等。
  - Warm tabu children 1.79M swaps: E>24の210 childrenを改善、finals
    E16 95 rows（旧4 masksのみ）・E24 130 rows（127 distinct）・
    15 rows E32–58残。E<16/E0なし。
  - GLS/random fixed weightsはstarting Eより改善せず。kopt2は36 low seeds＋
    512 sampled GLS E24 masksで改善2-swap0。2-opt exhaustiveは全2937 plateau
    masksでなくsample。

  **(5) 解釈・限界**
  Round18の「未seed tabuはD support basinに強く吸引」という見方に対し、
  GLS動的penaltyはDを避け多数の新E24 defect supportsを訪れることを示した。
  しかし観測可能なenergy floorは依然E16で、E16へ戻る経路とE24 plateauは
  あるがE0/E<16は一度も観測されず、固定Y0 disjoint解は未取得。
  Bounded stochastic heuristicであり大域下限・非存在証明ではない。SAT/CP-SAT/
  exact cover/DRATはround19実行していない。固定Y0は未解決のまま。
  **(6) round21追記: 限定近傍のexact CP-SAT再最適化**
  OR-Tools CP-SAT9.15.6755、energy exact linearization load∈0..6で
  Σep=(load−2)² exact。fixedF=seed SからF本外し、残りを固定し候補C全体から
  |F|本選び直す近傍。exchange=selectedからt本除きunselectedからt本追加する
  full t-swap ball。全戻りhex独立decode・E再計算一致。valid46 rows:
  OPTIMAL31・FEASIBLE5・INFEASIBLE5・UNKNOWN5、solver wall合計1210.2秒、
  max70.655秒、E0 hit0、minE16。
  - **E16全4 distinct masks**: touch F（k=28、defect点に触れるselected lines）
    で各々 **OPTIMAL objective=bound=16**（元seedを返す）。同じ近傍で
    **E=0 decision INFEASIBLE4/4**（0.23–0.41秒）、E≤14 decision INFEASIBLE
    （1.87秒）。
  - E16:0 wider fixedF touch+extras n=2,4,8,16,24,32,40（k=30..68、最大でも
    32 lines固定）全て **OPTIMAL16/bound16**。n=48,56,64,72（k=76..100）は
    FEASIBLE incumbent16、dual bounds10,0,0,0で28秒以内に未証明。
    **k=100は全問題**でOPTIMALではない。exchange full ball k=3,6,10
    OPTIMAL16/16、k=8はFEASIBLE16/bound4でinconclusive。
  - **E24 17 seeds**（round19 D外例1＋round18系8＋GLS outside-D8）で
    touch fixedF k=29..43: **17/17 OPTIMAL24/bound24**、近傍内E<24なし。
    E24 exchange k=3..6でE≤22 decision 4 rows UNKNOWN70秒、改善未発見。
  - **副産物**: exact再最適化が14 alternate E24 masksを返し、そのうち
    **3 masksはround19 2937 censusに無い新観測**（0-delta 1-line swap2・
    2-line swap1）。再計算E24・hist{1:12,2:376,3:12}。
    例 `0c248886013009129015009404d260824040b2019402908608248c201282218129202403422b014108a0900e430131040a04`。
    よって観測E24 distinct **≥2940**（大域分類でなく観測下界）。
  - Rank probe: full/free incidence rank225 over GF(2)・mod6 primes、
    kernel dims175/75。単純linear uniquenessではE0を排除できず未決。
  - 従ってround21はE16 valley局所最適性をexactに強め、E24 plateauに新しい
    観測点を加えたが **E<16/E0は依然0、global非存在は未証明**。
    tracked `w37-y0-plateau-round21-20261227`0.3MB raw/results/report。
  **(7) round23追記: full global CP-SAT1200秒でもE16/自明boundのまま**
  固定F/exchange近傍ではなく、自由300直線全てのBool x_l、Σx=100、
  load_p=Σ through x_l∈0..6、I=Σ C(load_p,2)、E=2(I−400)=Σ(load−2)²
  を直接最小化するfull global compact chord modelをOR-Tools CP-SAT w16 seed1、
  E16:0 hint、max_time1200秒で実行。
  - **status FEASIBLE（time limit、gap未閉）**、objective I=408,Q=8,E=16。
    Hexは供給E16:0 hintとbyte-identical、独立audit loads{1:8,2:384,3:8}・
    100 distinct free lines・roundtrip PASS。新E16 maskではない。
  - **raw best bound 400.0** ⇒ I≥400,Q≥0,E≥0の自明Cauchy boundのみ。
    1.43秒以降bound/incumbent改善なし。branches約38.0M、conflicts約3.89Mを
    workers合計で消費したが1200.561秒でOPTIMAL証明に至らず。
  - よってE0/E<16/new E16改善なし、**global E<16不存在は依然未証明**。
    FixedF局所exact結果(K round21)とは別に、full problemは未解決。
  - LP relaxation probes: root LP min I=400(Q=0)、uniform x_l=1/3が達成。
    chord+pair AND補強やQ≥0cutでもmin I=400。整数最適16との全体ギャップは
    integrality gapで、LP Farkas/relaxationではE0を排除できない。
  - Pilots compact+element w16/8秒 UNKNOWN、combined w16/8秒 UNKNOWN（setupのみ、
    証拠に不使用）。追加long runなし。
  - tracked `w37-y0-global-round23-20261227`0.15MB REPORT/README/results/
    solve_full.py/audit/logs。
  **(8) round24追記: independent capacity-2 exact cover branchingもwitnessなし**
  Worker y0-cover24がOR-Tools/CP-SATとは別のcustom C++ generalized Algorithm-X
  capacity2 solverを実装。各line free/selected/forbidden、各point need/avail
  propagation（need>avail fail、need0→free forbid、0<need=avail→force all）、
  positive-need pointでneed-subset of free lines branch（need1 k children,
  need2 C(k,2)≤15）、7 heuristics×randomized restarts。
  14 processes×99秒wall（1,386 CPU-s）のbounded portfolio:
  ```
    nodes                 58,281,984
    deadends              24,183,663
    propagation failures  117,365,001
    branch attempts       175,654,336
    restarts              167
    max selected depth    40 /100 lines
    found                  false (all14)
  ```
  Per-heuristic best depths h0 38,h1 39,h2 40,h3 34,h4 38,h5 39,h6 39。
  Time-truncated restartsで非網羅・UNSAT証明でなく、E0 witnessなし。
  GF2 incidence free300×400 rank225/nullity75、p=2,3,5,7,11,13,1009でも
  rank225でmodular contradictionなし。Tracked known10080全件loads2だが
  Y0 overlap5..51、disjoint/insidefree0（既知orbitからはE0 witness得られず）。
  Validator positive controls（Y0/known valid）、negative control E652 PASS。
  tracked `w37-y0-cover-round24-20261227`0.09MB REPORT/README/results/table/
  source/logs/validate。E0は依然open。
  **(9) round26追記: H=D16 orbital branching C++もboundedでwitnessなし**
  Round25 stabilizer H/22 free orbitsを用い、stabilizer-aware orbital branchingと
  capacity2 need/avail propagationを組み合わせた独立C++ `orbital_cover.cpp`を実装。
  Synthetic小instance群（sympy group/permutationと独立brute照合、12 instances）で
  orbital leaves/orbitsとbrute solutions/orbits一致、C++ SAT/UNSAT controls合格、
  実geometry invariants/validate Python検査PASS。E16 H-orbit2つsize4も
  symbolic traceで正しく扱うことを確認。
  最終portfolio **18 runs**（p1 10×360秒＋p2 8×240秒、合計5,520 CPU-run-s、
  評価mode/order/cap/minG/pointmode多様）:
  ```
    total nodes                  422,805,504 (orbital_nodes85 + point_nodes422,805,401)
    max selected depth           50 /100 lines
    found                        false (all18 TIMEOUT)
  ```
  P1 best depths 38,35,38,40,38,39,39,49,38,50、p2 best45。
  Orbital branching nodesはわずか85（G=16:82,G=2:3）。Free300中256 linesが
  size16 orbitsで、代表1本選ぶとstabilizerが小さくなり通常exact coverに戻るため
  削減効果は限定的。Soundness: H-equivariant propagation、G exact setwise
  stabilizer、各G-orbitのcompletionはA(forbid O)かB(select rep r, G←Stab_G(r))
  のtranslateを持つ帰納法で全H-orbitを被覆、feasible Zを除外しない。
  Synthetic12 instancesでorbital leaves/orbitsとbrute solutions/orbits完全一致、
  parameterized C++ SAT instance18 leaves/8 orbits=brute36/8、UNSAT instance
  EXHAUSTED_UNSAT。Real E16 traceは8 masks=2 orbits size4を両方被覆。
  Orbital branchingはlex-leaderでなく、E16 lex-min repが直接leafになるとは
  主張しない（orbitsのみ被覆）。
  Prior round24 capacity2 bounded58.28M nodesから約7.25倍nodesを探索したがE0なし。
  Time-truncated非網羅でUNSAT証明でなく、固定Y0は依然open。
  tracked `w37-y0-orbital-round26-20261227`0.45MB source/runs/logs/validation。
  **(10) round27追記: direct HiGHS MILP（300 binaries×400 exact-2 equalities）bounded、no incumbent**
  SciPy1.18.0埋込HiGHS1.12.0(githash4f96ee8)をCP-SAT/custom branchとは別engineとして適用。
  Residualを300 binary x_l（free lines）・400等式 Σ_{l∋p}x_l=2で直接表現。
  Sparse400×300 CSC nnz2400（row degree6,col degree8）、sum x=100 implied、
  rank_R(A)=225/nullity75。LP relaxationはHiGHSがx_min0/x_max1・
  222 fractional variablesのfractional vertexを返す（mean1/3,sum100、一意でない）。
  Direct MILP **11 production runs**（zero objective5:600/480/480/420/420秒、
  ones3:540/480/480秒、weights1 3:540/480/420秒、合計time-limit budget
  5,400秒）＋10秒smoke、全件SciPy status1=time limit・incumbentなし
  （x=None,fun=None）。Zero主目的の600秒runはraw HiGHS nodes43,907、
  `Primal bound inf, Dual bound0, Gap inf, Solution status -`。ones dual≈100、
  weights1 final dual4229–4249。Presolve削減なし、symmetry detection2 generators。
  Timeoutはinfeasibility proofでなく、固定Y0依然open。
  - Optional auxiliary elastic L1-slack variant（slacks s±≥0で等式緩和、元の
    feasibility modelと異なる）: elastic_420s status1 time limit、fun=62.
    0、nodes10,592、gap1.0、dual0。Raw_x独立検証はbinary・chosen101 lines、
    loads hist{1:27,2:338,3:35}、Y0とdisjoint、E=62、**valid_E0_2cover=false**。
    Near-solutionのみで2cover/E0 witnessでない。
  - Tracked `w37-y0-highs-round27-20261227`0.40MB README/REPORT/table/
    results_summary/raw runs13/logs/scripts/validation。
---

## 要約

固定Y0残差の局所探索をround19で強化しました。E16の4旧masksは変わらず
strict 2-opt minima（ΔE+16）。一方dynamic point penalty付きGLSは
D=L103∪H117 support basinを脱出し、**2937 distinct E24 masks**（2910新、
loads{1:12,2:376,3:12}、1662 ordered defect supports、1835 masksは欠損点が
全てD外）を訪問しました。Kicked ILS・recombination・warm tabuも試しましたが、
**E0なし・E<16は観測0**、観測最低Eは依然16。固定Y0 disjoint解は未取得で、
これは有界heuristic負であり非存在証明ではありません。Round21のexact CP-SATは
E16全4 masksのtouch近傍（k28、拡張k≤68の多く）でE=16が局所最適・E0/≤14
infeasible、E24 17 seeds touch近傍で24が最適と証明し、新E24 masks3個を追加
（観測≥2940）。ただしfull problem k100や広いexchangeは未証明・UNKNOWNで、
大域的なE<16/E0非存在は依然未解決です。
Round23はfull global問題を1200秒w16で直接最適化しましたが、返ったのは既知E16
（I408,Q8）と自明dual bound I400/Q0/E0のみで、38M branches・3.89M conflictsを
使ってもbound改善なし。LP緩和はminI400（x=1/3）で整数最適16とのintegrality gap。
したがってE0/E<16非存在は依然未証明、固定Y0はopenです。Round24では独立な
capacity2 exact-cover C++分岐探索を14プロセス×99秒で走らせ、58.28M nodes・
24.18M deadends・117.37M propagation failuresを探索しましたが、best depth40/100・
found0。Round26はH=D16 orbital branching C++で最終18runs（5,520 CPU-run-s）、
total422,805,504 nodes、max depth50/100まで探索しましたがfound0。
Orbital nodesは85のみで対称削減は限定的。Round27は別engineのdirect HiGHS MILP
300 binaries×400等式を11 production runs（budget5,400秒）走らせましたが、
全件time limit・incumbentなし。Elastic slack variantのfun62はloads{1:27,2:338,3:35}
のnear-solutionでE0 witnessではありません。いずれもtime-truncated非網羅で
UNSAT証明でなく、E0 witnessは依然ありません。
