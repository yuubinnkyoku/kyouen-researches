---
id: K2932
title: "C9 異常の原因探し — trace-1 類同士の P_C スワップ仮説は q=4 bucket-level census に反する (現行 χ² 17.6 vs swap 30.0 / 47.7)。C9 の多項式が単純に誤りとは考えにくい"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- testing whether the q=4 C9 excess is a trace-1 label/polynomial swap
- C9 swap hypothesis rejected by the q=4 bucket-level census
relations:
- type: related
  target: K2931
  note: "q=4 bucket (1,1) の C9 過剰 (9 対 4.42) の原因候補を検定"
- type: depends_on
  target: K2910
  note: "論文 Table 1 の P_C とクラスの対応"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/c9_swap_check.py
  role: verifier
  note: "q=4 bucket-level census (N=831) の chi2 を現行表と 2 つの swap 仮説で比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c9_swap_check.json
  role: data
  note: "current chi2 17.6 / swap(2,540) 30.0 / swap(4,3240) 47.7"
---

## 動機

`K2929`–`K2931`: q=4 の class-level で bucket (1,1) の **C9 (3^9) が過剰** (3 標本 N=320 で 9 対 4.42、
exact χ² 7.96 p .020、size 比例は p .24)。q=4 は C9 の P_C を実質検定する最初の点
(P_C(2)=0, q=3 期待 0.44)。

原因候補: 論文 Table 1 の V6 ラベル `(3^2)` と我々のクラス C9 の対応が間違っているのでは？
同じ trace を持つクラス同士の入れ替えは **trace-level 検定では見えない**。

trace=1 の 6 類と P(q):

| クラス (27直線 cycle type) | size | (a,b,c,d) | P2, P3, P4, P5 |
|---|---|---|---|
| `2^12 1^3` | 540 | (−1,−3,3,0) | 2, 36, 156, 440 |
| **`3^9` (C9)** | 480 | (−3,0,−2,12) | 0, 6, **68**, 252 |
| `4^5 2^3 1` | 3240 | (−1,−1,−1,−2) | 0, 40, 170, 468 |
| `6^4 3` | 4320 | (−1,0,0,0) | 8, 54, 192, 500 |
| `8^3 2 1` | 6480 | (1,1,1,0) | 30, 120, 340, 780 |
| `9^3` | 5760 | (0,0,1,0) | 18, 84, 260, 630 |

q=2 の観測: (2,540)=0, C9=0, (4,3240)=0 (いずれも 0 観測) に対し、 (6)=25, (8)=148, (9)=75 は
観測され q=2 class-level 検定 (K2915) は整合 → この 3 つは正しい対応。
入れ替え候補は q=2 で 0 観測の **C9 ↔ (2, 2^12 1^3, 1)** または **C9 ↔ (4, 4^5 2^3 1, 1)** の 2 つ。

## 検定: q=4 bucket-level census (N=831) の χ²

| 表 | bucket-level χ² | TV | bucket (1,7) 期待 | bucket (1,3) 期待 |
|---|---|---|---|---|
| **現行** | **17.6** | .060 | **5.27** (観測 7) | **172.45** (観測 193) |
| swap C9↔(2,540) | 30.0 | .063 | 2.04 | 172.45 |
| swap C9↔(4,3240) | 47.7 | .099 | 5.27 | 140.0 |

- スワップは q=4 bucket-level の当てはまりを**悪化させる**:
  (2,540) の swap は bucket (1,7) の期待を 5.27→2.04 にし (観測 7)、
  (4,3240) の swap は bucket (1,3) の期待を 172.45→140.0 にする (観測 193)。
- q=3 class-level (1,1) (N=110, K2923) でも swap は当てはまりを悪化させる (exact χ² 1.83 に対し
  swap は ~4.1–4.4)。

## 結論

**単純な trace-1 ラベル／多項式スワップでは C9 異常は説明できない。**
異常の原因は不明のまま (統計揺れか、より微妙な P_C9 の食い違いか)。
q=4 (1,1) の N=320 での p .020 は記録として残る。

## 検証

- ゲート `C9SWAP/*`、テスト `C9SwapTests`。

## 追記 (K2933)

第4標本で C9 異常は解消した (統合 N=509 で exact p .098)。この swap 検定は「揺れだった場合に備えた」記録として残す。
