---
id: K2653
title: "定理（(★)・(P3) の k=4/k=5 全称化・機械証明）: すべての k=4/k=5 クラス（m = p⁴u / p⁵u）で W/2 は rung 高さでない（(★)）かつ pos ≤ 2（(P3)・緊密）・C4/C5 認証済み W/D 地図（22/40 W-piece）上の系・pos 完全セル地図つき・K2647 の k=3 結果の k=4/k=5 拡張"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- machine-proof
- eps1
aliases:
- THEOREM (universal (star)/(P3) for k=4 and k=5, machine proof, 0440z): for every k=4 class (m = p^4*u) and every k=5 class (m = p^5*u) — equivalently every rational t = A/B > 1 — (star) W/2 is never a rung height: W(t) != 2*|H_i(t)| for all rung indices i (i = 0..4 resp. 0..5, T4a/T5a heights of K2649/K2651); (P3) pos = #{i : 2*|H_i(t)| < W(t)} <= 2, TIGHT (pos = 2 attained on 16 of 22 k=4 W-pieces and 28 of 40 k=5 W-pieces). The k=3 bound 2 (K2647) is invariant in k for k <= 5. Proof: on each W-piece (maximal run of map pieces sharing one W-claim w; k=4: 22 pieces from the 31-piece C4 map, k=5: 40 from the 52-piece C5 map) with valid region (Lambda_left, Lambda_right) between adjacent 'w'-boundary roots, the atoms w - 2*H_i and w + 2*H_i (10 resp. 12 per piece, 220 resp. 480 total) are root-isolated with the kit machinery (Sturm zones, shared-root merge, OVERLAPS coverage audit empty); (star) every rational root of every atom is enumerated exactly (internal rational-root splitting) and NONE lies in a valid region; (P3) pos is constant on the cells cut by the exact breakpoint list (left/right W-boundary zones + interior coincidence zones + rational 1 / Cauchy bound Bt at the outer ends), one exact representative per cell (midpoint, or Sturm bisection between the two chains when zones overlap the boundary-zone sliver), pos evaluated exactly in scaled integers; maxpos = 2 on all cells of both k. Spot brute verification (no claim map, full 5-subset enumeration): k=4 842 points, k=5 1002 points (Farey B<=24 + 120 random + targeted at 1e-6/7/8 off every 'w'-boundary and coincidence zone): 0 violations, maxpos_seen = 2. Reports byte-identical over 2 fresh runs
- COROLLARY (P0 for k=4/k=5, same machine, appendix A.2): 2*|H_0(t)| > W(t) for every REAL t of the valid line (rationality not needed): no cell pos set contains rung 0 and no CC4/CC5 attribution has i = 0, so the i=0 atoms w - 2*H_0 and w + 2*H_0 have NO real root in any valid region; rung 0 never reaches W/2. Consistent with k=3 (K2647/K2648 maps + CC3 with i=2 only). Finite-support observation (not claimed universal): |H_0| is the pointwise maximum of the rung heights at 600 random rational samples
- POS2 PAIR CENSUS (appendix A.3): the rung pairs attaining pos = 2 are k=3: {1,2},{1,3},{2,3} (K2648); k=4: {1,3},{1,4},{2,3},{3,4}; k=5: {1,3},{1,4},{2,3},{2,5},{3,4},{4,5}; {1,3} and {2,3} occur at all of k=3/4/5; no pair contains 0 (P0)
- POS CELL MAPS (complete, cell-exact, machine readable in the kit reports): k=4 per-W-piece collapsed sequences 0:[2] 1:[2,1,2] 2-4:[2] 5:[2,1,0] 6:[0,1] 7-11:[1] 12:[1,2] 13:[2] 14:[2,1] 15:[1,2] 16-20:[2] 21:[2,1,0] (33 representatives); k=5: 0:[2] 1:[2,1] 2-4:[1] 5:[0,1,2] 6-9:[2] 10:[2,1] 11:[1,0] 12:[0,1,2] 13-17:[2] 18:[2,1] 19-26:[1] 27:[0,1,2] 28:[2] 29:[2,1] 30:[1,2] 31:[2] 32:[2,1] 33:[1,2] 34-37:[2] 38:[2,1] 39:[1,0] (59 representatives); unlike the k=3 map of K2648 (piece mid-samples) these are cell-exact: every cell between consecutive breakpoints has its own certified representative
relations:
- type: depends_on
  target: K2650
  note: C4 機械証明の認証済み W/D 地図（31 ピース・walk-state）を入力として使用（22 W-piece に集約）。walk state が崩れれば本項目も要再証明
- type: depends_on
  target: K2652
  note: C5 機械証明の認証済み W/D 地図（52 ピース）を入力として使用（40 W-piece に集約）
