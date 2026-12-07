successfully downloaded text file (SHA: 833a1aeafcb0cd71e34842dfd3e0bde21927f82e)---
id: K1758
title: 平面格子の行間対和補題（K1744の2×m特性付けの一般化）と2D予算定理 K_2D(a,m) ≤ min(3a, m+2a−3)、K_2D(4,m)列の完結（(4,6)=9・(4,7)=10・(4,8)=11・(4,9)=12、m≥9で12=3aに安定する全称閉包）、K_2D(5,9)=13、飽和則 m_stab(a)=2a+1 の予想と3a決定手続き hunt_2d_3a.js（予想はK1783/K1790により修正）
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, universal-closure, budget-theorem, stabilization-length]
aliases: [cross-row pair-sum lemma general plane, 2d budget theorem planar, k2d 4xm column complete, k2d 5x9 5x10, saturation law 2a+1, hunt_2d_3a decision procedure]
relations:
- type: generalizes
  target: K1744
  note: K1744の2×m格子の共円2+2特性付け（対和一致⟺共円）を任意のa×m平面に一般化した行間対和補題。2×m閉形式の証明の中核方向を含む
- type: related
  target: K1755
  note: 3D箱(2,b,m)の行対和予算定理の平面類似版。3D版はx-スライス2枚の交差円に分類定理（P/C）が必要だが、平面版は補題のみで完結する
- type: depends_on
  target: K1743
  note: 3D箱共円レーンの枠組み・平面表K_2Dの既知値（(4,5)=9・(3,m)列・(2,m)列）の照合対象
- type: related
  target: K1654
  note: 3×m完全極大列挙（K_2D(3,m)=min(m+2,9)）は飽和則 m_stab(3)=7・安定値9=3aの既知例。本項は列キャップによる全称化の方法を明示化
- type: related
  target: K1757
  note: 同レーン第6ラウンドの平面値 K_2D(5,7)=11・(5,8)=12 の延長として (5,9)=13 を追加
- type: related
  target: K1783
  note: m_stab(5)=12=2a+2 — 飽和則予想 m_stab(a)=2a+1 の第1反例。K_2D(5,11)=14・(5,12)=15=3a
- type: related
  target: K1784
  note: m_stab(6)=13=2a+1 — 予想は a=6 で成立。K_2D(6,13)=18=3a
- type: related
  target: K1790
  note: m_stab(7)=16=2a+2 — 第2反例。修正予想: 偶数aは2a+1・奇数a≥5は2a+2（正誤3参照）
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/check_sum2_lemma.js
  role: verifier
  note: 行間対和補題の機械検証（L1: 14箱の全横断2+2部分集合で共円⟺対和一致の双方向0違反・独立実装の外心連立一次方程式による整数厳密判定。L2: 既刊witness 4件のSum2非交差と行サイズ≤3。L3: 予算上界≥厳密値の16箱照合）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/hunt_2d_3a.js
  role: verifier
  note: 「K_2D(a,m)=3a?」決定手続き。行サイズ{0,1,2,3}の全割当DFS+Sum2非交差枝刈り+完全禁止組（円+直線）検査。尽くしは K_2D(a,m)<3a の証明、発見はwitness。較正: (2,5)発見・(3,6)尽くし・(3,7)発見・(4,8)尽くし・(4,9)発見の5ケース全て既知値と一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sum2_lemma_check.json
  role: data
  note: 補題検証バッテリの完全レポート（L1_pass・L2_pass・L3_pass すべてtrue）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_4x6.json
  role: data
  note: K_2D(4,6)=9（完全B&B・complete:true・witness 9点 catalog-free Fraction検査126組0違反）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_4x7.json
  role: data
  note: K_2D(4,7)=10（同上・210組0違反）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_4x8.json
  role: data
  note: K_2D(4,8)=11（同上・330組0違反）。hunt_2d_3a.js(4,8)の尽くし（3,026,778 nodes）と独立一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_4x9.json
  role: data
  note: K_2D(4,9)=12（同上・495組0違反）。hunt_2d_3a.js(4,9)の発見と独立一致。全称閉包 K_2D(4,m)=12 ∀m≥9 のwitness
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_5x9.json
  role: data
  note: K_2D(5,9)=13（完全B&B・715組0違反）。5×m列の成長 m+4 の継続確認
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_5x10.json
  role: data
  note: K_2D(5,10)=14（完全B&B・nodes 255,657,244・witness 14点 catalog-free検査1001組0違反）。5×m列 m+4 成長の4点目
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_5x6.json
  role: data
  note: K_2D(5,6)=10（完全B&B・210組0違反）。5×m列 m+4 成長は m=5 から成立（例外なし）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_6x6.json
  role: data
  note: K_2D(6,6)=11（完全B&B・330組0違反）。6×m列の初厳密値（m+5 線上）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_6x7.json
  role: data
  note: K_2D(6,7)=13（完全B&B・nodes 23,301,512・715組0違反）。m+a−1 則の2番目の例外（12 予想に対し 13。値は 2a+1）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_2x5_3a.json
  role: data
  note: 較正: 発見（K_2D(2,5)=6=3aと一致）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_3x6_3a.json
  role: data
  note: 較正: 尽くし（K_2D(3,6)=8<9=3aと一致）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_3x7_3a.json
  role: data
  note: 較正: 発見（K_2D(3,7)=9=3aと一致）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_4x8_3a.json
  role: data
  note: 較正: 尽くし（K_2D(4,8)=11<12=3a・B&Bと独立一致・3,026,778 nodes）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_4x9_3a.json
  role: data
  note: 較正: 発見（K_2D(4,9)=12=3a・B&Bと独立一致・3,303,272 nodes）
