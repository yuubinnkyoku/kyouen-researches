---
id: K1892
title: K_circ(2,7,20) ≥ 38（38点 witness 2本・三重検査 PASS）とセル狭窄 {38,39} — cap 39 [K1755 min(m+3b−2,6b)]・T=39 SA 12M iteration 5 run 全陰性（ヒューリスティック）・両 38点 witness は B(2,7,20) で極大（addable=0・k=1 完全検査）・既知 m=17/m=19 witness の B(2,7,20) 埋め込みは 37点で極大打ち切り・派生: (2,20,7) = K_circ(2,7,20) ≥ 38 [K1858 反射対称]・(2,8,20)/(2,9,20)/(2,10,20) ≥ 38 [K1857 cross-b 埋め込み・catalog-free 検査 safe]
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, witness, b7-row, simulated-annealing, maximality, transpose-symmetry, cross-b-embedding]
aliases: [2720 38cap witness, b7 row m20 cell, 38-point safe set]
relations:
- type: depends_on
  target: K1755
  note: 上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。(2,7,20) では cap = min(39, 42) = 39
- type: related
  target: K1886
  note: b=7 列の前セル (2,7,19) ∈ {37,38}。本項目はその m+1 セル。m=19 の 37点 witness の B(2,7,20) 埋め込みは極大（本項目の addable scan）
- type: related
  target: K1858
  note: 反射 τ(x,y,z) = (x,z,y) による transpose 対称 K_circ(2,b,m) = K_circ(2,m,b)。38点 witness の transpose で (2,20,7) ≥ 38（実際は等号）
- type: related
  target: K1857
  note: cross-b 埋め込み単調性。(2,8,20)/(2,9,20)/(2,10,20) ≥ 38
