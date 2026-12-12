---
id: K2150
title: "(3,3,m) 容量曲線の完全確定と真の安定化長 m*(3,3)=15: ペア和予算補題（全称・紙証明: 任意の安全集合で同一列ペアの高さ和は単射で [1,2m−3] → Σ C(k_i,2) ≤ 2m−3、系 m_sat ≥ ceil((3ab+3)/2) が (2,2)→8・(2,3)→11・(3,3)→15 で全て厳密）+ capacity(3,3,m) = 5,8,10,13,15,16,18 (m=1..7・完全列挙) かつ min(27, m+12) (m≥8・予算タイト)、よって capacity=27 ⟺ m≥15（K1942 の ∀m≥20 を強化）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, maximal-safety, stabilization-length, capacity, pair-sum-budget, explicit-witness, complete-enumeration, 33m]
aliases: [33m capacity curve, m star 15, pair-sum budget lemma, pair sum injectivity, budget-tight witness, capacity min 27 m+12, saturation threshold ceil 3ab+3 over 2]
relations:
- type: depends_on
  target: K1936
  note: 禁止組生成・幾何述語の較正（quadgen の組数が m=3..20 の全18値で K1936 出版表と一致、Ptolemy と有理数外心の2述語が m=3..7 で集合レベル一致）。証人検証も同一スタックの独立2述語構成
- type: related
  target: K1942
  note: K1942 定理1（s(3,3,m)=27 ∀m≥20）を ∀m≥15 に強化し、未解決①（6≤m≤19 の容量）を完全解決。K1942 の「s」は容量の意味（K1942 が実測値として挙げた 6,7,8,9 は最小極大値であり、容量は 8,10,13,15 で別物——表記衝突は本項目で明示的に解消）
- type: related
  target: K1922
  note: (3,3,4) の容量 13 が K1922 センサスの出版値と一致（探索器の較正点として使用）
- type: related
  target: K1928
  note: ペア和予算補題の飽和閾値予測 ceil((3·4+3)/2)=8 が (2,2) の容量12飽和閾値 m≥8 と厳密一致
- type: related
  target: K1744
  note: 同じく ceil((3·6+3)/2)=11 が (2,3) の min(m+7,18) の飽和点 m=11 と厳密一致。3箱型 ((2,2),(2,3),(3,3)) すべてで予算閾値=達成閾値
- type: related
  target: K2151
  note: 未解決「一般 (a,b) での予算タイト性の達成側」への回答。8箱でタイト・(3,5) でパリティ障害による最初の反例・組分類補題と列満杯探索器の出版
- type: related
  target: K1939
  note: K1939/K1942 の実測 s(3,3,2..5)=6,7,8,9 は最小極大値。容量側は本項目で 8,10,13,15 に確定
artifacts:
- path: research/experiments/33m-capacity-curve-20261211/scripts/quadgen.js
  role: code
  note: 禁止組生成器（Ptolemy 等号・BigInt / 有理数外心+共面性の2述語）。K1936 出版表と全18値一致
- path: research/experiments/33m-capacity-curve-20261211/scripts/capsearch2.js
  role: code
  note: 容量探索器（プロファイル全列挙×高さ割当完全探索・D4列対称性排除・P1..P4/S3刈り）。バグ3件の発見・修正履歴付き
- path: research/experiments/33m-capacity-curve-20261211/scripts/capsearch.js
  role: code
  note: v1 参照実装（D4なし）。UNSAT 4レベルの独立交差確認に使用
- path: research/experiments/33m-capacity-curve-20261211/scripts/verify_witness.js
  role: code
  note: 証人検証器（全 C(N,4) 組×2述語）
- path: research/experiments/33m-capacity-curve-20261211/scripts/bb_points.js
  role: code
  note: 点単位分岐限定法（独立第3手法・m=1..4 で一致）
- path: research/experiments/33m-capacity-curve-20261211/output/capacity_curve.json
  role: data
  note: 機械可読な全結果（m=1..19・各値の上限/下限の出所・閉形式・緊性）
- path: research/experiments/33m-capacity-curve-20261211/output/search_log.json
  role: data
  note: 全探索実行（timeout なし完走）・v1/有理数述語/bb_points 交差検証・探索器バグ履歴
