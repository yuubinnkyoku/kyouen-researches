---
id: K3459
title: "固定Y0残差300自由line×100本の未seed tabu/SA/descent局所探索はE0解なし・観測最低energy E=16（6/400 tasks）。E16はloads{1:8,2:384,3:8}で8 load1点=Y0 line103・8 load3点=Y0 line117（または逆）に一致し、既知overlap2 free seed Zfreeの欠損support D=L103∪H117を共有するstrict local minima（best ΔE+10）。E24 27状態中2つはZfree+2本のliteral superset。SATではなく有界heuristic負"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- unseeded local search on Y0 residual reaches minimum energy16 but no E0 disjoint cover
- E16 states align with Y0 lines103 and117 deficit support
- residual tabu conductance landscape structured basin
relations:
- type: related
  target: K3427
  note: "固定Y0 disjoint2coverはSAT portfolio多数回UNKNOWNのまま。本項は別アルゴリズムの未seed局所探索でE0なし・床E16の構造を記録。存在/非存在の証明ではない"
- type: related
  target: K3446
  note: "全対称2cover既知orbitでY0と素な対称解なし。固定Y0解は必然非対称。本項は非対称解の一候補を局所探索で探したが未発見"
- type: related
  target: K3458
  note: "一般2cover random探索は既知orbitのみ。Y0残差に制限した本項では未seed局所探索すらE0に届かずstructured basin floorE16"
artifacts:
- path: research/experiments/w37-y0-local-round18-20261226/README.md
  role: source
  note: "固定Y0残差局所探索要約:Y0/300free/energy定義、tabu400 tasks minE16、SA min32、descent min64、E16構造"
- path: research/experiments/w37-y0-local-round18-20261226/REPORT.md
  role: source
  note: "詳細報告:energy identity, C/OpenMP tabu/SA/descent、selftest400k swaps、E16/E24分析、限界"
- path: research/experiments/w37-y0-local-round18-20261226/results_summary.json
  role: certificate
  note: "witness_found false; tabu400tasks hits0 minE16 hist;SA64 minE32;descent4096 minE64 mean98.75;best masks independent validation"
- path: research/experiments/w37-y0-local-round18-20261226/ls.c
  role: solver
  note: "Y0除外300自由lineから100本固定energy E=Σ(load−2)²をO(1)swap deltaでtabu/SA/descentするC/OpenMP実装"
- path: research/experiments/w37-y0-local-round18-20261226/analyze.py
  role: verifier
  note: "全best masks独立再検証:100distinct free lines,Y0非共有,loads/energy再計算,E16支持構造分析"
scope: "未seed heuristic局所探索の有界結果。E0 witnessなしはdisjoint2cover非存在の証明でなく、SAT/UNKNOWNや他アルゴリズムの未探索余地を残す。E16床は観測された局所basinで大域下限ではない。a<24trade・新2cover非存在も意味しない。"
evidence: |
  **(1) 残差問題とenergy**
  tracked Y0=100本のW(3,7)有効2cover。残る300自由直線を100本選ぶ。
  各点は自由6本のうちちょうど2本でcoveringされればZは有効2coverかつ
  Y0と素。残差load l_pに対し `E=Σ_p(l_p−2)²` はE=0 iff valid residual
  cover。各自由line8点、100本固定なので Eは全独立なload偏差の二乗和。

  **(2) C/OpenMP局所探索**
  worker y0-new18が固定size100-of-300 state、O(1) ΔE=2(8−deg[a]+deg[b]−adj)
  で全100×200 swap近傍を評価するtabu（tenure・aspiration付き）、SA、greedy descentを
  16threads未seed random初期状態から実行。selftest400,000 random swapsで
  loads/deg/energy全再計算一致、全best masksをPythonで独立再検証
  （100distinct free lines、Y0非共有、loads/energy一致）。
  - **Tabu:400 tasks、16 threads、合計約190秒wall**、accepted swaps
    25,847,104、task-CPU2599.2秒。**HIT0、E=0 state0**、観測最低 **E=16**
    （6 tasks）。best-E histogram:
    `16:6,24:27,26:3,32:18,34:4,36:8,38:3,40:53,42:22,44:38,46:50,48:69,
    50:34,52:29,54:10,56:5,58:7,60:5,62:5,64:3,66:1`。399/400 best masks distinct。
    tenure8–12・10–14でmin16、6–8で32、32–48で56。独立128×8s sweep2回も同じ
    min/distributionを再現。
  - **SA pilot**:64 tasks×5秒、T0=12→0.2、2cycles、0 hits、minE32、
    343,147,805 accepted swaps。
  - **Greedy descent**:4096 random restarts、single-swap local minima
    E=64..134、mean98.75、min64（random starts meanE523.91）。Tabuはこれらを
    脱出するが0には届かず。

  **(3) E16 structured basinの同定**
  **6つのE=16 best states全て**がloads `{1:8,2:384,3:8}`。8個のload1点は
  正確にtracked Y0 line **103** の点集合
  `L103=[14,85,140,188,236,284,332,380]`、8個のload3点はY0 line **117** の
  点集合 `H117=[16,86,143,200,208,265,322,372]`、またはその逆（4 normal・
  2 reversed）。`D=L103∪H117`はtracked overlap2 free seed
  `Zfree=M2(Y0)\Y0`のdeficit supportに一致。
  - 6状態全てがstrict single-swap local minima（best swap ΔE=+10）。
  - Zfreeとのoverlapは16,16,16,22,22,50と小〜中で、ZfreeへのHamming近傍では
    なく欠損supportを共有する別basin。
  - 全27個のE=24 best statesはloads `{1:12,2:376,3:12}`。うち2つ
    （main_tabu_8_12 task53、main_tabu_10_14 task38）はZfreeと98本重なり、
    literal `Zfree+2本`のsupersetでE24。tracked best-superset L1=24と整合。
  - 解釈（仮説）: 未seed残差tabuはY0の2本のskew lines103/117に沿う
    structured low-energy basinへ強く引かれ、観測floor E16。trackedの
    no-repair≤40 editsと整合的。ただし大域下限・非存在証明ではない。
  - 本round18はSAT再実行なし。固定Y0 disjoint解は未取得・未決のまま。
---

## 要約

固定Y0と素な100自由直線の残差問題を、SATではなくC/OpenMP未seed局所探索で
攻めました。tabu400 tasks（16threads約190秒、25.85M swaps）で**E0解0・
最低E=16**、SA min32、greedy descent min64。観測E16の6状態は全て
`{1:8,2:384,3:8}`で、load1点がY0 line103・load3点がY0 line117（または逆）に
正確に一致し、既知overlap2 seedの欠損supportを共有するstrict local minima
でした。E24 27状態中2つはZfree+2本のliteral superset。残差landscapeには
Y0の2直線に沿うstructured low-energy basinがあることを示しますが、
disjoint cover非存在の証明ではなく、固定Y0は未解決です。
