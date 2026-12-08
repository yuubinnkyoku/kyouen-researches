---
id: K1869
title: cap プロファイル完全分類定理（全称）— 線形 cap T = 3b+m−2 における feasible 行プロファイルは b+2 ≤ m ≤ 3b でちょうど 2 つ（gen (m−b−2, 3b−m+2, 0, 0)・Sum2 使用 U−1 と full-cover (m−b−1, 3b−m, 1, 0)・Sum2 使用 U ちょうど）・m = 3b+1, 3b+2 で gen のみ（m=3b+2 は all-3s (2b,0,0,0)）・m ≥ 3b+3 で 0 個（線形分支の Sum2 による到達不能・K1755 分岐境界 m=3b+2 の独立導出）・b=1..12 全 192 セル独立 brute-force 検証 PASS
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, warm-start, column-bounds]
aliases: [cap profile 2-classification theorem, linear branch profile classification, full-cover unique 1-row structure, K1755 branch boundary sum2 derivation]
relations:
- type: depends_on
  target: K1759
  note: 行サイズ ≤ 3（プロファイル空間の定義に必要）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]（Sum2 予算 U = 2m−3 の根拠・分類の中核）
- type: depends_on
  target: K1755
  note: 行対和予算定理 K_circ(2,b,m) ≤ min(3b+m−2, 6b)。本定理はこの線形分支の feasibility 構造を完全に決定し、分岐境界 m = 3b+2（両分支が 6b で一致）を Sum2 予算のみから独立に導出
- type: extends
  target: K1868
  note: K1868 命題 4（b=7 m=10..17 + (2,6,10) の機械全列挙による 2 プロファイル観測）を全 (b,m) に代数証明で一般化。b=8 m=11..13（profile_scan_r28.json）も本定理の実例
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_cap_profile_thm.py
  role: code
  note: 定理の独立機械検証器（定理予測 vs 早期打ち切りなし quadruple loop 全列挙・b=1..12 × m=b+2..3b+4 の 192 セル集合一致比較）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_cap_profile_thm.json
  role: verifier
  note: 検証結果 (cells_checked=192・mismatches=0・verdict=PASS・全セルの列挙プロファイルと sum2 使用値を含む)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_scan_r28.json
  role: data
  note: b=8 ターゲットの実例列挙 (profile_scan27.py)。cap 3 セル (m=11,12,13) は定理どおりちょうど 2 プロファイル
- path: research/log/2026-12-08-dimcirc-round28-cap-profile-theorem.md
  role: log
  note: round28 での発見経緯（b=7/b=8 観測 → 代数的全称証明 → 独立検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round28 経過セクション + addendum（定理出版の記録）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における行プロファイル分類
  の全称定理。安全 T-集合の必要条件（K1759 行サイズ ≤ 3・K1848 全行
  Sum2 pairwise disjoint ⊆ [1, 2m−3]・行数 2b・総数 T）を満たす行サイズ
  プロファイル (n3,n2,n1,n0) の集合を、線形 cap T = 3b+m−2（m ≥ b+2）
  において完全に決定する。(b,m) に依らず m ≤ 3b ならちょうど 2
  プロファイル（gen-reachable と full-cover）、m = 3b+1/3b+2 なら
  gen のみ、m ≥ 3b+3 なら空（線形 cap が Sum2 予算で到達不能）。
  round27 の b=7 機械全列挙観測と round28 の b=8 観測を一般化し、
  K1755 の分岐境界の位置を Sum2 予算から独立に導出する。全 cap
  セルの witness 探索が cold (gen) + full-cover warm の 2 プロファイル
  被覆で必要条件空間を漏れなくカバーできることの全称根拠。
---

## 命題（cap プロファイル完全分類定理）

b ≥ 1・m ≥ b+2 とし、T = 3b+m−2（K1755 線形分支）・U = 2m−3・
R = 2b とする。次の (i)–(iv) を満たす整数 4 つ組 (n3, n2, n1, n0) の
集合を P(b, m) とする：

- (i) 3n3 + 2n2 + n1 = T（総点数）
- (ii) 3n3 + n2 ≤ U（Sum2 予算・K1848）
- (iii) n3 + n2 + n1 + n0 = R（行数）
- (iv) n3, n2, n1, n0 ≥ 0（行サイズ ≤ 3 は K1759）

このとき:

1. **b+2 ≤ m ≤ 3b**: P(b,m) はちょうど 2 元。
   - **gen**: (m−b−2, 3b−m+2, 0, 0)。n1 = n0 = 0（全行が 2 or 3 点）・
     Sum2 使用 = 3n3+n2 = 2m−4 = U−1。
   - **full-cover**: (m−b−1, 3b−m, 1, 0)。**1 点行ちょうど 1 つ・空行
     なし**・Sum2 使用 = 3n3+n2 = 2m−3 = U ちょうど。
