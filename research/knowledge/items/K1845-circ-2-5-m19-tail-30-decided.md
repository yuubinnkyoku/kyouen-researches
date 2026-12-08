---
id: K1845
title: K_circ(2,5,m)=30 の全 m≥19 での決定（b=5 列 tail の完全確定・30点 witness と cap 30 の一致）・m=14..18 の下界更新 26,27,28,29,29（witness）・(2,5,14) T=27 プール相対陰性
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, tail-determination, witness, greedy-search, worklist-protocol]
aliases: [b5 column tail 30 decided, circ 2 5 m19 equals 30, b5 lower bounds m14..18, 2514 t27 pool-relative negatives]
relations:
- type: extends
  target: K1844
  note: b=5 列の確定を m≥19 の全てに拡張（16, 18, 19, 21, 22, 23, 24, 25 に続き m≥19 はすべて 30）。m=13..18 は残り2値に窄化
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = min(m+13, 30)（b=5・m≥17 で cap 30・全称証明+機械検証済み）
- type: related
  target: K1843
  note: チェーン/プール拡張ルートは m=13,14 では予算等号に届かず（greedy が m=15..17 で下界を回復）、m=19 で greedy が cap 到達 witness を発見
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_19_30.json
  role: data
  note: 30点 witness（B(2,5,19)・greedy seed 173205・wall 156s・reached_target）。cap 30 と一致し K_circ(2,5,19)=30、id 保存埋め込みで全 m≥19 に拡張
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_14_19_witnesses.json
  role: verifier
  note: 6 witness（m=14..19・26,27,28,29,29,30点）の catalog-free Fraction 検査。30点は C(30,4)=27,405 組 0 違反
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_14_26.json
  role: data
  note: 26点 witness（チェーン・addable 136=(0,3,13) 新 z=13 層）→ K_circ(2,5,14) ≥ 26
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_15_27.json
  role: data
  note: 27点 witness（greedy・restart 29032）→ K_circ(2,5,15) ≥ 27
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_16_28.json
  role: data
  note: 28点 witness（greedy・sandbox reset で中断時の flush best）→ K_circ(2,5,16) ≥ 28
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_17_29.json
  role: data
  note: 29点 witness（greedy・restart 45684）→ K_circ(2,5,17) ≥ 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_18_29.json
  role: data
  note: 29点 witness（greedy・restart 5780・m=17 witness とは別集合）→ K_circ(2,5,18) ≥ 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_5_14_19_sweep_report.json
  role: data
  note: b=5 列 m=14..19 greedy スイープの統合レポート（m=19 で reached_target・列状態表・更新予想）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/chain_2_5_14_18_report.json
  role: data
  note: プールの super-box チェーン拡張（m=14..18・完全 addable DFS）。チェーンは新 z 層のみから +1点/1-2層で飽和
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_15_chain_26.json
  role: data
  note: チェーン witness 群（構造証拠・catalog-free 検証済み）: witness_2_5_15_chain_26.json・witness_2_5_16_chain_26.json・witness_2_5_17_chain_27.json・witness_2_5_18_chain_27.json（下界としては greedy witness に置換済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/negative_2_5_14_t27_pool_routes.json
  role: data
  note: (2,5,14) T=27 のプール相対完全陰性（23点プール k=4・711基底 0・24点プール k=3・102基底 0・25点プール チェーン最大 26）+ greedy 180k restarts best=26（ヒューリスティック）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2513_25pool.json
  role: data
  note: 25点プール（37件）の B(2,5,14) addable 走査: 2/37 拡張可能・addable はすべて 136
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2511_24pool.json
  role: data
  note: 24点プール（301件）の B(2,5,14) addable 走査: 102/301 拡張可能・addable 数 1..4
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2510_23pool_ge4.json
  role: data
  note: 23点プール（2158件）の B(2,5,14) addable 走査（addable ≥4 の 711 基底を保持・分布 1:396 2:516 3:405 4:351 5:220 6:86 7:38 8:13 9:3・拡張可能 2028/2158）。k=4 DFS の再現用
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（b=5 列 tail 決定・m=14..18 窄化の記録）
- path: research/log/2026-12-08-dimcirc-worklist-round17-b5-column-tail.md
  role: log
  note: ラウンド17: b=5 列 m=14..19 スイープと tail 決定の経過