- type: related
  target: K1877
  note: T=39 (= 3b+m−2, k=0) の feasible プロファイルは (11,3,0,0) と (12,1,1,0) の 2 つのみ（本項目の独立導出が K1877 の k=0 計数と一致）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_20_38cap_s12345.json
  role: data
  note: 38点 witness（box [2,7,20]・seed 12345・cold start・iter 748,967・anneal_2bm_any2.js）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_20_38cap_s777.json
  role: data
  note: 38点 witness 第 2 本（seed 777・iter 719,246）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2720_38.json
  role: verifier
  note: 三重検査 PASS×2（catalog-free Fraction C(38,4)=73,815 組 0 違反・catalog 交差 contained=0〔365,122 quads〕・構造 プロファイル (10,4,0,0)・Sum2 34 distinct・max 37 = 2m−3）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_20_7_38_transposed.json
  role: data
  note: transpose witness（(2,20,7) ≥ 38・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_20_38_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,8,20) ≥ 38・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_20_38_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,9,20) ≥ 38・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_20_38_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,10,20) ≥ 38・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2720.json
  role: data
  note: 既知 3 witness（m=19 37点・m=17 36点×2）の B(2,7,20) id 保存埋め込みの k=1 addable scan。m=17 s31337 のみ addable=[266]・他 2 本は極大
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_20_37ext_greedy.json
  role: data
  note: m=17 36点 witness s31337 + 点 266=(0,0,19) の greedy 37点拡張（1 歩で極大打ち切り・contained_quads=0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2720_38cap.json
  role: verifier
  note: 両 38点 witness の k=1 addable scan（pool=2 maximal=2・extensible リスト空 = 39点はこれらの 1点拡張では不可）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_2720.json
  role: data
  note: T=39 SA 陰性サマリ（5 run 12M iteration・ヒューリスティック・非証明）+ T=39 必要条件プロファイル 2 つの独立導出
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/iter_extend.js
  role: code
  note: greedy k=1 拡張ループ（新規ツール・決定論的・最終状態の全カタログ安全性検査つき）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/crossb_embed.js
  role: code
  note: B(2,b,m)→B(2,b',m) id 保存埋め込みツール（新規・b' ≥ b）
- path: research/log/2026-12-08-dimcirc-round34-2720-38cap-witness.md
  role: log
  note: 発見経緯（カタログ再生成較正・addable scan→greedy 37点→SA 38点 2本・T=39 陰性・検証・出版手順）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列の未着手セル
  m=20 の下界確定。b=7 列は m=15..17 が予算等号（34/35/36・K1871/K1876）・
  m=18 {36,37}（並走 SA lane 所有）・m=19 {37,38}（K1886）だったが、m=20 は
  本項目が初の個別結果。38点 witness 2本と cap 39 [K1755] によりセルは
  {38,39} に狭窄。T=39 は予算等号セル（3b+m−2・k=0・feasible プロファイル
  2 つ）で、SA 12M iteration では未発見（m=18/19 と同じ cap−1 予想の
  傍証・ヒューリスティック）。witness・上界・極大性の整合は厳密
  （三重検査 + k=1 完全 addable scan）。11×11 空盤・19 roots には影響しない。
---

## 結果

**K_circ(2,7,20) ≥ 38**。よって cap 39 [K1755: min(m+3b−2, 6b) =
min(39, 42)] と合わせて **K_circ(2,7,20) ∈ {38, 39}**。

### Witness

- 38点集合 2本（B(2,7,20)・point id 列は artifact JSON 参照）・
  anneal_2bm_any2.js（published 必要条件パターン生成 SA・git blob sha1
  42fb1073 で main と byte-exact）・cold start・seed 12345 で iter
  748,967（wall 約 38 秒）・seed 777 で iter 719,246 で発見。
- **三重検査 PASS×2 (wcheck_2720_38.json)**:
  1. catalog-free Fraction 検査: C(38,4) = 73,815 組全列挙・0 違反。
  2. catalog 交差: cat_2_7_20.json（280点・365,122 quads・ローカル再生成。
     box_catalog.js は (2,7,10)=140/56,225・(2,7,19)=266/316,278 の
     既刊値で較正済み）で contained = 0。
  3. 構造: プロファイル (n3,n2,n1,n0) = (10,4,0,0)（14 行全部使用）・
     Sum2 34 個全部 distinct・max 37 = 2m−3（Sum2 予算は 37 中 34 使用）。

### 極大性 (addable scan・k=1 完全検査)

- **両 38点 witness とも B(2,7,20) で極大**（addable = 0）。39点集合は
  これら既知 witness の 1点拡張では得られない。
- 既知 witness の B(2,7,20) id 保存埋め込み（id = x+2(y+7z) は m に
  依存しない）3本の k=1 scan: m=19 の 37点 witness（K1886）と m=17 の
  36点 s121212（K1876）は極大・**m=17 の 36点 s31337 は点 266=(0,0,19)
  のみ addable**。greedy 拡張（iter_extend.js）で 37点集合が得られ
  （contained_quads=0・safe）、その後は極大打ち切り。

### T=39 SA 陰性（ヒューリスティック・非証明）

anneal_2bm_any2.js による T=39 探索 5 run・計 12M iteration
（12345 2M best=2・777 2M・31337 2M・121212 2M・12345 4M）すべて不発。
T=39 の必要条件プロファイルは行対和の counting から
(11,3,0,0) 型（36 pair-sum）と (12,1,1,0) 型（36 pair-sum）の 2 つのみ
（(13,0,0,1) は Sum2 予算 37 超過で除外・K1877 の k=0 計数と一致）。
Sum2 宇宙 [1,37] の 36/37 飽和が要求され、T=38 (10,4,0,0)（34/37）より
タイト。**K_circ(2,7,20) = 38 予想の傍証**（m=18/19 と同じ cap−1
パターン。ただし (2,7,16)/(2,8,12) の「2M 不発 → 4M 発見」教訓により
断定しない）。

### 派生結果（すべて catalog-free 検査 safe・73,815 quads 0 違反）

- **(2,20,7) ≥ 38**: 反射 τ(x,y,z) = (x,z,y)（K1858）による transpose
  witness。実際は等号で (2,20,7) = K_circ(2,7,20) ∈ {38,39}。
- **(2,8,20) ≥ 38** [K1857 cross-b 埋め込み]: セルは {38..42}
  （cap = min(20+22, 48) = 42）。
- **(2,9,20) ≥ 38**: セルは {38..45}（cap = min(45, 54) = 45）。
- **(2,10,20) ≥ 38**: セルは {38..48}（cap = min(48, 60) = 48）。

## エピステミック状態

- 下界 38 は witness + 三重検査で厳密。上界 39 は K1755 で厳密。
  セル {38,39} は確定事実。
- T=39 SA 陰性はヒューリスティック（非存在証明ではない）。
- 極大性主張は k=1 完全 scan による厳密な「これらの witness の 1点拡張
  不可」であり、39点不存在の主張ではない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap}（SA 陰性）・m=14 {32,33}・m=15..17 予算等号 34/35/36・
  m=18 {36,37}・m=19 {37,38}・**m=20 {38,39}（本項目）**。
