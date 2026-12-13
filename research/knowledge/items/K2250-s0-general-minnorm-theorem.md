---
id: K2250
title: "一般化最小ノルム定理（全 d≥2・全 s₀∈ℤ・完全証明）: Σt=s₀ を満たす 2d 個の相異なる整数の Σt² 最小値 N_d(s₀) は一意の witness T_d(s₀) で達成される。witness は s₀ ≡ d (mod 2d) のとき 2d 連続整数（単一ブロック）、それ以外のとき 2d+1 連続整数から内部 1 点を除いた集合（k = (d−s₀) mod 2d 番目の点を除去）で、各 (d, s₀) に候補がちょうど1つ存在する。準周期性 N_d(s₀+2d) = N_d(s₀)+2s₀+2d（witness は +1 並行移動）と鏡映対称 N_d(−s₀)=N_d(s₀) が従属。s₀=0 では K2244（N=d(d+1)(2d+1)/3・witness {±1,…,±d}）に帰着"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- generalized minimal-norm theorem (all d, all s0, fully proved): the minimum of sum t^2 over 2d distinct integers with sum t = s0 is attained by a unique witness; single block iff s0 = d mod 2d, otherwise 2d+1 consecutive integers minus one interior point at position k = (d-s0) mod 2d
- proof structure: end-block exchange (u,v)->(u+1,v-1) is sum-preserving for arbitrary s0, forcing minimizers into the candidate class (single block or 2d+1-minus-interior); the residue arithmetic (single-block sum = d mod 2d, two-block sum = d-k mod 2d) leaves exactly one candidate per (d, s0), hence uniqueness
- quasi-periodicity N_d(s0+2d) = N_d(s0) + 2 s0 + 2d with witness translation, and mirror symmetry N_d(-s0) = N_d(s0)
- machine verification V1-V6 ALL PASS: exhaustive window enumeration (|t| <= isqrt(N)+1) for d=2..6 and s0 in [-d-2, d+2] finds exactly one minimizer (the witness) per (d, s0); naive cross-check of the enumerator
relations:
- type: extends
  target: K2244
  note: "K2244 は s0=0（零和）の場合。本項は全 s0∈ℤ に拡張し、K2244 の witness {±1,…,±d} が s0=0 レジッド（k=d・m=−(d+1)）の公式に一致することを確認"
- type: related
  target: K2243
  note: "d=4 の走査で c<60 全剛性・c=60 が最初の非自明ゲームだった観察は本定理の d=4・s0=0 instance"
- type: related
  target: K2252
  note: "本定理の一意性が first-game 完全決定（剛性の下界と c=N_d(s0) での D∞=d∞=1）の基盤"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/s0_minnorm_theorem.py
  role: verifier
  note: "V1: 網羅窓完全列挙で最小性+一意性（d=2..6・65 組）・V2: 候補公式 d=2..12・V3: 準周期性・V4: 鏡映・V5: 交換補題 1400 例・V6: |s0|>2d スポット"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/cross_check_naive.py
  role: verifier
  note: "列挙器 all_sets_norm_le の naive 全数列挙との交叉（15 組・要素単位一致）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/s0_minnorm_check.log
  role: data
  note: "V1–V6 ALL PASS ログ"
---

## 定理

d ≥ 2, s₀ ∈ ℤ とする。2d 個の相異なる整数 t で Σt = s₀ を満たすものの
Σt² の最小値 N_d(s₀) は**一意の witness T_d(s₀)** で達成され、
T_d(s₀) は次の明示公式で与えられる:

- **s₀ ≡ d (mod 2d)**: T = {m+1, …, m+2d}（2d 連続整数）、
  m = (s₀ − d(2d+1))/(2d)。
- **それ以外**: k = (d − s₀) mod 2d ∈ [1, 2d−1] として
  T = {m+1, …, m+k} ∪ {m+k+2, …, m+2d+1}
  （2d+1 連続整数から内部の点 m+k+1 を除く）、
  m = (s₀ + k + 1 − (2d+1)(d+1))/(2d)。

