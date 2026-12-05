---
id: K1695
title: "Q9.1 への独立的な攻撃（別実装・別探索木）: 完全 DFS の校正は W(3,3) m=3 を 17 ノードで非存在と決定し、W(3,5) m=3 を 8,055 ノードで発見し、W(3,7) m=1,7 を各 29,610 ノードで非存在と決定する（Thas の機械的再確認）。Singer 軌道（25 点 × 16 個）では m ごとに完全に解け、m=1:0, 2:4, 3:0, 4:6, 5:0, 6:4, 7:0 —— これは K1653 の『4 個の 2-ovoid・0 個の 3-ovoid』を独立実装で確認し、m=1,4,5,6,7 まで拡張する。Sp(4,7) の巡回部分群 45 個（位数 6〜56、軌道数 16〜100）については軌道部分集合問題を全数解いて 3-ovoid は 0 個（44/45 完走）。**しかし同じエンジンは W(3,7) の m=2 と m=4 を冷間開始 20 分で見つけられない**（既知の 2-ovoid・hemisystem があるのに）ので、m=3 の『見つからない』は証拠にならない。fan 分解の構造測定（P₀ ∈ S と fan を固定すると P₀^⊥ の 57 点が全て決まるが、他の 392 直線はその平面と 1 点で交わるので何も強制しない）と、完全 fan 列挙に 3.78×10¹⁶ ノード ≈ 10⁵ core-year が要るという下限見積りを記録する"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- independent exact-cover attack on Q9.1 with a different search tree
- Singer orbits at q=7 resolve to 0 2 0 4 0 6 0 by m
- K1653 independently confirmed by a second implementation
- 45 cyclic subgroups of Sp(4,7) admit no invariant 3-ovoid
- cold-start DFS misses the known 2-ovoids and hemisystem at q=7
- fan decomposition has no propagation and needs 10^5 core-years
- W(3,7) incidence rank is 225 over F2 and F7 alike
relations:
- type: verifies
  target: K1653
  note: "K1653 は位数 25 の軌道 16 個（各 25 点）で 3-ovoid が 0 個、2-ovoid が各要素にちょうど 4 個であることを記録した。本項の別実装（C の完全 DFS + 別探索木の Python 参照実装）が同じ 16 軌道で m=2 が 4 個・m=3 が 0 個と独立に結論し、さらに m=1,4,5,6,7 を加えて完全な表にした。数値が一致したので K1653 の採用根拠が強くなる"
- type: related
  target: K1694
  note: "本項のエンジンも接続行列の rank が F₂ と F₇ の両方で 225、零空間が 175 次元で LP が 3/8·1 で実行可能であることを独立に確認した。これは K1694 の一様点定理（box 緩和はどの m でも空でない）の別経路の確認にあたる"
- type: related
  target: K1690
  note: "K1690 は並列 Gibbs が q=7 の規模で既知解を見つけられないことを校正で示した。本項は同じ事実を全く別のアルゴリズム（完全 DFS の冷間開始）で再現する: W(3,7) の m=2 と m=4 は既知だが 20 分では見つからない。二つの独立手法が同じ壁に当たっているので、q=7 の規模は局所探索・素朴 DFS の双方に対して強すぎる"
- type: related
  target: K1692
  note: "K1692 が明示構成した W(3,7) の 3-cover は、本項が定めた『負の対照』の直線側の実体である。本項のエンジンは点側しか回していないので、この 3-cover を side=line で再発見できるかは未検証。K1691(7) の要求は満たされていない"
artifacts:
- path: research/experiments/q91-independent-attack-20261205/w37.py
  role: source
  note: "自前の GF(7) と交代形式 B(x,y)=x0y2−x2y0+x1y3−x3y1 から W(3,q) を構成。400 点・400 直線・各 8 点・各 8 本・2 点に高々 1 直線を assert（1.4 秒）"
- path: research/experiments/q91-independent-attack-20261205/verify_solution.py
  role: verifier
  note: "解の検証器。点の座標だけを読み、79,800 個の点対から 2-空間を作り直して等方なものだけを残し、接続を再計算してヒストグラムを assert する。探索コードと一切共有しない"
