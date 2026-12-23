# 2026-12-22 用語訂正 (exponent vs max order) と W(E8) サンプリング (新ゴール round 64)

前ラウンド: `research/log/2026-12-22-cubic-weyl-e7-rational.md` (K3012)。

## やったこと

- **rationality_orders_check.py** (新規): 保存済みの order 集合から max と lcm を再計算。
  - JSON の `exponent` フィールドは **最大位数** (max element order) だった (lcm ではない)。
  - 真の exponent: E7=2520, E6=360, H4=60, F4=24, B5/B6/D5/D6=120, B7=D7=840。
  - K3010/K3011/K3012 の本文・表の「指数」→「最大位数」に訂正 + K3013 注記。
  - crystallographic_rationality.py に orders/max_order/exponent_lcm を追加して再生成 (4 s)。
- **e8_sampling_probe.py** (新規): W(E8) の乱択 100 元 (seed 42, 8 次元反射表現, 240 根作用)。
  位数 n を求め、gcd(m,n)=1 の全 m で trace(g^k) k=1..8 を比較 (char poly) → **反例なし**。
  orders seen {2,3,4,5,6,7,8,10,12,15,30}。E8 は未判定のまま (rational 予想を支持)。
- **K3013** 追加。

## 結果

- 訂正: 「指数」列は最大位数だった。真の exponent は lcm (E7 2520 等)。
- E8: 100 元サンプルで char poly の反例なし → 未判定。

## 検証

- ゲート RATORD/* 1 + E8SAMPLE/* 1、テスト RationalityOrdersAndE8Tests 2 個、全ゲート再実行。
- lead 計算 (subagent なし)。

## ファイル

- 新規: `rationality_orders_check.py`, `output/rationality_orders_check.json`, `output/rationality_orders_check.log`,
  `e8_sampling_probe.py`, `output/e8_sampling_probe.json`, `output/e8_sampling_probe.log`
- 更新: `crystallographic_rationality.py`, `output/crystallographic_rationality.json`, `run.py`, `test_sixer.py`,
  K3010, K3011, K3012
- 知識: `K3013`
