---
id: K3431
title: "位数2 reflection R=diag(1,-1,1,-1)不変2coverは不存在（solver報告INFEASIBLE）: 固定16点・64固定直線・168対orbitを232 Boolean/208 exactly-2-of-8へ厳密還元、固定直線はK8,8の2-factor16本・非固定42対orbit。centralizer PGL2(7)^2でWLOGな3辺固定後CP-SAT122.59秒INFEASIBLE・HiGHS全B&B251.73秒Infeasible。order3/6対角類(round14)と合わせ全非自明対角symplectic類が負、非対角類は未探索"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no reflection-invariant 2-cover under R diag(1,-1,1,-1)
- R-invariant 232-variable exactly-2-of-8 model infeasible
- all nontrivial diagonal symplectic symmetry classes give no invariant2cover
relations:
- type: depends_on
  target: K3427
  note: "round14でR order2はUNKNOWN、order3/6対角4+4 partitionsはCP-SAT INFEASIBLEだった。本項がRを専用還元でsolver-reported INFEASIBLEに解決"
- type: related
  target: K3294
  note: "既知pseudo-involution B不変1428 coversはB_pseudo対称。Rは別のsplit reflection classで、既知1428のどれもRを含む9非自明対角元に不変でない（round14 baseline）"
- type: related
  target: K3420
  note: "2cover探索は既知pseudo orbitに集中。対称不変2coverは全て非自明stabilizerを持つため非対称2coverではあり得ない。本項は非pseudo対称orbitの不在を示すが、非対称・固定Y0は別"
- type: related
  target: K3430
  note: "整数tradeラティスは既知差分で飽和。R不変2cover不存在は対称orbit側の独立な有限負で、両者とも新2cover非存在の大域証明ではない"
artifacts:
- path: research/experiments/w37-r-invariant-round15-20261226/README.md
  role: source
  note: "R不変2cover solver-reported INFEASIBLE要約:2独立solver、還元、symmetry breaking、unbroken timeout、proofなしの限定"
- path: research/experiments/w37-r-invariant-round15-20261226/REPORT.md
  role: source
  note: "詳細:固定点/直線構造、K8,8 2-factor導出、232vars/208 eq還元、PGL2(7)^2 WLOG証明とHamiltonian witness、solver結果、mod条件SAT、限界"
- path: research/experiments/w37-r-invariant-round15-20261226/results_summary.json
  role: certificate
  note: "task67最終結果集計。CP-SAT/HiGHS INFEASIBLE、unbroken UNKNOWN、PySAT結論なし、証明なしの注記"
- path: research/experiments/w37-r-invariant-round15-20261226/cpsat_reduced_sym.json
  role: certificate
  note: "OR-Tools CP-SAT16workers: INFEASIBLE elapsed122.592s,conflicts7467,branches1979060,seed20261226,sym_edges[0,1,8]"
- path: research/experiments/w37-r-invariant-round15-20261226/highs_reduced_sym.json
  role: certificate
  note: "SciPy/HiGHS1.12 status2 infeasible,complete B&B100%,27145nodes,251.725s,600s limit未達,1144784LP iterations"
- path: research/experiments/w37-r-invariant-round15-20261226/cpsat_reduced_nosym.json
  role: log
  note: "symmetry breakingなし12workers確認runはUNKNOWN timeout600.968s,conflicts0,branches1880。独立再証明にはなっていない"
- path: research/experiments/w37-r-invariant-round15-20261226/verify_reduction.json
  role: certificate
  note: "400/400 original orbit equations一致、all coeff0/1、208 exactly-2-of-8、K88 verified、symmetry edges[0,1,8]とHamiltonian2-factor16edges witness"
- path: research/experiments/w37-r-invariant-round15-20261226/prep_reduced.py
  role: solver
  note: "R orbit構造から232var/208eq還元模型を生成"
- path: research/experiments/w37-r-invariant-round15-20261226/verify_reduction.py
  role: verifier
  note: "元400点方程式との独立照合・sym breaking soundness witness監査"
- path: research/experiments/w37-r-invariant-round15-20261226/run_cpsat_reduced.py
  role: solver
  note: "CP-SAT還元模型ソルバ、--no-breakで無破砕も実行可能"
- path: research/experiments/w37-r-invariant-round15-20261226/run_highs.py
  role: solver
  note: "HiGHS MILP独立ソルバ"
- path: research/experiments/w37-r-invariant-round15-20261226/y_only_p23.json
  role: log
  note: "固定直線yのみの必要mod2/mod3条件はSAT0.11s、故障は単純parityでなく整数結合"