scope: >-
  共円4点ゲームの 3D 箱 B(2,5,m) の容量について、K_circ(2,5,m)=30 が
  全ての m≥19 で厳密に決定されたこと（下界: catalog-free 検証済み 30点
  witness の id 保存埋め込み・上界: 行対和予算定理の cap 30）、
  b=5 列の m=14..18 における下界の更新（26, 27, 28, 29, 29・いずれも
  検証済み witness）、(2,5,14) T=27 に対するプール相対の完全陰性、
  およびチェーン拡張の構造観察（addable 点は新 z 層のみ・予算等号は
  チェーンでは m=12 まで）。
---

## 命題

1. **K_circ(2,5,m) = 30（全ての m ≥ 19）。**
   下界: B(2,5,19) 内の 30点 witness（`witness_2_5_19_30.json`・greedy
   seed 173205・wall 156,351ms・reached_target）。点 id は x + 2(y+5z) で
   m 非依存のため B(2,5,19) ⊂ B(2,5,m)（m≥19）への埋め込みは id 保存
   （witness のまま安全）。よって K_circ(2,5,m) ≥ 30。
   上界: 行対和予算定理 [K1755] より K_circ(2,5,m) ≤ min(m+13, 30) = 30
   （m ≥ 17）。両者が一致し **K=30（m≥19 の全て）**。
   witness 検証: witness_check.py（catalog-free・Fraction 厳密）で
   C(30,4)=27,405 組すべて 0 違反・30点 distinct・safe。さらに
   scan_addable で B(2,5,19)・B(2,5,20) の両方で極大（cap と整合）。

2. **b=5 列 m=14..18 の下界更新（いずれも proved witness 下界）。**
   - K_circ(2,5,14) ≥ 26（チェーン witness・addable 136=(0,3,13)）→ {26,27}
   - K_circ(2,5,15) ≥ 27（greedy witness）→ {27,28}
   - K_circ(2,5,16) ≥ 28（greedy witness）→ {28,29}
   - K_circ(2,5,17) ≥ 29（greedy witness）→ {29,30}
   - K_circ(2,5,18) ≥ 29（greedy witness・m=17 とは別集合）→ {29,30}
   単調性（B(2,5,m) ⊂ B(2,5,m') で id 保存）により
   K_circ(2,5,m) ≥ 29 が全 m ≥ 17 で成り立つ。全 witness は
   `wcheck_2_5_14_19_witnesses.json` で catalog-free 検証済み。

3. **(2,5,14) T=27 のプール相対完全陰性（全称ではない）。**
   23点プール（T23_2510 census 2158件）k=4 拡張: 711 基底・0 witness。
   24点プール（301件）k=3 拡張: 102 基底・0 witness。25点プール（37件）
   チェーン（全 k）: 最大 26。greedy T=27（180k restarts・warm 26）も
   best=26。K_circ(2,5,14) ∈ {26,27} は T=27 decide で決着。

4. **構造観察（有限実験に基づく・全称主張ではない）。**
   チェーン拡張の addable 点は常に最新 z 層のみに現れ、成長は
   約 +1点 / 1-2層。m=8..12 の予算等号列はチェーンでは m=12 で終わり、
   greedy が m=15..17 で下界を予算−1まで回復、m=19 で cap 30 に到達。
   更新予想: K_circ(2,5,m) = m+12（m=13..17）・=30（m≥18）は現行証拠と
   整合（m=18 の 30 は未発見・{29,30}）。並走セッションの事前登録予測
   K_circ(2,5,13)=26（m+13・予算等号）は m=13 decide で判定される。

## エピステミック状態

- 命題1・2 は witness（完全4組検査・Fraction 厳密）と出版済み予算定理
  [K1755] による厳密主張。命題3 はプール相対（全称ではない）。命題4 は
  有限観察。
- greedy 陰性（m=14 T=27・m=17/18 T=30 の未到達）は証明にならない。
- m=13 の T=26 decide は並走セッションのレーン（事前登録 55d23c3d）。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。