---

## 主張

幅a・高さmの平面整数格子 {0..a−1}×{0..m−1}（禁止: 4相異点が同一円周上 or 同一直線上）の最大安全集合サイズを K_2D(a,m) とする。

**補題（行間対和・平面一般化）** y1≠y2 なる2行の点対 {x1,x2}⊂行y1、{x3,x4}⊂行y2（x1≠x2, x3≠x4）について、4点 (x1,y1),(x2,y1),(x3,y2),(x4,y2) が共円 ⟺ x1+x2 = x3+x4。

**系（2D予算定理）** 安全集合の各行の対和集合 Sum2(A_y) = {x+x' : x≠x' ∈ A_y} は互いに素で [1, 2a−3] に収まる。行サイズは3以下（水平4共線禁止）なので、t=3点行数・u=2点行数として 3t+u ≤ 2a−3、よって

  **K_2D(a,m) ≤ min(3a, 3m, m + min(2a−3, 2m, ⌊(2a−3+m)/2⌋), a + min(2m−3, 2a, ⌊(2m−3+a)/2⌋))**

（3a は鉛直列キャップ・3m は水平行キャップ・末尾2項が対和予算の両向き。m ≥ 2a−3 のとき min(3a, m+2a−3) に簡約。**正誤**: 初出版版は最終項を m + min(2a−3, m) としていたが、これは 2a−3 > m のレジームで証明されておらず実際に偽である（本文末尾の正誤節を参照）。2a−3 ≤ m では両者は一致し、本項の全応用は影響なし）。

**新厳密値（完全B&B・finite complete）** K_2D(4,6)=9, K_2D(4,7)=10, K_2D(4,8)=11, K_2D(4,9)=12, K_2D(5,6)=10, K_2D(5,9)=13, K_2D(5,10)=14（nodes 255,657,244）, K_2D(6,6)=11, K_2D(6,7)=13。5×m列は m=5..10 で 9,10,11,12,13,14（m=5 は K_5=9 の再確認）と m≥5 で正確に m+4。

**全称閉包（universal）** 鉛直列キャップ（各列≤3・m≥4で全称）より K_2D(4,m) ≤ 12 ∀m。K_2D(4,9)=12 のwitnessの単調埋め込みと合わせて **K_2D(4,m) = 12 = 3a ∀m ≥ 9**。同様の議論で既知の K_2D(2,5)=6・K_2D(3,7)=9 から K_2D(2,m)=6 ∀m≥5（K1744と整合）・K_2D(3,m)=9 ∀m≥7（K1654の行キャップ注記と整合）。

