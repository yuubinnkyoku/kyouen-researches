---
id: K3427
title: "Round14 有限全数負: 282,813大trade×1621pool適用916,879,746検査は565,626=全trade端点往復のみで外部0。非対称m4を含む全78,500,601 pairのtriple parityはeligible488全件LP/CP-SAT/2SATでC不存在→2cover0。非pseudo対角対称群のorder3/6不変2coverはCP-SAT INFEASIBLE、位数2 RはUNKNOWN。固定Y0残差exact2of6 SATは300vars10400節を10分でモデルなしUNKNOWN"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all282813 large m2 difference trades apply trivially only to their two endpoints in pool1621
- triple parity construction from asymmetric m4 covers has zero solutions among78500601 pairs
- no order3 or order6 diagonal-symplectic invariant2cover; reflection order2 open
- fixed-Y0 disjoint2cover SAT exact2of6 remains UNKNOWN after10min no model
relations:
- type: depends_on
  target: K3420
  note: "round13の全pair差trade282,813を全1621 poolへ適用。各tradeがpool内で適用可能なのは両端点だけと全数確認し、二親hybrid不能の構造を交換操作側から補強"
- type: related
  target: K3408
  note: "trivial-stabilizer非対称m4 covers1962個を用いたtriple parity Boolean構成を全数検査。asym同士28 eligible, asym×他460 eligibleいずれもC不存在。非対称m4から新2coverを作るこの経路は閉じた"
- type: related
  target: K3294
  note: "既知pseudo-involution2covers1428はB_pseudo不変。本項は他の対角symplectic元(order2 R,order3,order6)不変2coverを探索。order3/6はsolver上INFEASIBLE、order2 Rはtimeoutで未決。既知1428は9つの非自明対角元のどれに対しても不変でない"
- type: related
  target: K3425
  note: "既知差分spanが有理incidence kernel全体。本項trade適用は端点のみ、triple parityは非線形Boolean構成だが全滅。線形/Booleの自然経路が閉じたことは大域的非存在ではない"
- type: related
  target: K3426
  note: "同round14のrandom multistart/SAT外モデルは既知orbitのみ。本項はtrade適用・triple parity・他対称群・固定Y0 SATの負を別途まとめる"
artifacts:
- path: research/experiments/w37-m2-tradeapply-round14-20261226/README.md
  role: source
  note: "大trade適用の最終要約:282813 canonical trades×1621×2=916879746 directed tests、565626端点eventsのみ、外部0"
- path: research/experiments/w37-m2-tradeapply-round14-20261226/REPORT.md
  role: source
  note: "詳細報告: pool再検証、trade再生成bijection、C/OpenMP bitset、独立direct brute検証、遷移内訳、限界"
- path: research/experiments/w37-m2-tradeapply-round14-20261226/results_summary.json
  role: certificate
  note: "total_events565626, forward282813,reverse282813,outside0,E7 receive0,transitions A-A34410,A-B265608,B-A265608"
- path: research/experiments/w37-m2-tradeapply-round14-20261226/apply_run.log
  role: log
  note: "directed_checks916879746,16threads,forward/reverse hits各282813,wall0.638s"
- path: research/experiments/w37-m2-tradeapply-round14-20261226/direct_run.log
  role: log
  note: "独立direct400-bit bruteが同一565626-event集合を再現"
- path: research/experiments/w37-triple-parity-m4-round14-20261226/README.md
  role: source
  note: "最終要約: 非対称1962×自己1,923,741 pairs、非対称1962×他39,030=76,576,860 pairs、grand78,500,601、eligible28+460、positives0"
- path: research/experiments/w37-triple-parity-m4-round14-20261226/results/final_summary.json
  role: certificate
  note: "main28 eligible all gen2 trivial, CP-SAT28 INFEASIBLE+CaDiCaL153/Glucose42 UNSAT28+HiGHS LP infeasible28。cross460 eligible CP-SAT/SAT/LP all460 INFEASIBLE、positives0、独立r-vector再計算"
- path: research/experiments/w37-triple-parity-m4-round14-20261226/results/cpsat_solutions.jsonl
  role: log
  note: "28 asym-asym eligible pairsのCP-SAT全INFEASIBLE記録"