さらに準周期性 N_d(s₀+2d) = N_d(s₀) + 2s₀ + 2d（witness は T_d(s₀)+1）と
鏡映対称 N_d(−s₀) = N_d(s₀)（witness は −T_d(s₀)）が成り立つ。

## 証明

最小化集合 T の存在: Σt² ≤ N_d(s₀) なら各 |t| ≤ isqrt(N_d(s₀)) なので
候補は有限個。T を極大連続ブロックに分解する。

**(i) 候補クラス**: r ≥ 3、または r = 2 かつギャップ ≥ 2 のとき、
最初のブロック top u と最後のブロック bottom v の交換
(u,v)→(u+1,v−1) は**和を保存し**（(u+1)+(v−1) = u+v・s₀ 不問）、
u+1, v−1 ∉ T・u+1 ≠ v−1（r≥3 は v−u≥4、r=2 ギャップ≥2 は v−u≥3）で
2d 相異性を保ち、Σt² を 2(u−v+1) ≤ −4 だけ厳密減少させる。最小性に矛盾。
よって最小化集合は単一ブロックか「2d+1 連続から内部 1 点を除く」型。

**(ii) 候補はちょうど1つ**: 単一ブロックの和は 2dm + d(2d+1) ≡ d (mod 2d)
（m について単調）。2d+1-minus-1 型（第1ブロックサイズ k ∈ [1, 2d−1]）の和は
(2d+1)(m+d+1) − (m+k+1) ≡ d−k (mod 2d)（m について単調）。
和 = s₀ の解は: 単一ブロックは s₀ ≡ d (mod 2d) のときちょうど1つ、
2d+1-minus-1 型は k ≡ d−s₀ (mod 2d) ∩ [1, 2d−1] が s₀ ≢ d (mod 2d) のとき
ちょうど1つ（s₀ ≡ d では解なし）。よって各 (d, s₀) の候補はちょうど1つで、
それが一意の最小化集合である。∎

準周期性: t→t+1 は和 s₀ の集合から和 s₀+2d への全単射で
norm(T+1) = norm(T) + 2s₀ + 2d。鏡映: t→−t で (s₀, norm) → (−s₀, norm)。

## 機械検証（ALL PASS）

- **V1**（d=2..6・s₀ ∈ [−d−2, d+2]・65 組）: 網羅窓 [|t| ≤ isqrt(N)+1] で
  norm ≤ N かつ和 s₀ の 2d 集合を枝刈り DFS で完全列挙し、
  **各 (d, s₀) ちょうど1組・witness と一致**（最小性と一意性の直接確認）。
- **V2**（d=2..12・s₀ ∈ [−6d, 6d]）: 公式 witness のサイズ・相異・和・
  ブロック形状（単一 ⟺ s₀≡d・2ブロック gap1）。
- **V3/V4**: 準周期性・鏡映（N と witness の変換）。
- **V5**: 交換補題の計算内容（1400 ランダム非候補集合で和保存・相異保存・
  厳密減少・ギャップ前提 v−u≥3/4 を確認）。
- **V6**: |s₀| > 2d の追加網羅スポット（20 組）。
- **X**: 列挙器の naive 全数列挙交叉（15 組・要素単位一致）。

## 帰結

各 (d, s₀) の最初の非自明ゲームは c = N_d(s₀)（K2252 で完全決定）。
d=3 のレジッド別最初値: r=0: 28（K2241）, r=1: 27, r=2: 24, r=3: 19,
r=4: 26, r=5: 31（K2253 走査で確認）。単一ブロックレジッド s₀ ≡ d (mod 2d)
が各次元で最小の N_d を持つ（N_d(d) = d(d+1)(2d+1)/3 − d²）。

## 限界

- 定理は全称（紙証明+機械検証）。V1 の網羅列挙は d ≤ 6（証明は全 d をカバー）。
- 第2ノルム以降は K2251。μ₃ 以降の一般構造は未解決。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
