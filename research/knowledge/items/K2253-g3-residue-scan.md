---
id: K2253
title: "G₃(s₀,c) レジッド別完全走査（s₀=1..5・c≤118・有限完全計算）: 非剛性 191 ゲーム・census 交差 382 点 ALL PASS。最初の非剛性 c は K2250 予言どおり r=1: 27・r=2: 24・r=3: 19（単一ブロック・最小）・r=4: 26・r=5: 31 で、すべて禁止一意・D∞=d∞=1（K2252 系の実データ確認）。d∞ ≤ 3（191 ゲーム全て）・D∞ 最大 8（r=3 の c=115）・鏡映・並行移動の構造整合（r=1↔5 は c+4 シフト・r=2↔4 は c+2 シフト）。並行移動共変性（K2252 iii）により本走査 + K2241（r=0）で d=3 の全 2 パラメータ族 G₃(s₀,c) の骨格が完全決定"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/
topics: [geometry, parabola, stabilization-length, census]
aliases:
- complete residue scan of G_3(s0, c) for s0 = 1..5 and c <= 118 (parity c = s0 mod 2): 191 non-rigid games, 382 census cross-check points ALL PASS
- first non-rigid c per residue matches the generalized minimal-norm theorem exactly: 27, 24, 19, 26, 31; all with unique forbidden set and D_inf = d_inf = 1
- structural observations (finite data, no extrapolation): d_inf <= 3 across all 191 games; max D_inf = 8 at (s0=3, c=115); mirror/translation consistency of the first-game c values across residues
- with translation covariance (K2252) and the s0=0 scan (K2241), the skeleton of the entire two-parameter family G_3(s0, c) is determined by 6 residue scans
relations:
- type: related
  target: K2241
  note: "K2241 は r=0（s0≡0 mod 6・偶数 c 全走査・非剛性 35 ゲーム）の先例。本項は残る 5 レジッド。r=0 の最初の非剛性 c=28 も K2250 予言（N₃(0)=28）と一致"
- type: uses
  target: K2250
  note: "最初の非剛性 c = N₃(r) の予言に走査が一致（5/5 レジッド）"
- type: uses
  target: K2252
  note: "最初の非剛性ゲームの構造（禁止一意・D∞=d∞=1・s=K=2n）が走査で確認"
- type: related
  target: K2248
  note: "d∞ 側の同伴値を全ゲームで計上（d∞≤3 の観察は r=0 の K2248 観察と一致）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/scripts/s0_scan_d3.py
  role: verifier
  note: "レジッド別走査: skeleton（禁止・資格・droppable・D∞・d∞・n₀）+ census 交差（n ∈ {n₀, n₀+1}）+ 定理B。jsonl 追記再開方式"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/s0_scan_d3.jsonl
  role: data
  note: "295 レコード（59 c 値 × 5 レジッド・うち非剛性 191・census 交差つき）"
- path: research/experiments/parabola-ddim-moment-curve-s0-0845z-20261213/output/s0_scan_d3_summary.log
  role: data
  note: "レジッド別サマリ（(D∞, d∞) ヒストグラム・最初の非剛性・最大値）"
---

## 計算内容

d=3 の固定ノルム族 G₃(s₀, c)（禁止 = 6 点組で Σt = s₀ ∧ Σt² = c・盤面 B_n = {−n..n}）
を s₀ = 1..5（レジッド r = s₀ mod 6 の残り 5 族）・c ≤ 118（c ≡ s₀ mod 2）で
完全走査した。各 c 値について:

- **skeleton**: 禁止族・資格対・droppable・D∞（valid D の最大サイズ）・
  d∞（valid D の最小サイズ・K2248 双対）・n₀ を計算。
- **census 交差**: 非剛性ゲームは n ∈ {n₀, n₀+1} で
  s(n)（飽和 safe 集合の最小サイズ）を完全列挙で直接計算し、
  骨格予測 2n+1−D∞ と比較。定理B（2n+1 ≤ s + 2C(s,4)/5）も検査。

## 結果

- 走査 295 c 値・**非剛性 191 ゲーム・census 交差 382 点 ALL PASS**（fails=0）。
- **最初の非剛性 c**（すべて禁止一意・D∞=d∞=1・K2252 系どおり）:

| r | 最初の c | witness | n₀ |
|---|---|---|---|
| 1 | 27 | {−3,−2,0,1,2,3} | 3 |
| 2 | 24 | {−3,−1,0,1,2,3} | 3 |
| 3 | 19 | {−2,−1,0,1,2,3}（単一ブロック） | 3 |
| 4 | 26 | {−2,−1,0,1,2,4} | 4 |
| 5 | 31 | {−2,−1,0,1,3,4} | 4 |

- 構造観察（有限データ・外挿なし）:
  - **d∞ ≤ 3**（191 ゲーム全て。K2248 の r=0 観察と一致）。
  - D∞ は最大 8（r=3 の c=115）で、単一ブロックレジッド r=3 が
    最初の c=19（全レジッド最小）かつ D∞ 成長も最速。
  - 鏡映・並行移動の構造整合: r=1 と r=5 の最初の c の差 4 は
    G(1,27) → G(5,31)（m=1・c′ = c+2ms₀+6m² = 27+2·1·(−1)+6 = 31...
    すなわち鏡映 G(1,27) = G(−1,27) と並行移動 G(−1,27) ≅ G(5,31)）、
    r=2 と r=4 の差 2 も同様（T1 検証で族レベル確認済み）。
  - 禁止一意（nforb=1）のゲームは 191 中 46（最初の非剛性以外にも
    孤立した (s₀, c) 格子点が存在）。

## エピステミック状態

- 本項は**有限完全計算**（c ≤ 118・5 レジッド）。c > 118・他次元への外挿でない。
- d=3 の s₀ ≠ 0 族は球面ゲームではない（球面は e₁ = 0 強制・K2240）。
  2 モーメント族としての計算。
- census 実装は 0735z キットの検証済み fixednorm_census.py（不改変複製）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。
