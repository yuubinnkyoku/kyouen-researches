---
id: K1513
title: "W(3,7) の現状: K(1) ∈ [33,43]（新下界 33、H は Heisenberg Cayley グラフ）、τ ∈ [53,55]、二重平面の外側 F ≤ 14 では最小 55 のまま"
kind: proposition
status: computed
topics: [geometry, maximum-safe, search-methods, statistics]
aliases:
- K(1) of W(3,7) is between 33 and 43
- Heisenberg Cayley graph for W(3,7)
- status of tau(W(3,7))
relations:
- type: related
  target: K1512
  note: 二重平面の外側 f 点の理論（q=7 では F ≤ 14 で最小 55）
- type: related
  target: K1514
  note: モーメント恒等式（E の下界）
- type: related
  target: K1477
  note: q=5 の K(1) = 18 と同じ縮約（Aut 点推移 → K(1) = 1 + α(H)）
artifacts:
- path: research/experiments/w37-k53-20261202/independent_k1/SUMMARY.md
  role: data
  note: K(1) の MILP（343 変数で 1100 秒、incumbent 32 → 33 点、双対界 45）と 33 点 witness
- path: research/experiments/w37-k53-20261202/independent_k1/witness.json
  role: certificate
  note: 33 点 partial ovoid（座標と board.txt の 2 経路で検証）
- path: research/experiments/w37-k53-20261202/independent_k1/cayley_check.json
  role: verifier
  note: H が Heisenberg Cayley グラフであること（58,653 対で 0 mismatch）
- path: research/experiments/w37-k53-20261202/independent_dp_plus_f/results/exact_all_Z_q7_partial.json
  role: certificate
  note: 外側 F 点まで許したときの最小（F ≤ 14 で 55、全 Z を一度に）
- path: research/experiments/w37-k53-20261202/independent_dfs/REPORT.md
  role: data
  note: k=53 の完全 DFS（86 軌道すべて時間切れ）、k=51 の完全 UNSAT（154M ノード）、軌道ごとの W0
- path: research/experiments/w37-k53-20261202/independent_k54/SUMMARY.md
  role: data
  note: k=54/53 の局所探索（best uncovered 7/14、mu は 35 から下がらない）とバグ撤回の記録
scope: W(3,q) の q=7（400 点、400 直線、8 点/直線、srg(400,56,6,8)）における K(1)（最大 partial ovoid）、τ（ブロッキング数）、および二重平面から外れた点を許したときの最小値。
evidence: K(1)：Aut = Sp(4,7) は点推移（400 個の transvection で軌道 400/400）なので K(1) = 1 + α(H)、H は p0 と非共線な 343 点上の誘導グラフで 48 正則（8232 辺）。H はアフィン座標 x1 ≠ 0 の模型と一致し、Heisenberg 群 H_3(F_7) 上の Cayley グラフ Cay(H_3(F_7), {(0,w)}) に他ならない（58,653 対で 0 mismatch、スペクトル 48^1, 6^168, (−1)^48, (−8)^126）。MILP（HiGHS、343 変数、8232 辺 + 392 クリーク行）は 1100 秒で incumbent α(H) = 32（= 33 点）・双対界 45 で時間切れ、400 変数版はさらに弱い。よって 33 ≤ K(1) ≤ 43（上界は Tallini の q²−q+1 = 43 のまま）。33 点 witness は座標から（495 対すべて B ≠ 0）と board.txt から（各直線高々 1 点、ヒストグラム {0:136, 1:264}）の 2 経路で検証。較正：q=2,3,5 で 5, 7, 18（q=5 は K1477 と一致）。τ：53 ≤ τ ≤ 55 のまま（下界は Klein–Metsch 2005 Thm 1.3 を q=7 に代入、上界は二重鉛筆構成）。二重平面の外側を F 点まで許した厳密 ILP（全 Z を一度に扱う）で F ≤ 14 では最小 55 のまま（q=5 は F ≤ 16 で 29、q=3 は F ≤ 18 で 11 と較正）。局所探索は k=54 で未被覆 7、k=53 で 14 が最良（= 7(55−k) の二重鉛筆 attractor）、横断の未被覆本数 u は 35 から下がらない（1 億ムーブ）。
---

# W(3,7) の現状

## K(1)（最大 partial ovoid）: 33 ≤ K(1) ≤ 43（LP では閉じない）

- `Aut(W(3,7)) = Sp(4,7)` は点推移（400 個の symplectic transvection で軌道 400/400）。
  よって `K(1) = 1 + α(H)`、`H` は固定点 `p0` と非共線な **343 点**上の誘導グラフ。
- `H` は 343 頂点・8232 辺・**48 正則**（各頂点は 56 個の共線相手のうち `μ = 8` 個が `perp(p0)` 内）。
- **構造**: `H` はアフィン座標 `x1 ≠ 0` の模型と一致し、Heisenberg 群 `H_3(F_7)` 上の
  Cayley グラフ `Cay(H_3(F_7), {(0,w)})` に他ならない（58,653 対で 0 mismatch、
  スペクトル `48^1, 6^168, (−1)^48, (−8)^126`）。q=5 でも H は Heisenberg 群の Cayley グラフだった。