- path: research/experiments/q91-independent-attack-20261205/search.c
  role: solver
  note: "厳密 DFS。exactly-m 伝播（直線に m 点入れば残りは除外、直線から q+1−m 点除外されれば残りは採用）と min C(free,needed) 分枝。search_fast.c と同一インスタンスでノード数が完全一致することを校正で確認"
- path: research/experiments/q91-independent-attack-20261205/pyref.py
  role: solver
  note: "別の探索木による Python 参照実装。W(3,3) m=3 で 59 ノード（C 版は 17）と、同じ結論を違う木で出す"
- path: research/experiments/q91-independent-attack-20261205/output/singer.json
  role: data
  note: "Singer 軌道の完全な表。16 軌道すべてサイズ 25。m=1:0（10 ノード）、m=2:4（144）、m=3:0（141）、m=4:6（347）、m=5:0（141）、m=6:4（153）、m=7:0（10）。全 m で complete=true"
- path: research/experiments/q91-independent-attack-20261205/output/invariance.json
  role: data
  note: "Sp(4,7) の巡回部分群 45 個（位数 6〜56、軌道数 K=16〜100）についての軌道部分集合問題の全数結果。3-ovoid は 0 個、44/45 が complete=true、残り 1 個は位数 8・100 軌道（サイズ 4）で上限打ち切り"
- path: research/experiments/q91-independent-attack-20261205/output/fan_ladder.json
  role: data
  note: "fan 分解の費用模型。上限 10⁶ ノードで 40/40 が打ち切り、必要ノード数の下限 3.78×10¹⁶、16 コアで 6,549 年。上限を下げると下限も下がる（2×10⁵ で 1,591 年、2×10⁴ で 153 年）ので、これは測定点に依存する下限であって証明ではない"
- path: research/experiments/q91-independent-attack-20261205/output/verifications.json
  role: data
  note: "座標だけから再検証した 17 個のオブジェクト（2-ovoid と 4-ovoid）の結果。17/17 通過"
- path: research/experiments/q91-independent-attack-20261205/RUNS.md
  role: log
  note: "全走行のコマンド・ノード数・秒数。総計 15,120 core-second ≈ 4.2 CPU-hour（wall 約 1.5 時間）"