**飽和則（予想）** m_stab(a) := min{m : K_2D(a,m)=3a} について m_stab(2)=5, m_stab(3)=7, m_stab(4)=9 より **m_stab(a) = 2a+1** と予想する。成長期の経験則は K_2D(a,m) = m+a−1（2×m: m+1・3×m: m+2・4×m: m≥6でm+3・5×m: m≥5でm+4・6×m: m=6でm+5）。既知の例外は (4,5)=9 > 8 と (6,7)=13 > 12 の2箱（いずれも a 偶数・m=a+1・値 2a+1。(2,3)=4・(3,4)=6・(5,6)=10 は線上）。a=5,6,7 の飽和検証（(5,11)・(6,13)・(7,15) の3a決定）は実行中。

## 証明

**補題.** (⇒) 4点は共線になり得ない（水平線は単一行のみ含み、非水平な直線は各行と高々1点で交わるので、2行にまたがる4点は共線不可能。特に4点のうち3点は常に非共線）。共円なら一意な円の中心は弦 (x1,y1)(x2,y1) の垂直二等分線 x=(x1+x2)/2 上にあり、同時に x=(x3+x4)/2 上にある。よって x1+x2 = x3+x4。(⇐) 対和が一致すれば両弦の垂直二等分線は同一の鉛直線 x=c。中心候補 (c, cy) について2弦の半径²方程式 (x1−c)²+(y1−cy)² = (x3−c)²+(y2−cy)² は y1≠y2 より cy の一次方程式で常に可解。弦長が正なので解は真円を与える。∎

**系.** 補題により異なる行の対和は衝突しない（衝突すればその4点が共円で禁止）。対和の値域は [1+0, (a−2)+(a−1)] = [1, 2a−3]。3点行の対和は3個すべて相異（p<q<r に対し p+q, p+r, q+r の2つが等しいとすると対応する2点の一致が強制される）、2点行は1個。よって Σ_y |Sum2(A_y)| = 3t+u ≤ 2a−3。総点数は 3t+2u+v（v=1点行数）で、t+u+v ≤ m より v ≤ m−t−u、したがって 3t+2u+v ≤ 3t+2u+(m−t−u) = m+2t+u。2t+u は制約 3t+u ≤ B (=2a−3), t+u ≤ m の下で最大値 **min(B, 2m, ⌊(B+m)/2⌋)** を取る（B ≤ m では t=0, u=B。m < B ≤ 3m では両制約が同時に締まる頂点 t=⌊(B−m)/2⌋, u=m−t が支配的で f = m+t = ⌊(B+m)/2⌋ > m。B ≥ 3m では t=m, u=0 で f=2m。整数 (t,u) 全列挙 (B,M)≤60 の3,600ケースで閉形式と完全一致・`scripts/budget2d_erratum_check.js` V1。初出版版の「t=0, u=min(B,m) で最大」は B > m で誤り）。転置対称性 K_2D(a,m)=K_2D(m,a) により列向きの同じ議論が第4項を与える。列キャップ: 各鉛直列 x=const は直線なので安全集合では≤3点、よって総点数 ≤ 3a。行キャップ同様に ≤ 3m。∎

**新厳密値.** planar_capacity.js（完全B&B・published unchanged）による有限完全探索。complete:true・witnessは独立の Python/Fraction catalog-free 検査で全4点組0違反（126/210/330/495/715組）。

**全称閉包.** m ≥ 9 ≥ 4 に対し各鉛直列は4点以上を含み得るので安全集合の各列は≤3点、K_2D(4,m) ≤ 3·4 = 12（mに依存しない）。K_2D(4,9)=12 のwitnessを x 方向に平行移動埋め込みすれば K_2D(4,m) ≥ 12（m ≥ 9）。∎

## 検証

