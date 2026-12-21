---
id: K1909
title: K_circ(2,8,12) ≥ 33 決定 — full-cover warm start（make_warm27.js・profile (4,9,3)・Sum2 21/21）からの SA（seed 777・iter 3,190,699）が 33点 witness を発見・三重検査済み（catalog-free Fraction C(33,4)=40,920 組 0 違反・catalog 137,544 quads viol=0・構造 (3,11,2,0) Sum2 20/21）・セル {32..34} → {33..34}・cold 6 seed × 8M + surgery warm の全陰性 [r28/K1905] を覆う coverage gap の実証（full-cover profile への warm start が決定的）・新 witness は B(2,8,12) 内で cap 34 まで完全不活性（k=1 完全列挙 1 候補 viol=3・k=2 候補 0・cap 34 で打ち切り）・B(2,8,13) 内でも第2の 33点 witness として cap 35 まで完全不活性（k=1 3 候補最小 viol=1・k=2 2 候補最小 viol=7・k=3 は k=2 グラフ三角形なしで空）・K1901 の示唆した「(2,8,12) = 32」予想は反証
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, lower-bound, witness, simulated-annealing, full-cover-warm-start, coverage-gap, maximality, negative-search-lesson]
aliases: [2812 33 witness, full-cover warm start, SA coverage gap, second 33 witness 2813]
relations:
- type: depends_on
  target: K1906
  note: m-単調埋め込み。新 witness の B(2,8,13) 内埋め込みが (2,8,13) の第2の 33点 witness
- type: depends_on
  target: K1755
  note: cap(2,8,12) = min(34, 37, 48) = 34。不活性の打ち切りと セル上界に使用
- type: related
  target: K1901
  note: W33（(2,8,13) の第1 witness）と本項目の新 witness は別集合。K1901 のエピステミック状態「両 32点 witness が maximum である可能性（= 32 が exact）を強く示唆」は本項目で反証
- type: related
  target: K1905
  note: (2,8,12) T=33 の編集シェル排除（W/W' 周辺）と cold 6 seed × 8M 陰性はいずれも本 witness を含まない領域のみを探索していた
- type: related
  target: K1897
  note: warm start 設計の系譜（witness+1点 warm）。本項目は full-cover profile warm という別軸の有効性を実証
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_12_33_sa.json
  role: certificate
  note: 33点 witness（box [2,8,12]・SA full-cover warm s11 + seed 777・iter 3,190,699 で発見・三重検査済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_8_12_33_sa.json
  role: verifier
  note: witness_check.py catalog-free Fraction 検査（C(33,4)=40,920 組・forbidden 0・safe true）+ catalog viol=0 (cat_2_8_12.json 137,544 quads) + 構造 (3,11,2,0)・Sum2 20/21・max 21
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm33_2812_fc_s11.json
  role: data
  note: full-cover warm start その1（make_warm27.js・warmseed 11・profile (4,9,3)・Sum2 21/21 full・16行中13行使用）— 発見に至った run の初期状態
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm33_2812_fc_s12.json
  role: data
  note: full-cover warm start その2（warmseed 12・同一 profile）。seed 12345 では 8M 不発（best=3）・warmseed 依存の分散を示す
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_12_from_33sa.json
  role: data
  note: 新 witness の B(2,8,12) 内 k=1/k=2 拡張完全列挙（k1 1 候補 viol=3・k2 0 候補）→ cap 34 まで完全不活性
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_13_33new.json
  role: certificate
  note: 新 witness の B(2,8,13) 内 id 保存埋め込み（(2,8,13) の第2の 33点 witness・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_13_from_33sa.json
  role: data
  note: 同埋め込みの k=1/k=2 拡張完全列挙（k1 3 候補・最小 viol=1 が +199・k2 2 候補・k3 候補空）→ cap 35 まで完全不活性
- path: research/log/2026-12-08-dimcirc-round35f-2812-33sa-34lb-b9b10.md
  role: log
  note: 経緯（full-cover warm 構成 → FOUND → 三重検査 → 拡張列挙キャンペーン）
scope: >-
  共円4点ゲームの 3D 箱 B(2,8,12) の容量の下界確定。b=8 列 m=12 セルが
  {32..34} から {33..34} に狭まり、m=12 は m=13・m=14 と下界 33 で揃う。
  発見手段としての full-cover warm start（必要条件の Sum2 full cover
  profile から SA を始める）の有効性が、cold 6 seed × 8M と surgery warm
  の全陰性を覆う形で実証された。あわせて (2,8,13) に第2の 33点 witness
  が加わり、既知2 witness とも cap まで完全不活性になった。T=34 は
  両 witness を ≥2 点欠く集合のみが残る。11×11 空盤・19 roots には
  影響しない。
