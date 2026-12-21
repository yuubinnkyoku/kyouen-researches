---
id: K1747
title: "q=7, m=3 の局所探索の床 defect=14 は存在の証拠にならない: 同一カーネル・同一目的関数で q=5, m=3 は両側とも 0.04 秒で defect 0 を出す一方、q=7 では点側 14（8/8 シード）・直線側 28〜36（8/8 シード）で、直線側は解が存在することが分かっている。feasible な系で同じ探索と HiGHS が失敗するのだから、q=7 の失敗は探索の限界であって非存在の証拠ではない"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- the defect-14 floor of the W(3,7) local search carries no evidential weight
- the same tabu kernel solves m=3 at q=5 on both sides and fails on both sides at q=7
- HiGHS times out on the feasible 3-cover system, so MILP failure is not evidence
relations:
- type: related
  target: K1717
  note: "K1717 は MIP の時間切れを「ソルバーによる決着は閉じた」と読んだ。結論自体は本項でも変わらない。ただし本項は、同じソルバーが解の存在する直線側の系でも 240 秒で解を出さないことを示す。理由は「ソルバーが強いから」ではなく「ソルバーの失敗が何も意味しないから」である"
- type: related
  target: K1746
  note: "直線側 q=7 m=3 には 140 個の厳密な解がある（30769 ノードの全数探索）。したがって直線側で defect 0 に到達しないことは、解の非存在ではなく探索の失敗である"
- type: related
  target: K1745
  note: "defect = 14 ||Pi_6 w||^2 なので、点側の床 14 は min ||Pi_6 w||^2 = 1 という観測と同じ。本項はその観測が「存在しない」ことを支持しないと述べる"
- type: depends_on
  target: K1739
  note: "軌道商の全数探索（直線側 p5_02）が 140 解を出せることは、同じ q=7 の系でも厳密な手法なら解に到達することを示す。局所探索と全数探索の差はここにある"
artifacts:
- path: research/experiments/w37-cospectral-dual-20261206/dualsearch.py
  role: source
  note: "w37-3ovoid-localsearch-20261204 の search.py をそのまま import し、幾何オブジェクトだけ差し替えて run_tabu を同一パラメータで回す。差し替えは n / nlines / line_points / pt_lines / col の duck typing で、インスタンスの形（400 点・400 直線・size 150・8x8 入射）を assert する。multiprocessing を使わないのは、Windows の spawn で patch が落ちて別の幾何を黙って探索するのを避けるため"
- path: research/experiments/w37-cospectral-dual-20261206/output/search_compare.json
  role: data
  note: "q=7, m=3, iters=120000, stall=30000, 8 シードずつ。点側は 8/8 で defect 14・ヒストグラム {2:7, 3:386, 4:7}（2026-12-04 の結果の再現）。直線側は 28, 34, 34, 32, 30, 36, 28, 34 で 0 に到達しない"
- path: research/experiments/w37-cospectral-dual-20261206/q5_control.py
  role: source
  note: "同じカーネルを q=5, m=3 に適用する正の対照。size 78、両側（点・直線）で実行する"
- path: research/experiments/w37-cospectral-dual-20261206/output/q5_control.json
  role: data
  note: "q=5, m=3: 点側も直線側もシード 0 で defect 0、0.04 秒、サイズ 78、負荷ヒストグラム {3:156}。BLT 2009 §9 が記録する 3-ovoid（およびその双対の 3-cover）の独立な再構成になっている"
- path: research/experiments/w37-cospectral-dual-20261206/milp_q47.py
  role: solver
  note: "直線側 0/1 系 N t = 3·1 を HiGHS（scipy.optimize.milp, integrality=1）に渡す。240 秒で time limit、整数解なし。解が存在する系なので、これはソルバー失敗が非存在の証拠にならないことの直接の実例"
- path: research/experiments/w37-cospectral-dual-20261206/output/milp_q47.json
  role: data
  note: "status=1, message='Time limit reached.', seconds=240.02, has_solution=false, no_witness=true。同じ形の系が 30769 ノードの全数探索では 140 解を持つ"
---

## 主張

2026-12-04 の局所探索実験（`w37-3ovoid-localsearch-20261204`）は、`W(3,7)` の 3-ovoid を探して **defect 14 の床**に 100% 吸い込まれることを観測し、「非存在の証明ではないが弱い証拠」と記録した。本項はその証拠力を **ゼロ** に近づける較正を与える。

* 同じカーネル（`search.run_tabu`）・同じ目的関数（`sum_L (k_L - m)^2`）・同じ `m = 3` で、`q = 5` では**両側とも**シード 0 の 0.04 秒で defect 0 に到達する（サイズ 78、全直線 156 本がちょうど 3 点）。`q = 5` の 3-ovoid は BLT 2009 §9 が存在を記録している。
* `q = 7` では点側が 8/8 シードで defect 14（ヒストグラム `{2:7, 3:386, 4:7}` で完全に再現）、直線側が 8/8 シードで 28, 34, 34, 32, 30, 36, 28, 34。
* **直線側には 140 個の厳密な解がある**（K1746、30769 ノードの全数探索）。それでもタブー探索は 0 に到達しない。

したがって q=7, m=3 における探索の床は、その系の性格ではなくカーネルの限界を測っている。同じ論法で、HiGHS の time limit（本項の直線側で 240 秒・整数解なし）も非存在の証拠にならない。K1717 が「MIP による決着は閉じた」と結論したのは正しいが、その理由は「ソルバーが強い」ではなく「ソルバーの失敗が情報を持たない」である。

## 何が較正として効いているか

較正が効くのは、**コードを変えずに幾何だけを差し替えた**からである。`search.py` は `from geometry import W` を固定で持つので、`search.get_W` を差し替えて `Problem` を作る。multiprocessing は使わない。Windows の spawn では子が `search` を再 import するので patch が落ち、**黙って W(3,7) のまま探索する**危険がある。実際にこの境界は `Problem` の引数ではなくモジュール関数にあるため、並列化した瞬間に「両側を回した」という主張が静かに壊れる。インスタンスの形（400 点・400 直線・サイズ 150、入射 8x8）は構築時に assert する。

## 帰結

* Q9.1 に対して、局所探索と MILP の失敗は今後**証拠として数えない**。q=7 で意味を持つのは全数探索（K1739 の系）と証明だけである。
* 「探索が解を見つけない」ことと「解がない」ことを分ける具体的な実例が、同じ q=7・同じ m=3・同じ入射表の直線側に 140 個ある。以後の否定的主張はこの対照を必ず添える。

## 検算

`output/search_compare.json`（q=7、両側 8 シード、`prob.verify` が各最良解を独立に数え直す）、`output/q5_control.json`（q=5、両側 defect 0、サイズ 78）、`output/milp_q47.json`（240 秒 time limit）。点側 q=7 のヒストグラムが 2026-12-04 の記録と完全一致することは、差し替えが壊れていないことの確認になっている。

---
