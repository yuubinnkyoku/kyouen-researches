---
id: K1743
title: 3D箱の共円4点容量 K_circ: 小箱9種と(2,2,m)・(2,3,m)列は厳密、大箱4種は検証済みwitness下界、共面容量との分離
kind: proposition
status: computed
topics: [circle-4, 3d-box, capacity, lower-bound]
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
  note: (2,2,m) 共円列の閉形式 m+4 (m≥4)。(2,3,m) 列は増分 +2,+2,+1 でこの線形則が崩れる最初の列
- type: related
  target: K1654
  note: 3×m 平面の完全極大列挙。本実験のスライス上界入力 K_2D(3,m) がその最大値と一致（較正）
- type: related
  target: K0504
  note: 変種対照表の「3次元・共円または共線（4点版）」行の最初の数値
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/README.md
  role: proof-note
  note: K_circ表、(2,2,m)列、平面K_2D表、手法と検証スタックの説明
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_catalog.js
  role: code
  note: 箱の禁止4点組カタログ（円・直線別、幾何全数判定）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/box_capacity_bb3.js
  role: code
  note: 完全B&B（基本+スライス上界+検証済みシード下界）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/greedy_seed.js
  role: code
  note: 大箱witnessの貪欲構成（順序ランダム化3000試行）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/verify_independent.py
  role: verifier
  note: V4-V8: カタログPython独立実装全比較、容量総当たり、独立B&B、大箱witnessのcatalog-free安全検査
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_3_3_3.json
  role: data
  note: (3,3,3) カタログ: 364円・0直線・468禁止組（幾何的に直線4点組は存在しない）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_3_3_3.json
  role: data
  note: K_circ(3,3,3)=10 の厳密計算
- path: research/experiments/dimensional-circle-kyouen-20261206/output/seed_5_5_5.json
  role: data
  note: (5,5,5) の23点witness（V8検証済み）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat3_3_3_5.json
  role: data
  note: (3,3,5) の完全カタログ（円1248・直線9・禁止組1981、slim版の全リスト版）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap3_3_3_5.json
  role: data
  note: K_circ(3,3,5)=15 のシード付き完全B&B結果（nodes 15,295,571、V9検証済みwitness）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_3_4.json
  role: data
  note: (2,3,4) カタログ（円232・直線6・禁止組294）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_2_3_4.json
  role: data
  note: K_circ(2,3,4)=10 の厳密計算（V5検証済みwitness）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_2_3_5.json
  role: data
  note: K_circ(2,3,5)=12 の厳密計算（V5検証済みwitness）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cap_2_3_6.json
  role: data
  note: K_circ(2,3,6)=13 の厳密計算（V5検証済みwitness）
- path: research/log/2026-12-06-dimensional-circle-kyouen.md
  role: log
  note: 新規性確認・実施内容・限界の記録
scope: >-
  共円4点ゲーム（禁止=4相異点が同一円周上 or 同一直線上）の3D箱
  B(a,b,c)={0..a-1}×{0..b-1}×{0..c-1} の最大安全石数 K_circ(a,b,c)。
  (2,2,2),(2,2,3),(2,3,3),(2,3,4),(2,3,5),(2,3,6),(3,3,3),(3,3,4),(3,3,5) と
  (2,2,m) m=2..8 は完全B&Bで厳密。(3,3,6),(3,4,4),(4,4,4),(5,5,5) は
  検証済みwitnessによる下界のみ（厳密化は未完）。
  共面容量 K_copl との分離の測定が主目的。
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
| (3,3,3) | **10** | 厳密 | 8 [K0529] | **+2** |
| (3,3,4) | **13** | 厳密 | 8 [K1681] | **+5** |
| (3,3,5) | **15** | 厳密（シード付きB&B） | 9 [K1681] | **+6** |
| (3,3,6) | ≥16 | witness | 9 [K1681] | ≥+7 |
| (3,4,4) | ≥14 | witness | 9 [K1681] | ≥+5 |
| (4,4,4) | ≥17 | witness | 10 [K1682] | ≥+7 |
| (5,5,5) | ≥23 | witness | 13 [K1685] | ≥+10 |

(2,2,m) 列（厳密）: m=2..8 に対し 5, 6, 8, 9, 10, 11, 12（m≥4 で m+4、m≤8 で確認）。

