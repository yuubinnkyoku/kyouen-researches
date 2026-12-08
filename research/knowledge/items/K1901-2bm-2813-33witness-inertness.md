---
id: K1901
title: K_circ(2,8,13) ≥ 33 決定 — (2,8,12) 32点 witness W（s777）の B(2,8,13) 内 1点拡張の完全列挙（K1755 必要条件フィルタ・7 候補）で唯一の安全拡張が新レイヤー点 (1,4,12)（id 201）であり、33点 witness W33 = W ∪ {201} となる（三重検査: catalog viol=0・brute-force・witness_check.py catalog-free C(33,4)=40,920 組 0 違反）・セル {32..35} → {33..35}・さらに W33 は B(2,8,13) 内で極大（addable=0）・W と第2 witness W'（s121212）は B(2,8,12) 内で極大・W・W'・W33 のいずれも 34/35 点の安全集合に含まれない（34 拡張の完全列挙 9/34 候補すべて違反・2実装一致・35 は 34 部分集合論法・36+ は cap ≤ 35 [K1755]）
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, lower-bound, witness, maximality, local-exclusion, sum2-saturation, edit-neighborhood]
aliases: [2813 33 witness, extension enumeration, witness maximality, 34/35 inertness]
relations:
- type: depends_on
  target: K1755
  note: 必要条件（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）が列挙の枝刈り。witness はすべて必要条件を満たすので、必要条件で刈った列挙は安全集合の非存在主張に対して完全
- type: related
  target: K1856
  note: (2,8,13) ≥ 31（round25）。本項目で ≥ 33 に更新
- type: related
  target: K1897
  note: m=17 witness+1点 warm start 手法（b=7 m=18 = 37 決定）の b=8 m=13 適用。今回は 2点追加の完全列挙まで厳密化し、33 側で witness を発見
- type: related
  target: K1898
  note: 同じ「既知 witness の編集近傍の完全列挙」手法の (2,8,13) 適用。Sum2 飽和機構の別实例（W の 34 拡張は全候補が Sum2 23/23 full）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_13_33_from_2812.json
  role: certificate
  note: 33点 witness W33（box [2,8,13]・witness 33 ids・added [201]・violated 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_8_13_33.json
  role: verifier
  note: witness_check.py catalog-free Fraction 検査（C(33,4)=40,920 組・forbidden 0・safe true）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_13_from_32w.json
  role: data
  note: W の k=1/k=2 拡張の完全列挙（自由和フィルタ実装・k1 7 候補・k2 9 候補・各候補の witness と違反数込み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_13_from_32wb.json
  role: data
  note: W' の k=1/k=2 拡張の完全列挙（k1 13 候補・k2 34 候補）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_ext_2_8_13_32w_brute.json
  role: verifier
  note: 独立 brute-force 検証器の W 出力（全 C(176,1)/C(176,2) 超集合を直接フィルタ・k1_safe=1・k2_safe=0・自由和ロジックなし）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_ext_2_8_13_32wb_brute.json
  role: verifier
  note: 同 W' 出力（k1_safe=0・k2_safe=0）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/enumerate_ext_2813.js
  role: code
  note: 自由和フィルタ列挙器（k=1,2・K1755 必要条件・出力 JSON）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_ext_2813_brute.js
  role: code
  note: 独立 brute-force 検証器（全超集合直接検査・2実装の一致確認用）
- path: research/log/2026-12-08-dimcirc-round35c-2813-33witness-inertness.md
  role: log
  note: 経緯（T=34 warm start 再構築 → k=1 列挙で 33 witness 発見 → k=2 完全列挙で 34/35 不活性 → 2実装照合）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=8 列 m=13 セル
  {32..35} の下界更新と局所構造結果。(1) K_circ(2,8,13) ≥ 33
  （33点 witness・三重検査）。(2) witness W33・W・W' の極大性と
  34/35-不活性（完全列挙・2実装一致）。T=34 witness は（存在すれば）
  3つの既知 witness のいずれも含まない。11×11 空盤・19 roots には
  影響しない。
---

## 結果

**(1) 下界更新（厳密）**: K_circ(2,8,13) ≥ 33。witness は
W33 = W ∪ {(1,4,12)}（点 id 201・z=12 新レイヤー）。ここで W は
(2,8,12) 32点 witness（s777・[round25]・B(2,8,13) に id 保存埋め込み）。
セル {32..35} → **{33..35}**。cap 35 [K1755 線形領域] は不変。

