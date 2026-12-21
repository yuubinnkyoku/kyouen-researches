---
id: K1743
title: 3D箱の共円4点容量 K_circ: 小箱・(2,2,m)・(2,3,m) (m=3..11、m≥11は全称18)・(3,3,m) m=2..6・(2,4,4)・(2,4,5)・(3,4,4) は厳密、(3,3,6)=16 で共面との確定分離は +7、(2,3,m) 列は閉形式 min(m+7,18) に昇格 (K1755=第1証明、K1756=独立第2証明)
kind: proposition
status: computed
topics: [circle-4, 3d-box, capacity, lower-bound, partition-bound]
aliases: [circle-4 3d box capacity, K_circ table, circle vs coplanar separation]
relations:
- type: depends_on
  target: K1742
  note: circle-4の幾何判定（quad_geometry）とスライス上界の理論的基礎。二値箱(2,2,2)では命題Cにより共面版と一致
- type: related
  target: K1681
  note: 同じ箱の共面4点容量（(3,3,4)=8, (3,3,5)=9, (3,3,6)=9, (3,4,4)=9）。本項目の対照列
- type: related
  target: K1682
  note: (4,4,4) の共面容量10。K_circ≥17 で分離≥+7
- type: related
  target: K1685
  note: (5,5,5) の共面容量13。K_circ≥23 で分離≥+10
- type: related
  target: K0529
  note: (3,3,m) の共面容量列 3,6,8,8,9,9。共円版の対照
- type: related
  target: K0530
  note: 2×k×m の共面容量・Grundy分類。(2,2,m)・(2,3,m) 共円列の対照課題
- type: related
  target: K1744
  note: (2,2,m) 共円列の閉形式 12 (m≥8)。(2,3,m) 列は m=5..8 で m+7 が成り立ち、(2,2,m) とは違い飽和は m≥11 予想
- type: related
  target: K1755
  note: (2,3,m) 列の閉形式 min(m+7,18) (m≥5) の第1証明 (行対和予算定理・B(2,b,c)スプリット分類定理、並走系統・第4ラウンド後半)
- type: related
  target: K1756
  note: 同じ閉形式の独立第2証明 (スライス・ペアリング法・横断2+2補題、第5ラウンド本レーン)。m=9,10 の有限完全排除で予算上界のタイト性を独立確認
- type: related
  target: K1654
  note: 3×m の完全極大列挙ヒストグラム。本実験のスライス上界入力 K_2D(3,m) がその最大値と一致（較正）。行キャップ（note_cap）が K_2D(3,m)≤9 の全称上界の根拠
- type: related
  target: K0504
  note: 変種対照表の「3次元・共円または共線（4点版）」行の最初の数値
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/README.md
  role: proof-note
  note: K_circ表、(2,2,m)・(2,3,m)・(3,3,m)列、平面K_2Dの系、手法と検証スタックの説明
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_catalog.js
  role: code
  note: 箱の禁止4点組カタログ（円・直線別、幾何全数判定）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_capacity_bb3.js
  role: code
  note: 完全B&B（基本+スライス上界+検証済みシード下界）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/greedy_seed.js
  role: code
  note: 大箱witnessの貪欲構成（順序ランダム化・決定論PRNG）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/verify_independent.py
  role: verifier
  note: V1-V9: カタログPython独立実装全比較、容量総当たり、独立B&B、witnessのcatalog-free安全検査
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/witness_check.py
  role: verifier
  note: 汎用catalog-free witness安全検査（Fraction厳密、全C(w,4)組、負の対照済み）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/witness_check_round4.json
  role: data
  note: 第4ラウンドの新witness 6件のcatalog-free検査（全PASS）+負の対照
