---
id: K1690
title: "符号付き接続行列（K1694）の並列 Gibbs 焼きなましの校正曲線: 固定予算（12,000 段 × 256 レプリカ + 厳密降下）で q=3 m=2 は 3/3 発見（各 0.4 秒、20 点、{2:40} 検証済み）、q=5 m=3 は 2/3 発見（78 点、{3:156} 検証済み）だが、q=7 m=4 は 0/3 で energy 320〜424 に停滞する。**q=7 m=4 の hemisystem は存在が既知**（q=7 の両側国勢調査で MILP が 29 秒で構成済み）なので、この 0/3 は『解が無い』ではなく『手法が n=400 で壊れる』ことの測定である。したがって同じ手法を Q9.1（q=7 m=3、右辺 −2 でカーネル構造も無い）に当てた負の結果は証拠にならない。交互射影（projection + sign）も試したが 2 周期に落ちて使えない"
kind: computation
status: observed
topics: [geometry, search-methods, verification]
aliases:
- calibration curve for the signed-incidence local search
- Gibbs annealing finds hemisystems at q=3 and q=5 but not q=7
- local search fails on an object known to exist at n=400
- alternating projection cycles and is unusable here
- negative results from this search carry no evidential weight for Q9.1
relations:
- type: depends_on
  target: K1694
  note: "本項は K1694 の符号付き接続行列表示（m-ovoid ⟺ A y = (2m−q−1)·1, y ∈ {±1}^V）を探索に使った結果である。探索対象のエネルギー E(y) = Σ_L ((Ay)_L − c)² はそのまま K1694 の連立方程式の残差"
- type: related
  target: K1658
  note: "K1658 は緩和が盲目であることを記録した。本項は別の失敗モードを記録する: 局所探索は弛緩ではなく『近傍の壁』で失敗する。energy の下限が 0 でない値に張り付くのは、違反が全て大きさ 2 の二重欠損として現れるためで、単スピン反転では同時に直せない"
- type: related
  target: K1687
  note: "校正に使った q=7 m=4 の hemisystem は K1687 の q=7 系の一部として MILP で構成済み（29.08 秒、200 点、verified）。本項はそれを『存在が既知の対照』として使い、同じ問題を局所探索が解けないことを示す"
- type: related
  target: K1659
  note: "校正に使った 3 例（q=3 m=2, q=5 m=3, q=7 m=4）はいずれも m=(q+1)/2 の hemisystem 値で、K1694 の右辺 0 の場合。K1659 が記録した『既知の奇数 m は hemisystem 値だけ』という整理と整合する"
artifacts:
- path: research/experiments/w37-signed-incidence-ising-20261205/ising.py
  role: solver
  note: "並列 Gibbs 焼きなまし本体。1 段が 2 回の疎行列ベクトル積で、ΔE_j = 4·colsum_j − 4·y_j·(Bᵀd)_j。40 段ごとに劣ったレプリカを最良解 + 20% 撹乱で再種付けし、最後に厳密な単スピン最良改善降下を付ける"
- path: research/experiments/w37-signed-incidence-ising-20261205/batch.py
  role: solver
  note: "校正バッチ。3 つの対照を同一予算（12,000 段 × 256 レプリカ × 3 seed）で回す。解は exact_check（整数算術）と verify_object（全直線の交点ヒストグラム）の二重で検証"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/calibration.json
  role: data
  note: "校正曲線。q=3 m=2: 3/3 発見（0.38/0.45/0.48 秒、{2:40}）。q=5 m=3: 2/3 発見（6.92/8.34 秒、{3:156}）、seed 2 は energy 48。q=7 m=4: 0/3、energy 320/424/424、39〜54 秒。総 wall 162.6 秒"
- path: research/experiments/w37-signed-incidence-ising-20261205/proj.py
  role: solver
  note: "交互射影（y ← sign(P_A(y))、A = {z : Bz = c1}）の実装。失敗路線として記録: 撹乱なしでは 2 周期に落ち、q=5 m=3 で energy 184（800 段）、q=7 m=4 で energy 672（1,500 段）"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/q7_m3_line_ctrl.json
  role: data
  note: "直線側の負の対照（K1691(7) の要求）。存在が保証されている 3-cover を side=line, m=3 で探したが 0/3、energy 280/424/408、wall 550.1 秒。手法の能力不足が点側と直線側で同じであることを示す"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/ising_q7_m3_point.json
  role: data
  note: "Q9.1 本体（点側 m=3, c=−2）の走行。0/3、energy 344/392/432、wall 610.65 秒。校正が示す通り証拠にならない"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/proj_q5_m3_point_n0.0.json
  role: data
  note: "交互射影の失敗記録。energy 184、違反 46、0.63 秒"
- path: research/experiments/w37-signed-incidence-ising-20261205/output/proj_q7_m4_point_n0.0.json
  role: data
  note: "交互射影の失敗記録。energy 672、違反 156、3.73 秒"
