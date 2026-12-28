---
id: K3700
title: "境界スライス A8 (全 1 族, c=k−8) と S7 (単トークン, c=−7) の全称定理 — A8 は k≥8 で純パリティ (初の dead 全 1 族スライス)、S7 は m≥8 で移動サンドイッチ@z=m (初の z*=m、c=j−6 非崩壊の境界体現)、S7 基底行 m=7 は四重連鎖 (証明済み)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [slice A8 theorem, slice S7 theorem, dead all-ones slice, moving sandwich, quadruple chain]
relations:
- type: extends
  target: K3698
  note: "スライス系列 (cm4: A6/S5、cm5: A7/S6) の次層 (cm6: A8/S7)。同じ証明枠組み (lex 行帰納 + 基底行 closure + ステップ一様代数 + 遷移行の機械検証) を適用"
- type: related
  target: K3694
  note: "K3694 の観察 A (z* の m 係数は s 偶奇で +1/−1 交互) の境界スライス版: s=6 (偶) では S7 の z* = m (slope +1) で非崩壊。s=5 (奇) では S6 が dead だったのと対称"
- type: related
  target: K3697
  note: "S7 基底行 (m≤7) は K3697 の ECHO(7) を下から 8−m で打ち切った形 (連鎖長 ⌊(m+1)/2⌋、m=7 で四重 = スライス系列初)。A8 基底行 (k≤7) も有限サポートの echo/spike 行"
artifacts:
- path: research/experiments/cm6-slices-2026z-20261228/NOTES-cm6slices.md
  role: notes
  note: 定理陈述・新現象 (dead 全 1 族・移動サンドイッチ・四重連鎖)・証明 (P1 整礎性+空族 / P2 基底行 closure+engine クロスチェック / P3 遷移行+ステップ一様代数)・cm6 master theorem プログラムへの接続
- path: research/experiments/cm6-slices-2026z-20261228/prove_slices6.py
  role: verification
  note: closureA8/closureS7 (k,m≤300 × z≤700, 計 421,954 セル)・step_algebra_A8 (k=8 全 z + k≥9 一様)・step_algebra_S7 (m=8 全 z + m≥9 の 5 z-case 一様)・cross_engine (4,290 セル)・far_spots (141 セル)、ALL PASS BAD=0
- path: research/experiments/cm6-slices-2026z-20261228/probe_slices6.py
  role: probe
  note: A8/S7 値テーブル (k≤12, m≤14, z≤40)
- path: research/experiments/cm6-slices-2026z-20261228/output/probe_slices6.txt
  role: output
  note: 値テーブル (生値)
- path: research/experiments/cm6-slices-2026z-20261228/output/prove_slices6.txt
  role: output
  note: 検証実行ログ (計 427,441 セル ALL PASS)
- path: research/experiments/cm6-slices-2026z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm6-slices-2026z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "スライス A8 (X=(1^k), R=2k+z−8) と S7 (X=(m,), R=m+z−7, m=0 は空族) の全 (k,z)/(m,z)。cm6 ライン (c=j−6) の境界のみ。11×11 は管轄外"
evidence: "全称証明: lex (行,z) 帰納 (P1) + 基底行 closure 421,954 セル BAD=0 + 生 engine クロスチェック 4,290 セル + 遠方スポット 141 セル (P2) + 遷移行 (A8 k=8, S7 m=8) 全 z 機械検証 + ステップ行一様代数 56 case BAD=0 (P3)。engine pin 447f639d"
---

# 境界スライス A8 / S7 の全称定理 (K3700)

c=j−6 ライン (s=6、K3694 の偶奇交互予想で非崩壊予想) の 2 つの境界スライスを全称定理化。
証明枠組みは K3695/K3698 と同一: lex 行帰納 + 基底行 closure 検証 + 遷移行機械検証 +
ステップ行一様代数。スライス系列で 2 つの「シリーズ初」を含む。

※ 本アイテムは当初 K3699 として出版されたが、2025z レーンの c=j−4 master theorem (fda12d85)
が 6 秒先に同じ番号を取得したため、AGENTS.md 規約 (衝突時は後着の新規項目を再採番) に従い
K3700 に再採番した (2115z レーンの third-party xcheck は旧番号 K3699-cm6 に対するもの)。

## 定理