- MILP（HiGHS、343 変数 + 392 クリーク行）: 1100 秒・68,609 ノードで incumbent `α(H) = 32`
  （= 33 点の partial ovoid）・双対界 45。**閉じない**。400 変数版はもっと弱い（双対界 46〜49）。
- したがって **33 ≤ K(1) ≤ 43**（上界は Tallini の `q²−q+1` のまま）。33 点 witness は
  座標から（495 対すべて `B ≠ 0`）と `board.txt` から（各直線高々 1 点、`{0:136, 1:264}`）の
  2 経路で検証。4 つの独立探索がすべて 33 で止まり、34 は見つからない。
- 較正: 同じコードで q=2 → 5、q=3 → 7、q=5 → 18（K1477 と一致）。

### LP/スペクトルでは閉じない理由（判明）

`perp(p0)∖{p0}` の 56 点それぞれに対し、その点を通る 49 本の直線が `H` を 49 個の 7-クリークに分割する。
したがって `alpha(H) ≤ 49` で、LP（辺 + クリーク行）はその 49 を**達成**してしまう。
48 と 31 の 17 単位のギャップは LP/スペクトルには見えず、分枝限定でしか詰まらない。
294 変数版（`G1 = {t ≠ 0}`）でも `alpha(G1) ∈ [31,45]`、`K(1) ≤ 47` で Tallini の 43 が最良のまま。
なお「2 つ目の頂点を固定する」簡約は**無効**（安定化群の軌道が 144,144,3,3 で、最大軌道の外に 150 点残る）。

## τ（ブロッキング数）: 53 ≤ τ ≤ 55 のまま

- 下界 53 は Klein–Metsch 2005 Thm 1.3 を q=7 に代入したもの（論文は q 一般のみ、表はない）。
- 上界 55 は二重鉛筆構成（K1483）。
- **二重平面の外側 F 点を許した厳密 ILP**（`C ⊆ D∪Z ⟺ C∖D ⊆ Z` を使い全 Z を一度に扱う）で
  `F = 0..14` のどこでも最小 55。よって 53/54 点集合は **どの共線二重平面の外側にも 15 点以上**を
  持たねばならない。較正: q=5 は F ≤ 16 で 29、q=3 は F ≤ 18 で 11（F=18 は τ(W(3,3)) = 11 の再導出）。
- 局所探索: k=54 で未被覆 7、k=53 で 14 が最良（= `7(55−k)` の二重鉛筆 attractor）。
  横断の未被覆本数 `u` は 1 億ムーブでも 35 から下がらない（必要は k=53 で 21、k=54 で 28）。
- **完全 DFS（C、4 つの健全な枝刈り）**: k=53 の 86 軌道は 1 軌道あたり 4.0×10⁷ ノードの上限で
  **86/86 時間切れ**（計 3.44×10⁹ ノード）、深掘りでは 14 軌道を 5.8×10⁸ ノードずつ
  （計 8.18×10⁹）、総計 **1.3×10⁴ 万ノード超でも 53 点は見つからない**。
  重要な副産物: 枝刈りの「重なり予算」は軌道ごとに `W0 = |covE| ∈ {19,20,21}`
  （5/20/61 軌道）で、定数 21 を使う前回の実装は 25 軌道で誤りだった。
  k=51（m=1、τ ≥ 53 から不可能）は **154,476,546 ノード・468 秒で完全 UNSAT**
  — 「51 点は存在しない」の機械による独立再導出で、UNSAT 経路の検証にもなる。
  数え上げ枝刈りが効き始める深さが k=51 で約 10.5、k=53 で約 18 なので、
  素直な完全探索は 1 軌道あたり ~10¹⁵ ノード（~8 コア年）必要と見積もられる。
- **長時間 CDCL の結果（決着せず）**: 86 軌道 × 1200 秒 wall・14 ワーカーで走らせ、
  **56/86 軌道がすべて UNKNOWN**（1200 秒で得られるのは ~8M conflict で、30M の上限には届かない）。
  生存解析（42 走行で 0 解決、rule of three）では **1 軌道あたりの中央値 ≥ 70.5M conflict（95% 下界）**
  が必要で、これは 14 ワーカーで ~40 時間に相当する。よってこの掃引では決着しない。
  コントロール（5 点 extra の 55 点集合が SAT、0 点が UNSAT）は独立実装で再現済み。
- なお「MILP で τ ≥ 54」は無理: 分数解 `x = (1/8)·1` のせいで LP 下界はどのカットでも 50、
  二重平面の数え上げも KlM を改善できない（K1512 定理 S）。

## 文献

- `τ(W(3,7))` の厳密値は記録がない。Klein–Metsch 2005 は q 一般の不等式のみで、
  論文内に q=3,5,7 の表も数値もない。
- `τ(W(3,3)) = 11` と `q²+q−1` 構成は Govaerts 2003（Thm 5.5.1 / 5.5.2、後者は
  `W_{2n+1}(q)` で `q^{n+1}+q^n−q^{n−1}`）。`Q(4,q)` 側の数値（De Winter の 28、
  Cimráková–Fack の `q²+q−2`）は双対の別問題で `W(3,q)` のブロッキング集合ではない。
