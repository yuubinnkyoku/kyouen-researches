---
id: K3643
title: 単一トークン族 X=(m) の閉形式 — 定理 ST (列定数則と NO-ALL2 強形反例族の完全特徴付け)
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [single-token closed form, Theorem ST, column constancy, corner exception set P(z), witness family characterization]
relations:
- type: related
  target: K3642
  note: NO-ALL2 強形の単一トークン反例族を完全特徴付け (m = z+1 ∧ d ∈ P(z)、R は自動的に偶)。z∈{0,1} で反例が存在しない理由 (P(0)=P(1)=∅) を説明し、z=2/3/4 の最小反例が特徴付けの最小元であることを確認
- type: related
  target: K3641
  note: 純ストック族 (all-ones) に次ぐ第2の1パラメータ族の全域閉形式。在庫構造の両極 (トークン数自由・値1固定 vs トークン数1・値自由) を閉形式化した対になる結果
- type: related
  target: K3640
  note: BND・T2-ALL と整合 (値 2 は主域 m=z ∧ d∈P(z) のみで R 奇)。系 ST-4: z ≥ 1 では C-entry = 1 XOR v ∈ {0,1,3} が決して 2 にならないため O={2} は BND から自明に不可能 — {2} 不在則の実質は z=0 行のみ
artifacts:
- path: research/experiments/st-closedform-1550z-20261228/PROOF-ST.md
  role: proof
  note: 定理 ST の証明 (再帰導出・補題 O'/A'・有限ケース検証・被覆・組み立て)
- path: research/experiments/st-closedform-1550z-20261228/stcheck.py
  role: verifier
  note: 検証スイート (CHECK A/A2/B/C/D)。proof kernel は閉形式どうしの mex 恒等式の特徴量全被覆検証
- path: research/experiments/st-closedform-1550z-20261228/output/output_stcheck.txt
  role: output
  note: 全チェック PASS の実行記録 (48,300 セル恒等式 0 不一致・31,460 セル DP 一致・被覆 0 missing・tamper 検出)
date: 2026-12-28
---

## 命題 (定理 ST)

残差ゲーム H(R, X, z) (engine pin 447f639d) の単一トークン族 X = (m) について、
m ≥ 1, m+d ≥ 1, z ≥ 0 の**すべての**セル (m, d, z) := H(m+d, (m), z) が閉形式で与えられる。
b := m mod 2、P(z) := { d : 1 ≤ d ≤ z−1, d ≡ z−1 (mod 2) } とおくと:

**主域 d ≥ 1**:

- m < z: 値 = b
- m = z: d ∈ P(z) なら 2、他は b
- m > z: d ∈ P(z) なら 1 XOR b、他は b

**過剰在庫域 d ≤ 0** (n = m+d。値は m ≥ n について n のみで決まる — 補題 O'):

- z ≤ n−1: (n+z) mod 2
- z ≥ n: n 奇数なら 2、n 偶数なら 0

## 根拠

- 証明: research/experiments/st-closedform-1550z-20261228/PROOF-ST.md。
  単一トークン族の子は単一トークンまたは空なので族は自己完結な2項 mex 再帰を満たす。
  閉形式がこの再帰を満たすことを、特徴量還元 (補題 A': 恒等式は
  (mpos, inP, m=1?, d=1?, z=0?, m mod 2, z mod 2) のみの関数) により有限ケース解析に
  帰着し、48,300 セル (被覆確認 0 missing) で全検証した (proof kernel)。
- 独立確認: 生 DP と 31,460 セル一致、ランダム 4,000 セル一致、tamper 検出確認。

## 系

1. **列定数則**: z ∈ {0,1} で値 = m mod 2 が d に依らない (P(0) = P(1) = ∅ の帰結)。
2. **NO-ALL2 強形反例族の完全特徴付け**: 単一トークン族で「偶 R かつ全 A/B子 = 2」は
   ちょうど m = z+1 ∧ d ∈ P(z)。R = z+1+d は自動的に偶。
   z=2/3/4 の最小反例 X=(3),d=1 / X=(4),d=2 / X=(5),d=1 はこの最小元。
3. **値 2 の位置**: 主域では m = z ∧ d ∈ P(z) のみ (R 奇、T2-ALL 整合)。
4. **C-entry パリティ (ST-4)**: z ≥ 1 では O = {2} が BND から自明に不可能
   (C-entry = 1 XOR v ∈ {0,1,3} ∌ 2)。{2} 不在則 (K3642) の実質は z = 0 行のみ。

## 限界

- 主張は X = (m) に限る。一般 X への拡張はしない。
- check.py / build.py は PC 到達不可のため未実行 (前例踏襲)。
- 11×11 には関与しない。verdicts は不消費。WIN/LOSS 判定は chain-owner 専権。