- type: related
  target: K2647
  note: k=3 での (★)・(P3) 全称化の k=4/k=5 拡張。k=3 の上界 pos ≤ 2 が k ≤ 5 で不変
- type: related
  target: K2643
  note: k ≤ 2 での全称証明（S10f・S10g）からの系譜。これで (★)・(P3) は k ≤ 5 で全称
- type: related
  target: K2654
  note: 同一機械で決定した実一致点センサス CC4/CC5。(★) の有理性除外が鋭敏であること（無理点では一致が起きる）を示す
artifacts:
- path: research/experiments/star45-proof-0440z-20261219/scripts/star45.py
  role: proof
  note: 本体（W-piece 構築・原子根分離・(★) 有理根検査・pos セル代表点・スポット brute 検査・決定的）
- path: research/experiments/star45-proof-0440z-20261219/outputs/star4-report.json
  role: evidence
  note: k=4 機械可読報告（pos 地図・代表点・スポット統計 842/842/842・maxpos 2）
- path: research/experiments/star45-proof-0440z-20261219/outputs/star5-report.json
  role: evidence
  note: k=5 機械可読報告（pos 地図・代表点・スポット統計 1002/1002/1002・maxpos 2）
- path: research/experiments/star45-proof-0440z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・結果表
- path: research/experiments/star45-proof-0440z-20261219/scripts/posstruct.py
  role: proof
  note: 構造追補（(P0) のセル/帰属認証・pos ペア census・|H₀| pointwise max サンプル）・決定的
- path: research/experiments/star45-proof-0440z-20261219/outputs/posstruct-report.json
  role: evidence
  note: (P0) 認証・pos2 ペア census・H0 サンプル統計の機械可読形
- path: research/experiments/star45-proof-0440z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全ファイル sha256（入力 walk state・core・poly は c4/c5 キットと一致）
---

## 命題

**定理（(★)・(P3) の k=4/k=5 全称化・機械証明）**: すべての
k=4 クラス（m = p⁴u）・k=5 クラス（m = p⁵u）に対し
（同値にすべての有理 t = A/B > 1）:

1. **(★)**: W/2 は rung 高さでない（W(t) ≠ 2|H_i(t)|・
   k=4 は i = 0..4・k=5 は i = 0..5）。
2. **(P3)**: pos = #{i : 2|H_i| < W} ≤ 2（緊密: k=4 は 22
   W-piece 中 16・k=5 は 40 中 28 で pos = 2 を達成）。

k=3 で確定した上界 2（K2647）が k=4・k=5 でも破れない。
(★)・(P3) は k ≤ 5 の全クラスで全称成立。

**系 (P0)₄/₅**: 2|H₀(t)| > W(t) が有効直線上のすべての
「実」点 t で成立（有理性不要）。全セルの pos 集合が 0 を含まず
（付録 A.2・i=0 の原子は有効領域に実根なし）、CC4/CC5 の帰属に
i=0 がないことによる。

## 対象範囲

すべての k=4/k=5 クラス（p・u 上限なし）。有限実験ではなく、
認証済み C4/C5 W/D 地図（K2650/K2652）の上での論証的帰結
（全原子の厳密根分離 + 有理根の完全列挙 + セル完全分解）。

## 現在の根拠

- W-piece 集約: 'w' 境界のみが W 地図を変える。k=4: 31 ピース
  → 22 W-piece、k=5: 52 → 40。有効領域は隣接 'w' 境界根の間。
- 原子 w ± 2H_i をキット機械で根分離（OVERLAPS 監査空）。
  (★): 有効領域内の原子有理根は 0 個（完全列挙）。
- (P3): ブレークポイント（両端 + 内部一致 zone）でセル分解し、
  各セルに厳密代表点（重なり sliver では Sturm 二分）を 1 個、
  pos を整数評価。全セル pos ≤ 2。
- スポット brute（claim map 不使用・5 点部分集合全列挙）:
  k=4 842 点・k=5 1002 点（Farey + ランダム + 境界/一致 zone の
  ±10⁻⁶/⁻⁷/⁻⁸ 的定点）で map/star/pos 全一致・違反 0。
- 決定性: レポート JSON は fresh 2 回で byte 一致。

## 限界

- 認証済み walk state（K2650/K2652）に条件づく（C4/C5 と同一の
  エピステミック構造）。
- 実数全体では (★) は偽: CC4/CC5（K2654）の一致点が反例。
  (★) の本質は有理点での非一致。
- k ≥ 6・PQ 族は未着手。Lean 形式化未実施。check.py/build.py
  未実施（repo checkout なし・慣例開示）。verdicts 不消費。
  11×11 空盤 UNKNOWN 不変。
