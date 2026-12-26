---
id: K3475
title: "固定Y0残差のGLS動的penalty/多親探索はE16 support basinを脱出し新E24 plateauを発見: 2937 distinct E24 masks（2910新、loads{1:12,2:376,3:12}、1662 ordered defect supports、1835はdefect全てD外）・GLS alone2008 distinct E24。但しE<16観測0・E0なし、E16は旧4 masksのみ・2-opt厳密+16、全探索・recombination/warm tabuも新floorなし。有界heuristic負"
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
scope: "有界heuristic局所探索。E0 witnessなし、観測最低E16。E24 plateauは観測された有限sampleで大域分類でない。SAT/CP-SAT/exact cover/DRATなし、固定Y0存在/非存在を証明しない。"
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
---

## 要約

固定Y0残差の局所探索をround19で強化しました。E16の4旧masksは変わらず
strict 2-opt minima（ΔE+16）。一方dynamic point penalty付きGLSは
D=L103∪H117 support basinを脱出し、**2937 distinct E24 masks**（2910新、
loads{1:12,2:376,3:12}、1662 ordered defect supports、1835 masksは欠損点が
全てD外）を訪問しました。Kicked ILS・recombination・warm tabuも試しましたが、
**E0なし・E<16は観測0**、観測最低Eは依然16。固定Y0 disjoint解は未取得で、
これは有界heuristic負であり非存在証明ではありません。
