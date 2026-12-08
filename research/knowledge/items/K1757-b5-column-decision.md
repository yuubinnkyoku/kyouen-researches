---
id: K1757
title: (2,5,m)列の厳密値 K_circ(2,5,5)=16・K_circ(2,5,6)=18・K_circ(2,5,7)=19・K_circ(2,5,8)=21（予算タイプ完全決定法）、一般予想 K_circ(2,b,m)=min(m+3b−2,6b) の反例 (b,m)=(5,7) は m=b+2 の孤立例外、平面値 K_2D(5,7)=11・K_2D(5,8)=12
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, counterexample, planar-grid]
aliases: [b5 column exact values, 2bm budget-type decision procedure, general conjecture counterexample b5m7, isolated exception at m=b+2, k2d 5x7 5x8]
relations:
- type: depends_on
  target: K1755
  note: 完全決定法の前提として行対和予算定理（行上限3・Sum2互いに素⊆[1,2m−3]）とスプリット分類定理（P/Cのみ・3+1不存在）を使用
- type: refutes
  target: K1755
  note: K1755命題5の一般予想 K_circ(2,b,m)=min(m+3b−2,6b) ∀m≥b+2 は (b,m)=(5,7) で反例（真値19 < 予想20）
- type: depends_on
  target: K1743
  note: 3D箱共円レーンの枠組み。較正バッテリの照合対象 ((2,3,5..8),(2,4,4),(2,4,5),(2,4,7) の既知厳密値)
- type: related
  target: K1654
  note: 平面値 K_2D(5,7)=11・K_2D(5,8)=12 は 3×m 行構造の対照（5×m は本項が初計算）
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/decide_2bm.js
  role: verifier
  note: 予算タイプ完全決定法（行サイズ配置の全列挙+P-safe スライス設定列挙+C型交差検査+全カタログ最終検査）。較正バッテリ 15/15 PASS
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/calibration_battery.sh
  role: verifier
  note: 既知厳密値8箱の陰性・陽性対照バッテリ
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_7_T20.json
  role: data
  note: (2,5,7) T=20 完全決定: 0解（型A {2^10} と型B {3,2^8,1} の全46配置×112,648組合せ）。2回実行で同一結果
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_6_T19.json
  role: data
  note: (2,5,6) T=19 完全決定: 0解
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_5_T17.json
  role: data
  note: (2,5,5) T=17 完全決定: 0解
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_7_T19.json
  role: data
  note: 陽性対照: T=19 は4116解（既知19点witnessと同じ行タイプ {3,3,2^5,1^3} を含む）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_8_T21.json
  role: data
  note: (2,5,8) T=21 完全決定: 176解（型 {3,2^9} と {3,3,2^7,1}）。K_circ(2,5,8)=21 の下界
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_5_7_19_decide.json
  role: data
  note: 決定法が独自に発見した19点witness（catalog-free Fraction検査 3876組0違反）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_5_8_21_decide.json
  role: data
  note: 決定法が独自に発見した21点witness（catalog-free Fraction検査 5985組0違反）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/search_2_5_7_20.js
  role: verifier
  note: (2,5,7) T=20 の独立実装構造探索（予算型空間をquad-count枝刈りDFSで完全走破・A/B確認用）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/search_2_5_7_20.json
  role: data
  note: 上記の実行結果（12,842,105 samples + 662,925,438 DFS nodes・cap未到達・0発見）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_5x7.json
  role: data
  note: K_2D(5,7)=11（完全B&B、nodes 3,860,223、witness 11点）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_5x8.json
  role: data
  note: K_2D(5,8)=12（完全B&B、nodes 16,838,260、witness 12点）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/classify/cls_cat_2_5_7.json
  role: data
  note: (2,5,7) カタログの分類定理双方向検証 PASS（分類機械検証箱を20→24に拡張、b=5 の4箱を追加）
- path: research/log/2026-12-06-dimcirc-b5-column-decision.md
  role: log
  note: 第6ラウンド（b=5列決定セッション）の発見順序・較正・インシデントの記録
scope: >-
  共円4点ゲームの3D箱 B(2,5,m) 列 m=5,6,7,8 の容量の厳密確定（予算タイプ
  完全決定法による有限完全検証）、K1755命題5の一般予想
  K_circ(2,b,m)=min(m+3b−2,6b) ∀m≥b+2 の反例 (b,m)=(5,7)（m=b+2 の
  飛び地例外・m=b+3 では等号回復）、平面格子 5×7・5×8 の共円4点容量
  K_2D の初計算値。
---

## 命題

1. **(2,5,m) 列の厳密値（有限完全検証）**:
   **K_circ(2,5,5) = 16、K_circ(2,5,6) = 18、K_circ(2,5,7) = 19、
   K_circ(2,5,8) = 21。**
   m=5,6,7: 下界は既存の検証済み witness（greedy 16, 18, 19 点 [K1755]）。
   上界は予算タイプ完全決定法（decide_2bm.js）: 予算定理 [K1755] により
   T=17,19,20 を達成する行サイズ型はそれぞれ
   {2^7,1^3}、{2^9,1}、{2^10} と {3,2^8,1} のみに限られ、
   各型の全行配置 × 全 P-safe スライス設定 × 和の非交差 + C型交差検査を
   完全列挙しても安全な T 点集合は存在しない（0解）。
   (2,5,7) の20点不存在は2回の独立実行で同一（nodes・pair_checks 完全一致）。
   さらに独立実装の構造探索 search_2_5_7_20.js（同じ予算型空間を
   quad-count 枝刈り DFS で完全走破: 12,842,105 random samples +
   662,925,438 DFS nodes・time/node cap とも未到達・0発見）でも A/B 確認。
   m=8: 上界は予算定理で 21、下界は決定法の T=21 完全決定で **176解**
   （型 {3,2^9} 100解・{3,3,2^7,1} 76解・complete: true）。
   決定法が発見した21点 witness は catalog-free Fraction 検査で安全
   （C(21,4)=5985 組 0違反）。
