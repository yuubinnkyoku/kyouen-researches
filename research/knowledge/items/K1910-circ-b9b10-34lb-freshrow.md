---
id: K1910
title: K_circ(2,9,13) ≥ 34 決定 — W33 [K1901] の B(2,9,13) 埋め込みへの k=1 完全列挙（29 候補）で唯一の安全拡張が新列 y=8 の空行への点 (0,8,12)（空行の第1点は Sum2 を消費しない）・同一座標点が (2,9,14)/(2,10,13)/(2,10,14) でも安全（34点 witness 4箱・転置4箱は (2,13,9)/(2,13,10)/(2,14,9)/(2,14,10) ≥ 34・全8 witness catalog-free 検査 safe 合計 370,048 quad 0 違反）・b=8 では同じ列挙が全候補違反（(2,8,14) 6 候補・k=2 8 候補・k=3 候補空 → W33 は B(2,8,14) 内 cap 36 まで完全不活性）で「b 方向の成長は新規空行を与え拡張可能・m 方向の成長は既存行への追加で不活性」という構造機構を実例化・34点 witness 4箱とも k=1/k=2 拡張完全不活性（35/36 点の超集合なし）・帯帰結 K_circ(2,b,m) ≥ 34 for all b ≥ 9, m ≥ 13 and all b ≥ 13, m ≥ 9
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, cross-b-embedding, transpose-symmetry, lower-bound, witness, fresh-row-mechanism, sum2-saturation, maximality, family, column-bounds]
aliases: [2913 34 witness, fresh row mechanism, 34 family, b9 b10 column bounds, W33 2814 inertness]
relations:
- type: depends_on
  target: K1901
  note: W33 witness が拡張列挙の base。k=1 列挙は K1901 と同じく K1755 必要条件フィルタ（過剰除去なし）
- type: depends_on
  target: K1906
  note: m-単調補題・cross-b [K1857]・転置 [K1858] の合成で family と帯帰結を導く。(2,9,13)/(2,9,14)/(2,10,13)/(2,10,14) の旧セル {33..38}/{33..39}/{33..41}/{33..42} は K1906 で設定されたばかり
- type: depends_on
  target: K1755
  note: cap = min(3b+m−2, 2b+2m−3, 6b)。各セルの上界と不活性の打ち切りに使用
- type: related
  target: K1909
  note: 同一セッションの拡張列挙キャンペーン。(2,8,12)/(2,8,13) 側の結果は K1909
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_13_34.json
  role: certificate
  note: (2,9,13) 34点 witness（W33 埋め込み + (0,8,12)・k=1 完全列挙 29 候補で唯一の safe・catalog-free safe C(34,4)=46,376 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_14_34.json
  role: certificate
  note: (2,9,14) 34点 witness（同一座標拡張・k=1 34 候補で唯一の safe・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_13_34.json
  role: certificate
  note: (2,10,13) 34点 witness（同一座標拡張・k=1 55 候補で唯一の safe・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_14_34.json
  role: certificate
  note: (2,10,14) 34点 witness（同一座標拡張・k=1 62 候補で唯一の safe・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_13_9_34_transposed.json
  role: certificate
  note: (2,13,9) 34点 witness（(2,9,13) 34点の転置 [K1858]・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_13_10_34_transposed.json
  role: certificate
  note: (2,13,10) 34点 witness（転置・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_14_9_34_transposed.json
  role: certificate
  note: (2,14,9) 34点 witness（転置・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_14_10_34_transposed.json
  role: certificate
  note: (2,14,10) 34点 witness（転置・catalog-free safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_34_family_8boxes.json
  role: verifier
  note: 8 witness の catalog-free Fraction 検査統合記録（各 C(34,4)=46,376 組・合計 370,048 組・forbidden 0・全 safe）+ 構造必要条件（行サイズ ≤ 3・Sum2 distinct ⊆ [1,2m−3]）全箱 PASS
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_14_from_w33.json
  role: data
  note: W33 埋め込みの B(2,8,14) 内 k=1/k=2 拡張完全列挙（k1 6 候補全違反・最小 viol=1 が +194/+214・k2 8 候補全違反・k3 候補空）→ cap 36 まで完全不活性
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_9_13_from_w33.json
  role: data
  note: W33 埋め込みの B(2,9,13) 内 k=1/k=2 列挙（k1 29 候補・safe 1 = +232・k2 265 候補全違反・最小 viol=2）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_9_13_from_34w.json
  role: data
  note: 34点 witness の B(2,9,13) 内 k=1/k=2 列挙（k1 19 候補全違反・最小 viol=2・k2 91 候補全違反・最小 viol=4）→ 35/36 点の超集合なし
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_9_14_from_w33.json
  role: data
  note: 同 (2,9,14)（k1 34 候補・safe 1・k2 400 候補全違反・最小 viol=2）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_9_14_from_34w.json
  role: data
  note: 34点 witness の (2,9,14) 内列挙（k1 24 全違反・最小 viol=2・k2 177 全違反・最小 viol=4）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_10_13_from_w33.json
  role: data
  note: 同 (2,10,13)（k1 55 候補・safe 1・k2 1,206 候補全違反・最小 viol=1）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_10_13_from_34w.json
  role: data
  note: 34点 witness の (2,10,13) 内列挙（k1 45 全違反・最小 viol=1・k2 772 全違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_10_14_from_w33.json
  role: data
  note: 同 (2,10,14)（k1 62 候補・safe 1・k2 1,576 候補全違反・最小 viol=1）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_10_14_from_34w.json
  role: data
  note: 34点 witness の (2,10,14) 内列挙（k1 52 全違反・最小 viol=1・k2 1,073 全違反・最小 viol=2）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_14.json
  role: verifier
  note: 新カタログ 5 箱の独立サンプル交差検査の (2,8,14) 分（30,000 random 4-subsets・catalog 所属と Python Fraction 判定が完全一致・forbidden 58）。他4箱は cat_check_2_9_13/2_9_14/2_10_13/2_10_14.json（各 20,000 samples・0 disagreement）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/gen34_transpose_r35.py
  role: code
  note: 転置 4 witness 生成器（id 再符号化・範囲・重複・サイズ検査込み）