scope: "q=7（および校正用の q=3,5）に限定した計算。**Q9.1 は未決のままで、本項は存在も非存在も主張しない。**軌道部分集合問題の結果は『その群で不変な解が無い』ことだけを意味し、非不変な解の非存在を意味しない。45 個の巡回部分鎖は Sp(4,7) の部分群のごく一部であり、全ての部分群を覆わない。fan 分解の費用見積りは標本 176 個・打ち切り上限依存の下限であって、完全列挙の非実現性の証明ではない。本項の数値は lane の JSON から読んだもので、私は engine を再実行していない（K1653 との一致は lane の独立実装どうしの一致として扱う）。"
evidence: |
  **(1) 実装の独立性与**: 4 系統の engine。C の厳密 DFS 2 本（`search.c`,
      `search_fast.c`）が同一インスタンスで**ノード数まで一致**、別探索木の
      Python 参照実装 `pyref.py`、そして探索コードと一切共有しない検証器
      `verify_solution.py`（点対 79,800 個から 2-空間を作り直す）。

  **(2) 校正（これが負の主張を許すかどうかを決める）**:
      ```
        W(3,3) m=3   no 3-ovoid           17 nodes    complete
        W(3,3) m=2   432 two-ovoids      805 nodes    complete
        W(3,5) m=3   found, 78 points  8,055 nodes
        W(3,7) m=1   0 (Thas)         29,610 nodes    complete
        W(3,7) m=7   0 (Thas)         29,610 nodes    complete
        W(3,7) m=2   NOT found 20 min  31.5M nodes    incomplete
        W(3,7) m=4   NOT found 20 min  21.5M nodes    incomplete
      ```
      **最後の 2 行が決定的**である: `W(3,7)` の 2-ovoid と hemisystem は存在が
      既知なのに、同じ engine と同じ予算では冷間開始から見つからない。
      よって m=3 の『見つからない』は証拠として使えない。K1690 の校正と
      同じ結論を、全く別のアルゴリズムで独立に得たことになる。

  **(3) Singer 軌道の完全な表（実行、`singer.json`）**: 位数 50 の Singer 元の
      点軌道は 16 個すべてサイズ 25（16·25 = 400）。軌道の合併だけを候補に
      すると各 m で全数探索でき、
      ```
        m:      1    2    3    4    5    6    7
        count:  0    4    0    6    0    4    0
        nodes: 10  144  141  347  141  153   10
      ```
      すべて `complete = true`。**m=2 が 4 個・m=3 が 0 個という K1653 の数値が
      別実装で再現され**、さらに m=1,4,5,6,7 が埋まった。m と 8−m の対称
      （count(2)=count(6)=4、count(4)=6 で自己双対、count(1)=count(7)=0、
      count(3)=count(5)=0）は補集合の対称性と整合する。Singer 不変な spectrum は
      **ちょうど偶数 m** である。

  **(4) 45 個の巡回部分群（実行、`invariance.json`）**: `Sp(4,7)` の巡回部分群
      45 個（位数 6〜56、軌道数 K = 16〜100）について軌道部分集合問題を全数解き、
      **不変な 3-ovoid は 0 個**。44/45 が `complete = true`、残る 1 個は位数 8・
      100 軌道（サイズ 4）で上限打ち切り。校正として Singer 族では既知の
      2-ovoid・4-ovoid を正しく見つけているので、機構は正しい。

  **(5) fan 分解の構造測定（実行）**: `P₀ ∈ S` と、`P₀` を通る 8 直線それぞれに
      S 点を 2 個ずつ選ぶ「fan」を固定すると、`P₀^⊥` の 57 点はすべて決まる。
      ところが **他の 392 直線はその平面とちょうど 1 点で交わる**ので、
      決定済みの点が各直線に与える情報は 1 個だけで、**完全な fan でも
      決まる直線は 0 本**（実測）。残る問題は 343 点・392 直線で、
      112 直線があと 2 点、280 直線があと 3 点を要する
      （112·2 + 280·3 = 1064 = 8·133）。これが fan 分解に伝播が無い理由である。

  **(6) 費用の下限見積り（`fan_ladder.json`）**: fan を一様に標本すると、
      上限 10⁶ ノードで **40/40 が打ち切り**。そこから必要ノード数を
      3.78×10¹⁶ 以上と見積り、16 コアで 6,549 年。上限を下げると見積りも
      下がる（2×10⁵ で 1,591 年、2×10⁴ で 153 年）ので、これは
      **測定点に依存する下限であって証明ではない**。総計算量は
      15,120 core-second ≈ 4.2 CPU-hour。

  **(7) 線形証明の不在（独立確認）**: 接続行列の rank は F₂ でも F₇ でも 225、
      零空間は 175 次元で `3/8·1` が実行可能。K1694 の一様点定理と同じ結論を
      別経路で確認したことになる。

  **(8) 未検証のまま残したこと**: 本項の数値は lane の JSON から読んだ。
      私は engine を再実行していない。また K1692 の 3-cover を
      `side=line` で再発見できるかは試していないので、K1691(7) が要求する
      負の対照は未整備のままである。
---

## 測定量

独立実装による `q=7` の完全 DFS の校正（`W(3,3)` `m=3` を 17 ノードで非存在、
`W(3,5)` `m=3` を 8,055 ノードで発見、`W(3,7)` `m=1,7` を各 29,610 ノードで
非存在）、Singer 16 軌道（各 25 点）での全 `m` の完全な表（0,4,0,6,0,4,0）、
`Sp(4,7)` の巡回部分群 45 個で不変 3-ovoid が 0 個（44/45 完走）、fan 分解に
伝播が無いことの測定と費用の下限見積り。

## 範囲と限界

**Q9.1 は未決のままで、本項は存在も非存在も主張しない。**軌道部分集合問題の
結果は「その群で不変な解が無い」ことだけを意味する。45 個は `Sp(4,7)` の部分群の
ごく一部である。費用見積りは打ち切り上限に依存する測定であって非実現性の証明では
ない。数値は lane の JSON から読んだもので、engine は再実行していない。