- path: research/experiments/w37-triple-parity-m4-round14-20261226/results/cross_cpsat.jsonl
  role: log
  note: "460 asym-other eligible pairs全INFEASIBLE、r_p/hex付き"
- path: research/experiments/w37-other-sym-round14-20261226/README.md
  role: source
  note: "他のsymplectic元不変2cover探索: 10 line-orbit partitions、order3/6 INFEASIBLE、order2 R UNKNOWN"
- path: research/experiments/w37-other-sym-round14-20261226/REPORT.md
  role: source
  note: "詳細:対角Sp要素36→18 projective→10 partitions、CP-SAT/LP/CNF、R Feasibility/SAT、既知1428対称性baseline"
- path: research/experiments/w37-other-sym-round14-20261226/diagonal_results.json
  role: certificate
  note: "identityと9非自明partitionのorbits/feasible status/defect incumbent。order3全4・order6全4がINFEASIBLE、R order2だけUNKNOWN"
- path: research/experiments/w37-other-sym-round14-20261226/R_status.json
  role: log
  note: "R=diag(1,-1,1,-1):232 orbits={1:64,2:168},point fixed16、10/45/120秒UNKNOWN0sol、defect incumbent62 bound0、SAT22712vars77772clauses interrupted結論なし"
- path: research/experiments/w37-m2-random-round14-20261226/root/sat_y0.log
  role: log
  note: "root固定Y0残差exact2of6:300vars10400clauses,Cadical195約10分モデルなしで停止。UNKNOWN bounded timeoutで非存在証明でない"
- path: research/experiments/w37-y0-sat-long-round15-20261226/summary_r15.json
  role: log
  note: "round15強化CNF20,800節・15cubes+7diversified計22workersを615秒稼働、全TIMEOUT_HARDCUT=UNKNOWN、SAT0/UNSAT0/witness0/proof0"
- path: research/experiments/w37-y0-sat-long-round15-20261226/REPORT.md
  role: source
  note: "固定Y0残差の点+平面CNF監査、cube分割、ポートフォリオ、hard cutoff記録と限界"
- path: research/experiments/w37-y0-sat-round16-20261226/final_summary.json
  role: log
  note: "round16 Stab(Y0) order16対称性破砕付きSAT portfolio: wall805s,10 running TIMEOUT/UNKNOWN,1 crash,14 not_started,SAT0/UNSAT0/witness0"
- path: research/experiments/w37-y0-sat-round16-20261226/REPORT.md
  role: source
  note: "Stab(Y0)16元の抽出・semiregular性、lex-min symmetry breaking監査、portfolio結果、fixed-Y0 UNKNOWNの限界"
- path: research/experiments/w37-y0-sat-round17-20261226/final_summary.json
  role: log
  note: "round17 16並列最終:15 plain p0 cubes+SB1本 all16 TIMEOUT/UNKNOWN,8未起動,SAT0/UNSAT0,hard deadline20:14:02"
