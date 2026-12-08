---
id: K1846
title: b=6 列 m=10..18 の下界更新 25,26,27,28,29,30,30,32,33（検証済み witness）・予算−1帯の観測（m=16 のみ −2・プラトー可能性）・(2,6,10) T=26 greedy 陰性・初版の m=15,16 予算算定の正誤
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, witness, greedy-search, worklist-protocol]
aliases: [b6 column bounds m10..16, circ 2 6 lower bounds, b6 budget-minus-one band, 2610 greedy negative]
relations:
- type: extends
  target: K1786
  note: b=6 列（m=6..9 確定 20,22,23,25）の m=10..18 の下界を更新。m=9 は予算等号（修正予想 m≥b+3 の b=6 1点目）だが m=10 以降は greedy が予算に届かず予算−1帯に入る（m=16 のみ −2・プラトーか greedy 未探索）
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,6,m) ≤ min(m+16, 36)
- type: related
  target: K1845
  note: b=5 列の tail 決定（m≥19 で 30）と同じ手法（チェーン+greedy スイープ）。b=5 では予算等号列 m=8..12 の後 m=13..17 が予算−1帯で、b=6 では等号 m=9 の直後から予算−1帯
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_11_26.json
  role: data
  note: 26点 witness（greedy・restart 66826）→ K_circ(2,6,11) ≥ 26
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_12_27.json
  role: data
  note: 27点 witness（greedy・restart 1・新 z=11 層 addable）→ K_circ(2,6,12) ≥ 27
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_13_28.json
  role: data
  note: 28点 witness（チェーン・addable 146）→ K_circ(2,6,13) ≥ 28
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_14_29.json
  role: data
  note: 29点 witness（チェーン・addable 164）→ K_circ(2,6,14) ≥ 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_16_30.json
  role: data
  note: 30点 witness（greedy・restart 5038）→ K_circ(2,6,16) ≥ 30
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_15_30.json
  role: data
  note: 30点 witness（greedy seed 999・17.8s・reached_target）→ K_circ(2,6,15) ≥ 30
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_17_32.json
  role: data
  note: 32点 witness（greedy・32 at restart 39172）→ K_circ(2,6,17) ≥ 32
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_18_33.json
  role: data
  note: 33点 witness（greedy・33 at restart 2604）→ K_circ(2,6,18) ≥ 33
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_6_15_18_witnesses.json
  role: verifier
  note: 3 witness（m=15,17,18）の catalog-free Fraction 検査（全 4-subset・0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_6_10_18_sweep_report.json
  role: data
  note: 訂正・拡張版スイープレポート（m=10..18・correction フィールド付き・初版 greedy_2_6_10_16_sweep_report.json の正誤を含む）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_6_11_16_witnesses.json
  role: verifier
  note: 5 witness の catalog-free Fraction 検査（全 4-subset・0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_6_10_16_sweep_report.json
  role: data
  note: b=6 列 m=10..16 スイープの統合レポート（greedy 陰性 m=10・チェーン m=13,14・列状態表・予算−1帯の観測）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/chain26_step.js
  role: solver
  note: witness の B(2,6,m) チェーン拡張ツール（完全 addable DFS・増加 id 順）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（b=6 列 m=10..16 の記録）
- path: research/log/2026-12-08-dimcirc-worklist-round17-b6-column.md
  role: log
  note: ラウンド17追記: b=6 列スイープの経過
scope: >-
  共円4点ゲームの 3D 箱 B(2,6,m) の容量について、m=10..18 の下界が
  検証済み witness で更新されたこと（25, 26, 27, 28, 29, 30, 30,
  32, 33・ただし m=10 の 25 は既知 witness の埋め込みで greedy 陰性が
  追証）、m=9 の予算等号の後 m=10..18 がおおむね予算−1帯を追う
  観測（m=16 のみ −2・プラトー可能性）、(2,6,10) T=26 に対する
  greedy 陰性（ヒューリスティック）、および初版の m=15,16 予算
  算定の正誤。
---

## 命題

1. **b=6 列 m=10..18 の下界（いずれも proved witness 下界）。**
   - K_circ(2,6,10) ≥ 25（K1786 witness の埋め込み・従来から既知）
   - K_circ(2,6,11) ≥ 26（greedy witness・26 at restart 66826）
   - K_circ(2,6,12) ≥ 27（greedy witness・新 z=11 層 addable で即時 +1）
   - K_circ(2,6,13) ≥ 28（チェーン・addable 146）
   - K_circ(2,6,14) ≥ 29（チェーン・addable 164）
   - K_circ(2,6,15) ≥ 30（greedy witness・seed 999 で 17.8s で到達・初版の 29 から更新）
   - K_circ(2,6,16) ≥ 30（greedy witness・30 at restart 5038）
   - K_circ(2,6,17) ≥ 32（greedy witness・31 at 8208・32 at 39172）
   - K_circ(2,6,18) ≥ 33（greedy witness・33 at restart 2604）
   全 witness は wcheck_2_6_11_16_witnesses.json（m=11..14,16）と
   wcheck_2_6_15_18_witnesses.json（m=15,17,18）で catalog-free
   （Fraction 厳密・全 4-subset）検査済み。
   上界は予算定理 [K1755] K_circ(2,6,m) ≤ min(m+16, 36)。
   列状態: m=10 {25,26}・m=11 {26,27}・m=12 {27,28}・m=13 {28,29}・
   m=14 {29,30}・m=15 {30,31}・m=16 {30,31,32}・m=17 {32,33}・
   m=18 {33,34}。

