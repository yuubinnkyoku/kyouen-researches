---
id: K1756
title: (2,3,m) 列閉形式 min(m+7,18) の独立第2証明 (スライス・ペアリング法) と横断 2+2 構造補題 (m=9,10 は有限完全排除で予算上界のタイト性を独立確認)
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, closed-form, slice-pairing, universal, independent-proof]
aliases: [slice pairing method, crossing 2+2 lemma, 23m closed form second proof]
relations:
- type: depends_on
  target: K1743
  note: 3D箱K_circ表・m+7則 (m=5..8)・m=11飽和予想・平面系 K_2D(3,m)=min(m+2,9) の全称上界。本項目はこの予想を独立系統で確定
- type: related
  target: K1755
  note: 同じ閉形式の第1証明 (行対和予算定理、B(2,b,c) スプリット分類定理、並走系統・第4ラウンド後半)。本項目は証明系統が完全に独立する第2証明。2系統の独立証明で閉形式は二重に確定
- type: related
  target: K1744
  note: (2,2,m) 列の閉形式 min(m+4,12) (m≥4)。両列とも「+1/層の線形則 → 2·K_2D(b,·) への飽和」という同じ構造
- type: related
  target: K1654
  note: 3×m 完全極大列挙。スライス・ペアリング法の平面最大安全集合の行キャップ完全列挙と独立に整合
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/solve_23m_pairing.js
  role: code
  note: スライス・ペアリング完全解法（横断2+2補題＋平面k-集合の行キャップ完全列挙＋pair-pair制約照合）。陰性対照 (2,3,8) と陽性対照 (2,3,11) で較正
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_capacity_bb4.js
  role: code
  note: 第4ラウンドで喪失したbb4（ブロック分割上界）の再実装。(2,2,3)=6で較正
- path: research/experiments/dimensional-circle-kyouen-20261206/output/greedy_2_3_11.json
  role: data
  note: (2,3,11) の18点witness（並走round4b出版、m≥11の全称下界の実体。本レーンround5でwitness_check.py catalog-free再検証PASS）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pairwitness_2_3_11.json
  role: data
  note: (2,3,11) の18点witness第2系統（本レーンのペアリング法が再発見、catalog-free検証PASS。下界の二重確認）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_9_17.json
  role: proof-data
  note: (2,3,9) の17不可能の完全排除（平面9点集合7672個・8点集合67716個の全ペアリング、pair_checks 1,748,100,475）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_9_18.json
  role: proof-data
  note: (2,3,9) の18不可能の完全排除（pair_checks 2,540,846,809）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_10_18.json
  role: proof-data
  note: (2,3,10) の18不可能の完全排除（pair_checks 4,492,469,322）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/witness_check_round5.json
  role: verifier
  note: 並走round4b出版witness 7件の本レーンによるcatalog-free再検証＋自witness 2件＋陰性対照2件（全PASS）
- path: research/log/2026-12-06-dimensional-circle-kyouen-round5.md
  role: log
  note: 第5ラウンドの実施記録・対照・quad_geometry.jsの潜在的偽陽性の開示
scope: >-
  共円4点ゲーム（禁止=4相異点が同一円周上 or 同一直線上）の 3D 箱
  B(2,3,m)={0,1}×{0,1,2}×{0..m-1} の最大安全石数 K_circ(2,3,m) の
  全 m での値の独立第2証明。閉形式の命題自体は K1755 (行対和予算定理)
  と共通。本項目は (2,b,c) 箱の横断禁止組の 2+2 構造補題と、それに基づく
  スライス・ペアリング証明法（予算定理・B&B と独立な完全証明系統）を
  確立し、m=9,10 の有限完全排除で予算上界のタイト性を独立確認する。
---

## 命題

**(2,3,m) 列の閉形式**: K_circ(2,3,m) = min(m+7, 18) for all m ≥ 5。
すなわち m=5,6,7,8,9,10 に対し 12,13,14,15,16,17、m ≥ 11 に対し 18。
(m=3,4 は 8,10 で線形則の外。)
本項目はこの閉形式の**独立第2証明**を与える (第1証明は K1755 の行対和予算定理、
並走系統。2 つの証明は手法・コード・補題系が完全に独立)。

**横断 2+2 構造補題 (全称、(2,b,c) 箱一般)**: x-スライス {x=0}, {x=1} を
またぐ禁止 4 点組は、ちょうど各スライスに 2 点ずつ載る共円組 (2+2) に限る。
3+1 分割・横断共線組は存在しない。
(独立発見: K1755 の分類定理は同じ現象を含む強い形で特徴づける。本補題は
本レーンが独立に証明・機械検証した特別場合。)
- 証明: スライス内の 3 点は、共線ならその直線はスライス平面に含まれ、
  非共線なら決まる円の平面はスライス平面。いずれも第 4 点 (x=1) は載れない。
  直線はスライス平面に含まれない限り各平面と高々 1 点で交わり、箱の x 値は
  {0,1} しかないので、4 点を載せる直線はスライス内に閉じる。□
- 機械検証: (2,3,9..12) のカタログで横断禁止組 1479/1971/2556/3252 が
  全部 2+2、非 2+2 は 0。

