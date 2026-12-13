---
id: K2245
title: "第2最小ノルム定理（d ≥ 2・完全証明）: 2d 個の相異なる零和整数の Σt² で、最小値 min = d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）と次の値の間にはギャップがあり、第2最小値はちょうど min+2d。witness は鏡像対のちょうど2組: A = {−(d+1), −(d−1),…,−2, 0, 1,…,d} と B = {−d,…,−1, 0, 2,…,d−1, d+1}（min < Σt² < min+2d を満たす零和集合は存在しない）。証明: 正準交換（最初のブロック top u・最後のブロック bottom v・(u,v)→(u+1,v−1)・v−u≥3 で有効・Σt² を 2(v−u−1)≥4 だけ減らす）のチェーンは任意の零和集合から minset で終わる（終端は r=1 が零和不可能・r=2・v−u=2 が minset のみ・K2244）。minset へ1手で入る集合の逆列挙は x∈{−d,1}・y∈{−1,d}（x−1,y+1∉minset）・衝突 (1,−1) 除いてちょうど {A, B, C}（C = minset∖{±d}∪{±(d+1)}・ノルム min+4d+2・減少量 2(v−u−1) は A/B が 2d・C が 4d+2）。ノルム ≤ min+2d の非 minset 集合は、チェーン長 ≥ 2 なら最終前配置のノルム ≥ min+2d と単調性で矛盾し、チェーン長 1 なら {A,B,C} ∈ でノルム制限により {A,B}。d=1 は退化（第2最小は 8 = {±2} ≠ min+2d=4・x=y=−1 の衝突）で定理は d≥2。機械検証 V5a-d ALL PASS。ゲームへの帰結: G_d(0, min+2d) の禁止集合はちょうど A・B の2組（G₃(0,34)・G₄(0,68) の全走査データと witness まで完全一致）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- second minimal norm theorem (d>=2, fully proved): the second-smallest value of sum t^2 over 2d distinct zero-sum integers is exactly min + 2d where min = d(d+1)(2d+1)/3; no zero-sum set has norm strictly between min and min+2d
- exactly two witnesses, a mirror pair: A = {-(d+1), -(d-1),...,-2, 0, 1,...,d} and B = {-d,...,-1, 0, 2,...,d-1, d+1}
- proof: canonical end-block exchange chains terminate at the minimum set; the complete reverse enumeration of one-step predecessors of the minimum set is {A, B, C} (C has norm min+4d+2); a monotonicity argument then forces any non-minimal set of norm <= min+2d to be a one-step predecessor, hence A or B
- d=1 is degenerate (second norm is 8 from {+-2}, not min+2d=4); the theorem holds for d>=2
- game consequence: the game G_d(0, min+2d) has exactly two forbidden sets, A and B — matching the exhaustive scans G3(0,34) (K2241) and G4(0,68) (K2243) witness-for-witness
relations:
- type: extends
  target: K2244
  note: "最小ノルム定理（第1ギャップの左端）に続き、min と min+2d の間のギャップ（第2ギャップ構造）を確定。正準交換チェーンの終端分析は K2244 のブロック分解を共有"
- type: related
  target: K2241
  note: "d=3 instance: G₃(0,34) の禁止2組が定理の witness A・B と witness 単位で完全一致（[-4,-2,0,1,2,3] と [-3,-2,-1,0,2,4]）"
- type: related
  target: K2243
  note: "d=4 instance: G₄(0,68) の禁止2組が定理の witness A・B と完全一致（[-5,-3,-2,0,1,2,3,4] と [-4,-3,-2,-1,0,2,3,5]）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/secondnorm_theorem.py
  role: verifier
  note: "V5a: minset への1手逆列挙={A,B,C} の完全性 d=2..9・V5b: ギャップ内0組・min+2d はちょうど{A,B} を d=2..7 枝刈り完全列挙・V5c: 正準交換チェーンの minset 到達 d=2..8 ランダム100例・V5d: d=1 退化確認"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/secondnorm_theorem_check.log
  role: data
  note: "機械検証ログ（ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/secondnorm_scan.log
  role: data
  note: "予想発見ログ: d=3..7 で第2最小=min+2d・witness 2組の観察（証明の動機）"
---

## 定理

d ≥ 2 とする。2d 個の相異なる整数で Σt = 0 の Σt² について、
最小値 min = d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）の次に
小さい値は **min + 2d** であり、すなわち min < Σt² < min+2d を満たす
零和集合は存在しない。Σt² = min+2d の witness はちょうど2組:

  A = {−(d+1), −(d−1), …, −2, 0, 1, …, d}
  B = {−d, …, −1, 0, 2, …, d−1, d+1}（A の鏡像）

