---
id: K2240
title: "d次元モーメント曲線の球面ゲームの完全理論: (A) 崩壊定理 — d≥3 では 2d 相異点が共球になることはない（球面多項式の t^{2d-2} 係数が +1 に固定される一方 e₁=0 は恒等式 e₂=(e₁²−Σt²)/2 ≤ 0 を強制し e₂=1 と矛盾）ので球面は γ_d と高々 2d−2 実点で交わり禁止配置なし ⟹ s^{(d)}(n)=2n+1・d=2（放物線盤）が非自明な唯一の次元。(B) 固定ノルム族 G_d(s₀,c)（摂動曲線 (t,t²,t³+at) の球面ゲーム、禁止=2d点組で Σt=s₀ ∧ Σt²=c、c=−2−4a）の剛性 — d≥3 の飽和 safe k 点集合は 2n+1 ≤ k + 2C(k,2d−2)/(2d−1)（資格 τ の条件が x の2次式で各 B に ≤2 解・各 τ は q=s₀−Στ の1点のみを block）。d=2 では不成立（出版 n=25 k=9 証人が 51 > 9+2C(9,2)/3=33 で違反・正しい d=2 類似は K2200 鳩の巣 m−k ≤ C(k,3)）。(C) 骨格定理 — 各 G_d(s₀,c) は禁止集合・資格 τ・droppable がすべて |t| ≤ √c で有界のため有限計算で完全可解で、n ≥ n₀(s₀,c) で s(n) = 2n+1−D∞ が厳密に成立（D∞ は条件 (a) 全禁止 F が D と交わる (b) 各 q∈D に証人 τ_q ⊆ board∖D を満たす最大 |D| の有限最適化）。真の安定化長はちょうど n₀ で安定化後は傾き2の直線が永続 — d=2 の √n 型成長との二分法の機構は資格条件の第2項（ノルム）の有無"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, maximal-safe, variants, parabola, d-dimensional, stabilization-length, counting-bounds]
aliases:
- sphere collapse theorem for the moment curve: no 2d distinct cospherical points for d>=3, sphere meets gamma_d in at most 2d-2 real points, hence no forbidden configurations and s^{(d)}(n)=2n+1
- d=2 (parabola board) is the only nontrivial dimension of the pure moment curve sphere game; the t^{2d-2} coefficient of the sphere polynomial is fixed to +1 for d>=3 but absorbed by the center coordinate for d=2
- fixed-norm family G_d(s0,c): perturbed curve (t,t^2,t^3+at) sphere game has forbidden sets {sum t = s0, sum t^2 = c} with c = -2-4a; rigidity bound 2n+1 <= k + 2C(k,2d-2)/(2d-1) for saturated safe k-sets (d>=3), failing at d=2 where the correct analog is the K2200 pigeonhole m-k <= C(k,3)
- skeleton theorem: every G_d(s0,c) is finitely solvable; for n >= n0(s0,c) exactly s(n) = 2n+1 - D_inf (slope-2 line forever), the true stabilization length is n0; dichotomy vs the d=2 sqrt-type growth
relations:
- type: related
  target: K2200
  note: "定理Bは d≥3 における K2200 鳩の巣必要条件 m−k ≤ C(k,3) の精密化（因子 2/(2d−1)、資格条件の2次性による）。d=2 では資格 τ が非有界（全3点組）のため骨格も定理Bも成立せず、s(n) は √n 型（K2191 予想は n=25 で反例済み）— 次元二分法の d=2 側"
- type: related
  target: K1742
  note: "既存 d 次元レーン（二値超立方体・箱盤の共円4点・Sidon 特徴づけ）と本項は別ゲーム: あちらは格子点盤、こちらは曲線上の点盤（モーメント曲線）。R_d 公式・Sidon 容量には影響しない"
- type: related
  target: K1939
  note: "列予算定理の「安定化長」テーマの曲線盤版: 本項では安定化長が n₀(s₀,c) として明示され、安定化後の s(n) が傾き2の直線と完全に決定される（閾値の非構成的評価ではなく有限最適化による厳密値）"
- type: extends
  target: K2226
  note: "d=2 予算プログラム（budget-0/1/2 moment 法・K2223/K2226/K2234）を d≥3 へ一般化した位置づけ: d≥3 では予算が有限骨格に崩壊し、予算計算が D∞ の一発計算に置き換わる"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/README.md
  role: proof
  note: "定理A・B・骨格定理の証明概略と機械検証構成（V1-V6）・ゲーム定義・エピステミクス"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/ddim_sphere_collapse.py
  role: verifier
  note: "定理A機械検証: 恒等式 random 検証・d=3 の e₁=0∧e₂=1 不存在の全数確認・Sturm 連鎖（Fraction 厳密）による球面×γ₃ 実根数 ≤4 の 400 例確認・d=4 ≤6・d=2 対照。ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/fixednorm_skeleton.py
  role: verifier
  note: "骨格定理の実装: 禁止集合・資格対・droppable の有限列挙と D∞ 最大化解の全探索"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/collapse_verify.log
  role: data
  note: "定理A機械検証ログ（fails=0 ALL PASS）"