## 証明 (独立系統)

**上界 (m ≥ 7, 全称)**: S の各 x-スライスは 3×m 平面格子の safe 集合なので
|S ∩ スライス| ≤ K_2D(3,m) = 9 (行キャップ: 各行 ≤3、4共線は行上のみ。
K1743 の平面系と同じ全称上界)。スライスは 2 枚なので |S| ≤ 18。

**下界 (m ≥ 11, 全称)**: (2,3,11) の 18 点 witness は 2 系統で存在する
(greedy_2_3_11.json = 並走 round4b 出版・本レーンで再検証、pairwitness_2_3_11.json
= 本レーンのペアリング法が再発見)。いずれも witness_check.py (catalog-free、
全 C(18,4)=3060 組、Fraction 厳密幾何) で安全確認済み。安全性は点集合自身の
性質なので、m ≥ 11 の箱への単調埋め込みで K_circ(2,3,m) ≥ 18。

**m = 9, 10 (有限厳密・予算上界のタイト性の独立確認)**:
スライス・ペアリング法で上側を排除。
S = A ∪ B (A = S∩{x=0}, B = S∩{x=1}) が safe ⟺
(i) A, B は 3×m 格子の平面 circle-4 safe 集合、
(ii) 横断禁止組 (pair-pair) に A の 2 点組 × B の 2 点組 の組が一つも含まれない
(横断 2+2 補題よりこれで条件が完全)。
- |S|=18 ⟹ (9,9): 両スライスが平面最大 safe 集合。
- |S|=17 ⟹ (9,8) または (8,9) (対称性は pair-pair 集合の対称性で機械確認)。
3×m 格子の平面 safe k-集合は行キャップ分解で完全列挙できる
(9 点: 3×3 の行順列、8 点: (3,3,2) の順列)。k=9, 8 について:
- 3×9: safe 9 点集合 7,672 個、safe 8 点集合 67,716 個。
  (9,9) の全ペアリング → 18 は構成不能。(9,8) の全ペアリング →
  17 も構成不能。よって K_circ(2,3,9) ≤ 16。greedy 16 点 witness
  (greedy_2_3_9.json、並走 round4b 出版・本レーン再検証PASS) があり
  K_circ(2,3,9) = 16。
- 3×10: safe 9 点集合 40,464 個の全ペアリング (pair_checks 4,492,469,322)
  → 18 は構成不能。K_circ(2,3,10) ≤ 17。greedy 17 点 witness
  (greedy_2_3_10.json、同) があり K_circ(2,3,10) = 17。
- 対照: 陰性 (2,3,8) (既知 K=15) で target 17, 18 が正しく「不可能」、
  陽性 (2,3,11) target 18 は witness を再発見 (パイプラインの健全性)。
- 独立性: 本計算は K1755 の予算定理・B&B (box_capacity_bb3.js) と証明系統が
  完全に独立。cap_2_3_9 / cap_2_3_10 の B&B 実行は本項目出版時点で進行中
  (完了すれば第 3 系統の確認になる)。

**m = 5..8**: 既存の厳密値 12, 13, 14, 15 (K1743) = m+7。□

## 帰結と観察

- 第 4 ラウンドの「m+7 則は m=9,10 でも成立し、m=11 でスライス上界 18 に
  達して飽和する」という予想が、2 系統の独立証明で確定した。
- m=9,10 の有限完全排除は、K1755 の予算上界 min(m+7,18) が m=9 (16)・
  m=10 (17) でタイトであることの、予算定理を経由しない独立確認である。
- (2,2,m) (min(m+4,12), m≥4) と (2,3,m) (min(m+7,18), m≥5) の 2 列は
  「線形部分は +1/層、飽和値は 2·K_2D(b,·)」という同じ構造。b=2: 12 = 2·6、
  b=3: 18 = 2·9。一般予想: K_circ(2,b,m) = min(m+3b−2, 6b) (m≥b+2) は
  K1755 (b=2,3 は証明済み、b=4..6 は witness 一致) で扱う。
- 横断 2+2 補題は (2,b,c) 全般で成立するため、(2,4,m), (2,5,m) 列にも
  同じ手法 (平面列挙 + ペアリング、または軽い B&B) が使える。

## 限界

- m=9,10 の「不可能」は有限完全列挙 (ペアリング) による計算証明。
  m≥11 の 18 は全称 (上界は全称定理、下界は witness)。
- ペアリング法の平面列挙は行キャップに基づく完全列挙 (3×m 限定の議論)。
  b ≥ 4 の平面格子では行キャップだけでは「最大集合の構造」が絞れず、
  ペアリング法の効率は b=3 ほど良くない可能性がある。
- quad_geometry.js の quadForbidden には「最初の 3 点が共線で第 4 点が
  線外」の偽陽性がある (rankRows が rows[0], rows[1] しか検査しない)。
  出版済み結果はすべて影響なし (box_catalog.js は非共線 3 点組のみで
  呼出し、{0,1}^d には 3 点共線が存在しない)。ペアリング法では
  2 次元専用の det4=0 判定 (順序非依存) を使用して回避した。