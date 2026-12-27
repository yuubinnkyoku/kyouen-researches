---
id: K3430
title: "整数tradeラティス完全飽和: 明示1621有効2coversの差分1620本が整数kernel K_Z=ker_Z(A)全体をZ生成する（[K_Z:L]=1、D^Tの175非零Smith不変因子すべて1）。6個の厳密175×175 minorのGCD G=1126...5790の全10素因数でmod p rank175→真のindex d=1。round14の有理span fullから整数ラティスまで拡張"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- known1621 differences generate full integer kernel of W(3,7) incidence matrix
- integer trade lattice index one D^T primitive
- every integer balanced trade is an integer combination of known1621 cover differences
relations:
- type: depends_on
  target: K3425
  note: "round14でrank_Q A225・kernel_Q175を既知差分が有理span fullと証明。本項は整数ラティスL⊂K_Zの指数を厳密に1と決定し、有理spanを整数飽和まで強化"
- type: depends_on
  target: K3420
  note: "明示1621有効2covers A186+B1428+E7の差1620本を使用。D^TのSmith不変因子は全て1"
- type: related
  target: K3417
  note: "tradeはAt=0の整数ベクトル。本項により任意の整数tradeが既知orbit差分の整数線形結合。ただし{−1,0,1}係数・部分trade・a<24非存在や新2cover非存在は意味しない"
- type: related
  target: K3293
  note: "固定Y0解xがあればt=x−1_Y0は整数tradeだが、本項はその存在/非存在を判定しない。a16..23trade探索も別途未決"
- type: related
  target: K3555
  note: "Round33 exchange-vector sublattice L_ex strictly inside saturated K_Z rank175; round35 exact [K_Z:L_ex]=7^35, quotient(Z/7)^35, nonzero Smith invariants of spread-difference generators 1^140,7^35. Does not change K3430 saturation K_Z=ker_Z(N)"
artifacts:
- path: research/experiments/w37-trade-lattice-round15-20261226/README.md
  role: source
  note: "round15整数ラティスworker最終要約:[K_Z:L]=1、D^T primitive、175 Smith不変因子すべて1、計算範囲/限界"
- path: research/experiments/w37-trade-lattice-round15-20261226/REPORT.md
  role: source
  note: "詳細証明: A,D検証、determinantal divisor d=GCD all175-minors、6 exact Bareiss minorsのGCD G、全10素因数rankmod、HNF失敗の記録、非主張"
- path: research/experiments/w37-trade-lattice-round15-20261226/results_summary.json
  role: certificate
  note: "pool1621再検証、ADt zero exact、G factorint、全10素数rank=175、d=1結論、exact minors情報"
- path: research/experiments/w37-trade-lattice-round15-20261226/minors_gcd_seed20261226.json
  role: certificate
  note: "6個のexplicit maximal minor行・列・値、GCD G、minors elapsed、mod prime検証情報"
- path: research/experiments/w37-trade-lattice-round15-20261226/minors_gcd.py
  role: solver
  note: "maximal minor sampling、rankmod p、GCD/minor検証スクリプト"
- path: research/experiments/w37-trade-lattice-round15-20261226/det_tool.cpp
  role: verifier
  note: "GMP C++ Bareiss exact determinant、mod1000003 rank独立検証"
- path: research/experiments/w37-trade-lattice-round15-20261226/parallel_minors.py
  role: solver
  note: "並列minor生成・素因数rank検証の制御"
- path: research/experiments/w37-trade-lattice-round15-20261226/row_hnf.log
  role: log
  note: "C++行HNFはpivot39で時間/メモリ爆発し未完。最終証明はHNF不要のdeterminantal divisor法。bench_hnf_DT.log参照"