- **L1（補題の直接検証）**: check_sum2_lemma.js が14箱 (2,5),(2,6),(2,8),(3,4),(3,5),(3,6),(3,7),(3,9),(4,5),(4,6),(4,7),(4,8),(5,7),(5,8) の全横断2+2部分集合（合計8,409組）を独立実装の外心連立一次方程式（整数厳密算術・quad_geometry.js とコード非共有）で判定し、「共円⟺対和一致」の双方向違反0・3点共線ケース0。
- **L2（witnessの構造不変量）**: 既刊 witness k2d_3x9/3x10/5x7/5x8 の Sum2 非交差・行サイズ≤3 を確認。
- **L3（予算上界の健全性）**: 既知厳密値25箱すべてで予算上界 ≥ 厳密値（(2,2)..(2,5)・(2,12)・(3,7)・(3,9)・(3,10)・(4,5)・(4,9) の10箱でタイト）。
- **hunt_2d_3a.js 較正**: (2,5)→発見・(3,6)→尽くし・(3,7)→発見・(4,8)→尽くし・(4,9)→発見がすべて既知値（6,8,9,11,12）と一致。決定手続きとして健全（発見⟺K_2D(a,m)=3a・m≥4で列キャップ3aと整合）。
- **A/B**: (4,8) と (4,9) は B&B（planar_capacity.js）と hunt（構造DFS）の2系統で一致。

## エピステミック状態

補題・予算定理・全称閉包 K_2D(4,m)=12 ∀m≥9 は全称証明（手証明+機械較正）。K_2D(4,6..9)・(5,6),(5,9),(5,10)・(6,6),(6,7) は有限完全探索による厳密値。m_stab(a)=2a+1 と成長則 m+a−1 は有限データに基づく予想（成長則は a=5 で m=5..10 の6点・a=4 で m=6..8 の3点・a=6 で m=6 の1点で確認（例外2箱は明示）。飽和は a=2,3,4 で確定・a=5,6,7 は (5,11),(6,13),(7,15) の3a決定ハントで検証中）。標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo なし・SCHEMA.md と K1743/K1755 型に手動準拠・慣例開示）。

## 正誤 (erratum・2026-12-06 同日自己訂正)

初出版版の予算定理 **K_2D(a,m) ≤ min(3a, 3m, m + min(2a−3, m))** の最終項は **2a−3 > m のレジームで証明されておらず、実際に偽**である。

- **誤りの機構**: 証明の最大化「2t+u は t=0, u=min(2a−3, m) のとき最大」は 2a−3 > m で誤る。正しい LP 最大値は f_max(B,M) = min(B, 2M, ⌊(B+M)/2⌋)（B=2a−3）。m < B ≤ 3m では頂点 t=(B−m)/2 が支配的で f=(B+m)/2 > m。整数 (t,u) 全列挙 (B,M)≤60・3,600ケースで閉形式確認（`scripts/budget2d_erratum_check.js` V1 PASS）。
- **反例（転置向き・すべて有限完全計算値）**: K_2D(10,5)=K_2D(5,10)=14 > 10=min(30,15,5+min(17,5))。ほかに K_2D(9,4)=12>8・K_2D(8,6)=13>12・K_2D(7,6)=13>12・K_2D(9,5)=13>10・K_2D(4,2)=K_2D(2,4)=5>4 等、既知値の転置向き合計 **33箱**で出版版上界 < 厳密値（V3）。最小反例は (a,m)=(4,2)。
- **影響範囲**: 2a−3 ≤ m（縦長向き）では訂正版 = 出版版であり、本項のすべての応用（平面値はすべて m ≥ a・全称閉包は列キャップのみ使用・L3の25箱照合）は影響なし。L3 が縦長向きのみを照合していたためこの欠陥を検出しなかった（教訓: 転置対称な定理は両向きで較正する）。
- **訂正版の健全性**: 訂正上界は既知厳密値の両向き 82箱すべてで ≥ 厳密値・48箱タイト（V2 PASS）。
- 検証器: `scripts/budget2d_erratum_check.js`・`output/budget2d_erratum_check.json`（V1/V2/V3）。

## 正誤 2 (erratum 2・2026-12-06 hunt_2d_3a.js の safeAdd バグ・round8 発見)

本項の artifacts のうち `output/hunt/hunt_4x9_3a.json` の witness
[0,1,3,5,8,13,23,26,30,31,32,34] は **安全でない**（catalog-free Fraction 検査
witness_check.py・box [4,9,1] で C(12,4)=495 組中 1 違反・safe: false）。

