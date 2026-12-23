---
id: K3036
title: "**W(E6) の完全な既約キャラクタ表の再構成 (キャラクタ環 closure)**: 既知 14 既約 (K3035) から pointwise 積 (テンソル) を分解し、residual norm 1 の新既約を反復追加 (iter1 {60,60,64,64}, iter2 {20,24,24,60,80,90}, iter3 {10}) → **25 既約**。次数 **[1,1,6,6,10,15,15,15,15,20,20,20,24,24,30,30,60,60,60,64,64,80,81,81,90]**; Σd²=51840=|W|, Σd=892=involution 数 (K3033)。25 既約は正規直交; 25×25 値表を保存。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "complete W(E6) irreducible character table: 25 characters, degrees 1,1,6,6,10,15x4,20x3,24x2,30x2,60x3,64x2,80,81x2,90"
- "character-ring closure from 14 irreducibles via tensor products gives all 25 irreducibles"
- "sum of squares 51840, sum of degrees 892 (involutions)"
relations:
- type: extends
  target: K3035
  note: "sign twist を含む 14 既約から出発し、積の分解で残り 11 既約を同定"
- type: extends
  target: K3034
  note: "既知 7 既約 (+sign twist) を種に使用"
- type: extends
  target: K3033
  note: "Σd=892 (involution 数), Σd²=51840 の制約を完全に満たすことを確認"
- type: related
  target: K3022
  note: "χ₆ = t−1 を種に含む"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/w_e6_character_table_closure.py
  role: solver
  note: "14 既約 + sign twist から積の分解 (inner product 展開 → residual norm 1) を反復; 25 既約・次数・直交性・Σd/Σd² を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/w_e6_character_table.json
  role: data
  note: "labels, degrees (25), n_irreducibles 25, iterations_new_degrees, character_values 25x25, checks 6 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/w_e6_character_table.log
  role: log
  note: "実行ログ: 25 irreducibles, degrees, sum 892, sumsq 51840, iterations, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CHARFULL/* 2 ゲート"
---

## 方法

出発点: 14 既約 = 7 既約 (1, χ₆, ψ₁₅, χ₁₅', χ₂₀, χ₃₀, χ₈₁; K3022/K3030/K3034) + その sign twist (K3035)。

各反復: 既知既約の全 pair について pointwise 積 P = χ_a·χ_b (テンソル積キャラクタ) を
現在の正規直交集合で内積展開し、残差 R = P − Σ⟨P,χ⟩χ をとる。**‖R‖²=1 かつ R(1)>0**
なら R は新既約。新既約を追加して反復 (閉包)。

## 結果 (w_e6_character_table_closure.py)

- iter1: 新次数 {60, 60, 64, 64}
- iter2: {20, 24, 24, 60, 80, 90}
- iter3: {10}
- → **25 既約** で閉包 (新規なし)。

**次数多重集合 (25)**:
[1, 1, 6, 6, 10, 15, 15, 15, 15, 20, 20, 20, 24, 24, 30, 30, 60, 60, 60,
 64, 64, 80, 81, 81, 90]

- **Σ d² = 51840 = |W(E6)|** ✓ (完全性)
- **Σ d = 892 = involution 数** (K3033) ✓
- 25 既約は互いに正規直交 (⟨χ_i,χ_j⟩=δ_ij) ✓
- 25×25 の値表 (integer) を `w_e6_character_table.json` に保存。
- 残り 11 既約 (K3035) の次数: [10,20,24,24,60,60,60,64,64,80,90] — Σ=556, Σ²=35144 (K3035 と整合)。
- checks 6 個 all True。

## 検証

- ゲート `CHARFULL/*` 2 個、テスト W_E6CharacterTableTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 値表は数値的 closure の結果 (整数・直交性・Σd² は検証済みだが、教科書の表との照合は未)。
- 既約の同定は順序付き degree リストによる (個別ラベルの命名は名前なし)。


## 追記 (round 91, K3037): 完全表の検証

- 行・列直交 ✓; FS indicator 全 25 = 1 (実); sign-twist 対合は固定 5 (deg 10,20,60,80,90) + 10 対。


## 追記 (round 93, K3038): クラス構造定数

- 完全表から N_{ij}^k を全 15625 組計算 → 全て非負整数; 和規則 Σ|C_k|N=|C_i||C_j|。
- 例 N_{C16,C16}^{C1}=36=|C16| (反射対)。