scope: "整数ラティスK_Z=ker_Z(A)と既知差分生成ラティスLの指数が1である厳密計算（modular rank lift込み）。整数tradeのZ結合spanの事実であり、係数{−1,0,1}や非負/部分trade、最小support a<24、新2cover/非対称2cover/Y0-disjointの存在非存在は導かない。"
evidence: |
  **(1) 入力と整数trade**
  W(3,7)400×400点–直線0/1 incidence Aをwplaneから構築。tracked
  `w37-m2-hybrids-round13.../pools.json.gz`の明示1621有効2covers
  （A186+B1428+E7）を全件再検証: 100lines、A m=2·1_400、loads`{2:400}`。
  base m0=A idx0 `802121...0c44`。Dはm_i−m0∈{−1,0,1}^400、形状1620×400。
  `A D^T=0`を整数で厳密確認。L=row_Z(D)⊂K_Z={t∈Z^400:At=0}。
  rank A_Q225、K_Z rank175、L rank175（round14 K3425）。

  **(2) determinantal divisorによる指数**
  K_Zは整数線形写像Aのkernelなのでprimitive/saturated。L⊂K_Z、同rank。
  よって指数`[K_Z:L]=|tors(Z^400/L)|`。生成行列D^T(400×1620)のSmith標準形の
  非零不変因子の積＝torsion位数＝**D^Tの全175×175 maximal minorsのGCD d**
  （determinantal divisor）。したがってdを求めれば指数が決まる。
  HNFはsympy/C++ともpivot39で85秒・6GB超に膨張し未完だったが、このGCD法は
  HNF不要。

  **(3) 6個のexplicit maximal minorsのGCD G**
  GMP C++ Bareiss exact determinantで独立175 rows×175 cols minorsを6個計算。
  各行・列選択と値は`minors_gcd_seed20261226.json`。rank mod1000003=175確認、
  独立modular determinant照合。6個のGCDは
  ```
    G = 11260921191492538648198114957579310560205790
      = 2·3·5·7·13·257·22859·36847·8682694078311553·2194645036631
  ```
  （sympy factorint、積再確認）。全maximal minorsのGCD dは任意のsubset GCD Gを
  割る: **d | G**。

  **(4) Gの全素因数でrank full → d=1**
  dの任意の素因数qはGを割る。Gの全10素因数
  `{2,3,5,7,13,257,22859,36847,2194645036631,8682694078311553}` 各々について
  GMP modular rank `rank(D^T mod q)=175` を確認（round14の2,3,5,7,13は既知、
  残り5素数を新規計算）。したがってSylvester rank/SNFの性質上 qはdを割らない。
  d|Gなのにdに素因数がない ⇒ **d=1**。
  よって `[K_Z:L]=1`、**L=K_Z**、D^Tはprimitive、175個の非零Smith不変因子は
  すべて1。

  **(5) 意味と限界**
  **任意の整数balanced trade t（At=0, t∈Z^400）は既知1621差分1620本の
  整数係数線形結合**として書ける。round14の有理span full（K3425）から整数
  ラティス飽和へ強化。整数kernelに既知差分span外の「隠れたtrade方向」はない。
  ただし係数は一般に負・大きな整数を含み得る。{−1,0,1}係数/部分trade、a<24
  最小support、新2cover、非対称2cover、固定Y0非存在はこの定理からは出ない。
  LLL/CP-SAT低weight探索はtimeboxで未実行。HNF未完は指数結果に影響しない。
---

## 要約

明示1621有効2coversの差分trade 1620本が生成する整数ラティスLは、W(3,7)
incidence行列の**整数kernel K_Z全体に一致する**ことを厳密に証明した。
6個のexact 175×175 maximal minorのGCD `G=11260921191492538648198114957579310560205790`
の全10素因数でmod p rank175、真のdeterminantal divisor dはGを割るので**d=1**。
すなわち `[K_Z:L]=1`、D^Tの175非零Smith不変因子は全て1、任意の整数tradeは
既知1621差分の整数結合である。有理span fullを整数飽和まで強化した。これは
trade方向の線形/整数代数的閉性であり、{−1,0,1}小tradeや新2coverの非存在では
ない。