**(2) W33 の極大性（厳密）**: W33 に 1点追加して安全な 34点集合は
存在しない。W33 の必要条件を満たす 1点追加は 194・163・126 の 3つ
（W の k=2 列挙で 201 を含む組）で、違反は 1・3・4。

**(3) W・W' の B(2,8,12) 内極大性（厳密）**: 両 (2,8,12) 32点
witness（s777・s121212）とも、B(2,8,12) 内に 1点追加可能点がない
（addable=0）。W の B(2,8,12) 内必要条件通過追加は 73・121・126・163
（違反 4・3・4・3）、W' は 58・60・64・75・114・126・134・169・189
（違反 5・4・4・1・5・5・6・9・6）。(2,8,12) ∈ {32,33,34} の
うち 33 が SA 陰性（6 seed × 8M [round28]）であることと合わせ、
両 witness が maximum cap である可能性（= 32 が exact）を強く示唆
（非証明）。

**(4) 34/35-不活性（厳密）**: W と W' のいずれを含む安全な 34点・
35点集合も存在しない。よって W33 を含む 34/35 点安全集合も存在しない
（W33 ⊃ W のため）。T=34/35 witness（存在すれば）は 3つの既知
witness をすべて含まない。

### 列挙の完全性

- 編集スコープ: 32点 base からの (0除去+1追加) と (0除去+2追加)。
  2追加が同行もカバー（size ≤ 1 行のみ・size 2 行への 2点追加は
  行サイズ 4 で必要条件違反として正しく除外）。
- 枝刈りは K1755 必要条件（行サイズ ≤ 3 [同行 4点は共線]・
  全行 pair-sum distinct ⊆ [1, 2m−3 = 23] [平行 2 行の等和ペアは
  共円 quad]）。**安全集合は必要条件を必ず満たす**ので過剰除去なし。
- 通過候補: W は k=1 で 7・k=2 で 9、W' は k=1 で 13・k=2 で 34。
  catalog 違反（cat_2_8_13.json・r28 で C(208,4)=75,760,620 全照合
  PASS 済み）は W k=1: 0,1,3,3,3,4,4（唯一の 0 が 201）・k=2:
  1,3,4,4,4,6,7,7,8（0 なし）、W' は全候補 ≥ 1。
- **2実装独立検証**: (1) 自由和フィルタ列挙（enumerate_ext_2813.js）
  と (2) 自由和ロジックなし brute-force（verify_ext_2813_brute.js・
  全 C(176,1)=176・C(176,2)=15,400 超集合を直接必要条件検査）が
  **同一の候補集合・同一の違反数**で一致（k=1・k=2 とも両 witness）。
- 33点 witness の正の結果は第3検査として witness_check.py
  （catalog-free Fraction・C(33,4)=40,920 組）で 0 違反を確認。
- 35-不活性の導出: 35点安全集合 S ⊇ W があれば S \ W は 3 点なので
  1点除いた 34点部分集合は W を含む安全集合 → 34-不活性と矛盾。
  36 点以上は cap ≤ 35 [K1755] で最初から不存在。

### 構造の対比（観察・2例）

- W は Sum2 19/23 使用（自由値 {15,18,22,23}）で、唯一の安全拡張
  201 は新レイヤー z=12。旧レイヤー内の候補（73・121・126・163）は
  すべて違反 ≥ 3。
- W' は Sum2 16/23 使用（自由値 7 つ・予算は W より裕福）だが
  33/34 拡張がすべて違反。Sum2 予算の余裕は拡張可能性を保証しない。

## エピステミック状態

- (1)〜(4) は完全列挙・厳密。T=34 全体の非存在は主張しない
  （セル {33..35} 維持）。T=34 SA（warm start = W+{194,201}
  違反 1・seed 31337/777・8M iters）はヒューリスティックで
  継続中・現時点不発（best=1）。T=35 の SA 陰性（warm 3 状態 ×
  8M・cold 2 seed × 8M・best 4〜5）もヒューリスティック
  [round35b]。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=8 列の現況 [round25/r28]: m=8 {25..29}・m=9 {27..31}・
  m=10 {28..32}・m=11 {29..33}・m=12 {32..34}（T=33 は 6 seed ×
  8M SA 陰性 [r28]・ヒューリスティック）・m=13 **{33..35}**
  （本項目で {32..35} から更新）。