- **バグの機構**: 旧 safeAdd は新点追加時に「既存 3 点 + 新 1 点」型の禁止組
  しか検査せず、2 新点 + 2 旧点の 2+1+1 分割（4 点中 2 点が今回追加）を
  取りこぼす。修正は暫定マーキング（新点を全部マークしてから検査し外す）。
- **値は不変**: K_2D(4,9)=12 は (a) 完全 B&B witness `output/k2d/k2d_4x9.json`
  [0,1,5,7,9,16,19,24,26,30,31,34]（再検査 495 組 0 違反）と (b) 修正
  ツール hunt_2d_T.js が発見した新 witness
  [0,3,5,8,9,13,22,26,27,28,30,35]（同 0 違反・`output/hunt/calib_T/hunt_4x9_T12.json`）
  の 2 系統で下界が維持される。全称閉包 K_2D(4,m)=12 ∀m≥9（埋め込みは
  B&B witness 使用）は影響なし。他の出版 witness (2,5) [0,2,3,4,7,9]・
  (3,7) [0,1,6,9,11,13,17,19,20] は再検査で安全（0 違反）。
- **尽くし結果はすべて健全のまま**: safeAdd が許容的（見逃し方向）のみの
  ため探索空間は安全集合の空間を含み、「全枝不成立」は対象サイズの安全
  集合が不在であることの十分条件のまま。(2,5)/(3,6)/(3,7)/(4,8) の較正と
  (4,8) 尽くし (K_2D(4,8)=11 と陰性一致) は再検証済み。
- **修正ツール**: `scripts/hunt_2d_T.js`（旧ツールの引数互換 + ターゲット T
  の引数化・行サイズ型 (t,u,v) 優先列挙・予算先読み・発見 witness の全
  カタログ内部再検証 witness_reverified フィールド）。較正 9 ケース
  ((2,5)T=6 発見・(3,6)T=9 尽くし・(3,7)T=9 発見・(4,8)T=12 尽くし・
  (4,9)T=12 発見（有効 witness・旧ツール比 1/9.2 nodes）・(5,10)T=15 尽くし
  25,083,750 nodes（B&B 値 14 と陰性一致）・(5,11)T=15 尽くし
  212,055,150 nodes（K1783 と陰性一致）・(5,12)T=15 発見（K1783 とは
  異なる独立 witness）・(5,11)T=14 正対照発見）すべて既知値と一致。
  → K1786。

## 正誤 3 (erratum 3・2026-12-07 飽和則予想 m_stab(a)=2a+1 の反証と修正予想)

本項の「飽和則（予想） m_stab(a)=2a+1」は出版後に **a=5 と a=7 で反証された**。

- **反例**: m_stab(5)=12（K1783: K_2D(5,11)=14<15・K_2D(5,12)=15=3a・2a+1 予測の 11 に対し +1）・m_stab(7)=16（K1790: (7,15)=20・(7,16)=21=3a・予測 15 に対し +1）。a=6 は K1784 で m_stab(6)=13=2a+1 と予想どおり。
- **確定値列**: m_stab(2)=5・m_stab(3)=7・m_stab(4)=9・m_stab(5)=12・m_stab(6)=13・m_stab(7)=16。
- **修正予想（K1783/K1790 で提示）**: 偶数 a は 2a+1・**奇数 a≥5 は 2a+2**。
- **a=8 の決定状況（2026-12-07 時点）**: (8,16) k=23 (=3a−1) Pモード完全列挙が進行中（全陰性なら K_2D(8,16)≤22 より m_stab(8)≥17）。(8,17) k=24 (=3a) の DFS ハントが m_stab(8)=17（偶数則どおり）対 ≥18（偶数も破れる）を決める。
- **成長則 m+a−1 の例外族の更新**: 本項の例外 (4,5)=9・(6,7)=13（a 偶数・m=a+1・値 2a+1）に (8,9)≥17（K1797・下界のみ）が加わり3データ点目。奇数 a の (3,4)=6・(5,6)=10 は線上のまま。
