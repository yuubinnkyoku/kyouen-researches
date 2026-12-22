---
id: K2920
title: "25 類の実現状況の正確な内訳 — 明示的な三次方程式は 21 類 (F_2 18, F_3 2, F_9 底変換 1)、残る 4 類 (S_6 型 1^6, 2^2 1^2, 3^2, 4·2) は K2593 の一般位置 6 点配置の存在のみ。K2900 追記3 の「25 類すべてに明示的」「24 類が直接」は誤記"
kind: verification
status: verified
topics: [geometry, correctness]
aliases:
- accurate realisation status: 21 explicit cubic equations, 4 existence-only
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
| `F_3` の明示的な witness（`f3_witness.json`, `f3_witness_6_4_3.json`） | 2 |
| `F_9` への底変換（`last_class_by_base_change.json`） | 1 |
| **明示的な三次方程式がある合計** | **21** |
| 存在のみ（一般位置 6 点配置, `K2593`） | 4 |
| **合計** | **25** |

## 明示式がない 4 類

| order | cycle type | trace | size | S₆ 型 | 最小の体 |
|---|---|---|---|---|---|
| 1 | `1^27` | 7 | 1 | `1^6` | q=4 |
| 2 | `2^10 1^7` | 3 | 270 | `2^2 1^2` | q=4 |
| 3 | `3^9` | 1 | 480 | `3^2` | q=3 |
| 4 | `4^5 2^3 1` | 1 | 3240 | `4·2` | q=3 |

これらは `K2593` の「一般位置の 6 点配置」が q=3 または q=4 に存在することから、
blow-up / 反標準写像で滑らかな三次曲面が得られる（存在の証明）。
ただし **explicit な三次方程式・点数による類の確認はまだ書いていない**。

## 正しい言い方

- **25 類すべてが実現している**（存在する）: 21 類は明示的な三次方程式、4 類は 6 点配置の存在経由。
- **明示的な実現は 21 類**（20 類が直接 + 1 類が底変換）。「24 類が直接」は誤記。

## 検証

- ゲート `REALSTAT/*`、テスト `RealisationStatusTests`。
- 内訳: explicit 21 = 18 + 2 + 1, existence-only 4 (S₆ 型 `1^6`, `2^2 1^2`, `3^2`, `4·2`)。

## 残っている問い

- 4 類の明示的な三次方程式（最小の体 q=3 または q=4）を与えること。
