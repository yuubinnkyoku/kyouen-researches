---
id: K3712
title: "境界スライス A9 (全 1 族, c=k−9) と S8 (単トークン, c=−8) の全称定理 — A9 は k≥5 で純パリティ (番号付き系列 A6..A9 で最早の全 1 族死)、S8 は m≥9 で純パリティ (dead) で単トークン境界の alive/dead 偶奇交互が s=3..7 の 5 点全証明で完成 (証明済み)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [slice A9 theorem, slice S8 theorem, dead all-ones slice, dead single-token slice, quadruple chain odd positions, single-token boundary alternation]
relations:
- type: extends
  target: K3700
  note: "スライス系列 (cm4: A6/S5、cm5: A7/S6、cm6: A8/S7) の次層 (cm7: A9/S8)。同じ証明枠組み (lex 行帰納 + 基底行 closure + 遷移行機械検証 + ステップ一様代数) を適用"
- type: proves
  target: K3705
  note: "K3705 NOTES §7 item 2 (prove_slices7.py) を完了。A9/S8 の経験的観察を全称定理化。item 1 (死条件) と item 3 (左エッジ z0) は残課題"
- type: related
  target: K3695
  note: "全 1 族側は交互しない (A6 k≥7 dead、A7 sandwich@4 alive、A8 k≥8 dead、A9 k≥5 dead; cm3 の無番号 A は k≥3 dead)。K3705 の「シリーズ最早の全 1 族死」は番号付き系列 A6..A9 に限る修飾が必要なことを精密化"
- type: related
  target: K3693
  note: "単トークン境界の完全な偶奇交互 (dead ⟺ s 奇): S (c=−4, m≥5 dead) → S5 (alive) → S6 (dead) → S7 (alive) → S8 (dead)。5 点すべて個別定理として証明済み"
artifacts:
- path: research/experiments/cm7-slices-2230z-20261228/NOTES-cm7slices.md
  role: notes
  note: 定理陈述・m=0 規約 (空族 vs 0-トークン、K3695/K3698 規約の適用)・番号付きスライス系列の完全な表 (単トークン交互・全 1 族非交互)・証明 (P1-P3)・cm7 master theorem プログラムへの接続
- path: research/experiments/cm7-slices-2230z-20261228/prove_slices7.py
  role: verification
  note: closureA9/closureS8 (k,m≤300 × z≤700, 計 421,941 セル)・step_algebra_A9 (k=5 全 z + k≥6 一様)・step_algebra_S8 (m=9 全 z + m≥10 一様)・cross_engine (4,278 セル + 空族 400 セル)・far_spots (155 セル)、ALL PASS BAD=0
- path: research/experiments/cm7-slices-2230z-20261228/output/prove_slices7.txt
  role: output
  note: 検証実行ログ (計 426,812 セル ALL PASS)
- path: research/experiments/cm7-slices-2230z-20261228/probe_slices7.py
  role: probe
  note: A9/S8 値テーブル (k≤13, m≤14, z≤31)。S8 m=0 行は空族 ()/0-トークン (0,) の両値を併記して開示
- path: research/experiments/cm7-slices-2230z-20261228/output/probe_slices7.txt
  role: output
  note: 値テーブル (生値)
- path: research/experiments/cm7-slices-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-slices-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "スライス A9 (X=(1^k), R=2k+z−9) と S8 (X=(m,), R=m+z−8, m≥1) の全 (k,z)/(m,z)。cm7 ライン (c=j−7) の境界のみ。11×11 は管轄外"
evidence: "全称証明: lex (行,z) 帰納 (P1) + 基底行 closure 421,941 セル BAD=0 + 生 engine クロスチェック 4,278 セル + 空族 400 セル + 遠方スポット 155 セル (P2) + 遷移行 (A9 k=5, S8 m=9) 全 z 機械検証 + ステップ行一様代数 56 case BAD=0 (P3)。engine pin 447f639d。独立サニティ: K3705 probe テーブル 24 点と本 kit engine 照合全一致"
---

# 境界スライス A9 / S8 の全称定理 (K3712)

c=j−7 ライン (s=7、K3705 で 3 本目の崩壊ラインと特定) の 2 つの境界スライスを
全称定理化した。証明枠組みは K3695/K3698/K3700 と同一。
K3705 NOTES §7 item 2 (次回タスク) を完了したもの。

## 定理

