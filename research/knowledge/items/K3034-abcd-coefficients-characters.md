---
id: K3034
title: "**P_C(q) の abcd 係数から新たな既約キャラクタ**: a=abcd[0] (norm 1, a(1)=−15) → **χ₁₅' := −a は degree 15 の既約**; b=abcd[1] (norm 1, b(1)=81) → **χ₈₁ := b は degree 81 の既約**; **χ₃₀ := f−π+a** も norm 1・degree 30 の既約。13 関数 span の norm-1 整数結合探索 → **7 個の既約 (degrees 1,6,15,15,20,30,81)**: 1, χ₆, ψ₁₅, χ₁₅'=−a, χ₂₀, χ₃₀, χ₈₁。特に **sixers_fixed の完全分解 f = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀** (1+6+15+20+30=72; ρ=χ₁₅'+χ₃₀)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "abcd coefficients give irreducible characters chi_15a=-a (degree 15), chi_81=b (degree 81), chi_30=f-pi+a (degree 30)"
- "sixers_fixed = 1 + chi_6 + chi_15a + chi_20 + chi_30 (complete decomposition)"
- "norm-1 search over 13 class functions finds 7 irreducibles of degrees 1,6,15,15,20,30,81"
relations:
- type: extends
  target: K3026
  note: "sixers_fixed の完全分解 f = 1+χ₆+χ₁₅'+χ₂₀+χ₃₀ (ρ=χ₁₅'+χ₃₀, degree 45, norm 2)"
- type: extends
  target: K3030
  note: "ψ₁₅ に加えて χ₁₅'=−a という別の degree 15 既約キャラクタ"
- type: extends
  target: K3003
  note: "P_C(q) の係数 abcd 自体が W(E6) クラス関数 (a,b は norm 1 の既約キャラクタ)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/abcd_coefficients_characters.py
  role: solver
  note: "a,b,c,d をクラス関数として norm を計算; χ₁₅'=−a, χ₈₁=b, χ₃₀=f−π+a の norm 1・次数を確認; f の完全分解と 13 関数 span の norm-1 探索"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/abcd_coefficients_characters.json
  role: data
  note: "chi15a/chi81/chi30 values, sixers_decomposition, norm1_search (degrees [1,6,15,20,30,81], n 7, expressions), checks 8 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/abcd_coefficients_characters.log
  role: log
  note: "実行ログ: degrees 15/81/30 norm 1, sixers decomposition ok, norm1 degrees, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "COEFCHAR/* 2 ゲート"
---

## 設定

field_spectrum の各 W(E6) クラス C は P_C(q) = q⁴ + a q³ + b q² + c q + d の係数
`abcd = [a,b,c,d]` を持つ。これらはクラス関数:

| 係数 | norm | 値 (C1) | 解釈 |
|---|---|---|---|
| a=coef0 | 1 | −15 | **χ₁₅' := −a (既約 degree 15)** |
| b=coef1 | 1 | 81 | **χ₈₁ := b (既約 degree 81)** |
| c=coef2 | 3 | −185 | virtual (⟨c,ψ₁₅⟩=−1) |
| d=coef3 | 4 | 150 | ⟨d,χ₃₀⟩=1 |

## 結果 (abcd_coefficients_characters.py)

- **χ₁₅' := −a**: norm 1・degree 15 → 既約 (ψ₁₅ (K3030) とは別の degree 15 既約)。
  χ₁₅' の値 (先頭): [15, 3, 7, −1, 1, 0, −2, 0, ...]。
- **χ₈₁ := b**: norm 1・degree 81 → 既約 (値の先頭 [81, −3, 9, −3, −1, 0, ...])。
- **χ₃₀ := f − π + a**: norm 1・degree 30 → 既約 (値の先頭 [30, 2, −10, −2, 0, 3, ...])。
- **sixers_fixed の完全分解**: **f = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀** (点ごとに一致;
  1+6+15+20+30 = 72)。→ K3026 の ρ = f−π = χ₁₅' + χ₃₀ (degree 45, norm 2) と整合。
- **13 関数 span の norm-1 整数結合探索** (≤4 非零項, 係数 ±1,±2):
  7 個の既約 **degrees [1, 6, 15, 20, 30, 81]** を発見:
  1, χ₆, ψ₁₅={1:1,χ₂₀:1,χ₂:−1}, χ₁₅'={coef0:−1}, χ₂₀,
  χ₃₀={coef0:1,f:1,π:−1}, χ₈₁={coef1:1}。
- 残差: χ₃ = χ₂₀ + χ₃₀ + (norm 2, degree −44); χ₄ = 1+χ₆+χ₁₅'+χ₂₀−χ₃₀−χ₈₁
  + (norm 2, degree 75); χ₂ = 1+χ₂₀−ψ₁₅ (K3030)。
- checks 8 個 all True。

## 検証

- ゲート `COEFCHAR/*` 2 個、テスト AbcdCoefficientsCharactersTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 探索は 13 関数・≤4 項・係数 ±1,±2 の範囲。W(E6) の 25 既約のうち 7 個を同定したにすぎない。
- χ₃, χ₄ の残差 (norm 2) の既約同定は未。


## 追記 (round 86, K3032): {-1,0,1}^13 全探索

- 3^13=1,594,323 通りの係数で norm-1 ヒット 38 個 → distinct 7 関数 (degrees 1,6,15,15,20,30,81)。
  この span の {-1,0,1} ラティスに新規既約はない (K3034 の 7 既約で全部)。


## 追記 (round 87, K3033): involution 数による残り次数の制約

- Σd=892 (involution 数), Σd²=51840; 既知 7 既約は Σ=168, Σ²=8348 → 残り 18 既約は Σ=724, Σ²=43492。
  (次数表の再構成は未完)


## 注 (round 88): 再採番 K3031 → K3034

- 本項目は round 85 に K3031 として作成されたが、別レーンが K3031
  (`K3031-ktpi-odd-dip-exact-windows.md`) を使用したため、統合時の K 番号衝突を解消すべく
  round 88 に **K3034** へ再採番した (内容は不変)。
- 参照元 (K3026/K3028/K3030/K3032/K3033, ログ, コード docstring) も K3034 に更新済み。


## 追記 (round 89, K3035): sign twist で新既約 7 個

- sign = −1 は C16..C25 (size 和 25920=|W|/2) — 固有値重複度から決定。
- 既知 7 既約の sign twist は全て新規 → 同定済み 14 既約。残り 11 既約 Σ=556, Σ²=35144。


## 追記 (round 90, K3036): 完全キャラクタ表の再構成

- 本項の 7 既約 + sign twist (K3035) から積の closure で 25 既約全部を再構成 (K3036)。
