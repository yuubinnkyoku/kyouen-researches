---
id: K3013
title: "rationality 表の用語訂正と W(E8) の現状: 我々が K3010–K3012 の表で『指数 (exponent)』と書いた列は実は **最大位数 (max element order)** であり、群論の exponent (= 位数の lcm) ではない (両者は全群で不一致: W(E7) max 30 vs lcm 2520, W(E6) 12 vs 360, W(H4) 30 vs 60, W(F4) 12 vs 24, W(B5,B6,D5,D6) 12 vs 120, W(B7)=W(D7) 24 vs 840)。**W(E8) は無作為 100 元 (seed 42, 8 次元反射表現) で、位数と互いに素な全ての冪の特性多項式が一致し反例なし** → 未判定のまま (rational 予想を支持)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "correction: the 'exponent' column in the rationality tables is max element order, not exponent (lcm of orders)"
- "W(E7) max order 30, exponent 2520; W(E6) max 12, exponent 360; W(H4) max 30, exponent 60"
- "W(E8) sampling probe: 100 random elements, no coprime-power char-poly obstruction"
relations:
- type: extends
  target: K3012
  note: "K3010–K3012 の表の '指数' 列を最大位数に訂正し、真の exponent (lcm) を計算"
- type: related
  target: K3011
  note: "H4 の指数 30 → 最大位数 30; 真の exponent は 60"
- type: related
  target: K3010
  note: "F4 指数 12 → 最大位数 12; exponent 24"
- type: related
  target: K3009
  note: "K3009 の probe の exponent 列は lcm で正しい (定義が異なる)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/rationality_orders_check.py
  role: solver
  note: "保存済み orders から max と lcm を再計算し、JSON の 'exponent' フィールドが max order であることを確認: output/rationality_orders_check.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/rationality_orders_check.json
  role: data
  note: "rows (F4,B5,B6,D5,D6,H4,E7,B7,D7,E6): orders, max_order, exponent_lcm, stored_exponent_field; checks 7 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/e8_sampling_probe.py
  role: solver
  note: "W(E8) 8 次元反射表現の乱択 100 元 (seed 42): 位数 n を 240 根作用から計算し、gcd(m,n)=1 の全 m で power sums trace(g^k) k=1..8 を比較 → 反例なし: output/e8_sampling_probe.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/e8_sampling_probe.json
  role: data
  note: "n_samples 100, seed 42, witness null, orders_seen [2,3,4,5,6,7,8,10,12,15,30], checks 2 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "RATORD/* 1 + E8SAMPLE/* 1 ゲート"
---

## 訂正 (用語)

K3010–K3012 の表の列「指数 / exp」は、実際には JSON の `exponent` フィールド
= `max(orders)` = **最大位数** を指していた。群論の **exponent** は位数の lcm であり、
両者は一致しない:

| 群 | 最大位数 | exponent = lcm(orders) |
|---|---|---|
| W(F4) | 12 | 24 |
| W(B5), W(B6), W(D5), W(D6) | 12 | 120 |
| W(E6) | 12 | 360 |
| W(H4) | 30 | 60 |
| W(E7) | 30 | 2520 |
| W(B7), W(D7) | 24 | 840 |

- 検証: `rationality_orders_check.py` が保存済みの order 集合 (crystallographic/H4/E7 JSON,
  E6 は field_spectrum の 25 類) から max と lcm を再計算 → JSON の `exponent` は
  max と全一致、lcm とは全不一致 (checks 7 個 all True)。
- 注: K3009 の小群 probe の `exponent` 列は L = lcm(orders) で計算しており正しい
  (S6: 60, A5: 30, D5: 10 など)。混乱を避けるため、K3010–K3012 の表は
  「最大位数」の列と読み替えること。
- K3010/K3011/K3012 の本文も「指数」→「最大位数」に修正した
  (E7: 最大位数 30 = Coxeter 数 h=30; H4: 最大位数 30 = h=30; F4: 最大位数 12 = h=12)。

## W(E8) の現状 (未判定)

- W(E8) は 696,729,600 元で全数法は不可能。
- **無作為サンプリング**: 8 次元反射表現 (有理行列) で 8 単純反射の random word 100 個
  (seed 42, 長さ {3,4,5,6,8,10,12,15,18})。各 g の位数 n を 240 根への作用から求め、
  gcd(m,n)=1 の全 m について trace(g^k) (k=1..8) を比較 (Newton で特性多項式を決定)。
  **100 元すべてで反例なし** (同一 char poly) → 非 rational の証拠は見つからない。
- ただしサンプリングは証明ではない: **W(E8) は未判定のまま**。
- 見られた位数: {2,3,4,5,6,7,8,10,12,15,30}。

## 検証

- ゲート `RATORD/*` 1 + `E8SAMPLE/*` 1、テスト RationalityOrdersAndE8Tests 2 個。
- 独立検証はなし (lead 計算; 直前の subagent PI_AI_ERROR 連続のため)。

## 限界

- E8 は未判定 (サンプル 100 元のみ)。
- 「指数」の誤記は K3010–K3012 の表・本文にあった (本項目で訂正)。JSON の
  `exponent` フィールド名は互換のため残してあり、max_order / exponent_lcm を併記。


## 追記 (round 65, K3014): E8 サンプリングは vacuous — 撤回

- 有理表現 (W(E8) の 8 次元反射表現は整数行列 = 有理表現) では、gcd(m,|g|)=1 の任意の m で
  **char poly(g^m) = char poly(g) が常に成立** (固有値は 1 の冪根、Galois 安定、ζ↦ζ^m)。
- 実例: **A5 は非 rational** だが 5 点置換表現で 60 元・152 組の coprime 冪の char poly が
  全て一致 (不一致 0)。
- よって本項目の E8 サンプリング (char poly 比較) は **E8 の rationality について何の
  証拠にもならない**。「rational 予想を支持」の記述は撤回。**E8 は未判定のまま**。