**A9 (全 1 族, c=k−9, R=2k+z−9)**: すべての k≥0, z≥0 (R≥0) に対し:
- k=0: 0 (空族)
- k=1: 0@z=7, 2@z=8, 1@z≥9 / k=2: 2@z=6, 0 それ以外
- k=3: 2@z∈{4,6}, 0@z∈{3,5}, 1@z≥7 / k=4: 2@z∈{2,4}, 0 それ以外
- **k≥5: 純パリティ k%2 (全 z≥0) — 番号付き系列 (A6..A9) で最早の全 1 族死**
  (A6: k≥7、A8: k≥8、A9: k≥5。ただし cm3 の無番号 A (c=k−5) は k≥3 で
  純パリティのため、系列全体での「最早」ではない — K3705 の表現の精密化)

**S8 (単トークン, c=−8, R=m+z−8, m≥1)**: すべての m≥1, z≥0 (R≥0) に対し
(m=0 は空族 ≡ 0、K3695/K3698 と同じ規約。K3705 probe の m=0 行は
0-トークン (0,) のアーティファクトで定理外):
- 一様基底行形式 (1≤m≤8): 2@{z∈[8−m,8]: z≢m (mod 2)},
  0@{z∈[8−m,8]: z≡m (mod 2)}, m%2@z≥9
- m=7: 2@{2,4,6,8}, 0@{1,3,5,7}, 1@z≥9 (**四重連鎖**) /
  m=8: 2@{1,3,5,7}, 0 他 (**四重連鎖・奇数位置**, ドメイン z≥0 全域)
- **m≥9: 純パリティ m%2 (全 z≥0) — dead** (S6 (c=−6) と同じ型)

## 意義

1. **単トークン境界の alive/dead 偶奇交互が 5 点・全証明で完成**:
   S (c=−4, s=3): dead → S5 (s=4): alive (sandwich z*=m) →
   S6 (s=5): dead → S7 (s=6): alive (移動サンドイッチ) →
   S8 (s=7): dead。**dead ⟺ s 奇** は (m,b,1^j) 族の崩壊/非崩壊交互法則
   (K3705: s=3,5,7 崩壊 / s=4,6 非崩壊) の境界版そのものであり、
   s=8 の S9 (c=−9) は m≥10 移動サンドイッチ alive という明確な予測を与える。
2. **全 1 族側は交互しない** (dead, dead, alive, dead, dead @ s=3..7):
   2 つの境界族の非対称性そのもの。A9 の死の閾値 k≥5 は番号付き系列内
   最早 (7, alive, 8 → 5)。
3. **S8 m=8 行はドメイン全域・奇数位置のみの四重連鎖** という新しい形
   (連鎖長 4 は m=7, m=8 の両方に出現、S7 m=7 と並び系列最大タイ)。
4. **cm7 master theorem への接続**: c=j−7 族 (m,b,1^j) の族外子は
   (2,1,j) の A 子 → A9、(m,1,0) の B 子 → S8 のみ。prove_cm7.py の
   child model の oracle が揃った。残る障害は K3705 §7 item 1
   (死条件の (b,m) 依存、(z0,P)-普遍性の破れ) と item 3 (左エッジ z0 公式)。

## 証明の骨格

- **P1**: A9 の子は (k−1, z+1) または同行 z−1、S8 の子は (m−1, z)
  (m=1 の除去子は空族 ≡ 0) または同行 z−1 → lex (行, z) 帰納が整礎。
  空族 ≡ 0 は R 帰納。
- **P2**: 基底行 (A9 k≤4, S8 m≤8) は closure 421,941 セル + 生 engine
  クロスチェック 4,278 セル + 空族 400 セル + 遠方スポット 155 セル、ALL PASS。
- **P3**: A9 k=5 は子行 4 (有限サポート) から全 z 機械検証で 1 everywhere、
  k≥6 は子行 k−1≥5 が純パリティのため mex({1⊕σ, 1⊕σ})=σ で一様。
  S8 m=9 は子行 8 (奇数位置四重連鎖・有限サポート) から全 z 機械検証で
  1 everywhere、m≥10 は子行 m−1≥9 が定数パリティ (移動サンドイッチなし、
  S7 より単純) で一様。

## 注意

- 検証: prove_slices7.py 計 426,812 セル ALL PASS BAD=0 (engine pin
  447f639d)。詳細は NOTES-cm7slices.md §3。
- 系列レベルの偶奇交互法則 (一般 s への外挿) は経験的パターンのまま
  (境界版は 5 点すべて個別定理として証明済み)。
- c=j−7 の (m,b,1^j) 族の z* 則・死条件は本アイテムの管轄外
  (経験的、K3705)。