scope: "R不変2coverの厳密還元模型に対する2ソルバのINFEASIBLE報告と、WLOG3辺固定の数学的soundness証明・還元監査に基づくsolver-reported負。独立DRAT/DRUP証明は得ていない。unbroken CP-SATはUNKNOWN timeout、PySATは結論なし。非対角semisimple/irreducible/unipotent一般・非可換部分群は未探索。非対称2cover不在・固定Y0非存在は意味しない。"
evidence: |
  **(1) R作用の構造と厳密還元**
  R=diag(1,-1,1,-1)∈Sp(4,7)（J標準形でM^T J M=J、R²=I、projective order2）。
  400直線上: 固定直線64、非固定対orbit168（{1:64,2:168}）。400点上: 固定点16
  （E+∩E-の各PG(1,7)8点ずつ）、非固定点対192。
  - 固定点pを通る8本の等方直線はすべてR固定（p固有のE±成分によりRは
    pを通る各直線上でprojectiveに恒等）。したがって非固定line-pair orbitは
    固定点を通らない。固定点負荷2の式は固定直線yのみの
    `Σ_{l∋p} y_l=2`。選択固定直線は二部K_{8,8}（固定点8+8、固定直線64=全辺）の
    2-regular spanning subgraph=2-factor。よって固定直線は**16本**。
  - 総直線100=16+2|支持非固定対orbit| ⇒ 非固定line-pair orbit **42個**。
  - 各非固定点対iには、それを通る非固定line-pair orbit7個のx変数と、唯一の
    固定直線y変数の計8変数が通り、load2条件は**exactly-2-of-8**。
    192非固定点対＋16固定点=**208 equations**、変数はy64+x168=**232 Boolean**。
  `verify_reduction.py`が元の全400点方程式と照合:400/400一致、全係数0/1、
  208式すべてexactly-2-of-8、K8,8二部性、総数42/16が従うことを確認
  （`verify_reduction.json`）。CP-SATのpresolveで211vars/209constraintsまで縮小。

  **(2) WLOG 3辺固定のsoundness**
  RのSp(4,7)内centralizerはSp(E+)×Sp(E-)≅SL(2,7)×SL(2,7)、16固定点上
  PGL(2,7)×PGL(2,7)（各side8点にsharply3-transitive）として作用。
  Side Uの任意点u0の2-factor隣接2点を右PGL2でv0,v1へ写し、v0の他のF隣接点を
  u0固定部分群でu1へ写せる。よって任意解はcentralizer移送で
  `(u0,v0),(u0,v1),(u1,v0)`の3辺をFに含むよう正規化可能。
  tracked固定直線順序でy-index **[0,1,8]**（u0=0,v0=1,v1=9,u1=2）。
  この3辺を含むHamiltonian16-edge2-factorを明示し、symmetry-broken instanceが
  非空（vacuousでない）ことを確認。逆移送で得る解は元のR不変2cover。
  注意: 負の結論はこのWLOG証明に依拠する。unbroken版は独立に再証明していない。

  **(3) 2独立ソルバ結果**
  ```
    solver/model        status      elapsed      search evidence
    CP-SAT16w sym       INFEASIBLE  122.592s     7467 conflicts,1,979,060 branches
    HiGHS MILP sym      status2     251.725s     27,145 nodes, B&B tree100%,1,144,784 LP iters
    CP-SAT12w unbroken  UNKNOWN     600.968s     0 conflicts,1880 branches (timeout)
  ```
  CP-SAT seed20261226（sym固定3辺[0,1,8]）、HiGHS1.12は600秒limit未達で
  complete B&B探索を終了。両者独立実装が同じ厳密還元模型をinfeasibleと報告。
  Unbroken CP-SAT seed20261227は600秒でUNKNOWN、独立確認にはならず。
  PySAT direct CNF corrected（各exactly-2-of-8を56 triple at-most-2+8 seven-literal
  at-least-2の64節、総13312/13315節）はCaDiCaL195/Glucose42/Minisat22とも
  時間内SAT/UNSAT未到達。proof logging CaDiCaL195もDRUP完了せず。
  初期draftのpairwise at-most-2=at-most-1 bugの0.02秒UNSATは撤回済みで
  結果に不使用。よってCP-SAT/HiGHSのsolver statusと数学的soundness証明に
  基づくsolver-reported negativeで、独立DRAT証明ではない。

  **(4) 位置づけ**
  Round14 K3427で対角Sp要素のorder3 4 partitions・order6 4 partitionsは
  CP-SAT INFEASIBLE、order2 RだけがUNKNOWNだった。本項でRも負となり、
  identityを除く**全非自明対角symplectic類の不変2coverがsolver上不存在**。
  各非自明クラスの代表のみ検査（対角は共役類を網羅）。固定直線のみのmod2/mod3
  必要条件はSAT（`y_only_p23.json`）なので単純奇偶ではなくxとの整数結合が本質。
  既知1428のいずれも9非自明対角元に不変でなく、この負は既知pseudo orbitの
  対称性とは独立。R不変coverが存在すれば非自明stabilizerを持つので非対称では
  あり得ないが、非対称2cover・Y0-disjoint・非対角類・非可換部分群不変coverは
  未決のまま。
---

## 要約

pseudo-involutionとは別の位数2 symplectic reflection `R=diag(1,-1,1,-1)`に
不変な有効2coverを、固定点/固定直線の組合せ構造から**232 Boolean変数・208個の
exactly-2-of-8式**へ厳密還元した。固定直線はK8,8の2-factor16本、非固定line-pair
orbitは42個。centralizer PGL(2,7)^2によるWLOG3辺固定（soundness証明＋Hamiltonian
witness）の下、**CP-SAT122.59秒INFEASIBLE・HiGHS完全B&B251.73秒Infeasible**の
2独立solver報告。unbroken CP-SATは600秒UNKNOWNで独立確認未達、DRAT証明なし。
これでround14のorder3/6と合わせ全非自明対角symplectic類の不変2coverが負。
非対角類・非可換部分群・非対称2cover・固定Y0は未探索/未解決。