- path: research/log/2026-12-08-dimcirc-round35f-2812-33sa-34lb-b9b10.md
  role: log
  note: 経緯（拡張列挙キャンペーン・fresh-row 機構の発見・カタログ構築と交差検査）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=9/10 列 m=13/14
  セルの下界更新と、witness 拡張の fresh-row 機構の発見。K1901 の W33
  は b 方向に成長させた箱では新規空行の第1点（Sum2 消費ゼロ）で
  34点に到達できる一方、m 方向では既存行への追加のみで全候補違反。
  8箱の 34点 witness family（主4 + 転置4）と、(2,8,14) での W33 の
  cap までの完全不活性が確定。b=9 列 m=13 は {34..38}、m=14 は
  {34..39}、b=10 列 m=13 は {34..41}、m=14 は {34..42} に更新。
  11×11 空盤・19 roots には影響しない。
---

## 結果

**(1) (2,9,13) 下界更新（厳密）**: K_circ(2,9,13) ≥ 34。W33 [K1901]
の B(2,9,13) 内埋め込み [K1906 cross-b] からの k=1 拡張完全列挙
（K1755 必要条件フィルタ・29 候補）で唯一の安全拡張は +232 =
(0,8,12)（新列 y=8 の空行 (0,8) の第1点・Sum2 消費ゼロ）。
34点 witness は catalog-free Fraction 検査 safe（C(34,4)=46,376 組・
0 違反）。セル {33..38} [K1906 設定] → **{34..38}**（cap 38 不変）。

**(2) 34点 family 8箱（厳密）**: 同一座標拡張 (0,8,12) が
(2,9,14)（k=1 34 候補で唯一 safe）・(2,10,13)（55 候補）・(2,10,14)
（62 候補）でも唯一の安全 k=1 拡張。4 witness の転置 [K1858] で
(2,13,9)・(2,13,10)・(2,14,9)・(2,14,10) ≥ 34。全 8 witness が
catalog-free 検査 safe（合計 370,048 quad・0 違反）・構造必要条件
全箱 PASS。

