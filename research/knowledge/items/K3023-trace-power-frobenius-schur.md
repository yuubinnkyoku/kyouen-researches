---
id: K3023
title: "**t_prefix = trace(g^k) の検証と Frobenius–Schur**: t_prefix = [t(g),t(g²),t(g³),t(g⁴)] は class(g^k) の trace と全 25 類で一致 (k=2,3,4; class_power_map 照合)。χ_k(g)=χ_refl(g^k)=t_prefix[k−1]−1 のノルムは **k=1..4 で 1, 3, 4, 8**; **⟨χ₁,χ₂⟩=0**; **Frobenius–Schur indicator ν(χ)= (1/|W|)Σ|C|χ(g²) = 1** (χ_refl は実表現)。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "t_prefix[k-1] = trace of class(g^k) for k=2,3,4 (all 25 classes)"
- "chi_k(g)=chi(g^k) norms 1,3,4,8 for k=1..4; <chi_1,chi_2>=0; Frobenius-Schur indicator 1"
relations:
- type: extends
  target: K3022
  note: "t=1+χ_refl (K3022) を使い、t_prefix から χ(g^k) のノルム・FS indicator を計算"
- type: related
  target: K3003
  note: "class power map (class_power_map) と t_prefix の整合確認"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_power_character_check.py
  role: solver
  note: "t_prefix の意味 (class(g^k) の trace) を power map で検証; χ_k のノルム (k=1..4), ⟨χ_1,χ_2⟩, FS indicator ν を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_power_character_check.json
  role: data
  note: "t_prefix_semantics all True, norms {1:1,2:3,3:4,4:8}, inner_chi1_chi2 0, frobenius_schur_nu 1, checks 9 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_power_character_check.log
  role: log
  note: "実行ログ: semantics, norms, inner, nu, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRACEPOW/* 2 ゲート"
---

## 設定

field_spectrum の各クラスは `t_prefix = [t(g), t(g²), t(g³), t(g⁴)]` を持つ
(t は 1+反射表現の trace, K3022)。χ := t−1 = χ_refl。

## 結果 (trace_power_character_check.py)

1. **意味の検証**: `t_prefix[k−1] == trace(class(g^k))` が k=2,3,4 で全 25 類一致
   (class_power_map の power["2"/"3"/"4"] を照合)。同様に k=1 は自明。
2. **χ_k(g) := χ(g^k) = t_prefix[k−1] − 1** の内積 (1/|W|)Σ|C|·χ_k χ_l:
   - ‖χ₁‖² = 1 (既約, K3022), ‖χ₂‖² = **3**, ‖χ₃‖² = **4**, ‖χ₄‖² = **8**。
   - ⟨χ₁,χ₂⟩ = **0**。
3. **Frobenius–Schur indicator**: ν(χ) = (1/|W|) Σ|C| χ(g²) = **1**
   → χ_refl は実表現 (self-dual)。
- checks 9 個 all True。

## 検証

- ゲート `TRACEPOW/*` 2 個、テスト TracePowerCharacterTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- t_prefix は k≤4 のみ (データの範囲)。k>4 の χ_k のノルムは未計算。
- χ₂ の分解 (ノルム 3 → 3 個の既約の和) の具体的な既約は未同定。


## 追記 (round 77, K3024): χ_k の Gram 行列

- ⟨χ_i,χ_j⟩ = [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]]; ⟨χ_i,1⟩=[0,1,0,1]。
  ⟨χ₁,χ₄⟩=1, ⟨χ₂,χ₃⟩=1, ⟨χ₂,χ₄⟩=2 の非自明相関。


## 訂正 (round 83, K3029): χ_k (k≥2) は virtual

- χ_k(g)=χ_refl(g^k) (k≥2) は**実際のキャラクタではなく virtual クラス関数** (Adams ψ^k)。
  χ₂(1)=6 だが ⟨χ₂,1⟩=1・⟨χ₂,χ₂₀⟩=1 → 1+20=21>6 で矛盾; χ₂ は負値 (C4 −2 等)。
- 上記「限界」の『χ₂ の分解 (ノルム 3 → 3 個の既約の和)』は**撤回**。
  k=1 の χ₁=χ_refl (ノルム 1) は実キャラクタで正当。
