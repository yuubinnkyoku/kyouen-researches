---
id: K1846
title: b=6 列 m=10..16 の下界更新 25,26,27,28,29,29,30（検証済み witness）・予算−1帯の観測（m=9 等号の後は m=10..16 で予算−1・b=5 の m=13..17 と相同的）・(2,6,10) T=26 greedy 陰性
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, witness, greedy-search, worklist-protocol]
aliases: [b6 column bounds m10..16, circ 2 6 lower bounds, b6 budget-minus-one band, 2610 greedy negative]
relations:
- type: extends
  target: K1786
  note: b=6 列（m=6..9 確定 20,22,23,25）の m=10..16 の下界を更新。m=9 は予算等号（修正予想 m≥b+3 の b=6 1点目）だが m=10 以降は greedy が予算に届かず予算−1帯に入る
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
  共円4点ゲームの 3D 箱 B(2,6,m) の容量について、m=10..16 の下界が
  検証済み witness で更新されたこと（25, 26, 27, 28, 29, 29, 30・
  ただし m=10 の 25 は既知 witness の埋め込みで greedy 陰性が追証）、
  m=9 の予算等号の後 m=10..16 が予算−1帯を追う観測、および
  (2,6,10) T=26 に対する greedy 陰性（ヒューリスティック）。
---

## 命題

1. **b=6 列 m=10..16 の下界（いずれも proved witness 下界）。**
   - K_circ(2,6,10) ≥ 25（K1786 witness の埋め込み・従来から既知）
   - K_circ(2,6,11) ≥ 26（greedy witness・26 at restart 66826）
   - K_circ(2,6,12) ≥ 27（greedy witness・新 z=11 層 addable で即時 +1）
   - K_circ(2,6,13) ≥ 28（チェーン・addable 146）
   - K_circ(2,6,14) ≥ 29（チェーン・addable 164）
   - K_circ(2,6,15) ≥ 29（m=14 witness の埋め込み・単調性）
   - K_circ(2,6,16) ≥ 30（greedy witness・30 at restart 5038）
   全 witness は wcheck_2_6_11_16_witnesses.json で catalog-free
   （Fraction 厳密・全 4-subset）検査済み。
   上界は予算定理 [K1755] K_circ(2,6,m) ≤ min(m+16, 36)。
   列状態: m=10 {25,26}・m=11 {26,27}・m=12 {27,28}・m=13 {28,29}・
   m=14 {29,30}・m=15 {29,30}・m=16 {30,31}。

2. **(2,6,10) T=26 greedy 陰性（ヒューリスティック・非証明）。**
   (2,6,9)=25 witness を warm start に 180,000 restarts・best=25。
   K1786 の埋め込み実験（round15・25点 witness は B(2,6,10) で極大）
   と合わせ、K_circ(2,6,10)=25 の傍証。予算 26 は m=10 では
   非 tight の可能性が強い。

3. **予算−1帯の観測（有限実験に基づく・全称主張ではない）。**
   b=6 列は予算等号 m=9（=b+3・25=min(9+16,36)）の後、m=10..16 で
   予算−1（25,26,27,28,29,29,30）を追う。これは b=5 列の予算−1帯
   （m=13..17・K1845）と相同的で、修正予想「m≥b+3 は予算等号」は
   等号帯の長さが b 依存（b=5 は m=8..12 の5連続・b=6 は m=9 のみ）
   であることを示唆する。成長は約 +1点/1-2層。

## エピステミック状態

- 命題1 は witness（完全4組検査・Fraction 厳密）による厳密主張。
- 命題2 の greedy 陰性は証明にならない（K_circ(2,6,10) ∈ {25,26} 不変）。
- 命題3 は有限観察（greedy best の並び）であり、確定値の主張を含まない。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## 訂正 (2026-12-08 08:02Z・r17-2513 セッション・別セッションによる算術検証・commit 情報は push 時)

命題3「m=10..16 で予算−1 (25,26,27,28,29,29,30)」の括弧内の下界と
「予算−1」の対応は **m=15,16 で誤り**。予算 [K1755] min(m+16, 36) は
m=15 で 31・m=16 で 32 なので、witness 下界 29 (m=15)・30 (m=16) は
**予算−2** であり予算−1 (30・31) ではない。sweep report
(greedy_2_6_10_16_sweep_report.json) 自身の target フィールド
(m=15: target 30 未到達・m=16: target 31 未到達) が既に正しい値を
示している。正しい観測: **b=6 列の witness 下界は m=10..14 で予算−1
(5セル)・m=15,16 で予算−2 に落ちる**。

この修正は相同的性の読みにも影響する: b=5 列の予算−1帯は m=13..18
(m=18 の下界 29 = cap 30 − 1 を含む6セル) で、b=6 列は m=15 で既に
予算−2 に脱落する。よって「b=5 (m=13..17) と相同的」は m=15 以降の
データでは支持されず、等号帯の長さの b 依存性の示唆は b=6 の
m=15,16 ではむしろ逆方向 (b=6 の方が予算から早く脱落) を向く。
ただし m=15,16 の greedy restarts (60k/40k) は m=10,11 (180k/140k)
より少なく、予算−1 witness の存在は排除されていない (ヒューリスティック
・非証明)。m=15,16 での追加探索 (restarts 増加・チェーン再開) が
この観測の確定に必要。

命題1 (witness 下界) と命題2 (greedy 陰性) は影響を受けない
(下界の値と検証は正しい・上界の引用も正しい)。