- path: research/experiments/dimensional-circle-kyouen-20261206/output/kbox_table.json
  role: data
  note: サブ箱容量表（sorted dims → K_circ、19エントリ）。分割上界の入力
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_2_3_7.json
  role: data
  note: K_circ(2,3,7)=14 のシードなし完全B&B結果（bb3、nodes 26,660,980、第2実装A/B一致）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_3_3_2.json
  role: data
  note: K_circ(3,3,2)=8（軸置換で(2,3,3)と同型、独立計算一致、nodes 4,656）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_2_4_4.json
  role: data
  note: K_circ(2,4,4)=12（bb3、nodes 508,538）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap3_3_3_5.json
  role: data
  note: K_circ(3,3,5)=15 のシード付き完全B&B結果（nodes 15,295,571、V9検証済みwitness）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/solve_23m_pairing.js
  role: code
  note: 第5ラウンド: スライス・ペアリング完全解法（横断2+2補題＋平面k-集合の行キャップ完全列挙＋pair-pair制約照合）。陰性対照 (2,3,8)・陽性対照 (2,3,11) で較正
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_capacity_bb4.js
  role: code
  note: 第5ラウンド: 喪失したbb4（ブロック分割上界）の再実装。(2,2,3)=6 で較正
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_9_17.json
  role: proof-data
  note: K_circ(2,3,9)≤16 の証明データ（17構成不能: 平面9点集合7672個・8点集合67716個の全ペアリング、pair_checks 1,748,100,475）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_10_18.json
  role: proof-data
  note: K_circ(2,3,10)≤17 の証明データ（18構成不能: 平面9点集合40,464個の全ペアリング、pair_checks 4,492,469,322）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_9_18.json
  role: proof-data
  note: K_circ(2,3,9)≤16 の補助証明データ（18構成不能: pair_checks 2,540,846,809。17排除と併用）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pair_2_3_11_18.json
  role: proof-data
  note: 陽性対照（18点witnessをペアリング法が再発見。m≥11全称18の下界の実体）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/pairwitness_2_3_11.json
  role: data
  note: (2,3,11) の18点witness（ペアリング法発見。並走round4bのgreedy_2_3_11.jsonと独立で2系統目）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/greedy_2_3_11.json
  role: data
  note: (2,3,11) の18点witness（並走round4b出版。m≥11全称下界の実体。本レーンround5でcatalog-free再検証PASS）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/seed_3_3_8.json
  role: data
  note: (3,3,8) の19点witness（下界≥19。catalog-free検証PASS）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_3_9.json
  role: data
  note: (2,3,9) の禁止4点組カタログ（決定的生成。ペアリング法・bb3の入力）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_3_10.json
  role: data
  note: (2,3,10) の禁止4点組カタログ（決定的生成）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_3_11.json
  role: data
  note: (2,3,11) の禁止4点組カタログ（決定的生成）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_3_3_7.json
  role: data
  note: (3,3,7) の禁止4点組カタログ（決定的生成。bb4実行の入力）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_3_3_8.json
  role: data
  note: (3,3,8) の禁止4点組カタログ（決定的生成）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d_table_ext.json
  role: data
  note: k2d_table.json + 証明済みK_2D(3,9..12)=9 の拡張版（bb3入力。根拠はK_2D(3,m)=min(m+2,9)全称系）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/witness_check_round5.json
  role: verifier
  note: 自witness 2件 + 並走round4b出版witness 7件のcatalog-free検査（全PASS）+ 陰性対照2件（円・線quadを正しく検出）
- path: research/log/2026-12-06-dimensional-circle-kyouen-round4.md
  role: log
  note: 新規性確認・実施内容・環境リセットとスクリプト喪失の記録・限界
- path: research/log/2026-12-06-dimensional-circle-kyouen-round5.md
  role: log
  note: 第5ラウンド: (2,3,m)閉形式確定・ペアリング法・bb4再実装・並走round4bとの重複回避と相互検証の記録
scope: >-
  共円4点ゲーム（禁止=4相異点が同一円周上 or 同一直線上）の3D箱
  B(a,b,c)={0..a-1}×{0..b-1}×{0..c-1} の最大安全石数 K_circ(a,b,c)。
  (2,2,2),(2,2,3),(2,3,3),(2,3,4),(2,3,5),(2,3,6),(2,3,7),(2,3,8),
  (2,3,9),(2,3,10),(2,3,11),(3,3,2),(3,3,3),(3,3,4),(3,3,5),(3,3,6),
  (2,4,4),(3,4,4) と (2,2,m) m=2..8 は完全探索で厳密
  ((2,3,9),(2,3,10) はペアリング法、(2,3,m) m≥11 は全称)。(4,4,4),(5,5,5) は検証済みwitnessによる
  下界のみ（厳密化は未完）。共面容量 K_copl との分離の測定が主目的。
---

## 命題（計算結果）

共円4点ゲームの3D箱容量 K_circ について（K_copl は共面4点版の既知値）:

| 箱 | K_circ | 根拠 | K_copl | 分離 |
|---|---|---|---|---|
| (2,2,2) | 5 | 厳密 | 5 [K0526] | 0（命題Cにより一致が必然） |
| (2,2,3) | 6 | 厳密 | — | — |
| (2,3,3) | 8 | 厳密 | — | — |
| (2,3,4) | 10 | 厳密 | — | — |
| (2,3,5) | 12 | 厳密 | — | — |
| (2,3,6) | 13 | 厳密 | — | — |
| (2,3,7) | **14** | 厳密（シードなしB&B + 逆順第2実装A/B） | — | — |
| (2,3,8) | **15** | 厳密（シード付きB&B。実行記録はログ、アーティファクトは次ラウンド再生成） | — | — |
| (2,3,9) | **16** | 厳密（第5ラウンド: ペアリング法で17・18を完全排除 + greedy 16点witness） | — | — |
| (2,3,10) | **17** | 厳密（第5ラウンド: ペアリング法で18を完全排除 + greedy 17点witness） | — | — |
| (2,3,11) | **18** | 厳密（=スライス上界18。18点witnessは2系統。m≥11は全称18、K1755/K1756） | — | — |
| (3,3,2) | **8** | 厳密（軸置換で(2,3,3)と同型・独立計算一致） | — | — |
| (2,4,4) | **12** | 厳密 | — | — |
| (2,4,5) | **14** | 厳密（並走round4b: bb3 nodes 5,035,212。witnessは本レーンround5でcatalog-free再検証） | — | — |
| (3,3,3) | **10** | 厳密 | 8 [K0529] | **+2** |
| (3,3,4) | **13** | 厳密 | 8 [K1681] | **+5** |
| (3,3,5) | **15** | 厳密（シード付きB&B） | 9 [K1681] | **+6** |
| (3,3,6) | **16** | 厳密（シード付きB&B。実行記録はログ、アーティファクトは次ラウンド再生成） | 9 [K1681] | **+7** |
| (3,4,4) | **15** | 厳密（シード付きB&B。実行記録はログ、アーティファクトは次ラウンド再生成） | 9 [K1681] | **+6** |
| (4,4,4) | ≥17 | witness | 10 [K1682] | ≥+7 |
| (5,5,5) | ≥23 | witness | 13 [K1685] | ≥+10 |

(2,2,m) 列（厳密）: m=2..8 に対し 5, 6, 8, 9, 10, 11, 12（m≥8 で 12、全称証明 K1744）。

(2,3,m) 列（厳密・閉形式確定）: m=3..11 に対し 8, 10, 12, 13, 14, 15,
**16, 17, 18**、**m ≥ 11 は全称 18**。第5ラウンドで m=9,10 をスライス・
ペアリング法（横断2+2補題 + 3×m 平面safe集合の行キャップ完全列挙 +
pair-pair照合、B&Bと独立な証明系統）で厳密確定し、(2,3,11) の18点witness
（2系統、catalog-free検証済み）+ 全称スライス上界18で m≥11 を全称確定。
**K_circ(2,3,m) = min(m+7, 18) ∀m≥5** が閉形式として確定（K1755 行対和予算定理=第1証明、K1756 スライス・ペアリング法=独立第2証明）。
第4ラウンドの「m=11 で 18 に達して飽和」予想が完全に確定した。

(3,3,m) 列（厳密）: m=2..6 に対し 8, 10, 13, 15, **16**。増分 +2, +3, +2, +1。
共面版 3,6,8,8,9 [K0529] との分離は m=6 で **+7**（確定分離の最大）。
(3,3,7) は greedy 18点 witness で下界 ≥18、分割上界 21（z[6,1]: 16+5。第4ラウンドの「20」は 15+5=20 が6層分しか被覆しない算術ミスと第5ラウンドで特定・訂正）。(3,3,8) は第5ラウンドの greedy 19点 witness で下界 ≥19、静的上界 24（z[6,2]: 16+8、x[2,1]: 15+9。当初の「上界 21 (z[6,1])」は 7 層分しか被覆しない算術ミスで第5ラウンド後半に訂正）。

**平面系（第4ラウンドの厳密化、既存結果からの系）**:
K_2D(3,m) = min(m+2, 9) (∀m≥1)。上界 9 は行キャップ（横線上の4石は共線違反、
横でない直線は3行盤と高々3点で交わる → 各行高々3石。K1654 の note_cap に
明示済み）で全称、下界は m=7 の9石 witness の埋め込みで m≥7 に全称。
m=1..10 は K1654 の完全列挙の最大値 3,4,5,6,7,8,9,9,9,9 と一致。
帰結として (2,3,m) のスライス上界 18 (m≥7) は全称として厳密に成立。