2. **(2,6,10) T=26 greedy 陰性（ヒューリスティック・非証明）。**
   (2,6,9)=25 witness を warm start に 180,000 restarts・best=25。
   K1786 の埋め込み実験（round15・25点 witness は B(2,6,10) で極大）
   と合わせ、K_circ(2,6,10)=25 の傍証。予算 26 は m=10 では
   非 tight の可能性が強い。

3. **予算−1帯の観測（有限実験に基づく・全称主張ではない）。**
   b=6 列は予算等号 m=9（=b+3・25=min(9+16,36)）の後、m=10..18 で
   おおむね予算−1（25,26,27,28,29,30,30,32,33・予算は 26..34）を追う。
   例外は m=16（30 vs 予算 32・−2・3 run 計 ~140k restarts で 31 未到達・
   b=5 の 29-プラトー (m=17,18) と同じプラトーの可能性か greedy 未探索）。
   これは b=5 列の予算−1帯（m=13..18・K1845・m=18 の 29 = cap 30 − 1
   を含む）と相同的で、修正予想
   「m≥b+3 は予算等号」は等号帯の長さが b 依存（b=5 は m=8..12 の
   5連続・b=6 は m=9 のみ）であることを示唆する。

## 正誤 (初版 2026-12-08 07:50Z 出版に対する)

初版は m=15,16 の予算を 30,31 と誤算定し（正しくは 31,32）・
「m=10..16 で予算−1 (25,26,27,28,29,29,30)」と記載した。同誤りは
別セッション (r17-2513・commit e36a05a2・07:57Z) の独立算術検証でも
指摘された。さらに seed 999 の再実行で m=15 は 30 に到達
（予算−1 に復帰）。訂正後の観測は上記の通り（m=16 のみ −2）。
数値の正誤情報は greedy_2_6_10_18_sweep_report.json の correction
フィールドにも記録済み。witness 自体はすべて初版から正しい
（検証済み・不変）。

## エピステミック状態

- 命題1 は witness（完全4組検査・Fraction 厳密）による厳密主張。
- 命題2 の greedy 陰性は証明にならない（K_circ(2,6,10) ∈ {25,26} 不変）。
- 命題3 は有限観察（greedy best の並び）であり、確定値の主張を含まない。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## round24 追記 (2026-12-08 11:3xZ・K1855 による)

本項の命題1 の列状態のうち m=13..17 の 5 セルが K1855 で予算等号により
決着した: **K_circ(2,6,13)=29・K_circ(2,6,14)=30・K_circ(2,6,15)=31・
K_circ(2,6,16)=32・K_circ(2,6,17)=33**（構造強制 SA witness・三重検査
済み・witness_2_6_1[3-7]_*cap.json・wcheck_2_6_13_17_witnesses.json）。
これにより:

- 命題3 の予算−1帯観測の m=13..17 部分は反転（greedy/チェーンの
  限界だったことが確定）。m=16 の −2 特異点（プラトー可能性）も解消。
- 残る deficit 帯は m=10..12 のみ（(2,6,10) は埋め込み極大 + greedy
  180k 陰性で特に強い傍証あり・いずれも未決定のまま）。
- m=18..20 は r23 セッション所有の未解決セル（本追記では untouched）。

列状態（更新後）: m=6..9 = 20,22,23,25・m=10 {25,26}・m=11 {26,27}・
m=12 {27,28}・m=13..17 = 29,30,31,32,33 [K1855]・m=18 {33,34}・
m=19 {34,35}・m=20 {33..36}。

### round24b 追記 (2026-12-08 12:0xZ・K1856 による)

上記 round24 追記の後、m=11,12 も予算等号で決着した
（K_circ(2,6,11)=27・K_circ(2,6,12)=28 [K1856]）。これにより
「残る deficit 帯は m=10..12 のみ」は **m=10 のみ** にさらに縮小。
(2,6,10) T=26 は構造強制 SA 6 seed（各 1.5M〜2M iters）でも不発
（best=1）であり、greedy 陰性 + 埋め込み極大 + SA 陰性の3重傍証を
持つ b=6 列唯一の deficit 候補セル（{25,26} のまま・非証明）。
列状態（最終）: m=6..9 = 20,22,23,25・m=10 {25,26}・
m=11..17 = 27,28,29,30,31,32,33・m=18 {33,34}・m=19 {34,35}・
m=20 {33..36}。