| box | 生成法 | 旧セル [K1906] | 新セル |
|---|---|---|---|
| (2, 9,13) | W33 + (0,8,12) | {33..38} | **{34..38}** |
| (2, 9,14) | 同 + m-単調 | {33..39} | **{34..39}** |
| (2,10,13) | 同 + cross-b | {33..41} | **{34..41}** |
| (2,10,14) | 同 | {33..42} | **{34..42}** |
| (2,13, 9) | 転置 | {33..41} | **{34..41}** |
| (2,13,10) | 転置 | {33..43} | **{34..43}** |
| (2,14, 9) | 転置 | {33..43} | **{34..43}** |
| (2,14,10) | 転置 | {33..45} | **{34..45}** |

**(3) W33 の B(2,8,14) 内完全不活性（厳密）**: 同じ列挙を
(2,8,14)（新レイヤー z=13・U=25 で自由和 +2）で実行すると
k=1 6 候補（最小 viol=1: +194, +214）・k=2 8 候補（最小 viol=3）・
k=3 候補は k=2 グラフに三角形なしで空。cap 36 [K1755] と合わせ
**W33 を含む 34/35/36 点安全集合は B(2,8,14) 内に存在しない**
（K1906 の (2,8,14) ≥ 33 を超える witness は W33 を ≥2 点欠く）。

**(4) 34点 witness の k=1/k=2 不活性（厳密）**: 4 主 witness とも
k=1 全候補違反（(2,9,13): 19 候補 min viol=2・(2,9,14): 24 候補
min 2・(2,10,13): 45 候補 min 1・(2,10,14): 52 候補 min 1）・
k=2 全候補違反（91/177/772/1,073 候補・min 4/4/—/2）。よって
**これら 34点 witness を含む 35/36 点安全集合は存在しない**
（b=9/10 箱の cap は 38/39/41/42 で 37+ は k=3 以降・未列挙）。

**(5) 帯帰結（厳密）**: K1906 の帯帰結と同様の合成で
**K_circ(2,b,m) ≥ 34 が (b ≥ 9 かつ m ≥ 13) または
(b ≥ 13 かつ m ≥ 9) の全セルで成立**（(2,9,13) ≥ 34 を起点に
cross-b [K1857]・m-単調 [K1906]・転置 [K1858] を合成）。
ただし既知下界がより強いセルがある（例: (2,8,15) ≥ 34 [K1871]）。

## 構造機構（観察・b/m 非対称の実例化）

- **fresh-row 機構**: b を増やすと新規の空行 (x, b) が生まれる。
  空行の第1点は行内ペアを持たず Sum2 を一切消費しない。W33 埋め込み
  の行はすべて占有されているため、m を増やしても新点は既存行に
  入り Sum2 と quad の両制約に直面する（(2,8,14): 全候補違反）。
  b を増やすと第1点がただで入る（(2,9,13): 唯一の safe が空行点）。
  これは予算定理 cap = min(3b+m−2, ...) の b 係数 3 vs m 係数 1
  の非対称と整合する（観察・b=8..10 の2方向での列挙对比）。
- 34点 witness の profile: 主4箱では 17 行（16 + 空行1）・maxrow 3・
  Sum2 20/23（(2,13,*) 転置側では 25 行・Sum2 11/17）。
  空行点は Sum2 21個目を使わず、slack 3 を残す。

## エピステミック状態

- (1)〜(5) は完全列挙・埋め込み論法・witness 検査による厳密な結果。
  ただし k=3 以降（37+ 点の超集合）は b=9/10 箱では列挙しておらず、
  35/36 の不活性は「これら 34点 witness を含む集合」に限られる。
  T=35 全体の非存在は主張しない。
- (2,8,14) の T=34 は未決（セル {33..36}）。viol=1 warm 候補
  W33+{194}・W33+{214}（新レイヤー点）を得た（SA 用・ヒューリスティック）。
- 新カタログ 5 箱（(2,8,14) 206,632・(2,9,13) 241,546・(2,9,14)
  293,303・(2,10,13) 332,365・(2,10,14) 403,756 quads）は
  box_catalog.js [r28 校正済みコード] で生成し、Python Fraction
  独立実装と random 4-subset 交差検査（30k/20k × 5 箱・全一致・
  0 disagreement）で校正。全 quad 完全照合は実施していない
  （サンプル交差検査のみ・開示）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=8/9/10 列の現況 [本項目後]: b=8: m=12 {33..34} [K1909]・m=13
  {33..35}・m=14 {33..36}・b=9: m=13 **{34..38}**・m=14 **{34..39}**・
  b=10: m=13 **{34..41}**・m=14 **{34..42}**（本項目）。