---

## 結果

**(1) 下界更新（厳密）**: K_circ(2,8,12) ≥ 33。witness は SA
（anneal_2bm_any2.js・full-cover warm s11・seed 777・iter 3,190,699・
wall 150s）で発見。三重検査: (a) witness_check.py catalog-free Fraction
全 C(33,4)=40,920 組 0 違反・(b) catalog cat_2_8_12.json（137,544 quads・
[r28] 全照合済み）viol=0・(c) 構造検査 PASS（行サイズ ≤ 3・Sum2
pairwise distinct・max 21 ≤ U=21）。セル {32..34} → **{33..34}**
（cap 34 [K1755] は不変）。

**(2) 発見機構（実証）**: witness は full-cover warm start
（make_warm27.js・profile (4,9,3)・Sum2 21/21 full cover・warmseed 11）
から到達した。cold 6 seed × 8M [r28]・surgery warm（W 周辺 viol=1）
[K1905 era]・warmseed 12 + seed 12345（8M・best=3）はいずれも不発。
make_warm27.js の設計コメント「initRandom は perfect cover をほぼ
完了しない」どおり、cold SA が到達しない profile 領域への warm start
が決定的だった。**SA 陰性の重ね合わせは非存在の証拠にならない**
（K1901 エピステミック状態の「= 32 を強く示唆」は反証）。
なお最終 witness の profile は (3,11,2,0)・Sum2 20/21 で、warm start の
(4,9,3) full-cover から遷移している（warm の価値は到達可能領域の
拡大であって profile の保存ではない）。

**(3) 新 witness の B(2,8,12) 内完全不活性（厳密）**: k=1 拡張の
必要条件通過候補は +168 の1つのみ（viol=3）・k=2 候補は 0。よって
この witness を含む 34点安全集合は存在しない（35 以上は cap 34 で
最初から不存在）。**cap までの完全不活性**。

**(4) B(2,8,13) の第2 witness とその完全不活性（厳密）**: 新 witness
の B(2,8,13) 内 id 保存埋め込み [K1906 補題] は (2,8,13) の W33
[K1901] とは異なる第2の 33点 witness。k=1 候補 3（+199 viol=1・
+168 viol=3・+201 viol=4）・k=2 候補 2（最小 viol=7）・k=3 候補は
k=2 グラフに三角形がないため空。cap 35 [K1755] と合わせて
**cap までの完全不活性**。W33 と合わせ、(2,8,13) の安全な 34/35点
集合は既知2 witness のいずれも ≥2 点欠く（K1905 の W・W' 排除と
合わせて既知4 witness のいずれも ≥2 点欠く）。

### 列挙の完全性

- enumerate_ext_2813.js（K1901/K1905 と同一コード・K1755 必要条件
  フィルタ・安全集合は必要条件を必ず満たすので過剰除去なし）。
  (2,8,12) カタログは [r28] 全照合済み・(2,8,13) カタログは
  [r28] C(208,4)=75,760,620 全照合 PASS 済み。
- k=3 の空性: k=3 候補はその全 3 対が k=2 候補であることを要する
  （必要条件は部分集合に遺伝する）ため、k=2 グラフの三角形列挙で
  完全に決まる。(2,8,12): k2=0 → 空。(2,8,13): k2=2（共有点なし）
  → 空。

## エピステミック状態

- (1)(3)(4) は厳密（witness + 完全列挙）。(2) は観察（SA の挙動に
  つける機構説明・ヒューリスティック）。
- (2,8,12) の T=34（= cap・予算等号）の存在は未決（セル {33..34}）。
  新 witness を含む 34点集合は (3) で排除済み。full-cover warm
  profile (3,12,1) からの T=34 SA 2 run は実行中（結果は log 参照）。
- (2,8,13) の T=34 は未決（セル {33..35}）。viol=1 warm 候補が
  W33+{194,201} [K1901 era] に加え新 witness+199 を得た。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=8 列の現況 [本項目後]: m=11 {29..33}・m=12 **{33..34}**（本項目）・
  m=13 {33..35}・m=14 {33..36} [K1906]・m=15 ≥34 [K1871]。