## 手法

coplanar-safe ⟹ circle-safe（円・直線は平面に載る）ので常に K_circ ≥ K_copl。

- `box_catalog.js`: 箱の全4点組を幾何判定して禁止組カタログを作る。
- `box_capacity_bb3.js`: 完全B&B（基本上界 + スライス上界 + シード下界）。
- **ブロック分割上界**（第4ラウンドに開発、スライス上界の一般化）: 任意の軸の
  composition で箱をサブ箱に分けると各サブ箱の禁止組は全体の禁止組でもあるので
  |S∩ブロック| ≤ K_circ(サブ箱)、静的上界 = Σ K(サブ箱) の最小。これを実装した
  bb4 で (3,3,6),(3,4,4),(2,3,8) を厳密化した（例: (3,3,6) では z 分割
  [5,1] が 15+5=20 でスライス上界 24 を改善）。増分カウンタ実装で
  (2,3,6) は nodes 2,906,864→600,953（4.8倍）。**bb4 スクリプトは
  セッション末の環境リセットで喪失**（実行記録はログに保存、次ラウンドで
  再実装・再検証予定。静的分割上界の数値自体は確定サブ箱容量の算術で
  再現可能）。
- 大箱の下界は `greedy_seed.js`（貪欲 + 決定論PRNG）の witness。
  (3,4,4) では greedy が 15 点を見つけ、そのまま最適値になった。

## 根拠と限界

- 厳密値はすべて完全B&B（有限完全列挙、complete: true）による。
  カタログは Python 独立実装（明示外心・Fraction）と全比較（V4）、
  容量は総当たり（V6）と独立B&B（V7）で一致。
- (2,3,7)=14 は2実装A/Bで一致: bb3（スライス上界、nodes 26,660,980）と
  逆順処理の第2実装（nodes 16,468,175、witness は別の14点解）。
  逆順第2実装のスクリプトはリセットで喪失、結果記録はログ。
- (3,3,6)=16 はシード（=旧witness 16点、V8検証済み）始動の完全探索
  （nodes 154,763,370、wall 248s、bb4）。(3,4,4)=15 は greedy 15点
  シード始動（nodes 20,849,583、wall 14s）。(2,3,8)=15 は greedy 15点
  シード始動（nodes 51,769,044、wall 221s）。bb4 の実行記録（nodes・wall・
  complete:true）はログに保存済みだが、スクリプト喪失後の再生成アーティ
  ファクトは bb3 による再計算で次ラウンドに補完する。
- 第4ラウンドの新witness 6件（(2,3,7) 2種、(2,3,8)、(3,4,4)、(3,3,7)、
  (3,3,6) 旧seed）は `witness_check.py`（カタログ不使用、Python/Fraction、
  全 C(w,4) 組）で安全確認（witness_check_round4.json、全PASS）。
  負の対照（既知の円quad・7点線）も検出を確認。
- (3,3,2)=8 は (2,3,3)=8 の軸置換同型箱の独立計算で一致（軸置換不変性の
  実機較正、nodes 4,656）。(2,4,4)=12 は bb3 シードなし（nodes 508,538）。
  環境リセット前後で nodes まで完全一致（決定論性の再確認）。
- (2,2,m) の 12 (m≥8) は全称証明 (K1744)。(2,3,m) の m+7 は m=5..8 の
  有限確認であり、m≥9 の閉形式としては主張しない（予想として記録）。
- 大箱 (4,4,4),(5,5,5) は witness 下界のみ（「≥」で主張）。(4,4,4) の
  静的分割上界は 22（x[3,1]: 15+7）で、厳密化には 16..22 の反証が必要。
- 環境リセットが本セッションで2回発生。2回目で bb4/bb5 スクリプト・
  拡張検証器・実行中ジョブが喪失。GitHub 上の全成果物と実行記録から
  カタログ・シード・容量を再生成（カタログ quad 数・greedy witness・
  bb3 nodes が完全一致）。check.py/build.py は sandbox に repo が
  なく未実行（慣例開示）。

## 事後進展（2026-12-06 第4ラウンド）

- **K_circ(3,3,6) = 16 が厳密確定**（分離 +7 は確定分離最大）。
- **K_circ(3,4,4) = 15 が厳密確定**（分離 +6）。greedy 15点が最適。
- **(2,3,m) 列 m=7,8 = 14, 15 が厳密確定**。m=5..8 で m+7 が成立し、
  スライス上界 18 (m≥7) との組で「m=11 で 18 に飽和」予想を提示。