## 証明

**正準交換**（K2244 と同じ): 零和 2d 点集合 T を極大連続ブロック分解し、
最初のブロックの top u・最後のブロックの bottom v とする。
r ≥ 2・v−u ≥ 3 なら交換 (u,v)→(u+1,v−1) は有効（u+1, v−1 ∉ T）で
零和・相異を保ち Σt² を 2(v−u−1) ≥ 4 だけ厳密に減らす。
K2244 の分析より、交換できない非 minset 終端配置は存在しない
（r=1 は零和不可能・r=2・v−u=2 は minset のみ）。
よって**任意の零和集合の正準交換チェーンは minset で終わる**。

**minset の1手先行者の完全列挙**: T の正準交換が minset に着地するとは
minset = (T∖{u,v})∪{u+1,v−1}・T = (minset∖{x,y})∪{x−1,y+1}
（x = u+1, y = v−1 ∈ minset・u = x−1, v = y+1 ∉ minset）。
x−1 ∉ minset ⟺ x ∈ {−d, 1}・y+1 ∉ minset ⟺ y ∈ {−1, d}。
組 (x,y) ∈ {(−d,−1), (−d,d), (1,d), (1,−1)} のうち (1,−1) は
x−1 = y+1 = 0 の衝突で不可。残る3組は:
  (−d,−1) → A（減少量 2(v−u−1) = 2d）
  (1,d)   → B（減少量 2d）
  (−d,d)  → C = minset∖{±d}∪{±(d+1)}（減少量 4d+2・ノルム min+4d+2）
で、いずれも正準交換で minset に戻る（A: u=−(d+1), v=0・
B: u=0, v=d+1・C: u=−(d+1), v=d+1 がブロック端）。

**ギャップの証明**: T を零和で norm(T) ≤ min+2d・T ≠ minset とする。
正準交換チェーン T → T₁ → … → Tₖ → minset（k ≥ 0）を取る。
k ≥ 1（チェーン長 ≥ 2）なら norm(Tₖ) ≤ norm(T) − 4 ≤ min+2d−4
だが Tₖ ∈ {A,B,C} で norm(Tₖ) ≥ min+2d — 矛盾。
よって k = 0・T ∈ {A,B,C} で、norm(T) ≤ min+2d より T ∈ {A,B}。∎

**d=1 の退化**: minset = {−1,1} で (x,y) = (−d,−1) = (−1,−1) は
x = y の衝突。第2最小は {±2} の 8 で min+2d = 4 に一致しない。
定理は d ≥ 2 が正しい範囲。

## 機械検証（scripts/secondnorm_theorem.py・ALL PASS）

- **V5a**（d=2..9）: minset へ「1手で入る」集合を (u,v) 全走査で独立列挙し
  {A,B,C} と一致（各 d ちょうど3組）。
- **V5b**（d=2..7）: Σt² ≤ min+2d・零和の 2d 点集合を枝刈り完全列挙:
  ギャップ (min, min+2d) 内は 0 組・min+2d はちょうど {A,B} の2組。
- **V5c**（d=2..8・ランダム零和 100 例ずつ）: 正準交換チェーンが
  すべて minset に到達（終端は minset のみ）。
- **V5d**: d=1 の退化を確認（第2最小 8 ≠ 4）。

## ゲームへの帰結

G_d(0,c) の禁止集合 = Σt=0 ∧ Σt²=c の 2d 点組なので:
- **G_d(0, min+2d) の禁止集合はちょうど A・B の2組**。
  d=3: G₃(0,34) の禁止2組 [-4,-2,0,1,2,3]・[-3,-2,-1,0,2,4]
  （K2241 全走査）= A・B ✓。d=4: G₄(0,68) の禁止2組
  [-5,-3,-2,0,1,2,3,4]・[-4,-3,-2,-1,0,2,3,5]（K2243 全走査）= A・B ✓。
- 各次元 d の非自明ゲームは c = min（禁止1組）→ c = min+2d（禁止2組）
  の順に現れ、その間の剛性はこの定理から**全 d で証明される**
  （d=3: c=30, 32・d=4: c=62, 64, 66 の剛性は全走査と定理の双方から確定）。

## 限界

- 定理は全称（紙証明+機械検証 d ≤ 9 の補助検証）。
- 第3最小値以降（d=3: 38・40…・d=4: 72…）の一般構造は未着手
  （逆列挙の多段化で拡張可能な見込み）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