2. **m = 3b+1**: P = {(2b−1, 1, 0, 0)}（gen のみ）。
3. **m = 3b+2**: P = {(2b, 0, 0, 0)}（gen のみ・all-3s。このとき
   線形 cap 3b+m−2 = 6b は 6b 分支と一致し、両者が接する）。
4. **m ≥ 3b+3**: P = ∅。すなわち T = 3b+m−2 を満たす安全集合は
   存在し得ない（K1759+K1848 のみから従う）。

## 証明

(i) より n1 = T−3n3−2n2、(iii) より n0 = R−n3−n2−n1 =
2n3+n2−b−m+2。非負性は次と同値:

- (A) n0 ≥ 0 ⟺ 2n3+n2 ≥ b+m−2
- (B) n1 ≥ 0 ⟺ 3n3+2n2 ≤ 3b+m−2
- (C) (ii) そのもの: 3n3+n2 ≤ 2m−3

(A) の 2 倍から (B) を引くと n3 ≥ m−b−2。(A) の n2 の下界
b+m−2−2n3 を (C) に代入すると n3 ≤ m−b−1。よって
**n3 ∈ {m−b−2, m−b−1}**（整数・他の値は不可）。

- n3 = m−b−2 のとき: (A) より n2 ≥ 3b−m+2、(B) より
  n2 ≤ 3b−m+2。よって n2 = 3b−m+2 に確定（feasible ⟺ m ≤ 3b+2）。
  代入すると n1 = 0・n0 = 0・Sum2 = 2m−4。これが gen。
- n3 = m−b−1 のとき: (A) より n2 ≥ 3b−m、(C) より n2 ≤ 3b−m。
  よって n2 = 3b−m に確定（feasible ⟺ m ≤ 3b）。代入すると
  n1 = 1・n0 = 0・Sum2 = 2m−3 = U。これが full-cover。

両ケースとも (n3, n2) が一意に確定するため、P(b,m) の元は高々 2 つ
で上記のとおり。∎

## 独立機械検証

verify_cap_profile_thm.py が定理予測と早期打ち切りなし quadruple
loop 全列挙 (0 ≤ n_i ≤ 2b) を b = 1..12・m = b+2..3b+4 の全 192
セルで比較: **mismatches = 0・verdict = PASS**
(verify_cap_profile_thm.json)。

整合性（既存の独立データとの一致）:

- b=7 m=10..17 + (2,6,10): round27 の profile_scan27.json と完全一致
  （full-cover 族 (m−8, 21−m, 1, 0) = (m−b−1, 3b−m, 1, 0)）。
- b=8 m=11,12,13: profile_scan_r28.json と完全一致。
- b=10 m=13: gen (1,19,0,0) は round29 pre-registration の
  「best profile (1,19,0)」と一致。full-cover は (2,17,1,0)。
- b=7 m=17 (r30 の decide ターゲット): gen (8,6,0,0)・
  full-cover (9,4,1,0)。

## 帰結

1. **全 cap セルの探索戦略（全称）**: 線形領域 b+2 ≤ m ≤ 3b の
   cap セルはどの (b,m) でも予算 witness のプロファイルが gen か
   full-cover の 2 つに限られる。cold any2（gen 側に到達しやすい）+
   full-cover warm start で必要条件プロファイル空間を漏れなく被覆
   できる。b=7/b=8 で実証済みの戦略が全列で正当化される。
2. **full-cover witness の構造制約**: 線形領域の cap witness が
   full-cover 側なら、**1 点行をちょうど 1 つ持ち・空行を持たず**、
   Sum2 予算をちょうど使い切る。K1868 の (2,7,16) 35 点 witness
   （行 (8,5,1,0)）はこの予測の実例。
3. **K1755 分岐境界の独立導出**: m ≥ 3b+3 では線形値 3b+m−2 が
   Sum2 予算で到達不能（P = ∅）となり、cap は自明な上界 6b
   （K1759 の行サイズ ≤ 3 × 2b 行）に移る。両分支は m = 3b+2 で
   3b+m−2 = 6b として一致し、その点での唯一のプロファイルが
   all-3s (2b,0,0,0) である。K1755 の min(3b+m−2, 6b) の切替位置が
   Sum2 予算のみから導かれる。
4. **0 プロファイル上界の系**: m ≥ 3b+3 かつ K1755 が線形分支を
   主張するなら K_circ(2,b,m) ≤ 3b+m−3。ただし 6b ≤ 3b+m−3
   (m ≥ 3b+3) なので実効 cap は 6b のまま（K1755 と整合・新上界
   なし）。0 プロファイル証明の方法論（K1868 命題 5）の全称版。

## エピステミック整理

本定理は必要条件空間の分類であり、witness の存在には言及しない
（2 プロファイルのいずれも witness を持たないセルがあり得る）。
証明は K1759・K1848 を前提とする（両者は証明済み）。機械検証は
代数証明の検査であり、証明の本体は上記の導出。11×11 空盤・
19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo checkout なし・慣例開示）。