**A8 (全 1 族, c=k−8, R=2k+z−8)**: すべての k≥0, z≥0 (R≥0) に対し:
- k=0: 0 (空族)
- k=1: 0@z=6, 2@z=7, 1@z≥8 / k=2: 2@z=5, 0 それ以外
- k=3: 2@z∈{3,5}, 0@z∈{2,4}, 1@z≥6 / k=4: 2@z∈{1,3}, 0 それ以外
- k=5: 2@z∈{1,3}, 0@z∈{0,2}, 1@z≥4 / k=6: 2@z=1, 0 それ以外
- k=7: 2@z=1, 0@z=0, 1@z≥2
- **k≥8: 純パリティ k%2 (全 z≥0) — シリーズ初の dead 全 1 族スライス**

**S7 (単トークン, c=−7, R=m+z−7)**: すべての m≥0, z≥0 (R≥0) に対し (m=0 は空族 ≡ 0):
- m=1: 0@z=6, 2@z=7, 1@z≥8 / m=2: 2@z=6, 0 それ以外
- m=3: 2@z∈{5,7}, 0@z∈{4,6}, 1@z≥8 / m=4: 2@z∈{4,6}, 0@z∈{3,5}, 0@z≥7
- m=5: 2@z∈{3,5,7}, 0@z∈{2,4,6}, 1@z≥8 (三重連鎖)
- m=6: 2@z∈{2,4,6}, 0 それ以外 (三重連鎖)
- m=7: 2@z∈{1,3,5,7}, 0@z∈{0,2,4,6}, 1@z≥8 (**四重連鎖**、スライス系列初)
- **m≥8: 移動サンドイッチ@z=m — 2@z=m, 1⊕(m%2)@z<m, m%2@z>m (初の z*=m, slope +1)**

## 新現象の意義

1. **A8 k≥8 純パリティ**: 全 1 族の境界が s=6 で完全に死ぬ。A6/A7 は常にサンドイッチを
   保持していた。S6 (cm5) の m≥7 純パリティと対称で、境界の「死」が両側のスライス系列を
   交互に降りてきている (単トークン側 cm5 で死 → 全 1 族側 cm6 で死)。
2. **S7 m≥8 移動サンドイッチ**: z* が m とともに動く (slope +1)。S5/S6 のサンドイッチは
   固定位置だった。これが c=j−6 非崩壊 (K3694 予想の s=6 での m-slope +1) の境界での
   直接的な体現。同一セッションの probe_cm6.py で (m,b,1^j) 族の z* = m−b−1−2⌊j/2⌋
   (m-slope +1) も観測 (K3701、経験的)。
3. **S7 基底行の連鎖成長**: 2@{z: 8−m ≤ z ≤ 7, z ≡ m (mod 2)} (K3697 の ECHO(7) の
   下打ち切り)、連鎖長 ⌊(m+1)/2⌋、m=7 で四重 (スライス系列初、族内の最大 echo と並ぶ)。

## 証明の骨格

- **P1**: A8 の子は (k−1, z+1) または同行 z−1、S7 の子は (m−1, z) または同行 z−1
  (m=1 の除去子は空族) → lex (行, z) 帰納が整礎。空族 ≡ 0 は R 帰納。
- **P2**: 基底行 (A8 k≤7, S7 m≤7) は closure 421,954 セル + 生 engine クロスチェック
  4,290 セル + 遠方スポット 141 セル (S7 は z=m±{1,2,5,20,60}, m≤40)、ALL PASS。
- **P3**: A8 k=8 は子行 7 (有限サポート) から全 z 機械検証で 0 everywhere、
  k≥9 は子行 k−1≥8 が純パリティ 1⊕σ のため mex{1⊕σ, 1⊕σ}=σ で一様。
  S7 m=8 は子行 7 (四重連鎖・有限サポート) から全 z 機械検証で 2@8, 1@z<8, 0@z>8、
  m≥9 は子行 m−1≥8 が移動サンドイッチ@z=m−1 のため 5 z-case
  (early/m−1/m/m+1/tail) 一様代数 (代表: z=m で mex{1⊕σ, σ}=2)。

## 注意

- 検証: prove_slices6.py 計 427,441 セル ALL PASS BAD=0 (engine pin 447f639d)。
  詳細は NOTES-cm6slices.md §3。
- c=j−6 の (m,b,1^j) 族の z* 則・遷移帯 echo は本アイテムの管轄外 (経験的、K3701)。