- path: research/experiments/33m-capacity-curve-20261211/output/witnesses/
  role: data
  note: 19証人 w1_5..w19_27（全て両述語で違反0・witness_verification.log）
- path: research/experiments/33m-capacity-curve-20261211/README.md
  role: doc
  note: 主結果表・補題証明・較正・再現手順・証明と有限計算の区別・MANIFEST-sha256
scope: >-
  曲線4点ゲーム（q=4・共円または共線の4点禁止）の3D箱 B(3,3,m)={0,1,2}²×{0..m−1}
  における容量 capacity(3,3,m)（安全集合の最大サイズ）の全 m での確定。
  (1) ペア和予算補題（全称・紙証明・任意の (a,b,m) 箱）。
  (2) m=1..7 は完全列挙（UNSAT はキャリブレーション済み探索器+独立実装交差確認）。
  (3) m=8..19 は予算上限+検証済み証人（m=8..15 は予算タイト）。
  (4) 真の安定化長 m*(3,3)=15 の確定（K1942 の [6,20] を解決し ∀m≥20 を ∀m≥15 に強化）。
  11×11 空盤・verdicts には影響しない。
---

## 主結果

**capacity(3,3,m) = 27 ⟺ m ≥ 15**（真の安定化長 m\*(3,3) = 15）。

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15+ |
|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|-----|
| capacity | 5 | 8 | 10 | 13 | 15 | 16 | 18 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

閉形式: **m ≥ 8 で capacity(3,3,m) = min(27, m+12)**。m=1..7 は例外。

## 定理A（ペア和予算補題・全称・紙証明）

任意の (a,b) ≥ 2、m ≥ 1、q=4 曲線ゲームの安全集合 S ⊆ B(a,b,m)（列石数 k_i）に対し:

**Σᵢ C(kᵢ,2) ≤ 2m − 3**（m=1 では左辺=0）。

証明: 同一列内の石の順序なしペアに高さ和 z₁+z₂ を対応させる。
和が等しい2つの相異なるペア {z₁,z₂}, {z₃,z₄} について:
(i) 同一列内なら、ペアが石を1つ共有し和が等しい場合は同一ペアだから、
相異なる2ペアは4つの相異なる石を含み、同一縦直線上の4点（共線・禁止）。
(ii) 異なる列 c₁≠c₂ なら、2本の平行な縦線は常に共面（平行2直線は共面）で、
4点 A,B∈c₁, C,D∈c₂ は台形。|AC|² = d²+(z₃−z₁)²、|BD|² = d²+(z₄−z₂)²
（d² = 列間の水平距離）。z₁+z₂ = z₃+z₄ ⟹ z₄−z₂ = z₁−z₃ ⟹ |AC|=|BD|
で二等辺台形、ゆえに4点共円（禁止）。
よって写像 (列, ペア) → 和 は単射。和の値域は [0+1, (m−2)+(m−1)] = [1, 2m−3]
（m≥2）。 ∎

**系A1（飽和閾値の閉形式）**: 列数 ab・列容量3（4点縦共線のため q=4 では
列石数 ≤ 3 が常に成立）の箱で、列満杯 3ab 点の安全配置には 3ab 個の
相異なるペア和が必要なので **m_sat ≥ ceil((3ab+3)/2)**。
- (2,2): 8 — K1928 の容量12飽和 m≥8 と厳密一致
- (2,3): 11 — K1744 の min(m+7,18) 飽和点 m=11 と厳密一致
- (3,3): 15 — 本項目の m\* = 15 と厳密一致（下限は明示証人）

**系A2（(3,3,m) の上限の閉形式）**: minPairs(N) := min{ΣC(kᵢ,2) :
Σkᵢ=N, kᵢ≤3, 列数≤9} とすると capacity(3,3,m) ≤ max{N : minPairs(N) ≤ 2m−3}。
m ≥ 8 でこの値は **min(27, m+12)** に一致する（例: m=8 では N=21 が
minPairs=15 > 13 で予算不能、N=20 は minPairs=13 ≤ 13 で可能）。

## 定理B（m=1..7 の容量・有限完全列挙）

capacity(3,3,1..7) = 5, 8, 10, 13, 15, 16, 18。

