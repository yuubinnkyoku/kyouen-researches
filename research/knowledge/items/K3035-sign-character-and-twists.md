---
id: K3035
title: "**W(E6) の sign キャラクタの完全決定と sign twist による新既約 7 個**: t_prefix (k=1..4) + power map (k=5,6) の p1..p6 から各クラスの n 乗根固有値の重複度 m_i を解き (全 25 類で非負整数解)、det = (−1)^{m_{n/2}} より **sign = −1 は C16..C25 の 10 類のみ** (size 和 25920 = |W|/2 → 指数 2 の線形キャラクタ)。既知 7 既約の sign twist は全て新規 (self-twist なし; ψ₁₅⊗s ≠ χ₁₅') → **14 既約を同定** (degrees 1,1,6,6,15,15,15,15,20,20,30,30,81,81)。残り 11 既約は Σ=556, Σ²=35144。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E6) sign character: -1 exactly on C16..C25 (10 classes), sizes sum 25920 = |W|/2"
- "sign character from eigenvalue multiplicities solved using p1..p6 (t_prefix + power maps 5,6)"
- "sign twists of the 7 known irreducibles are 7 new irreducibles: 14 of 25 identified, remaining 11 sum 556 sumsq 35144"
relations:
- type: extends
  target: K3034
  note: "既知 7 既約 (abcd 係数) の sign twist を計算し、新規 7 既約を得る"
- type: extends
  target: K3033
  note: "14 既約同定後: 残り 11 既約の Σ=556, Σ²=35144 (involution 数 892 の制約の更新)"
- type: related
  target: K3022
  note: "χ₆=t−1 (反射表現) の固有値重複度を解いて det=sign を導出"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/sign_character_and_twists.py
  role: solver
  note: "p1..p6 から n 乗根固有値の重複度を全 25 類で解き (Gaussian elimination + rounding)、sign=(−1)^{m_{n/2}} を計算; 既知既約の twist と残り制約"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/sign_character_and_twists.json
  role: data
  note: "multiplicities 25, sign 25, sign_minus_classes, sign_minus_size_sum 25920, known_twists (all new), n_identified_irreducibles 14, remaining {11,556,35144}, checks 6 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/sign_character_and_twists.log
  role: log
  note: "実行ログ: sign minus, twists all new, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SIGNTW/* 2 ゲート"
---

## 設定

t_prefix は k=1..4 の trace t(g^k); k=5,6 は class_power_map の power["5"],["6"] から
t(class(g^k)) を得る。p_k := t(g^k) − 1 = χ₆(g^k) = Σ λ_i^k (χ₆ の固有値)。
既知 7 既約 (K3022, K3030, K3034): 1, χ₆, ψ₁₅, χ₁₅', χ₂₀, χ₃₀, χ₈₁。

## 結果 (sign_character_and_twists.py)

1. **固有値重複度**: 各クラス (位数 n) で固有値が n 乗根 (m_i=m_{n−i}) であるとして
   Σm_i=6, p_k (k=1..6) の連立を解く → **全 25 類で非負整数解**。
2. **sign = det = (−1)^{m_{n/2}}** (n 偶数; n 奇数は +1; 共役対の積は 1)。
   → **sign = −1 は C16, C17, C18, C19, C20, C21, C22, C23, C24, C25 の 10 類**、
   他 15 類で +1。
   10 類の size 和 = **25920 = |W|/2** → 指数 2 の線形キャラクタ (sign) として整合。
3. **sign twist**: 既知 7 既約を sign 倍すると **全て新規** (self-twist なし;
   ψ₁₅⊗sign ≠ χ₁₅') → 新既約 7 個 (degrees 1,6,15,15,20,30,81)。
4. **同定済み既約 = 14 個** (1,1,6,6,15,15,15,15,20,20,30,30,81,81)。
   残り **11 既約** は Σ = 892 − 336 = **556**, Σ² = 51840 − 16696 = **35144**。
- checks 6 個 all True。

## 検証

- ゲート `SIGNTW/*` 2 個、テスト SignCharacterAndTwistsTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 固有値重複度の解は数値線形代数 (Gaussian elimination + rounding); 全 25 類で整数解。
- 残り 11 既約の次数同定は未 (Σ=556, Σ²=35144 の制約のみ)。


## 追記 (round 90, K3036): キャラクタ環 closure で完全表へ

- 14 既約から積 (テンソル) の残差 norm 1 を反復 → 25 既約 (完全) で閉包。
- 次数 [1,1,6,6,10,15×4,20×3,24×2,30×2,60×3,64×2,80,81×2,90]; Σd²=51840, Σd=892。
