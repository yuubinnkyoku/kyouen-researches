---
id: K2252
title: "first-game 完全決定と並行移動共変性（全 d≥3・全 s₀∈ℤ・完全証明）: (i) c < N_d(s₀)（c≡s₀ mod 2）の G_d(s₀,c) は剛性で s(n)=2n+1。(ii) c = N_d(s₀) の G_d(s₀,c) は禁止集合が witness T_d(s₀) のみ（一意）で、資格は (T∖{q}, q) のみ・droppable = T・valid D は T のシングルトン恰好・D∞ = d∞ = 1・n₀ = max|T| で s(n) = K(n) = 2n（n ≥ n₀）。(iii) t→t+m により G_d(s₀,c) の骨格（禁止・資格・droppable・D∞・d∞）は G_d(s₀+2dm, c+2ms₀+2dm²) と一致（並行移動共変性）⟹ d=3 の全 2 パラメータ族は 6 レジッド走査で完全決定"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, d-dimensional, stabilization-length]
aliases:
- first non-trivial game of every (d, s0), fully determined: rigid for all c < N_d(s0), unique forbidden set (the norm witness) at c = N_d(s0), D_inf = d_inf = 1, s(n) = K(n) = 2n for n >= max|T|
- translation covariance of the skeleton: t -> t+m maps the forbidden/eligible/droppable families of G_d(s0, c) onto those of G_d(s0+2dm, c+2ms0+2dm^2); D_inf and d_inf are translation invariants; the full two-parameter family G_d(s0, c) reduces to 2d residue scans
- mirror t -> -t maps G_d(s0, c) to G_d(-s0, c) with D_inf/d_inf invariant
- machine verification F1-F5 + T1 ALL PASS: rigidity sweep below N, skeleton structure at N, census s(n)=2n at n0 and n0+1 for d=3..5, K-side direct check, family-level translation equality including D_inf=8 cases
relations:
- type: extends
  target: K2244
  note: "K2244 帰結（s0=0: 最初の非自明ゲーム G_d(0, d(d+1)(2d+1)/3)・D∞=1・s(n)=2n for n≥d）の全 s₀ 拡張"
- type: related
  target: K2240
  note: "骨格定理・D∞/d∞ 定義に基づく。n₀ = max|T| は骨格要素の最大座標と一致"
- type: related
  target: K2247
  note: "K2247 は s0=0 の c=min+2d での完全解（D∞=2・d∞=1）。本項は各 (d,s₀) の最初の非自明ゲーム c=N_d(s₀)（D∞=d∞=1）の全 s₀ 決定"
- type: related
  target: K2248
  note: "K(n) = 2n+1−d∞ の双対フレームワーク（K2248）の s₀≠0 への適用"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/s0_first_game.py
  role: verifier
  note: "F1: 剛性掃引（c<N 全 c）・F2: 禁止一意・droppable・valid D シングルトン恰好・F3: census s(n)=2n at n0,n0+1・F4: K 側直接確認・F5: 定理B。d=3..5 の 17 (d,s₀) で ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/translation_check.py
  role: verifier
  note: "T1: 並行移動共変性の族レベル完全一致（禁止・資格・droppable・D∞・d∞・正負 m・D∞=8 ケース 含む 19 組）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/s0_first_game.log
  role: data
  note: "F1–F5 ALL PASS ログ"
---

## 命題

d ≥ 3, s₀ ∈ ℤ とする（固定ノルム族 G_d(s₀,c)・K2240 フレームワーク）。

**(i) 剛性の下界**: c < N_d(s₀)（c ≡ s₀ mod 2 は必要条件）なら
G_d(s₀, c) に禁止配置は存在しない（N_d(s₀) の最小性）⟹ 剛性・s(n) = 2n+1。

**(ii) c = N_d(s₀) の完全解**: 禁止集合は witness T = T_d(s₀) のみ（K2250 一意性）。
資格 (τ, q) は τ∪{q} が禁止 ⟹ τ∪{q} = T ⟹ (τ, q) = (T∖{q}, q)（q ∈ T）のみ。
droppable = T。valid D の条件 (a) から D ⊆ T 非空、(b) から
各 q ∈ D の唯一の証人 τ = T∖{q} が D∖{q} と交わらないためには D = {q}。
よって **valid D = T のシングルトン恰好・D∞ = d∞ = 1**。
n₀ = max|T|（資格の座標はすべて T 内）で
**s(n) = K(n) = 2n（n ≥ n₀）**。
K 側の直接論法: B_n ⊇ T で盤面全体は unsafe ⟹ 最大 safe ≤ 2n、
B_n∖{q}（q ∈ T）は safe（唯一の禁止 T は q を含み部分集合にならない）かつ
飽和（q は τ = T∖{q} で block される）⟹ K(n) = 2n。

**(iii) 並行移動共変性**: t → t+m は「和 s₀・norm c」の 2d 相異集合から
「和 s₀+2dm・norm c+2ms₀+2dm²」への全単射。禁止族・資格対・droppable は
+m で移り、D∞/d∞ の最適化条件 (a)(b) は族内部の条件なので
**D∞・d∞ は並行移動不変**（census 側の s(n) 列そのものは盤面 B_n の
対称性の影響を受けるが、漸近式 s(n)=2n+1−D∞ の D∞ と n₀ は共変）。
鏡映 t → −t は G_d(s₀,c) ↔ G_d(−s₀,c) で D∞/d∞ 不変。
帰結: **G_d(s₀,c) の骨格は s₀ mod 2d のレジッド走査で完全決まる**
（d=3 は 6 レジッド: r=0 は K2241、r=1..5 は K2253）。

## 機械検証（ALL PASS）

- **F1**（d=3..5・17 (d,s₀)）: c < N の全 c（正しいパリティ）で禁止空。
- **F2**: c = N で禁止一意（= witness）・droppable = T・
  valid D 全列挙が T のシングルトン恰好。
- **F3**: census（完全列挙・0735z 検証済み実装）で n ∈ {n₀, n₀+1} の
  s(n) = 2n・定理B（2n+1 ≤ s + 2C(s,2d−2)/(2d−1)）OK。
- **F4**: board∖{q}（q ∈ T）の safe 性・飽和性・盤面全体の unsafe 性。
- **T1**（19 組・正負 m・D∞=8 ケース含む）: 並行移動前後で
  禁止族・資格対・droppable・D∞・d∞ が完全一致。

## 限界

- d = 2 は 2 モーメント族としての骨格計算は可能だが、census の出版実装が
  1 モーメント（放物線盤）モードのため検証は d ≥ 3 に限定して実施
  （定理自体は d=2 でも骨格のレベルで成立）。
- 有限実験は d=3..5 のサンプル (d,s₀)。証明は全 d≥3。
- 11×11 空盤には無関係。verdicts 不消費。