scope: "round14の有限pool/all-pair/triple-parity全数負と他symmetry solver status。trade適用・triple parityは指定集合の全数。other-sym solver INFEASIBLEは独立DRAT証明未確認、R order2はUNKNOWN。固定Y0 SATは10分timeoutのみ。新/asymmetric2cover・固定Y0非存在の一般証明ではない。"
evidence: |
  **(1) 282,813大tradeのpool1621適用は全件端点往復のみ**
  round13 m2-walkが作ったA-A17,205対＋A-B265,608対の差trade282,813 canonical
  signed（sizes44..95、重複collapse0）を、explicit pool1621全coversへ両向きに適用。
  containment/disjoint bitset C/OpenMP16threadsで
  `282,813×1,621×2=916,879,746 directed tests`。
  ```
    forward hits P⊂C,N∩C=∅             282,813
    reverse hits N⊂C,P∩C=∅             282,813
    total events                          565,626 = 2×282,813
    events to another cover              0
    outside targets                       0
  ```
  各tradeはちょうどforward1件・reverse1件のみで、forward target=reverse source、
  reverse target=forward source。全282,813でこれが成立。遷移はA→A34,410、
  A→B265,608、B→A265,608。E7（Y0/root/tradeclosure）はsourceにもtargetにも
  一切ならない。独立direct400-bit brute（bitset索引なし）が同一565,626-event
  集合を再現。全eventのpredicate numpy再検査pass。pool1621全件再検証。
  したがって既知pool内でpairwise-difference tradeは端点以外のどこにも適用不能、
  新2cover・新profile・asym/walk-resistant候補0。新trade family一般の非存在ではない。

  **(2) 非対称m4 coverを用いたtriple parity Boolean構成の全数負**
  対象: trivial-stabilizer/非対称m4 covers1962 masks
  （round9 164＋gen2 1646＋new236136＋r10only82 16、全distinct・loads`{4:400}`）。
  任意m4 A,Bについて点pの共通直線数r_p=|A_p∩B_p|。r_p=0ならagreement E_p空で
  |C∩E_p|=r_p−1=−1不可能、r_p=4ならE_p=8全直線でm4 Cは4本しか選ばず
  r_p−1=3不可能。よってeligibility必要条件r_p∈{1,2,3}全400点。
  条件を満たせば、m4 Cで|C∩E_p|=r_p−1となるものを探し、`H=A△B△C`が
  load2の100直線2coverになる（incidence二重数え上げで|H|=100自動）。
  - **非対称同士** `C(1962,2)=1,923,741` pairsを完全screen。eligibleは
    **28 pairsのみ**（全てgen2_trivial1646内、r-count型
    {1:78,2:260,3:62}等）。28全件でCモデルが **CP-SAT INFEASIBLE≤0.006秒**。
    独立にCaDiCaL153・Glucose42 CNFも28/28 UNSAT、HiGHS LP緩和も28/28
    infeasible。よってasym-asym triple parity 2coverは0。
    他の1,923,713 pairsはr0/r4で不適格（r0のみ76,595、r4のみ75,614、
    両方1,771,504等）。
  - **非対称×他の明示m4** 1962×39,030=`76,576,860` pairsも全screen。eligibility
    **460 pairs**（非対称A206種・相手B220種、round9 44/gen2 368/new23648；
    B側known280/gen2164/r9 16）。460全件を
    **CP-SAT INFEASIBLE≤0.028秒、CaDiCaL153/Glucose42 460/460 UNSAT、
    HiGHS LP460/460 infeasible**。positives0、r-vector460独立再計算一致。
  - 合計 **78,500,601 pairs（少なくとも一方が非対称）を走査、eligible488、
    triple parity2cover 0**。明示非対称m4からこのBoolean triple写像で新2coverは
    得られない。有限の明示catalogに関する全数結果。

  **(3) 非pseudo symplectic元に不変な2cover探索**
  標準symplectic Jで対角Sp要素 D(a,b)=diag(a,b,a^-1,b^-1),a,b∈F7*を全36通り
  検証（M^T J M=J）。projectively18 distinct→line-orbit partitionsはidentity
  と9非自明（order4対角は-1非平方のため存在せず）。
  ```
    id proj_order  line orbits(size)              exact feasibility(CP-SAT8w)
    1   2         232 {1:64,2:168}                 UNKNOWN 0sols (10/45/120s)
    2   3         140 {1:10,3:130}                 INFEASIBLE 0.44s
    3   3         140 {1:10,3:130}                 INFEASIBLE 0.25s
    4   3         144 {1:16,3:128}                 INFEASIBLE 0.004s
    5   3         144 {1:16,3:128}                 INFEASIBLE 0.007s
    6   6          82 {1:4,2:3,3:20,6:55}           INFEASIBLE 0.021s
    7   6          82 {1:4,2:3,3:20,6:55}           INFEASIBLE 0.015s
    8   6          88 {1:16,3:16,6:56}             INFEASIBLE 0.002s
    9   6          88 {1:16,3:16,6:56}             INFEASIBLE 0.004s
  ```
  R=diag(1,-1,1,-1)はorder2、232 orbits=64固定+168対、point fixed16。
  16 threads? CP-SAT8 workersで10/45/120秒ともUNKNOWN0solution。L1 defectは
  10秒incumbent62・bound0で上界のみ（最適性未証明）。order3/4 partitionsの
  feasibility INFEASIBLEはCP-SAT報告で独立DRAT未確認。defect incumbentは
  valid coverでない。RのSAT totalizer22712vars77772clausesはwrap時中断、結論なし。
  baselineとしてknown1428復元全件はB_pseudo不変（B_pseudo:204 orbits=
  8固定+196対、fixed point0）で、**1428のいずれも9非自明対角元のどれにも
  不変でない**。order3/6 invariant2coverはsolver上0、order2 Rは未決。
  非対称元不変を許す一般2coverは別問題。

  **(4) 固定Y0残差SATは10分UNKNOWN**
  Y0 2coverを100 unit0で除外し、外側300直線から各点残り6本のうちちょうど2本を
  選ぶexact2of6 CNF（300vars、各点 at most2 C(6,3)=20節＋at least2 6節、
  合計10,400節）をCadical195で直接solve。約10分間モデルなしで停止。
  SAT modelなしは有界timeoutで、UNSAT/非存在の証明ではない。固定Y0未解決。
  **round15追記**: Y0を除く300vars・各点exact2of6に、400点行に加え400平面行
  （各planeの自由6本からexact2本）を加えた20,800節の強化CNFも構築・監査
  （Y0が各plane2本、自由6本）。15 complete cubes（点0の6自由直線から2本選ぶ
  全C(6,2)=15通り）＋7 diversified solvers（CaDiCaL195/300, Glucose42,
  MapleChrono等）計22実workerを615秒並列稼働。0 SAT・0 UNSAT・witness0・
  proof0、22/22 hard cutoff timeout（残14 configs未起動）。したがって有界
  UNKNOWNのまま。tracked `w37-y0-sat-long-round15-20261226/summary_r15.json`。
  **round16追記**: tracked GSp軌道ヒストグラムから `Stab_GSp(Y0)` の明示16元を
  抽出・監査（位数分布{1:1,2:9,4:2,8:4}、Y0を集合として保存）。点在400上
  25 orbits全てsize16のsemiregular作用で点stabilizerは自明、free-line orbitsは
  size16が16・size8が5・size4が1。任意解のG軌道16個から32bit lex-min代表を
  取るexact symmetry breaking（480aux vars/2820節）を監査し、full-instance
  SB付きarms＋plain cube計最大10同時実行を805秒（総CPU5,691秒）。結果
  **SAT0・UNSAT0・witness0・proof0**、10 running TIMEOUT=UNKNOWN、
  cad300 seeded1件は4.96秒でcrash(no result)、14 not started。固定Y0は
  依然bounded UNKNOWNで非存在証明ではない。tracked
  `w37-y0-sat-round16-20261226/final_summary.json`。
  **round17追記**: 16並列で全15 plain point+plane p0 cubes＋full-instance
  Stab(Y0)-SB1本を同時稼働（19:59:31開始の短いabort試行2回の後、最終は
  20:00:52開始・wall790秒→20:14:02 hard deadline）。**16/16 TIMEOUT=UNKNOWN**、
  8 queued SB arms未起動、SAT0/UNSAT0/witness0/proof0、crashなし。初回round17
  launcherはstatus telemetry atomic replace競合で234.88秒時に停止したが
  原因修正・全worker clean kill後に再実行し、最終は完走。固定Y0は依然
  bounded UNKNOWNで非存在証明でない。tracked
  `w37-y0-sat-round17-20261226/final_summary.json`。
---

## 要約

Round14のその他の有限全数負をまとめた。282,813個のm2差tradeを明示1621
2coversへ全適用すると565,626 events=全tradeの端点往復のみで外部目標0。
非対称m4 covers1962を含む全78,500,601 pairのtriple parity Boolean構成は
eligibility488（asym-asym28、asym-other460）全件でCがLP/CP-SAT/2SATにより
不成立で、新2cover0。他symplectic対角元不変2coverはorder3・order6の
8 partitionsがCP-SAT INFEASIBLE、位数2 reflection RはUNKNOWN・witnessなし。
固定Y0残差exact2of6 SATは10分UNKNOWN。新しい2cover・非対称2cover・固定Y0解は
未取得で、いずれも有限/bounded結果であり大域的非存在ではない。
