---
id: K3032
title: "**13 関数 span の {-1,0,1} 全探索**: 3^13 = 1,594,323 通りの整数結合を網羅 (meet-in-the-middle) → norm 1 のヒット **38 個**、distinct な関数 **7 個** (degrees 1,6,15,15,20,30,81 = 1, χ₆, ψ₁₅, χ₁₅', χ₂₀, χ₃₀, χ₈₁)。よって 13 関数 span の {-1,0,1} ラティスに新規既約はない (K3031 の ≤4 項探索を全数に拡張)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exhaustive {-1,0,1}^13 norm-1 search: 1594323 combinations, 38 hits, 7 distinct irreducible functions"
- "no new irreducibles in the {-1,0,1} lattice of 13 known class functions (degrees 1,6,15,20,30,81)"
relations:
- type: extends
  target: K3031
  note: "K3031 の ≤4 項・係数 ±1,±2 探索を {-1,0,1}^13 の全数探索に拡張 (同じ 7 既約)"
- type: related
  target: K3030
  note: "ψ₁₅ (degree 15) と χ₁₅' (degree 15) の 2 つが degree 15"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/norm1_full_search.py
  role: solver
  note: "13 関数の Gram 行列を作り、7+6 分割の meet-in-the-middle で 3^13 全数を走査; norm 1・正次数のヒットを分類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/norm1_full_search.json
  role: data
  note: "n_combinations 1594323, n_hits 38, n_distinct_functions 7, degrees [1,6,15,20,30,81], checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/norm1_full_search.log
  role: log
  note: "実行ログ: combos/hits/distinct/degrees, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "NORMSRCH/* 2 ゲート"
---

## 設定

13 関数: 1, t, χ₆, π, χ₂₀, f, χ₂, χ₃, χ₄, coef0..coef3 (K3028/K3031 のもの)。
係数 c ∈ {−1,0,1}^13 の全 3^13 = 1,594,323 通りを meet-in-the-middle (7+6 分割) で走査。

## 結果 (norm1_full_search.py)

- norm 1・正次数のヒット: **38 個**。
- それらが与える distinct な関数: **7 個**、degrees **1, 6, 15, 15, 20, 30, 81**
  (= 1, χ₆, ψ₁₅, χ₁₅', χ₂₀, χ₃₀, χ₈₁; degree 15 は 2 個)。
- → **13 関数 span の {-1,0,1} ラティスに新規既約キャラクタはない**。
  K3031 の探索 (≤4 項, 係数 ±1,±2) を全数 {-1,0,1}^13 に拡張しても同じ 7 既約。
- checks 5 個 all True (n_combinations 1594323, hits 38, distinct 7, degrees, 15 が 2 個)。

## 検証

- ゲート `NORMSRCH/*` 2 個、テスト Norm1FullSearchTests 1 個。
- lead 計算 (subagent なし)。

## 限界

- 係数は {-1,0,1} のみ; ±2 を含む組合せは 5^13 で全数は未探索 (K3031 は ≤4 項で ±2 を試した)。
- 13 関数の span の外の既約 (残り 18 個) は別のクラス関数が必要。
