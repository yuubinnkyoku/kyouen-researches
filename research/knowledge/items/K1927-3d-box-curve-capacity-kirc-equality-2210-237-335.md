---
id: K1927
title: 3D箱の曲線q=4容量のcensus非依存確定 (2,2,10)=12・(2,3,7)=14・(3,3,5)=15（K_circ一致は18箱に拡張）+ 禁止組確定値 1900/1466/1981 + s上限 8/9/9
kind: proposition
status: computed
topics: [curve-4, 3d-box, capacity, kirc-equality, witness, forbidden-quads]
aliases: [curve capacity census-free determination, capacity equals kcirc, box 2 2 10, box 2 3 7, box 3 3 5]
relations:
- type: depends_on
  target: K1743
  note: K_circ(3,3,5)=15（シード付き完全B&B）・(2,3,7)=14（2実装A/B一致）の厳密値が上界の根拠
- type: depends_on
  target: K1744
  note: K_circ(2,2,m)=12 ∀m≥8 の全称証明が(2,2,10)上界の根拠
- type: depends_on
  target: K1755
  note: (2,3,m)閉形式 min(m+7,18) ∀m≥5 の第1証明（(2,3,7)上界の全称根拠）
- type: depends_on
  target: K1756
  note: 同閉形式の独立第2証明（スライス・ペアリング法）
- type: related
  target: K1922
  note: 36点箱censusの容量一致15箱（Addendum 4・5）。本項目はcensus非依存経路で18箱に拡張。s列・g(∅)予測の登録先
evidence:
- path: research/experiments/k1927-box-2210-237-335-20261209/README.md
  note: 実験キットの説明（方法・結果・検証スタック・開示）
- path: research/experiments/k1927-box-2210-237-335-20261209/constructive_results.json
  note: 全結果（較正15/15・quads・証人7件の座標・容量確定チェーン・s上限・拡張テスト・greedyヒストグラム）
- path: research/experiments/k1927-box-2210-237-335-20261209/verify_witness_curve.py
  note: Python整数厳密の独立検証器（bash障害中につき本セッションでは未実行・開示済み）
- path: research/log/2026-12-09-s11-lane-2210-237-335-constructive.md
  note: セッションログ（bash DB障害下のin-session計算の記録）
---

## 主張

1. **容量の確定（census非依存）**: 3D曲線q=4ゲーム（4共円 or 4共線禁止）の箱容量
   - capacity(2,2,10) = 12
   - capacity(2,3,7) = 14
   - capacity(3,3,5) = 15
2. **禁止組の確定値（有限完全列挙・C(n,4)全組）**:
   quads(2,2,10)=1,900・quads(2,3,7)=1,466・quads(3,3,5)=1,981
3. **s（極大安全集合の最小サイズ）の上限（構成的）**:
   s(2,2,10)≤8・s(2,3,7)≤9・s(3,3,5)≤9

## 確定の論理

曲線安全集合は4共円組も含まないため共円安全でもある。禁族の包含関係から
capacity ≤ K_circ は常に成立（自明）。一方、構成的証人（constructive_results.json・
いずれも安全+極大を機械検証・座標つき）が

- (2,2,10): 12点 = K_circ(2,2,10)（K1744 全称証明 K_circ(2,2,m)=12 ∀m≥8）
- (2,3,7): 14点 = K_circ(2,3,7)（K1755/K1756 全称閉形式 min(m+7,18) の2系統独立証明
  ＋ K1743 完全B&B 2実装A/B一致）
- (3,3,5): 15点 = K_circ(3,3,5)（K1743 シード付き完全B&B・有限完全列挙）

に達するため、両側から挟んで capacity = K_circ が確定する。census（全安全集合
列挙）を経由しない容量確定は本項目が初。

## 系・観察

- **容量=K_circ一致は15箱→18箱**（共線禁止の追加は18箱すべてで容量を下げない）。
- (2,2,10)・(2,3,7)の上界は全称証明グレード、(3,3,5)は有限完全列挙グレード。
- **証人移転（有限観察）**: (2,2,9)容量証人（12点）は(2,2,10)でも極大。
  (2,3,6)容量証人（13点）は(2,3,7)でも極大（13点極大と14点容量行の共存）。
  (3,3,4)容量証人（13点）は(3,3,5)では(2,0,4)の1点のみ追加可能 → 14点極大。
- greedy探索（3戦略・各箱1200走）は(2,3,7)/(3,3,5)で8-極大を発見せず
  （s=9の傍証・有限観察）、(2,2,10)では8-極大を21回発見（s=8と整合）。

## 検証スタック

幾何述語はk1922実験のboxlib.jsと同一の整数厳密述語のTypeScript移植。
- 公表quads数15箱と完全一致（較正15/15）。
- 公表census極大証人6件（(2,2,9)@8,12・(2,3,6)@8,13・(3,3,4)@8,13）が
  元箱で安全+極大として再現（6/6）。
- quads数・全証人検証は2つの実行セッションで決定論的再現一致
  （同一述語の再実行であり実装独立性ではない）。
- verify_witness_curve.py（Python整数厳密・JS実装と独立）を同梱
  （bash障害中につき本セッションでは未実行・開示済み）。

## エピステミック状態

- 容量3箱・quads3箱は確定値。s上限は構成的bounds（正確値はcensus待ち）。
- greedyヒストグラムは探索の偏りのある有限観察（全称主張なし）。
- census・guard・Grundy・g(∅)検証は未実行（次回課題）。g(∅)予測
  (3,3,5)=3・(2,3,7)=0 はK1922 Addendum 5登録済み・未検証。
- 11×11標準盤・19 rootsは全時点UNKNOWN・本結果はverdictを消費しない。
- check.py/build.py未実行（repo checkoutなし）。パソコン到達不可
  （scheduled task実行）。bash DB障害（2026-12-09T05:03Z〜）のため
  Node/Pythonは未実行（全計算はrun_typescriptサンドボックスのTS実装）。
- K1927はAGENTS.md慣例の仮番号（K1926は並走k12行レーンが05:13Zに取得済みのため変更）。

## Addendum 1（2026-12-09・同日夕：K1928出版に伴う訂正と拡張）

- **訂正**: 本項目の「禁止組の確定値」(2,2,10)=1,900・(2,3,7)=1,466・(3,3,5)=1,981
  は既出版値の独立再確認であった（cap_2_2_10.json・cap_2_3_7.json の
  n_forbidden_quads・cat_big_3_3_5_slim.json。いずれも
  dimensional-circle-kyouen-20261206）。本レーンのTS列挙はこれらと完全一致
  （実装独立の十字検証）。本項目の新規性は容量のcensus-free確定・s上限・
  証人移転観察にある。
- **拡張**: K1928が本項目の3箱を含む2全称列
  （capacity(2,2,m)=12 ∀m≥8・capacity(2,3,m)=min(m+7,18) ∀m≥5）を確定し、
  census-free確定を7箱に拡張した。容量=K_circ一致は本項目の18箱から
  2全称列+census-free 7箱へ拡張。
