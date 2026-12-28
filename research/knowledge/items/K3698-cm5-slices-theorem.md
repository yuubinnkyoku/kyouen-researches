---
id: K3698
title: "境界スライス A7 (全 1 族, c=k−7) と S6 (単トークン, c=−6) の全称定理 — A7 は k≥4 で一律 sandwich@4、S6 は m≥7 で純パリティ (シリーズ初の dead 単トークンスライス)、基底行は echo 連鎖 (証明済み)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [slice A7 theorem, slice S6 theorem, dead single-token slice, sandwich at 4 for all-ones]
relations:
- type: proves
  target: K3697
  note: "K3697 の境界スライス観察 (A7 k≥4 sandwich@4、S6 m≥7 純パリティ) を全称定理化。K3697 の (z0,P) 仮則・振る舞い表・echo は引き続き経験的・未証明"
- type: related
  target: K3695
  note: "cm4 の A6/S5 全称定理 (prove_slices4.py) と同じ証明枠組み (lex 行帰納 + 基底行 closure + ステップ一様代数) を 1 つ深いスライスに適用。S6 m=1 行は A7 k=1 行と同一 (X=(1,), R=z−5)"
artifacts:
- path: research/experiments/cm5-slices-2026z-20261228/NOTES-cm5slices.md
  role: notes
  note: 定理陈述・証明 (P1 整礎性+空族 / P2 基底行 closure+engine クロスチェック / P3 ステップ一様代数)・cm5 master theorem プログラムへの接続
- path: research/experiments/cm5-slices-2026z-20261228/prove_slices5.py
  role: verification
  note: closureA7/closureS6 (k,m≤300 × z≤700, 計 421,965 セル)・step_algebra_A7 (k≥5 両パリティ×z-case 0..6+尾部)・step_algebra_S6 (m=7 全 z + m≥8 一様)・cross_engine (1,978 セル)・far_spots (92 セル)、ALL PASS BAD=0
- path: research/experiments/cm5-slices-2026z-20261228/output/prove_slices5.txt
  role: output
  note: 検証実行ログ (計 423,067 セル ALL PASS)
- path: research/experiments/cm5-slices-2026z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm5-slices-2026z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "スライス A7 (X=(1^k), R=2k+z−7) と S6 (X=(m,), R=m+z−6, m=0 は空族) の全 (k,z)/(m,z)。cm5 ライン (c=j−5) の境界のみ。11×11 は管轄外"
evidence: "全称証明: lex (行,z) 帰納 (P1) + 基底行 closure 421,965 セル BAD=0 + 生 engine クロスチェック 1,978 セル + 遠方スポット 92 セル (P2) + ステップ行一様代数 32 case BAD=0 (P3)。engine pin 447f639d"
---

# 境界スライス A7 / S6 の全称定理 (K3698)

cm5 ライン (c=j−5, K3697) の 2 つの境界スライスを全称定理化した。
証明枠組みは K3695 (cm4 の A6/S5) と同一: lex 行帰納 + 基底行 closure 検証 + ステップ行一様代数。

## 定理

**A7 (全 1 族, c=k−7, R=2k+z−7)**: すべての k≥0, z≥0 (R≥0) に対し
H(R, (1^k), z) は:
- k=0: 0 (空族)
- k=1: 0@z=5, 2@z=6, 1@z≥7
- k=2: 2@z=4, 0 それ以外
- k=3: 2@z∈{2,4}, 0@z∈{1,3}, 1@z≥5
- k≥4: **sandwich@4** — 2@z=4, 1⊕(k%2)@z<4, k%2@z>4 (k 非依存の形状)

**S6 (単トークン, c=−6, R=m+z−6)**: すべての m≥0, z≥0 (R≥0) に対し
H(R, (m,), z) は (m=0 は空族 ≡ 0):
- m=1: A7 k=1 と同一行 (0@5, 2@6, 1@≥7)
- m=2: 2@z=5, 0 それ以外
- m=3: 2@z∈{4,6}, 0@z∈{3,5}, 1@z≥7
- m=4: 2@z∈{3,5}, 0 それ以外
- m=5: 2@z∈{2,4,6}, 0@z∈{1,3,5}, 1@z≥7 (三重連鎖)
- m=6: 2@z∈{1,3,5}, 0@z∈{0,2,4}, 0@z≥6 (三重連鎖)
- m≥7: **純パリティ m%2** (z 非依存) — シリーズ初の dead 単トークンスライス

## 証明の骨格

- **P1**: A7 の子は (k−1, z+1) または同行 z−1、S6 の子は (m−1, z) または同行 z−1
  (m=1 の除去子は空族) → lex (行, z) 帰納が整礎。空族 ≡ 0 は R 帰納。
- **P2**: 基底行 (A7 k≤4, S6 m≤6) は closure 421,965 セル + 生 engine クロスチェック
  1,978 セル + 遠方スポット 92 セル、ALL PASS。
- **P3**: A7 k≥5 は子行 k−1≥4 が sandwich@4 (σ′=1⊕σ) のため閉包等式が (σ, z-case)
  一様代数に帰着 (z-case 0..6+尾部を機械検証、代表: z=4 で mex{1⊕σ, σ}=2)。
  S6 m=7 は子行 6 (三重連鎖・有限サポート) から全 z 機械検証で 1 everywhere、
  m≥8 は子行 m−1≥7 が純パリティのため mex{1⊕σ, 1⊕σ}=σ で一様。

## 意義

1. **m≥7 の純パリティ (dead 単トークンスライス) はシリーズ初**。cm4 までの単トークン
   スライス (S5: m≥6 で 2@{3,5} 型の活性が残る) と違い、S6 では単トークン側の境界が
   完全に死ぬ。c=j−5 ラインの崩壊 (K3697) が境界でも完結している。
2. **A7 k≥4 sandwich@4 は m 非依存・k パリティのみ**。K3697 の (z0,P) 仮則の
   「全 1 族」境界が厳密化された。
3. **cm5 master theorem への接続**: prove_cm5.py カバーグリッド帰納の境界条件
   (b=∞ 側 = A7、m 側 = S6) が oracle として揃った。残るは (z0, P) 帰納の定式化
   (m±1 子での (z0,P) 遷移、z0−P=4 の保存性、コーナー m+b≤4 の分離)。

## 注意

- K3697 探索時の S6 m=0 行は X=(0,) (実質 m=1 の 1 シフト) だったが、本定理は
  m=0 を空族 X=() ≡ 0 として定式化 (K3695 の S5 と同じ規約)。
- 検証: prove_slices5.py 計 423,067 セル ALL PASS BAD=0
  (engine pin 447f639d)。詳細は NOTES-cm5slices.md §2。