scope: "手法の測定であって数学的主張ではない。固定予算（12,000 段 × 256 レプリカ、3 seed）での q=3 m=2 / q=5 m=3 / q=7 m=4 の成否と、その予算での q=7 m=3（Q9.1 本体）の残差のみを記録する。**Q9.1 の真偽については何も主張しない。**予算を増やせば q=7 で成功し得るので『0/3 だから解が無い』は誤り。より強い厳密探索（分枝限定・CP）の成否については何も言わない。"
evidence: |
  予算を固定して 3 つの対照を回した（12,000 段 × 256 レプリカ × 3 seed、最後に厳密降下）。

  **(1) 対照は全て存在が既知**:
      ```
        q=3 m=2  n=40   c=0  2-ovoid 20 点が存在（両側国勢調査 census_q3）
        q=5 m=3  n=156  c=0  3-ovoid 78 点が存在（同 census_q5）
        q=7 m=4  n=400  c=0  hemisystem 200 点が存在（census_q7 で MILP 29.08 秒）
      ```
      3 例とも m = (q+1)/2、すなわち K1694 の右辺 0 の場合である。

  **(2) 結果（実行、`output/calibration.json`）**:
      ```
        q=3 m=2:  3/3 発見   0.38 / 0.45 / 0.48 秒   20 点   {2: 40}   検証済み
        q=5 m=3:  2/3 発見   6.92 / 8.34 秒          78 点   {3: 156}  検証済み
                  seed 2 は energy 48（違反 12）
        q=7 m=4:  0/3 発見   energy 320 / 424 / 424  39 / 40 / 54 秒
      ```
      総 wall 162.6 秒。**n=400 で、存在が既知の対象を 1 度も見つけられない。**

  **(3) なぜ下限が 0 にならないか**: 停滞時の違反はすべて**大きさ 2 の二重欠損**
      （line sum が 0 であるべき所が ±2）として現れる。energy = 4 × 違反数 なので
      320 = 80 本、424 = 106 本。単スピン反転は 1 本の直線和を ±2 動かすので、
      直せる違反と壊す違反が同数になり、この殻から抜けられない。これは
      K1658 の緩和の盲目性とは**別の失敗モード**（近傍の壁）である。

  **(4) 交互射影は使えない**: `y ← sign(y − B⁺(By − c1))` は不動点が解と一致する
      きれいな枠組みだが、撹乱なしでは 2 周期に入る。実測で q=5 m=3 は
      energy 184（800 段、0.63 秒）、q=7 m=4 は energy 672（1,500 段、3.73 秒）で、
      同じ予算の Gibbs（q=5 で解に到達）より明確に悪い。路線として捨てた。

  **(5) したがって Q9.1 への含意は無い**: 同じ手法を q=7 m=3（c = −2）に当てると
      `output/ising_q7_m3_point.json` の結果になるが、上の校正が示す通り
      **この手法は q=7 の規模で、しかもカーネル構造のある易しい c=0 の場合に
      すら既知解を見つけられない**。c=−2 はカーネル構造が無く strictly 難しい。
      よって m=3 の負の結果は『見つからなかった』以上の意味を持たず、
      Q9.1 の証拠として引用してはならない。

  **(6) 直線側の負の対照も失敗した（追記、実行）**: K1691(7) は『Q9.1 を解くコードは
      既知の 3-cover を side=line で再発見できなければならない』と要求する。
      K1692 が明示構成した 3-cover があるので、同じ予算
      （12,000 段 × 256 レプリカ × 3 seed）で `side=line, m=3` を回した:
      ```
        seed 0: energy 280 (70 違反)
        seed 1: energy 424 (106 違反)
        seed 2: energy 408 (102 違反)
        found: false,  wall 550.1 秒
      ```
      **存在が保証されている直線側の 3-cover すら見つからない。**よってこの手法は
      q=7 の両側で同じように能力不足であり、(i) 点側 m=3 の負の結果は証拠に
      ならない、(ii) 同時に『転置バグで直線側だけ解いた』という疑いも、
      直線側が解けていない以上は生じない。K1691(7) の負の対照は
      **この手法では満たせなかった**（満たすには MILP か厳密探索が必要）。

  **(7) 既存記録との整合**: corpus の `w37-dualside-census-20261205/localsearch.py`
      も、q=7 m=1（spread の存在は Thas と構成で既知）で cost 24 に停滞して
      いた。q=7 の密度では局所探索が一般に不足するという同じ壁である。
---

## 測定量

固定予算（12,000 段 × 256 レプリカ + 厳密降下）で対照 3 例の成否を測った。
`q=3` `m=2` は 3/3、`q=5` `m=3` は 2/3 で発見し、いずれも全直線の交点
ヒストグラムで検証済み。`q=7` `m=4` は 0/3 で energy 320〜424 に停滞する。
**`q=7` `m=4` の hemisystem は存在が既知**なので、この 0/3 は手法が `n=400` で
壊れることの測定であって非存在の証拠ではない。

## 範囲と限界

これは数学的主張ではなく手法の測定である。予算を増やせば `q=7` で成功し得るので
「0/3 だから解が無い」は誤り。Q9.1 については何も主張しない。直線側の負の対照
（K1692 が構成した既知の 3-cover）も同じ予算で失敗しており、K1691 が要求する
対照はこの手法では満たせなかった。
