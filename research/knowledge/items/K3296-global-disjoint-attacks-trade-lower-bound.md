---
id: K3296
title: "固定 Y0 の大域攻撃: 直線-点 incidence trade d=+A−R（互いに素、|A|=|R|=a）は a=3..7 の全範囲で存在しない（cadical195 UNSAT、a=8は未検査）。CP-SATはhint Zfreeで direct UNKNOWN 180s、L1最小化は最良16のまま改善なし、LP min-editは分数30の頑健頂点(6/7)Zfree+(2/7)B、LNS64試行は0 SAT/9 timeout。候補なし・非存在証明ではない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no line-point incidence trade of size a=3,4,5,6,7 in W(3,7)
- minimum tested trade size lower bound a>=8 for a=3..7
- CP-SAT with Zfree hint remains UNKNOWN after 180s
- CP-SAT L1 residual best 16 equals the Zfree hint
- fractional min-edit LP vertex (6/7)Zfree+(2/7)B with cost 30
- LNS around the LP support finds no disjoint 2-cover
relations:
- type: related
  target: K3292
  note: "同じ重なり最小2の射影像 Zfree を中心にした攻撃。K3292 は編集距離≤40をDRAT付きで排除した厳密近傍。本項は LP min-edit=30、trade最小、LNS/CP-SATの有界試行を記録するが、非存在の新証明ではない"
- type: related
  target: K3293
  note: "大域候補が存在すれば安定化群は自明（K3293）。本項の試行でも候補は見つからず、対称解を探す方針を支持しない負の観測"
- type: related
  target: K3294
  note: "対称・非射影の直線側2-coverは実在するがY0と素な対称解は0。本項は完全に非対称な2-coverを探した独立的探索の記録"
- type: related
  target: K3295
  note: "別round2のQ9.1側Algebra負のゲート。本項は固定Y0拡張側の探索負・小trade下界"
artifacts:
- path: research/experiments/w37-global-disjoint-attacks-20261226/report.md
  role: source
  note: "各手法の定義・実測値・タイムアウト・限界。候補なし、CANDIDATE不在"
- path: research/experiments/w37-global-disjoint-attacks-20261226/summary.json
  role: data
  note: "幾何再確認、LP頂点、LNS、trade、CP-SAT、random samplingの機械可読集約"
- path: research/experiments/w37-global-disjoint-attacks-20261226/trades_min.py
  role: solver
  note: "d=+A−R、A,R互いに素、|A|=|R|=a、各点で incidence が等しいことを exact unary sequential counter と totalizer で符号化。初期片方向符号化は不正モデルを許したため破棄・修正済み"
- path: research/experiments/w37-global-disjoint-attacks-20261226/trades_min_results.json
  role: certificate
  note: "cadical195, 43,552 vars / 442,356 clauses。a=3: UNSAT 39.5s, a=4: 57.94s, a=5: 68.61s, a=6: 74.79s, a=7: 233.08s。DRATは未保存"
- path: research/experiments/w37-global-disjoint-attacks-20261226/lp_probe.py
  role: solver
  note: "300自由直線のLP。random objectiveで225分数変数、min-edit LP最適30.000、頂点(6/7)Zfree+(2/7)B"
- path: research/experiments/w37-global-disjoint-attacks-20261226/lp_minedit.json
  role: data
  note: "min-edit LP頂点。B56本、荷重{1:384,4:16}、3·load_A+load_B=7"
- path: research/experiments/w37-global-disjoint-attacks-20261226/lns_restricted_results.json
  role: data
  note: "support-only UNSAT0.015s、random ground-set拡張64試行: 0 SAT,55 UNSAT,9 timeout(1s/instance)、k=24以上未実行"
- path: research/experiments/w37-global-disjoint-attacks-20261226/cpsat_hint_default.json
  role: data
  note: "OR-Tools CP-SAT direct, hint Zfree, 300 BoolVars,8 workers,180.13s UNKNOWN。conflicts2369, branches3,581,554"
- path: research/experiments/w37-global-disjoint-attacks-20261226/cpsat_l1_hint.json
  role: data
  note: "L1残余最小化、6 workers,180.08s FEASIBLE best16 bound0.0、見つかった唯一解はhint Zfree自身。最適性・非存在の証明ではない"