(2,3,m) 列（厳密）: m=3..6 に対し 8, 10, 12, 13。増分は +2, +2, +1 で、
m=6 で初めて折れる。(2,2,m) の線形則 m+4 とは違い、単純な閉形式は見えない。
m≥7 は未計算（次課題）。

補助値（スライス上界の入力、平面 K_2D）: 3×4=6, 3×5=7, 3×6=8, 4×5=9,
3×7=9, 3×8=9, 2×3=4, 2×4=5, 2×5=6, 2×6..2×8=6。3×m は K1654 の完全極大
列挙の最大値と一致する較正値。

## 手法

coplanar-safe ⟹ circle-safe（共面4点組は円または直線に載るとは限らないが、
逆は常に成り立つ: 円・直線は平面に載る）ので常に K_circ ≥ K_copl。

- `box_catalog.js`: 箱の全4点組を幾何判定（rank ≤ 1 なら共線、rank=2 かつ
  外心連立系 2c·u_i = |p_i|²−|p_1|² が可解なら共円）して禁止組カタログを作る。
- `box_capacity_bb3.js`: 完全B&B。上界は基本 + スライス上界（任意の軸平行
  スライスは平面格子の circle-4 safe 集合なので |S∩スライス| ≤ K_2D(寸法)、
  3方向の和の最小）。下界は検証済みシード。
- 大箱の下界は `greedy_seed.js`（貪欲 + 順序ランダム化3000試行）の witness。

## 根拠と限界

- 小箱5種と (2,2,m) 列は完全B&Bによる有限完全列挙で厳密。カタログは Python
  独立実装（明示外心・Fraction）と全比較（V4）、容量は総当たり（V6:
  (2,2,2),(2,2,3),(2,3,3)）と独立B&B（V7: (3,3,3)）で一致。
- 大箱4種の witness は catalog-free の Python/Fraction 幾何直接検査（V8）で
  全 C(w,4) 組が安全であることを独立検証済み（下界 16, 14, 17, 23 は厳密な
  下界）。上限側は未確定で、値は「≥」としてのみ主張する。
- (3,3,5)=15 は検証済みシード（14点、V8相当の安全検査をカタログ照合で実施）
  始動の完全B&Bで厳密（nodes 15,295,571、wall 242s）。15点 witness は
  V9（catalog-free 全 C(15,4)=1365 組直接検査）で安全を独立検証済み。
- (2,3,m) m=4,5,6 はシードなし完全B&Bで厳密（nodes 44,626 / 271,613 /
  2,906,864、いずれも complete: true）。witness は V5 と同一手法の
  catalog-free 直接検査で安全を独立検証済み。
- (2,2,m) の m+4 線形増加は m≤8 の有限確認であり、閉形式としては主張しない。
- 各層（2×2 正方形）はそれ自体が禁止円なので層あたり高々3石。線形増加は
  縦方向の円制約の緩さを示す。
- (3,3,3) のカタログは直線4点組を0個含む。{0,1,2}³ には4点共線が存在しない
  （K1742 命題Cの系と同様の整数論的理由）。

## 事後進展（2026-12-06 第3ラウンド）

- **K_circ(3,3,5) = 15 が厳密確定**（従来の witness 下界 ≥14 を更新）。
  シード付き完全B&B（seed 14点、nodes 15,295,571）と witness の V9 独立検証。
  共面容量 9 [K1681] に対する分離は **+6** に確定し、(3,3,4) の +5 を超えて
  3D箱での最大の確定分離となった。
- **(2,3,m) 列 m=4,5,6 = 10, 12, 13 が厳密確定**（m=3 の 8 と合わせて
  m=3..6 で 8, 10, 12, 13）。シードなし完全B&B、witness 独立検証済み。
  増分 +2, +2, +1 は (2,2,m) の線形則とは異なる形状。
- 実験ファイルの輸送バグを発見・修復した（push時に末尾改行なしファイルの
  最終1バイト `}` が欠落し、seed 5ファイルが無効JSONとして出版されていた。
  MANIFEST-sha256.txt との hash 照合で「GitHub版+`}`」が元ファイルと
  byte-exact 一致することを機械証明の上で修復コミット化。他の 60 JSON・
  scripts・README・knowledge item は無傷と確認済み）。
- 残る大箱 (3,3,6),(3,4,4),(4,4,4),(5,5,5) の厳密化は未完（次課題）。
  (3,3,5) が4分で完了したことから、(3,3,6)（禁止組 3207）も
  シード付きなら同程度の計算で厳密化できる見込み。
