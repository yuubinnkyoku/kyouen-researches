---
id: K2920
title: "25 類の実現状況の正確な内訳 — 明示的な三次方程式は 22 類 (F_2 18, F_3 3, F_9 底変換 1)、残る 3 類 (S_6 型 1^6, 2^2 1^2, 4·2) は K2593 の一般位置 6 点配置の存在のみ。K2900 追記3 の「25 類すべてに明示的」「24 類が直接」は誤記"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "accurate realisation status: 22 explicit cubic equations, 3 existence-only"
- correction of the "25 explicit realisations" overstatement
relations:
- type: supersedes
  target: K2900
  note: "追記3 の『25 類すべてに明示的な実現（24 類が直接）』は誤記。正しくは 21 類が明示的、4 類は存在のみ"
- type: depends_on
  target: K2593
  note: "残る 4 類の実現は一般位置 6 点配置の存在 (最小の体の表) に拠る"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/realisation_status.py
  role: verifier
  note: "class_ledger.json, f3_witness*.json, last_class_by_base_change.json から 25 類の内訳を再構成"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/realisation_status.json
  role: data
  note: "explicit 21 (F2 18, F3 2, F9 1), existence-only 4"
---

## 何を訂正するか

`K2900` 追記3 は「**25 類すべてに明示的な実現**（24 類が直接、1 類が底変換）」と書いたが、
これは数え間違い。実際に集計すると:

| | 数 |
|---|---|
| `F_2` の明示的な witness（国勢調査 16 + `K2901` の構成 2） | 18 |
| `F_3` の明示的な witness（`f3_witness.json`, `f3_witness_6_4_3.json`, `f3_witness_3_3.json`） | 3 |
| `F_9` への底変換（`last_class_by_base_change.json`） | 1 |
| **明示的な三次方程式がある合計** | **22** |
| 存在のみ（一般位置 6 点配置, `K2593`） | 3 |
| **合計** | **25** |

## 明示式がない 3 類

| order | cycle type | trace | size | S₆ 型 | 最小の体 |
|---|---|---|---|---|---|
| 1 | `1^27` | 7 | 1 | `1^6` | q=4 |
| 2 | `2^10 1^7` | 3 | 270 | `2^2 1^2` | q=4 |
| 4 | `4^5 2^3 1` | 1 | 3240 | `4·2` | q=3 |

これらは `K2593` の「一般位置の 6 点配置」が q=3 または q=4 に存在することから、
blow-up / 反標準写像で滑らかな三次曲面が得られる（存在の証明）。
ただし **explicit な三次方程式・点数による類の確認はまだ書いていない**。

## 正しい言い方

- **25 類すべてが実現している**（存在する）: 21 類は明示的な三次方程式、4 類は 6 点配置の存在経由。
- **明示的な実現は 22 類**（21 類が直接 + 1 類が底変換）。「24 類が直接」は誤記。

## 検証

- ゲート `REALSTAT/*`、テスト `RealisationStatusTests`。
- 内訳: explicit 22 = 18 + 3 + 1, existence-only 3 (S₆ 型 `1^6`, `2^2 1^2`, `4·2`)。

## 残っている問い

- 3 類の明示的な三次方程式（最小の体 q=3 または q=4）を与えること。

## 追記 (K2921)

`(3,3)` の F_3 witness が探索で見つかった（`K2921`: #X=13,91,919, t3=7）。
明示的な三次方程式は **22 類**、existence-only は **3 類**（`1^6`, `2^2 1^2`, `4·2`）になった。

## 追記 2 (K2922)

残る existence-only の 3 類も明示化された（`K2922`）: identity は Fermat/F4、
(4·2) は F3 探索、 (2^2 1^2) は F5 探索。**明示的な三次方程式 25 類・existence-only 0**。
内訳は F2 18, F3 4, F4 1, F5 1, F9 1。
