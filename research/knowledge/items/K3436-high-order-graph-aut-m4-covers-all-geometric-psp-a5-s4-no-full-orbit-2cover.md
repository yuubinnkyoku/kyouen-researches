---
id: K3436
title: "高次graph Autを持つ明示m4 covers22個（|Aut|=60 A5が10個・|Aut|=24 S4が12個）の全抽象自己同型888要素がF7射影symplectic行列で実現されPGSp(4,7)内に閉じる（exotic0、Stab=Aut_graph）。全H-orbit不変2coverは22個とも0、最小L1 defect80が最適。A5は全2^14 orbit部分集合を独立bruteでも0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all high-order graph automorphisms of explicit m4 covers are geometric A5/S4
- 888 of 888 Aut(m4) elements realized in PSp(4,7)
- no A5-invariant or S4-invariant 2-cover on W(3,7)
relations:
- type: related
  target: K3408
  note: "明示非対称m4 cover census1962個の周辺で見つかった高次のgraph Aut対称m4 coversを幾何実現。非対称certified coversとは別の対称m4 exoticsで、既知3 profilesの2coverではない"
- type: related
  target: K3435
  note: "A5は位数5元、S4は位数3元を含み、K3435の位数5/3不変2cover不存在と独立に整合。H-orbit full不変2cover0はorbit incidence CP-SATとbruteでも確認"
- type: related
  target: K3431
  note: "非pseudo対称類の2cover不存在の別証拠。A5/S4は非可換幾何群だが、その不変2coverはなく、新2coverは非対称側に残る"
- type: related
  target: K3416
  note: "既知m4は全てunsplit。高次対称m4 C自身も200直線でsplitされず、H-orbit不変2coverも全数0。2coverとm4対称性の対応を明示"
artifacts:
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/README.md
  role: source
  note: "幾何実現・H不変2cover負の要約:22 masks=10 A5+12 S4、888/888 elements geometric、orbit数/defect80"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/REPORT.md
  role: source
  note: "詳細:対象mask idx、Aut再計算、matrix reconstruction、λ∈{1,2,4}検証、orbit2cover法、brute独立監査、限界"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/results/summary.json
  role: certificate
  note: "scope22 masks11 pairs, geometric_realization total888/PSp888/exotic0, by_group A5/S4, H_invariant_2covers counts0/min defect80"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/results/generators_and_groups.json
  role: certificate
  note: "22 covers各のnormalized generator matricesと群データ。全888要素はwork/high_order_geometry*.json"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/results/high_order_summary.tsv
  role: data
  note: "mask/group/orbit/solve行の表"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/high_order_geometry.json
  role: certificate
  note: "r10only82高次20 masksの全抽象Aut要素・射影行列・λ・400点作用一致の完全記録（2.6MB）"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/high_order_geometry_new236.json
  role: certificate
  note: "r11new236 idx42,193のS4対称m4 cover2個の行列記録"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/orbit_2cover_results.json
  role: certificate
  note: "22行のorbit sizes/cover_orbits/CP-SAT 2cover0/min L1 defect80 OPTIMAL/全realised true"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/orbit_2cover.py
  role: solver
  note: "Hのall400 line orbitsと不変2cover exact feasibility/min defect CP-SAT、A5 brute監査"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/analyze_high.py
  role: verifier
  note: "Aut full再計算と888要素のPGL行列再構成・symplectic similitude検証"
- path: research/experiments/w37-m4-aut-geometry-round16-20261226/orbit.log
  role: log
  note: "orbit2cover実行ログ・class別集計"