---

## 命題

放物線盤（γ₂(t)=(t,t²) 上の零点4点組禁止ゲーム）の d 次元類似として、
純モーメント曲線 γ_d(t)=(t,t²,…,t^d) 上の球面ゲームを定めると:

### 定理A（崩壊定理、全称）

d ≥ 3 のとき 2d 個の相異なる実点 γ_d(t₁),…,γ_d(t_{2d}) は決して共球にならない。
したがって球面は γ_d と高々 2d−2 個の実点で交わり、d≥3 のモーメント曲線盤
（任意の有限 t 集合上のゲーム）に禁止配置は存在しない。よって s^{(d)}(n) = 2n+1
（飽和 safe 集合は盤面全体のみ、ゲームは trivially 先手勝ち）。d=2 が非自明な
唯一の次元である。

証明: 球面 Σxᵢ²+Σuᵢxᵢ+w=0 の γ_d 制限は p(t)=t^{2d}+t^{2d−2}+（低次項）。
2d 相異点が共球なら p=Π(t−tᵢ) なので e₁=0 ∧ e₂=1。恒等式
e₂=(e₁²−Σt²)/2 により e₁=0 ⟹ e₂=−Σt²/2 ≤ 0 < 1 で矛盾。2d−1 実根なら
残り1根も実根（実係数の非実根は共役対）なので交点数 ≤ 2d−2。d=2 では
t² 係数が中心座標 u₂ で吸収され自由であり e₁=0 のみが残る（放物線盤）。

### 定理B（固定ノルム族の剛性、全称・d≥3）

G_d(s₀,c)（禁止 = Σt=s₀ ∧ Σt²=c なる 2d 点組）の飽和 safe k 点集合は
2n+1 ≤ k + 2C(k,2d−2)/(2d−1) を満たす。資格 τ（|τ|=2d−1,
Σt²(τ)+q²=c, q=s₀−Στ）の条件は固定 B に対する x の2次式（leading 2）で
各 B に ≤2 解、各資格 τ は1点のみを block する。d=2 では全3点組が資格で
この精密化は不成立（出版 n=25 k=9 飽和証人が 51 > 33 で違反・機械確認済み）。
d=2 の正しい類似は K2200 の鳩の巣 m−k ≤ C(k,3)。

### 骨格定理（有限性・完全可解性、全称）

各 G_d(s₀,c) について禁止 2d 点組・資格 τ・droppable はすべて |t| ≤ √c で
有界。n ≥ n₀(s₀,c)（骨格要素の最大座標）で s(n) = 2n+1 − D∞ が厳密に成立。
D∞ は (a) 全禁止 F が D と交わる (b) 各 q∈D に証人 τ_q ⊆ board∖D、を満たす
最大 |D|（D ⊆ droppable）で有限最適化により明示計算できる。
真の安定化長は n₀(s₀,c)、安定化後は傾き2の直線が永続する。
d=2 では資格 τ が非有界のため骨格が無限で s(n) は √n 型 — 二分法の機構は
禁止条件の第2項（ノルム）の有無そのものである。

## 幾何的動機

摂動曲線 γ_a(t)=(t,t²,t³+at)（d=3）の球面ゲームは G₃(0,−2−4a) に一致する
（球面多項式 t⁶+(1+2a)t⁴+u₃t³+(1+u₂)t²+(u₁+au₃)t+w と Π(t−tᵢ) の係数比較で
e₁=0 ∧ e₂=1+2a、e₃..e₆ は自由係数で吸収）。a=0 は c=−2<0 で不可能（定理A）。
奇数 c は t²≡t (mod 2) より Σt²≡Σt=s₀ (mod 2) で不可能。

## 根拠

- 定理A/B/骨格定理は上記の紙証明（README §2-4）。
- 機械検証: V1 恒等式・V2 d=3 全数不存在・V3 Sturm による実根数 ≤4（400例）・
  V4 d=4 ≤6（200例）・V5 d=2 対照（collapse_verify.log ALL PASS）。
- 骨格定理の census による独立交差: 19 ゲーム × n∈{n₀,n₀+1} の 38 点で全一致
  （K2241・crosscheck.log fails=0）。

## 限界

- 定理Aは純モーメント曲線に限る。摂動族（固定ノルム）は非自明で、その完全解は K2241。
- 定理B・骨格定理は G_d(s₀,c) 族（曲線上の点盤）に限り、格子点盤の d 次元ゲーム
  （K1742-K1744）には適用されない。
- D∞ の c→∞ での漸近挙動は未確定（K2241 の観察: c≤118 で D∞ は 6 まで増加）。
- 11×11 空盤・標準盤の勝敗には無関係。verdicts 不消費。
