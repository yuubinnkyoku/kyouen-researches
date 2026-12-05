---
id: K1694
title: "CAPS_q 閉形式 — K1693 需給上限の O(w) 閉形式導出と w=6..8・q=5..10 の9開前線 (6x31/6x26/6x23/7x38/7x32/7x28/7x26/8x29/8x26) でのプロファイル除外 (27..135 クラス死滅・石数下界系、生存クラスへの主張なし)"
kind: proposition
status: computed
topics: [rectangles, maximal-safe]
aliases: []
relations:
- type: depends_on
  target: K1693
  note: "q>=5 計数クラス機構の前半成果 (3前線・w=4..5)。本項はその CAPS_q に閉形式を与え、w=6..8 の9前線へ拡張 (K1693 が未収録とした w=6 表のギャップを埋める)"
- type: depends_on
  target: K1202
  note: "blocking-counting 需給機構の源流 (w=3, q=4)。閉形式は q=4 でも成立し較正ゲートで検証"
- type: depends_on
  target: K1207
  note: "w-general q=4 計数クラス表 (w=4..7)。トップ B 較正値 236/566/1112/1928 として使用"
artifacts:
- path: research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/README.md
  role: proof
  note: "主張 C1 (閉形式)・C2 (9前線デッドリストと石数下界系) の記述・4ゲート検証規律の開示"
- path: research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/scripts/caps_closed_form_w6_w8.py
  role: proof
  note: "実装A (composition 再帰)・実装B (literal 列挙) は出版済みスクリプトから verbatim、実装C が新閉形式。全ゲート通過時のみ exit 0 (fail-closed)"
- path: research/experiments/qgeneral-caps-closed-form-w6-w8-20261205/output/caps_closed_form_w6_w8.json
  role: data
  note: "9表の完全クラス表 (compact 行形式)・9前線デッドリスト・石数集計・検証カバレッジ"
---

## 主張

**C1 (CAPS_q 閉形式)。** K1693 の被覆発生数上限
`CAPS_q(r) = sum over 非水平 (q-1)-部分集合 Q of sum_{i in D} max(0, 2-u_i(Q))`
(k = sum r, t = q-1, D = 欠損行集合, h = 飽和行数) に対し、和の順序交換により

`CAPS_q(r) = sum_{i in D} [ 2*C(k-r_i, t) + r_i*C(k-r_i, t-1) - 2*(h - [r_i = t]) ]`

が成り立つ。根拠: (i) u_i=0 の非水平 t-部分集合は「行 i を避ける t-部分集合」
C(k-r_i, t) 個から水平もの (飽和行 j≠i の全石集合、h - [r_i=t] 個。安全性より
行石数は高々 t なので水平 t-部分集合は飽和行の全石集合に限る) を除いたもの、
(ii) u_i=1 は r_i*C(k-r_i, t-1) 個で常に非水平 (t-1 >= 1 石が行 i 外)、
(iii) u_i >= 2 の寄与は max(0, 2-u_i) = 0。各項は O(w) 評価でき、
w=8 q=10 (24,310 クラス) の全表も数秒。

**C2 (9開前線でのプロファイル除外と石数下界)。** 閉形式により、CSV で
開前線と記録された以下の (w,q,m) において `B_q(r) < m` の行プロファイル
クラスは witness を持てない (プロファイルのみによる厳密除外):

| 前線 | クラス総数 | 死滅 | 死滅クラスの最大石数 | witness 石数の下界 |
|---|---|---|---|---|
| (6,5) 6x31 | 209 | 27 | 6 | >= 7 |
| (6,6) 6x26 | 461 | 32 | 7 | >= 7 |
| (6,7) 6x23 | 923 | 43 | 7 | >= 8 |
| (7,5) 7x38 | 329 | 27 | 6 | >= 7 |
| (7,6) 7x32 | 791 | 40 | 7 | >= 7 |
| (7,7) 7x28 | 1715 | 44 | 7 | >= 8 |
| (7,8) 7x26 | 3431 | 65 | 8 | >= 9 |
| (8,9) 8x29 | 12869 | 95 | 9 | >= 10 |
| (8,10) 8x26 | 24309 | 135 | 10 | >= 11 |

石数下界系: witness の石数 n はそのプロファイルの和に等しいので、
k = n のクラスが全滅する n は witness の石数として不可能
(既知 witness の実際の石数 22..71 よりはるかに弱いが厳密な必要条件)。

## 検証 (fail-closed・4ゲート全通過時のみ exit 0)

1. q=4 較正: w=3..7 トップ B = 68/236/566/1112/1928 (K1202/K1207 出版値) を
   閉形式で再現。
2. bit-exact 回帰: K1693 出版表 (445 クラス行・3前線デッドリスト 22/26/30) を
   閉形式で完全再現。
3. A (composition 再帰) vs C (閉形式): w<=7 の 7859 クラス全数一致。
   w=8 は決定的サンプル (毎20番目): (8,9) 644/12869、(8,10) 1216/24309。
4. B (literal 列挙) vs C: 各表で石数最小 400 クラス (C(k,t) <= 60000) 全数 +
   決定的サンプル (最大22/表)。カバレッジは output JSON に正確記録。

## 限界

- 死滅クラスは少数石 (k <= 10) に限り、トップクラスは除外できない。
  前線の決着は各前線レーン (six-row/eight-row 群) の領域であり、本項は
  インスタンス削減のみを提供する (takeover ではない)。
- 生存クラスへの不在主張は一切行わない。集計上界は K0318 curve-packing
  上界より弱く、上界改善としては主張しない。
- w=8 の A vs C はサンプリング (開示済み)。閉形式自体は w<=7 全数と
  出版値 bit-exact で強く検証済み。