scope: "tracked明示m4 coversのうちgraph |Aut|>=12の22個に関する有限計算。全H-orbit和である不変2coverのみ排除し、部分群不変・任意2cover・非対称2coverは対象外。m4 C自身のsplit可否は既存unsplit証明K3409等に別途依存。DRAT証明なしのCP-SAT status（A5はbrute独立）。"
evidence: |
  **(1) 対象と群**
  高次の抽象line/incidence graph Autを持つ明示m4 coversを全数再計算:
  - r10only82から|Aut|>=12の20 masks（order60 10個、order24 10個）
  - r11new236からorder24の2 masks idx42,193を追加
  合計 **22 masks=11 complement pairs**、全件exact m4（200直線・全点load4）。
  Cの選択線集合は各Hのorbit和。全抽象AutをPython line graph/coloured bipartite
  graph両方で再計算しtracked C censusと件数・complete・探索node一致。
  - **order60: 10 masks /5 pairs、H≅A5**、element order hist `{1:1,2:15,3:20,5:24}`。
    masks r10only82 idx `7,12,15,19,22,59,62,66,69,74`。
  - **order24: 12 masks /6 pairs、H≅S4**、orders `{1:1,2:9,3:8,4:6}`。
    masks r10only82 idx `21,26,29,32,38,43,49,52,55,60`＋r11new236 idx`42,193`。

  **(2) 888/888要素が幾何実現**
  各抽象自己同型の400点への作用から射影行列を再構成し全400点で一致確認。
  - **全888要素**（10×60＋12×24）がPGL(4,7)のF7射影行列として実在。
  - 正規化行列は各要素で一意、全888が `M^T J M=λJ`、λ∈{1,2,4}=平方のみ。
    よって全要素はscalar倍でPSp(4,7)に入り、自動的にPGSp/GSp(4,7)。
    exotic/non-geometric要素 **0**。
  - よってこれら22 coversで `Stab_PGSp(C)=Aut_graph(C)=H` が厳密一致。
    生成元正規化行列は`results/generators_and_groups.json`、全888行列は
    `work/high_order_geometry*.json`。
  - 例: r10only82 idx7(A5) generators M1=diag(1,4,1,2)(λ1,order3),
    M2=[[1,4,1,1],[3,6,1,2],[1,3,6,4],[3,4,3,1]](λ4,order2)。
    これらは高次graph Autが単なる抽象偶然でなく本物のsymplectic collineation。

  **(3) H全orbit不変2coverは22個すべて0、min defect80**
  400直線上でHのorbit partitionを計算:
  ```
    H    masks  line orbits  orbit sizes                              Cが占めるorbit数
    A5    10       14        {5:2,20:6,30:3,60:3}                     7
    S4    12       25        {2:1,6:1,8:7,12:4,24:12}                 12 or13
  ```
  各orbit変数y_o∈{0,1}、全400点pで `Σ_o cnt[o,p] y_o=2` のCP-SAT:
  **22/22 INFEASIBLE/exhausted、solution0**。A5≤0.019秒、S4≤0.081秒。
  最小L1 defect `Σ_p |load_p−2|` も**22/22でOPTIMAL80**。
  - A5 10 masksは `2^14=16,384` orbit部分集合を全数brute独立列挙し、
    やはりexact2cover0・min defect80。defect80 subsetは直接lineから再計算。
  - S4 12 masksのdefect/INFはCP-SAT status依存。
  - これはfull H-orbit和の2coverのみの負。より小さい部分群不変や任意の
    非対称2coverは対象外。
  - 独立整合: A5は位数5元、S4は位数3元を含み、K3435/K3427のそれら単元不変
    2cover不存在と完全に整合。H不変2coverがあれば位数5/3元不変になり矛盾。
    逆に単元負だけではH不変に限らず、本項はorbit和を直接全数検査した。
---

## 要約

graph Aut |Aut|≥12を持つ明示m4 covers **22個**（A5 order60が10個、
S4 order24が12個）について、抽象Aut全要素 **888/888** がF7射影symplectic
行列で実現され、全てPSp(4,7)にscalar倍で入ることを明示行列で証明した。
`Stab_PGSp(C)=Aut_graph(C)`でexotic自己同型は0。全400直線上のH-orbitは
A5で14、S4で25。H全orbit和の2coverはCP-SATで**22/22不成立**、最小L1 defectは
**22/22で80（最適）**、A5全10個は2^14部分集合bruteでも独立確認。
高次symmetry m4は本物の幾何対称性だが、そこからH不変2coverは得られない。
