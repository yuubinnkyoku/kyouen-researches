---
id: K3020
title: "**F_q-twist 数**: q=2,4,8,16,32,64 の F_q-同型類 (exact 36,25,30,22,35,21) を Frobenius 類 C_k ごとに数えた。**F_q 形の数 (=その Frobenius 類の twist 数) の分布**: q=2 → {1:7,2:8,3:1,4:1,6:1} (18 類), q=4 → {1:2,2:4,3:2,4:1,5:1} (10 類), q=8 → {1:1,2:8,3:1,4:1,6:1} (12 類), q=16 → {2:3,3:1,4:2,5:1} (7 類), q=32 → {1:6,2:8,3:1,4:1,6:1} (17 類), q=64 → {2:1,3:2,4:2,5:1} (6 類)。和は既知の exact 同型類数と一致。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "twist counts: number of F_q-isomorphism classes per Frobenius class for q=2,4,8,16,32,64"
- "q=2: 18 Frobenius classes, distribution {1:7,2:8,3:1,4:1,6:1}; q=64: 6 classes {2:1,3:2,4:2,5:1}"
relations:
- type: related
  target: K3003
  note: "Frobenius 類 = class map の行き先 W(E6) クラス; q ごとの行き先分布 (twist 数)"
- type: related
  target: K3008
  note: "Q3 (twist/descent) の最初の定量データ: F_q 形の Frobenius 類ごとの数"
- type: related
  target: K2950
  note: "q=2 の 36 同型類の Frobenius 類分布 (18 類)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/twist_counts.py
  role: solver
  note: "q=2,4,8,16,32,64 の F_q 同型類 (f4/f8/f16/f32 iso classes, f64 closure 21) を Frobenius 類ラベルで集計; 分布とチェック"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/twist_counts.json
  role: data
  note: "forms_per_frobenius_class (6 q), distribution, n_iso_classes_expected, n_frobenius_classes, checks 8 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/twist_counts.log
  role: log
  note: "実行ログ: 各 q の n_iso, n_frob, dist, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TWIST/* 2 ゲート"
---

## 設定

F_q 上の同型類 c は Frobenius 類 (W(E6) クラス C_k) を持つ (K3003 の target)。
同じ Frobenius 類に属する F_q-同型類の個数を「そのクラスの F_q 形の数」= twist 数と呼ぶ。

## 結果 (twist_counts.py)

| q | #iso 類 | #Frob 類 | 分布 (forms per class) |
|---|---|---|---|
| 2 | 36 | 18 | {1:7, 2:8, 3:1, 4:1, 6:1} |
| 4 | 25 | 10 | {1:2, 2:4, 3:2, 4:1, 5:1} |
| 8 | 30 | 12 | {1:1, 2:8, 3:1, 4:1, 6:1} |
| 16 | 22 | 7 | {2:3, 3:1, 4:2, 5:1} |
| 32 | 35 | 17 | {1:6, 2:8, 3:1, 4:1, 6:1} |
| 64 | 21 | 6 | {2:1, 3:2, 4:2, 5:1} |

- 和 = 36,25,30,22,35,21 = 既知の exact F_q 同型類数に一致 (checks)。
- データ源: q=2 f2 orbits の class; q=4 square_class_f4; q=8 class_f8;
  q=16/32 各 iso class の member の class_f16/f32; q=64 f64 closure components (21, exact)。
- 観察: q=2,8,32 は {2:8} を共有するなど似た形 (8 個の 2 形クラス)。
  q=16,64 は {2,3,4,5} 型 (1 が無い)。

## 検証

- ゲート `TWIST/*` 2 個、テスト TwistCountsTests 2 個; checks 8 個 all True。
- lead 計算 (subagent なし)。

## 限界

- 数えているのは「F_q 同型類の Frobenius 類ごとの個数」だけ。
  群論的な twist (H^1) の記述・|Aut| との関係は未整備 (Q3 の入口)。
- q=64 は closure components (= exact 21) を iso classes として使用。


## 追記 (round 74, K3021): twist 数と mass の関係 (q=2)

- #forms(C) = |PGL4(F2)|·mass_C = 20160·(|C|P_C(2)/51840) が 18 類で一致 (K3021)。
