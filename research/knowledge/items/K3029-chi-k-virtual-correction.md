---
id: K3029
title: "**訂正 (K3023 の χ_k 解釈)**: χ_k(g)=χ_refl(g^k) (k≥2) は一般に **virtual クラス関数 (Adams operation ψ^k χ)** であり実際のキャラクタではない。χ₂(1)=6 だが ⟨χ₂,1⟩=1・⟨χ₂,χ₂₀⟩=1 (K3028) → 実キャラクタなら 1+20=21>6 で不可能; χ₂ は C4=−2, C11=−3, C12=−3, C24=−1 で負値。→ K3023 の『χ₂ の分解 (ノルム 3 → 3 個の既約の和)』は誤り → 撤回。K3024/K3028 の内積はクラス関数の内積であり、既約分解の重複度ではない。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "chi_k(g)=chi(g^k) for k>=2 are virtual (Adams) class functions, not characters"
- "chi_2(1)=6 but <chi_2,1>=1 and <chi_2,chi_20>=1: 1+20=21>6 obstruction"
- "correction: chi_2 is not a sum of 3 irreducibles (K3023 retracted)"
relations:
- type: refutes
  target: K3023
  note: "K3023 の限界に書いた『χ₂ の分解 (ノルム 3 → 3 個の既約の和)』を撤回; χ_k (k≥2) は virtual"
- type: related
  target: K3024
  note: "χ_k の Gram 行列はクラス関数の内積 (重複度の解釈は不可)"
- type: related
  target: K3028
  note: "⟨χ₂,1⟩=1, ⟨χ₂,χ₂₀⟩=1 が degree 6 と矛盾 → χ₂ は virtual"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/chi_k_virtual_correction.py
  role: solver
  note: "χ₂,χ₃,χ₄ の値・負値クラス・次数と ⟨χ₂,1⟩, ⟨χ₂,χ₂₀⟩ を計算し degree obstruction (1+20>6) を確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/chi_k_virtual_correction.json
  role: data
  note: "chi2/chi3/chi4 values, chi2_negative_classes [[C4,-2],[C11,-3],[C12,-3],[C24,-1]], degree 6, inner 1 and chi20, obstruction, checks 7 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/chi_k_virtual_correction.log
  role: log
  note: "実行ログ: chi2 values, neg classes, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CHIVIRT/* 2 ゲート"
---

## 訂正の内容

K3023 の「限界」に

> χ₂ の分解 (ノルム 3 → 3 個の既約の和) の具体的な既約は未同定。

と書いたが、これは誤り。χ_k(g) = χ_refl(g^k) (k≥2) は一般に **実際のキャラクタではなく
virtual クラス関数** (Adams operation ψ^k χ) である。

## 反証 (chi_k_virtual_correction.py)

- χ₂(1) = 6 (t_prefix[1] − 1 at C1)。
- K3028 の内積表から ⟨χ₂,1⟩ = 1, ⟨χ₂,χ₂₀⟩ = 1, ⟨χ₂,χ₆⟩ = 0。
  もし χ₂ が実キャラクタなら、1 と χ₂₀ (次数 20) を重複度 1 で含むので
  χ₂(1) ≥ 1 + 20 = 21 > 6 — 矛盾。
- χ₂ の値は負: C4=−2, C11=−3, C12=−3, C24=−1 (他に 0 が 3 クラス)。
- χ₃, χ₄ も負値をとる (min χ₃=−3, min χ₄=−3)。
- checks 7 個 all True。

## 帰結

- K3024 の Gram 行列・K3028 の 9×9 表は **クラス関数の内積** として正しいが、
  非負整数重複度の既約分解としては読めない (χ_k, k≥2 は virtual)。
- χ₁ = χ_refl は実キャラクタ (K3022) なので k=1 のノルム 1 は正当。
- 残る課題: χ_k の virtual 分解 (符号付き重複度) を完全な既約表で確認すること。


## 追記 (round 84, K3030): χ₂ の virtual 分解

- χ₂ = 1 + χ₂₀ − ψ₁₅ (ψ₁₅ = 1+χ₂₀−χ₂ は degree 15 の既約キャラクタ; norm 1)。
- norm-1 探索で既知 span の既約は 1, χ₆, χ₂₀, ψ₁₅ の 4 種のみ。