- 上限: 列プロファイル（k₀..k₈, kᵢ≤3, Σ=N）全列挙 × 各プロファイル内の
  高さ割当の完全探索（capsearch2・全レベル timeout なし完走・探索ログ同梠）。
  N = capacity+1（と m=6 の N=18、m=7 の N=20）が UNSAT。
- 下限: 検証済み証人 w1_5..w7_18。
- 交差検証: capsearch v1（独立実装）が m=4 N=14・m=5 N=16・m=6 N=18・
  m=7 N=20 の UNSAT を再現。有理数述語 quads での end-to-end 再実行が
  m=6 N=17・m=7 N=19・m=7 N=20 の UNSAT を再現（ノード数完全一致）。
  bb_points（点単位 B&B 第3手法）が m=1..4 の容量 5,8,10,13 で一致。
  K1922 出版値 (3,3,4)=13 に一致。
- 探索器の健全性: 較正（m=1..5 で3実装+出版値の一致）に加え、独立検証済み
  証人の DFS リプレイ計装による刈り検査を実施。発見・修正済みバグ3件
  （P3 undo のゼロクリア=過小制約、同列複数 undo の順方向復元=過剰制約、
  m=1 の 2m−3=−1）は search_log.json に文書化。

## 定理C（m=8..19 の容量・予算タイト）

capacity(3,3,8..19) = 20,21,22,23,24,25,26,27,27,27,27,27。

- 上限: 系A2（紙証明）。m=15..19 は加えてプロファイル最大 9×3=27
  （4点縦共線）。
- 下限: 検証済み証人 w8_20..w19_27（全 C(N,4) 組を Ptolemy 等号・
  有理数外心の独立2述語で完全検査し違反0）。
- **予算タイト性**: m=8..15 の最適証人は 2m−3 個のペア和値をちょうど
  すべて1回ずつ使用する（budget-perfect）。ペア和予算は m≥8 で
  容量の本質的な障害として完全に特徴付けられる。
- m=1..7 では予算上界（9,10,11,14,16,18,19）は達成されない
  （実際は 5,8,10,13,15,16,18）。ギャップは完全列挙で閉じた。

## 表記の明示的解消（K1942・K1939 との整合）

- **容量 s_cap(3,3,m)**: 安全集合の最大サイズ。本項目の主対象。
  K1942 の定理「s(3,3,m)=27」の s はこちら。
- **最小極大値 s_min(3,3,m)**: 極大安全集合の最小サイズ。
  K1939/K1942 の「実測 s(3,3,2..5)=6,7,8,9」はこちら。
- 両者は別物: s_cap(3,3,2..5) = 8,10,13,15 ≠ 6,7,8,9 = s_min。
  m ≥ 15 では s_cap = 27（本項目）だが s_min は別問題のまま。

## 未解決・次課題

- s_min(3,3,m)（最小極大値）の m≥6 の値と安定化: K1942 の予算定理
  （m≥663 で全極大=列満杯）と組み合わせると s_min の安定化長は
  [15, 663] に押し込められた。s_min(3,3,m)=27 の成立範囲は未解決。
- K1942 の未解決②「m∈[15,662] で極大≠列満杯の配置が存在するか」は
  未解決のまま（容量の確定とは独立な構造問題）。
- 一般 (a,b) 箱での予算タイト性: (2,2)・(2,3)・(3,3) で飽和閾値=
  達成閾値が厳密一致だった。**K2151 で解決**: (2,4),(2,5),(2,6),(3,4),(4,4)
  でもタイト（検証済み証人）だが **ab ≡ 3 (mod 4) ではパリティ障害により偽**
  （m_sat ≥ (3ab+5)/2・最小例 (3,5) で m_sat=25）。(2,7) の m=23 は未解決。
- m=8..15 の budget-perfect 証人の構造（どのペア和値をどの列に割り当てる
  かの組合せ構造）は未分類。一般構成があれば予算タイト性の達成側が
  (a,b) 一般に全称化できる可能性。

## 証明と有限計算の区別

- 定理A・系A1・系A2・m≥8 の上限: 紙証明（全称）。
- 定理B の上限: 有限完全列挙（機械・探索器の較正と交差検証付き）。
- 定理B/C の下限: 明示証人の有限全検査（2述語・違反0）。
- 探索の失敗は主張に使わない（本項目の探索は全て完走・UNSAT は
  完全列挙に基づく）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・
  scheduled task 実行でパソコン到達不可）。
