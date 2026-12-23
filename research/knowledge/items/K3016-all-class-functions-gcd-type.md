---
id: K3016
title: "**すべての W(E6) クラス関数は gcd(d,360) 型不変量**: class map target_d(c)=class(g^d) が gcd(d,360) のみに依存する (K3003) ので、任意の W(E6) クラス関数 f に対し **f(target_d(c)) は gcd 型のみ**。例: trace t (= #X 公式 q²+1+q·t), order, cycle_type_27 (= n_blocks, n27, 直線数), sixers_fixed, t_prefix, t1, t2, abcd。**trace 分布表** (24 型) を確定 (g=1: {−2:1,−1:3,0:8,1:11,2:9,3:2,4:1,5:1}; g=2: {−2:2,0:2,1:6,2:8,3:9,4:7,7:2}; g=72: {2:4,7:32}; g=360: {7:36})。**63 fields・2268 rows** の保存 t データと点公式が全一致 (不一致 0)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "every W(E6) class function gives a gcd(d,360)-type invariant"
- "trace histogram by gcd type: g=1 {-2:1,-1:3,0:8,1:11,2:9,3:2,4:1,5:1}, g=2 {-2:2,0:2,1:6,2:8,3:9,4:7,7:2}"
- "t and #X = q^2+1+q*t are gcd-type-controlled; verified on 63 fields (2268 rows)"
relations:
- type: extends
  target: K3015
  note: "直線数 (cycle_type_27 の固定点公式) も一般原理の一例; 本項目は任意のクラス関数に一般化"
- type: extends
  target: K3003
  note: "gcd(d,360) 型 class map の帰結: クラス関数は全て gcd 型不変量"
- type: related
  target: K3006
  note: "n_blocks, n27, Aut もクラス関数 (Aut は別枠) の例"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_class_function_table.py
  role: solver
  note: "24 gcd 型ごとに trace ヒストグラム (36 軌道) を計算; 63 fields・2268 rows の per-rep t と点公式 #X=q²+1+qt を照合; class-function フィールド一覧"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_class_function_table.json
  role: data
  note: "class_function_fields (trace,order,cycle_type_27,sixers_fixed,t_prefix,t1,t2,abcd), t_histogram_by_gcd (24 型), n_fields_checked 63, n_rows_checked 2268, trace_mismatches 0, point_formula_mismatches 0, checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_class_function_table.log
  role: log
  note: "実行ログ: 63 fields, 2268 rows, t_mismatches 0, p_mismatches 0, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDCLASS/* 2 ゲート"
---

## 一般原理

K3003: target_d(c) = class(g^d) は gcd(d,360) のみに依存する。
したがって **W(E6) の任意のクラス関数 f** (25 クラス上の関数) について
`f(target_d(c))` は gcd(d,360) のみの関数である。
field_spectrum に含まれるクラス関数的フィールド: trace, order, cycle_type_27,
sixers_fixed, t_prefix, t1, t2, abcd。
(既知の例: trace t → 点公式; cycle_type_27 → n_blocks, n27, 直線数。)

## trace 分布表 (24 gcd 型)

36 軌道にわたる trace のヒストグラム。例 (g → {t: 個数}):

- g=1: {−2:1, −1:3, 0:8, 1:11, 2:9, 3:2, 4:1, 5:1}
- g=2: {−2:2, 0:2, 1:6, 2:8, 3:9, 4:7, 7:2}
- g=3: {−2:2, −1:7, 0:2, 1:9, 2:2, 3:8, 5:4, 7:2}
- g=4: {−2:6, −1:6, 1:6, 2:4, 4:9, 7:5}
- g=6: {−2:2, −1:4, 2:4, 3:11, 7:15}
- g=8: {−2:6, 1:6, 2:4, 4:9, 7:11}
- g=9: {−1:7, 0:2, 1:9, 2:2, 3:8, 5:4, 7:4}
- g=60: {−2:2, −1:6, 7:28}; g=72: {2:4, 7:32}; g=360: {7:36}
- 全 24 型は `t_histogram_by_gcd`。

## 検証 (gcd_class_function_table.py)

- **63 fields・2268 rows** (t と n_points の行キーがある 58 tower fields + 5 missing fields):
  - per-rep の保存 t が gcd 公式の trace と**全一致 (0 不一致)**。
  - 保存 `n_points` が `q²+1+q·t` (q=2^d) と**全一致 (0 不一致)**。
- d=3,4,5,6 の field JSON には t/n_points の行キーがない; d=1,2 は行データなし
  → これら 6 体は本検査では未カバー (t の gcd 型性は式から従う)。
- checks 5 個 all True。

## 検証

- ゲート `GCDCLASS/*` 2 個、テスト GcdClassFunctionTableTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 内容は K3003 の直接の帰結 (新規性は「類関数すべてへの明示化 + trace 分布表 + 63 fields の一致確認」)。
- `field_spectrum` にあるクラス関数のうち上記 8 個のみ列挙。


## 追記 (round 75, K3022): trace t の正体 = 1 + 反射表現キャラクタ

- 直交関係: Σ|C|t = |W| = 51840, Σ|C|t² = 2|W| = 103680 → χ=t−1 は既約 6 次キャラクタ。
- 反射類 C16 (size 36) で χ=4 → 反射表現キャラクタ (sign twist でない)。t = 1 + χ_refl。


## 追記 (round 79, K3026): sixers_fixed の置換キャラクタ分解

- sixers_fixed は degree 72 の推移置換キャラクタ (norm 5) → f = 1+χ₆+χ₂₀+ρ (ρ degree 45, norm 2)。