2. **一般予想の反例とその孤立性**: K1755 命題5の予想
   K_circ(2,b,m) = min(m+3b−2, 6b) ∀m≥b+2 は **(b,m)=(5,7) で反例**
   （予想値 20、真値 19）。b=2 [K1744], b=3, b=4 [K1755] では
   m=b+2 から等号が成立していたため、b=5 が最初の反例。
   ただし **(2,5,8) (=m=b+3) では等号が回復**（21 = 予算上界）するため、
   反例は m=b+2 の飛び地例外である可能性が高い。
   修正予想: K_circ(2,b,m) = min(m+3b−2, 6b) ∀m≥b+3
   （b=2,3,4 は m≥b+2 で成立、b=5 は m=8 で成立・m=9.. は未調査）。
   m∈{b,b+1} の例外（上界−1）とは異なり、m=b+2（線形領域の最初）での
   不成立であり、b=6 の m=b+2 (=8) と m=b+3 (=9) の判定が次課題。
3. **平面値（初計算・完全B&B）**: **K_2D(5,7) = 11**（witness 11点、
   nodes 3,860,223）、**K_2D(5,8) = 12**（witness 12点、nodes 16,838,260）。
   いずれも complete: true。K_2D(2,m)=min(m+1,6)、K_2D(3,m)=min(m+2,9)
   との対照では 5×m は m+4 程で成長（5×7: 11 = 7+4、5×8: 12 = 8+4）。
4. **分類定理機械検証の拡張**: classify_check.py の双方向一致検証を
   (2,5,5),(2,5,6),(2,5,7),(2,5,8) に拡張（20→24箱、全 PASS、3+1分割0）。
   特に (2,5,7) カタログ（7619禁止組 = 2210 P×2 + 3199 C）は本項の
   主結果の入力であり、分類定理の両方向が機械検証済みであることが
   決定法の健全性の前提になる。

## 方法（予算タイプ完全決定法）

decide_2bm.js は [K1755] の2定理を前提として T 点安全集合の存在を完全決定する:
(i) 予算定理により行サイズ s_r∈{0..3}、Σs_r=T、ΣC(s_r,2)≤2m−3 を満たす
行サイズ型を全列挙（例: (2,5,7) T=20 は {2^10} と {3,2^8,1} の2型91配置）;
(ii) x-swap 商（A ≤ xswap(A) の配置のみ処理）で各解軌道を一度だけ覆う;
(iii) 各スライスの P-safe 設定（行ごとの z 部分集合・スライス内対和の
非交差・平面禁止組の増分カウント枝刈り）を全列挙（(2,5,7) 型Aは
スライスあたり1856設定）;
(iv) スライス間で対和の非交差 + C型禁止組の交差検査（スライス0の
点対から誘発されるスライス1禁対集合 F との照合）;
(v) 候補は全カタログ（円・直線の全禁止組）で最終検査。
較正: 既知厳密値の8箱 ((2,3,5..8),(2,4,4),(2,4,5),(2,4,7)) で
「T=既知値+1 → 0解」「T=既知値 → ≥1解」が 15/15 PASS。
陽性対照 (2,5,7) T=19 は4116解を発見（既知 witness と同じ行タイプを含み、
決定法が独自に発見した19点 witness は catalog-free Fraction 検査で安全）。

## 根拠と限界

- 3つの上界（T=17,19,20 の不存在）は有限完全列挙による厳密な結果で
  あるが、[K1755] の予算定理・分類定理（ともに全称証明+機械検証済み）に
  依存する。依存は明示的に開示する（decide_2bm.js の depends_on フィールド）。
- 下界の witness 16, 18, 19 は既刊 [K1755]（catalog-free 検査済み）。
  19点の第二系統 witness を本項の決定法が追加発見（同検査 PASS）。
  (2,5,8)=21 の下界は決定法の T=21 完全決定（176解）とその witness の
  catalog-free 検査（5985組 0違反）。上界は予算定理（全称）。
- K_2D(5,7), K_2D(5,8) は完全B&B（planar_capacity.js、complete: true）。
- (2,5,9) 以降の (2,5,m) と b≥6 の (2,b,m)（例: (2,6,8) の m=b+2・
  (2,6,9) の m=b+3）は未確定で、修正予想（m≥b+3 で等号）の検証が次課題。
- 5×m 平面値は固定幅 q=5 レーンの対象領域に近いが、本項は (2,5,m) 決定の
  必要入力（スライス上界）として計算した補助値であり、q=5 レーンの
  安定化長などの主張とは独立。


## 事後進展（2026-12-08・K1840）

- b=5 列はその後 m=9 で K_circ(2,5,9)=22 [K1786]、**m=10 で
  K_circ(2,5,10)=23** [K1840] に確定。本項の修正予想
  （K_circ(2,b,m) = min(m+3b−2, 6b) ∀m ≥ b+3）は b=5 で m=8, 9, 10 の
  3点連続確認となった（m=8 は本項・m=9, 10 は K1786/K1840）。
