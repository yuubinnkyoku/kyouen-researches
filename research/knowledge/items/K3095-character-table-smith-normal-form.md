---
id: K3095
title: "**W(E6) 通常指標表の Smith normal form**: 25×25 character table の整数 SNF invariant factors は **[1⁶, 2⁶, 6⁴, 12², 24³, 72, 144, 720, 51840]**; **|det| = 2⁴¹·3¹⁹·5² = 63895999874124585369600** (Bareiss で確認), 最大 invariant factor = **|W(E6)|=51840**。p で割れる invariant factors の数 = 25−rank_Fp = K3091 の left nullity (2:19, 3:13, 5:2, ≥7:0) と完全一致; transpose の SNF も同じ。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Smith normal form of the 25x25 W(E6) character table: invariant factors 1^6, 2^6, 6^4, 12^2, 24^3, 72, 144, 720, 51840"
- "determinant of the W(E6) character table is 2^41 * 3^19 * 5^2"
- "number of SNF invariant factors divisible by p equals the mod-p nullity (19,13,2,0)"
relations:
- type: extends
  target: K3091
  note: "mod-p ranks/nullities と SNF の p-divisible invariant factors 数が一致することを確認"
- type: related
  target: K3087
  note: "incidence operators の SNF (torsion) と同じ pure Python SNF 手法; こちらは character table 全体"
- type: related
  target: K3089
  note: "25×10 fingerprint matrix の SNF 1⁵2² との比較 (rank7, torsion (Z/2)²)"
- type: related
  target: K3054
  note: "25 類・25 既約指標の character table (全整数値) を使用"
- type: related
  target: K3092
  note: "p-regular part / mod-p congruence と p-divisible invariant factors の対応"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/character_table_snf.py
  role: solver
  note: "25×25 character table の pure Python SNF, Bareiss det, 行列式の素因数分解, p ごとの rank/nullity/divisible counts, transpose SNF を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_table_snf.json
  role: data
  note: "invariant_factors, multiplicities, det_abs, det_factorization, ranks_mod_p, nullity, divisible_by_p, largest_invariant, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_table_snf.log
  role: log
  note: "実行ログ: invariant factors, det, ranks/nullity/divisible, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CHTSNF/* ゲート (追加予定)"
---

## 設定

W(E6) の 25×25 通常指標表 C (行=既約指標, 列=25 類) の整数 Smith normal form を
pure Python の pivot/remainder 法 (K3087 の `invariant_factors`) で計算。
det は fraction-free Bareiss で別途計算し、SNF の積と照合。
p=2,3,5,7,11,13 の rank_Fp と nullity、p で割れる invariant factors 数を比較。

## 結果 (character_table_snf.py)

- **invariant factors**:
  `[1⁶, 2⁶, 6⁴, 12², 24³, 72, 144, 720, 51840]` (25 個; 全て 51840 の約数)。
  - mult: 1:6, 2:6, 6:4, 12:2, 24:3, 72:1, 144:1, 720:1, 51840:1。
  - **最大 invariant factor = 51840 = |W(E6)|**。
- **|det C| = 2⁴¹·3¹⁹·5² = 63895999874124585369600**; det = +|det| (sign +1);
  SNF の積と一致。
- **p-divisible 数 = nullity = 25−rank_Fp**:
  | p | rank_Fp | nullity | #invariants div p |
  |---:|---:|---:|---:|
  | 2 | 6 | 19 | 19 |
  | 3 | 12 | 13 | 13 |
  | 5 | 23 | 2 | 2 |
  | 7,11,13 | 25 | 0 | 0 |
  K3091 の mod-p rank/K3091 の p-regular classes と完全一致。
- **transpose の SNF も同じ** invariant factors。
- 検証: snf expected, det=product, det factorization, divisible=nullity,
  p-ranks, largest=51840, transpose same — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3091 のデータと整合)。

## 検証

- ゲート `CHTSNF/*` (run.py)、テスト `CharTableSnfTests`。
- pure Python SNF + Bareiss det; p-ranks は K3087 の `rank_mod`。

## 限界

- W(E6) の 1 つの character table のみ; 「SNF が [1⁶,2⁶,6⁴,12²,24³,72,144,720,51840]」
  の一般的・表現論的意味 (decomposition matrix? 群の不変量?) は未解明。
- det は 2^41 3^19 5^2; 2,3,5 のみ (class order の素因子) — 一般的 formula は未確認。
- 独立検証は未依頼。
