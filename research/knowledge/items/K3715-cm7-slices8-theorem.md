---
id: K3715
title: "c=j−8 ライン境界スライス S9 (c=−9) / A10 (c=k−10) の全称定理 — S9 は m≥10 で移動サンドイッチ alive となり単トークン境界交互法則 (dead ⟺ s 奇) の 6 点目 (s=8) が証明済みに完了 (s=3..8 完全証明)、A10 は k≥10 純パリティ (dead) + k=9 孤立 alive 行 FIT@1 + ECHO 階段 w=7−2⌊(k−2)/2⌋、新レンマ base_tail_uniformity が K3712 証明記述の形式的ギャップも遡及的に閉じる、engine 深さ上限 R≳3300 (lru_cache × CPython 3.12 C 再帰予算) を開示"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [slice S9 theorem, slice A10 theorem, alternation law 6th point proved, isolated alive row k=9, base tail uniformity lemma, engine depth cap 3333, c=j-8 oracles proved]
relations:
- type: extends
  target: K3712
  note: "スライス系列 (cm4: A6/S5、cm5: A7/S6、cm6: A8/S7、cm7: A9/S8) の次層 (cm8 相当: A10/S9)。同じ証明枠組み + 新レンマ base_tail_uniformity。単トークン境界交互法則は s=3..8 の 6 点すべて個別定理として証明済みに"
- type: proves
  target: K3714
  note: "K3714 の事前登録予測 (S9 m≥10 移動サンドイッチ alive) と観察 (A10 k≥10 PURE、k=9 FIT@1、ECHO 階段) を全称定理化。実験→予想→全称証明→独立検証のフルサイクルが完了"
- type: rigor-note
  target: K3712
  note: "prove_slices7.py には基底行 (S8 m≤8 / A9 k≤4) の tail 一様性レンマが明示されていなかった (grid z≤700 内のみ step 検査)。本キットの base_tail_uniformity が同じ算術で遡及的に補完 (定理の真偽には非影響、verify V4 が z=701/2000 で engine 再検証 BAD=0)"
- type: related
  target: K3713
  note: "S9/A10 は c=j−8 ライン (C'_b(m,j,z)=H(m+b+2j+z−8,(m,b,1^j),z)) の族外 oracle として証明済みに揃った → c=j−8 死条件分類器に着手可能。c=j−7 の fast 移行 j_f / F/E 交互 (child model 帰納) は依然として master theorem の本丸"
artifacts:
- path: research/experiments/cm7-slices8-2230z-20261228/NOTES-cm7slices8.md
  role: notes
  note: 定理陈述・証明 (P1-P3 + base_tail_uniformity レンマ)・K3712 への遡及的精密化・engine 深さ上限の開示・検証合計・次タスク
- path: research/experiments/cm7-slices8-2230z-20261228/prove_slices8.py
  role: verification
  note: closureS9/closureA10 (m,k≤300 × z≤700, 計 421,927 セル)・step_algebra_S9 (m=10 窓+一様、m≥11 4 z-case × 2 parity)・step_algebra_A10・base_tail_uniformity (新レンマ、S9 m=1..9 / A10 k=1..9 算術 + 深部インスタンス)・cross_engine (4,665)・far_spots (190)、ALL PASS BAD=0 計 426,900 セル
- path: research/experiments/cm7-slices8-2230z-20261228/output/prove_slices8.txt
  role: output
  note: 検証実行ログ (426,900 セル ALL PASS)
- path: research/experiments/cm7-slices8-2230z-20261228/verify_slices8.py
  role: verification
  note: 独立深検証: V1 構造化 48,455・V2 ランダム 2,000 (R≤1200)・V3 サンドイッチ/深部 66 (m≤800)・V4 K3712 基底行 tail 24 (z=701/2000)、計 50,545 セル ALL PASS。engine 深さ上限 (R≳3300) の測定と開示を含む
- path: research/experiments/cm7-slices8-2230z-20261228/output/verify_slices8.txt
  role: output
  note: 検証実行ログ (50,545 セル ALL PASS)
- path: research/experiments/cm7-slices8-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-slices8-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "c=j−8 ライン (s=8) の境界スライス: S9 セル H(m+z−9,(m,),z) (m≥1)、A10 セル H(2k+z−10,(1^k),z) (k≥0)、すべての z≥0 (R≥0)。c=j−7 ライン本体・11×11 は管轄外"
evidence: "全称証明: R 帰納 + closure grid 421,927 セル + 遷移行機械検証 + ステップ一様代数 + base_tail_uniformity レンマ (K3700 枠組み + 新レンマ)。独立検証: 生 engine cross-check 4,665 + far spots 190 + 深部 50,545 セル (R≤~1641) すべて BAD=0。engine pin 447f639d"
---

# c=j−8 境界スライス S9/A10 の全称定理 (K3715・証明済み)

K3714 の事前登録予測的中 (S9) と新観察 (A10) を全称定理化した。
単トークン境界の alive/dead 偶奇交互法則 (dead ⟺ s 奇) の
**6 点目 (s=8) が証明済みとなり、法則は s=3..8 で完全証明**。

## 定理

**S9 (単トークン, c=−9, m≥1)**: 基底行 1≤m≤9 は一様 ECHO 形式
(w=8+(m%2)、S8 と完全同型で w が +1)、**m≥10 は移動サンドイッチ
FIT@m (alive)**: 2@z=m, (1⊕σ)@z<m, σ@z>m。

**A10 (全 1 族, c=k−10)**: k=1: FIT@9 / 2≤k≤8: ECHO 階段
w(k)=7−2⌊(k−2)/2⌋ / **k=9: FIT@1 (孤立 alive 行)** / **k≥10: 純パリティ
(dead)**。

## 証明の構成

P1: R 帰納 (全着手が R を 1 減らす、R=0 終端 0)。
P2: closure grid 421,927 セル BAD=0 + 生 engine クロスチェック +
遠方スポット。P3: 遷移行 (S9 m=10 / A10 k=10) の全 z 機械検証 +
m≥11 / k≥11 の一様代数 (S9 は 4 z-case、z=m でサンドイッチが再生産
される)。**新レンマ base_tail_uniformity**: 基底行の tail (z>分岐点)
では step に入る値がすべて定数パリティになり mex{(m−1)%2, 1^(m%2)}
= m%2 が一様。これが grid (z≤700) を超える基底行の z 拡張を閉じる。

## 付帯成果

1. **K3712 への遡及的精密化**: prove_slices7.py にこの tail レンマが
   明示されていなかった (形式的ギャップ)。同じ算術が S8/A9 の基底行
   に適用され、verify V4 が z=701/2000 で engine 再検証 BAD=0。
   定理の真偽には非影響。
2. **engine 深さ上限の開示**: pinned engine H は lru_cache ×
   CPython 3.12 の固定 C 再帰予算により **R≳3300 (実測 ~3333) で
   RecursionError** (sys.setrecursionlimit 無効)。将来キットは
   R>3300 の engine 直接計算を前提にしてはならない。
3. S9/A10 が c=j−8 ラインの族外 oracle として揃い、c=j−8 死条件
   分類器 (K3713 の cm7 版) に着手可能になった。

## エピステミック定型

11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
未実行 (PC 到達不可、scheduled task)。