- **(3,3,2)=8, (2,4,4)=12 を確定**し、kbox_table.json として整備。
- **ブロック分割上界を開発**: スライス上界の一般化。(3,3,6) の静的上界
  24→20、(3,4,4) 21→19、(3,3,4) 21→15。大箱厳密化の主 bottleneck
  だった上界の弱さを解消（スクリプトはリセットで喪失、次ラウンド再実装）。
- **平面系の系 K_2D(3,m)=min(m+2,9) を厳密化**（行キャップ + 埋め込み、
  K1654 の完全列挙と較正）。(2,3,m) の上界 18 の全称性がこれで確定。
- 残る大箱 (4,4,4),(5,5,5) の厳密化は未完（次課題）。必要なサブ箱容量
  (2,4,4)=12 は本ラウンドで確定済み。(3,3,7) は greedy 18点 witness で
  下界 ≥18、分割上界 20（完全探索は次課題）。

## 事後進展（2026-12-06 第5ラウンド）

- **(2,3,m) 列が閉形式 min(m+7,18) ∀m≥5 に昇格**（K1755 行対和予算定理=第1証明、K1756 スライス・ペアリング法=独立第2証明、2系統の独立証明で二重確定）。
  m=9 は 16（17・18をペアリング法で完全排除）、m=10 は 17（18を完全排除）、
  m≥11 は全称 18（スライス上界 + (2,3,11) の18点witness埋め込み）。
- **スライス・ペアリング法を開発**（B&Bと独立な完全証明系統）:
  横断2+2構造補題（(2,b,c)箱のスライス横断禁止組は2+2共円のみ、
  証明+カタログ機械検証）+ 3×m平面safe集合の行キャップ完全列挙 +
  pair-pair制約照合。陰性対照 (2,3,8)、陽性対照 (2,3,11)（18点witness
  を再発見）で較正済み。
- **bb4（ブロック分割上界）を再実装**（box_capacity_bb4.js、
  (2,2,3)=6で較正）。(3,3,7) の静的分割上界を 20→21 に訂正（z[6,1]）。
- **(3,3,8) 下界 ≥19、静的上界 24**（greedy 19点witness、catalog-free検証PASS。上界は z[6,2]: 16+8（x[2,1] と同値）。当初の 21 (z[6,1]) は 7 層被覆のみで 8 層箱に無効、第5ラウンド後半に訂正）。
  **(2,4,5)=14 は並走round4bが厳密確定**（cap_2_4_5.json、bb3 nodes
  5,035,212。本レーンがwitnessをcatalog-free再検証しPASS）。
  (2,4,6) 下界 ≥16（並走round4b witness、同再検証PASS）。本レーンの
  (2,4,5)/(2,4,6) 重複実行・witnessは出版取りやめ。(3,3,7) のbb4実行は次課題。
- **quad_geometry.js の潜在的偽陽性を特定・開示**: quadForbidden は
  「最初の3点が共線で第4点が線外」を「禁止」と誤判定する
  （rankRows が rows[0], rows[1] のみ検査）。既存の全用途では発火しない
  （box_catalog.js は非共線3点組のみで呼ぶ、{0,1}^d に3点共線なし）ため
  出版済み結果への影響はない。ペアリング法は2次元専用 det4=0 判定で回避。
- a(6)=15 は K1748 で確定済み（本項目の旧記述 a(6)∈[12,27] は解決済み）。

## 事後進展（2026-12-06 第5ラウンド後半）

- **3D 全3軸対和互いに素補題（→ K1759）**: 任意の軸平行箱の安全集合は
  各軸 o の o 平行線内ペア和集合が全 o 行で互いに素かつ [1, 2L_o−3] 収納
  （K1755 行対和予算の全箱・全軸一般化。全称証明 + 機械検証 50,148 組
  両方向 0 違反）。a=2 の x 軸場合は K1755 の系「完全占有セル高々1個」と一致。
- **bb6/bb7（チェックポイント/レジューム付き完全 B&B）を実装・校正**
  （全3軸対和予算枝刈り。既知厳密値 4 箱全一致、(2,4,5) は bb3 比
  nodes 1/31、レジューム忠実性確認。→ K1759・V13）。
- **(2,5,7)=19 の独立検証と (3,3,7) の確定探索を bb7 で実行中**
  （いずれもチェックポイント付き。完了時に値を反映。この時点では
  (3,3,7) ∈ {18,19,20,21} のまま）。