scope: "W(3,7) の固定 K2903 Y0 と素な2-coverの大域探索。整数tradeはa=3..7をUNSATで排除（a=1,2,8以上は未検査）。LPは緩和のみ。LNSはLP support近傍64試行、CP-SATはhint Zfree180秒、random samplingは10試行各2秒。いずれも候補なしだが非存在は証明しない。"
evidence: |
  **(1) 幾何再確認** 400×400 incidence A の Q-rank225、free300直線の rank225、各点free6本。
  Zfree=M2(Y0)\Y0 は98直線、荷重{1:16,2:384}、Dは素な2直線{103,117}の和。
  Y0自身は荷重2。

  **(2) LP probe** バイナリ緩和 `x∈[0,1]^300, A_free x=2` は実行可能で大きく分数。
  ランダム目的で頂点は225分数変数、`max min(x,1−x)≈0.4996`、sum100。
  Zfreeからの編集数最小化LPの最適値は **30.000**（98−68）。頂点は
  `x*=(6/7)Zfree+(2/7)B`、BはUの56直線で荷重 `{1:384,4:16}`、support154、
  全点で `3·load_A(p)+load_B(p)=7`。Zfreeに負・Uに正の任意の目的で同じ頂点
  （λ2,5,10,20とrandom edits）。整数変数は146個0・154分数・1個もなし。
  LP下界30は整数下界ではなく、DRAT付き整数下界はK3292の≥42。

  **(3) LNS** LP supportのZfree∪B（154直線）だけを許すSATは
  cadical195で **UNSAT 0.015s**（1776節）。よって6Zfree+2Bの単純な0/1解は
  support内にない。B以外のU146本からランダムにTを加え、hard1s/instance:
  ```
    k=2 : 12試行 0SAT 9UNSAT 3timeout
    k=4 : 12試行 0SAT 11UNSAT 1timeout
    k=8 : 12試行 0SAT 10UNSAT 2timeout
    k=12: 12試行 0SAT 10UNSAT 2timeout
    k=16: 12試行 0SAT 11UNSAT 1timeout
    k=20:  4試行 0SAT  4UNSAT 0timeout
  ```
  計64試行、0 SAT、55 UNSAT、9 timeout、55.1秒。k=24,32,40未実行。
  非存在ではなく個別インスタンスの結果。

  **(4) 最小trade** `d=1_A−1_R`、A,Rは互いに素な直線集合、|A|=|R|=a、
  各点でAとRのincidenceが等しい（A_free d=0）。符号化は400本のA/R、
  totalizerで各a本、各点のcountをexact unary sequential counterで等値。
  cadical195、43,552 vars / 442,356 clauses。結果:
  ```
    a=3 UNSAT 39.50s
    a=4 UNSAT 57.94s
    a=5 UNSAT 68.61s
    a=6 UNSAT 74.79s
    a=7 UNSAT 233.08s
  ```
  初期の片方向カウンタ符号化はinvalid modelを許したため破棄し、両方向exact版で
  再実行。したがって **a=3..7 の非自明tradeは存在しない**。a=8以上、a=1,2は
  本項では未確定。DRAT証明は保存していないのでcomputedの範囲。
  （この結果は任意の2-cover間の差分にも適用できるが、a≥8のtradeは否定しない。）

  **(5) CP-SAT** OR-Tools9.15.6755。direct feasibility: 300 BoolVars、400点荷重=2、
  hint=Zfree、8 workers、180.13sで **UNKNOWN**（conflicts2369, branches3,581,554,
  propagations4.63M）。L1残差 `Σ|load−2|` 最小化: 6 workers、180.08sで
  **FEASIBLE best16, bound0.0**、最初の解は1.20sのhint Zfree自身のみで改善なし。
  最適性証明でもF=0非存在でもない。

  **(6) Random full sampling probe** 400直線 exact-2-of-8 CNF（25,600節）を
  cadical195 random phases、fresh solver、hard2s子プロセスで10試行:
  0 SAT、10 timeout。2秒では何も言えない不決着。

  **限界** 候補は0。完全な非存在証明はない。未実行: trade a=1,2,8以上、
  LNS k≥24、CP-SAT長時間、random sampling長時間、大tradeを用いたMCMC。
  K3292の厳密下界≥42とK3290の射影軌道排除が現在の確定境界。
---
+
+## 要約
+
+最良の overlap-2 seed `Zfree` の周囲で、LP・LNS・CP-SAT・trade列挙・random
+sampling を試したが、`Y0` と素な 2-cover は見つからなかった。厳密に新しいのは
+最小 trade の範囲限定下界で、a=3..7 の非自明な整数 incidence trade は存在しない
+（a=8以上は未検査、DRAT未保存）。LP min-edit は30の分数頂点、CP-SAT L1 は
+hintの16のまま、direct CP-SATは180秒でUNKNOWN。いずれも非存在の証明ではない。
+
+詳細・生数値は
+[実験 report](../experiments/w37-global-disjoint-attacks-20261226/report.md)。
*** End Patch
