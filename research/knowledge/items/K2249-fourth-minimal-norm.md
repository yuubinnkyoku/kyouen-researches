---
id: K2249
title: "第4最小ノルム定理（全 d≥2・完全証明）: 零和 2d 点相異整数集合の Σt² スペクトルの第4値は μ₄ = d=2: min+6d+4（witness 3組: P4w・鏡像・C∖{−1,1}∪{−2,2}（自明鏡像））・d=3: min+4d+2（witness 1組: C）・d≥4: min+4d（witness 2組: P1w と鏡像）で、**d=6 のみ例外的に witness 4組**（P1w・鏡像・P2c=P2w∖{−(d−2),−3}∪{−(d−1),−2}・鏡像）。μ₃ と μ₄ の間に達成可能値は存在しない。証明 = pred の多段特徴づけ（pred(P2w): d=4 {min+8d} / d=5 {min+6d−6, min+8d−6, min+8d} / d≥6 {min+6d−12, min+6d−6, min+8d−6, min+8d}・pred(P1w): d=3 {58} / d≥4 {min+6d, min+8d+6}・pred(C): d=2 {26,30,30,34} / d=3 {52,56,56,60}・pred(P4w) d=2 {38,42}・pred(自明鏡像) d=2 {40}）+ チェーン論法の拡張（d≥4 は C がチェーンに現れず X₂∈{P2w,P1w}・X₃∈pred(P2w) のみ分岐で d=6 で P2c が μ₄ に到達・d=6 は 6d−12=4d を満たす唯一の次元）。機械検証 U1–U6（d=2..12・ALL PASS・0800z キット）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0800z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- fourth minimal norm theorem (fully proved for all d>=2): mu_4 = min+6d+4 for d=2 (3 witnesses), min+4d+2 for d=3 (unique witness C), min+4d for d>=4 (2 mirror witnesses), except d=6 which has 4 witnesses — the unique sporadic dimension; no spectrum values between mu_3 and mu_4
- complete characterization of pred(P2w) for all d>=4: {min+8d} for d=4; {min+6d-6, min+8d-6, min+8d} for d=5; {min+6d-12, min+6d-6, min+8d-6, min+8d} for d>=6, one witness each
- complete characterization of pred(P1w): {58} for d=3; {min+6d, min+8d+6} for d>=4, one witness each
- sporadic d=6: the middle-block pair of pred(P2w) has norm min+6d-12 which equals mu_4=min+4d iff d=6, giving the extra mirror pair of witnesses
- spectrum table: the first four values with witness counts are fully determined for every d>=2
relations:
- type: extends
  target: K2246
  note: "第3最小ノルム定理（K2246 amend・pred(A) 4対特徴づけ+チェーン論法）の直接の続き。pred の多段化で第4値を確定"
- type: extends
  target: K2244
  note: "正準交換の終端分析（交換不能な零和集合は minset のみ）がチェーン論法の基盤"
- type: extends
  target: K2245
  note: "pred(minset)={A,B,C} がチェーンの第1段"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/scripts/fourthnorm_theorem_check.py
  role: verifier
  note: "U1–U6: pred(P2w)/pred(P1w)/pred(C)/pred(P4w) 特徴づけ d=2..12・独立全数列挙 d=2..7（naive 交叉 d=2..5）・μ₄ 公式 d=2..12"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/fourthnorm_theorem_check.log
  role: data
  note: "U1–U6 ログ（ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/fourthnorm_theorem_check.json
  role: data
  note: "機械検証の全結果データ"
---

## 対象範囲

2d 個の相異なる整数で Σt=0 の Σt² スペクトルの第4値と witness（全 d≥2）。
第3値まで（K2246 amend）に続き、pred の多段化（pred² 解析）で第4値を
完全証明した。記号は K2246 と同じ:
min = d(d+1)(2d+1)/3、minset = {±1,…,±d}、
A = {−(d+1)} ∪ [−(d−1),−2] ∪ {0,…,d}、B = 鏡像、
C = minset∖{±d}∪{±(d+1)}（norm min+4d+2）。
P1w = A∖{−(d+1),−2}∪{−(d+2),−1}（μ₃ witness・d≥3）・
P2w = A∖{−(d−1),−2}∪{−d,−1}（μ₃ witness・d≥4）・
P4w = A∖{−(d+1),d}∪{−(d+2),d+1}（d=2 の pred(A) 唯一元）。

## 結果

**定理（全 d≥2）**: スペクトルの第4値と witness:

| d | μ₃ | μ₄ | μ₄ witness |
|---|----|----|-----------|
| 2 | min+4d+2 = 20 | min+6d+4 = 26 | **3組**: P4w={−4,0,1,3}・鏡像={−3,−1,0,4}・{−3,−2,2,3}（自明鏡像） |
| 3 | min+4d = 40 | min+4d+2 = 42 | **1組**: C={−4,−2,−1,1,2,4} |
| 4 | min+4d−4 = 72 | min+4d = 76 | 2組: P1w・鏡像 |
| 5 | min+4d−4 = 126 | min+4d = 130 | 2組: P1w・鏡像 |
| 6 | min+4d−4 = 202 | min+4d = 206 | **4組**: P1w・鏡像・P2c・鏡像（sporadic） |
| ≥7 | min+4d−4 | min+4d | 2組: P1w・鏡像 |

μ₃ と μ₄ の間に達成可能ノルムは存在しない。ここで
P2c = P2w∖{−(d−2),−3}∪{−(d−1),−2}（d=6 では {−7,−6,−5,−2,−1,0,…,6}・
norm 206 = μ₄）。**d=6 は pred(P2w) の中間ブロック対のノルム min+6d−12 が
μ₄ = min+4d と一致する唯一の次元**（6d−12 = 4d ⟺ d=6）で、
第4最小 witness が鏡像2組ではなく4組になる sporadic な例外。

## 証明（全 d≥2）

正準交換 CE・チェーンの有限性と minset 到達（K2244）・
pred(minset) = {A,B,C}（K2245）・pred(A) の4対特徴づけ（K2246 amend）
を前提する。T を零和 2d 集合・チェーン T = X₀ → X₁ → … → X_k = minset
（norm 厳密減少・各ステップ ≥4 減）とする。

### 補題 L3（pred(P2w) の完全特徴づけ・d≥4）

P2w のブロック分解: d=4 は [−5,−4] ∪ [−1,4]（2ブロック）・
d≥5 は [−(d+1),−d] ∪ [−(d−2),−3] ∪ [−1,d]（3ブロック）。
x 候補（x∈P2w・x−1∉P2w）= 各ブロックの bottom・y 候補 = 各ブロックの top
（d≥5: x∈{−(d+1),−(d−2),−1}・y∈{−d,−3,d}）。9対を CE(T′)=P2w で判定:

- (−(d+1),−3): first block {−(d+2)}={x−1}・last block [−2,d]（bottom=y+1）✓
  norm min+6d−6（d≥5）
- (−(d+1),d): ✓ norm min+8d（d≥5）
- (−(d−2),−3): d=5 は x=y ✗・d≥6 は first block [−(d+1),−(d−1)]（top=x−1）✓
  norm min+6d−12
- (−(d−2),d): ✓ norm min+8d−6（d≥5）
- (−(d+1),−d): last bottom −1 ≠ y+1=−(d−1) ✗・(−(d−2),−d) は y<x ✗・
  (−1,d) は first top −d ≠ x−1=−2 ✗・(−1,−d)/(−1,−3) は y<x ✗

d=4（2ブロック: x∈{−5,−1}・y∈{−4,4}）: (−5,4) のみ有効（norm min+8d）。
(−5,−4) は last bottom −1 ≠ −3 ✗・(−1,4) は first top −4 ≠ −2 ✗。

### 補題 L4（pred(P1w) の完全特徴づけ・d≥3）

P1w のブロック分解: d=3 は {−5} ∪ [−1,3]（2ブロック）・
d≥4 は {−(d+2)} ∪ [−(d−1),−3] ∪ [−1,d]（3ブロック）。
d=3: x∈{−5,−1}・y∈{−5,3}: (−5,−1) は y+1=0∈T∖{x,y} で相異性違反 ✗・
(−1,3) は first top −5 ≠ −2 ✗・(−5,3) のみ有効（norm 58）。
d≥4: x∈{−(d+2),−(d−1),−1}・y∈{−(d+2),−3,d}:
- (−(d+2),−3): first block {−(d+3)}={x−1}・last block [−2,d] ✓ norm min+6d
- (−(d+2),d): ✓ norm min+8d+6
- (−(d−1),−3)/(−(d−1),d): first top −(d+2) ≠ x−1=−d ✗（d=4 は前者 x=y ✗）
- (−1,d): first top −(d+2) ≠ −2 ✗

### 補題 L5（小次元の pred・d=2,3）

- d=2: C = {−3},{−1},{1},{3}（4シングルトン）:
  pred(C) = {(−3,1): 30・(−3,3): 34・(−1,1): 26} + 鏡像（30 が2つ）。
  P4w = {−4},[0,1],{3}: pred(P4w) = {(−4,1): 38・(−4,3): 42}。
  自明鏡像 {−3,−2,2,3} = C∖{−1,1}∪{−2,2}: pred = {(−3,3): 40}。
- d=3: C = {−4},[−2,−1],[1,2],{4}: x∈{−4,−2,1,4}・y∈{−4,−1,2,4}:
  pred(C) = {(−2,2): 52・(−4,2): 56・(−2,4): 56・(−4,4): 60}。

### 補題 L6（チェーン論法の拡張）

T を μ₃ < norm(T) ≤ μ₄ とする。チェーンの各 Xᵢ は norm ≤ μ₄。

**(a) d≥4（μ₄ = min+4d < min+4d+2）**: X_{k−1} ∈ pred(minset) で
norm < μ₄ より X_{k−1} ∈ {A,B}（C は norm min+4d+2 > μ₄ で除外・
k=1 なら T∈pred(minset) に (μ₃, μ₄] の元なし）。X_{k−2} ∈ pred(A)∪pred(B)
で norm ≤ μ₄ は L1（K2246）より {P2w (μ₃), P1w (μ₄)}。X_{k−3} ∈
pred(P2w)∪pred(P1w) で norm ≤ μ₄ は L3/L4 より:
pred(P1w) = {min+6d, min+8d+6} > μ₄・pred(P2w) は d=4,5 は全元 > μ₄・
d=6 は P2c (min+6d−12 = min+24 = μ₄) のみ・d≥7 は min+6d−12 ≥ min+4d+2 > μ₄。
X_{k−4} は norm > μ₄ で不可能。よって:
- (μ₃, μ₄) の値は取れない（X_{k−2}∈{μ₃,μ₄}・X_{k−3}∈{} or {μ₄}・
  他段の候補はすべて (μ₃, μ₄) の外）。
- norm(T) = μ₄ の T は T = X_{k−2} = P1w（k=2）または T = X_{k−3} = P2c
  （k=3・d=6 のみ）。鏡像を合わせて witness は d≥4 で2組・d=6 で4組。

**(b) d=3（μ₄ = 42 = min+4d+2）**: k=1: T ∈ pred(minset) で norm 42 は C
（witness）。k≥2: X_{k−1} ∈ {A,B}（norm < 42）・X_{k−2} ∈ pred(A)∪pred(B)
で ≤42 は P1w (40) のみ・X_{k−3} ∈ pred(P1w) = {58} ✗。k=2 なら T=P1w
（norm 40 ✗）。よって (40,42) に値なし・42 の witness は C のみ。

**(c) d=2（μ₄ = 26）**: k=1: pred(minset) に 26 なし。k=2:
X₁ ∈ {A,B,C}（すべて norm < 26）で T ∈ pred(X₁) norm 26:
pred(A) = {26}（P4w）・pred(B) = {26}（鏡像）・pred(C) ∋ 26（自明鏡像
{−3,−2,2,3}）の3組。k=3: X₂ ∈ pred(X₁) で norm ≤ 26 かつ X₁ ∈ pred(X₂):
X₂ = P4w（26）なら X₁ ∈ pred(P4w) = {38,42} ✗・X₂ = 自明鏡像（26）なら
X₁ ∈ pred(自明鏡像) = {40} ✗・X₂ = A/B/C（14/20）なら X₁ ∈ pred(X₂) で
26 は P4w・自明鏡像のみ（上記）で X₀ ∈ pred(P4w)∪pred(自明鏡像) は
norm > 26 ✗。よって (20,26) に値なし・26 の witness は3組。∎

## 機械検証（scripts/fourthnorm_theorem_check.py・ALL PASS・~0.2s）

- **U1**（d=4..12）: pred(P2w) のブルートフォース列挙が L3 の予言と厳密一致
  （対の構造・ノルム・各1 witness・witness 同一性）。
- **U2**（d=3..12）: pred(P1w) が L4 と厳密一致（d=3 {58}・d≥4 {min+6d, min+8d+6}）。
- **U3**: pred(C)（d=2 {26,30,30,34}・d=3 {52,56,56,60}）・
  pred(P4w)（d=2 {38,42}）・pred(自明鏡像)（d=2 {40}）が L5 と厳密一致。
- **U4**（d=2..7）: 独立枝刈り全数列挙（norm ≤ μ₄）でスペクトル [min, μ₄] が
  ちょうど {min, min+2d, μ₃, μ₄}・witness 数 {1, 2, w₃, w₄}・μ₄ witness が
  予言集合と厳密一致。**d=6 は counts [1,2,2,4] で sporadic 4組を直接確認**
  （d=2 は [1,2,1,3]・d=3 は [1,2,2,1]・他は [1,2,2,2]）。
- **U5**（d=2..12）: pred 多段プール経由で μ₄ 公式・witness 数・同一性が
  全 d で一致（d=8..12 は pred 解析のみで第4値 440/606/810/1056/1348 を確認）。
- **U6**（d=2..5）: 枝刈り DFS が naive 全数列挙と完全一致。

## 限界

- 第5値以降は未解析。d≥4 では C（min+4d+2）が第5値候補だが
  d=7 では pred(P2w) の中間ブロック対（min+6d−12 = min+30）が
  C のノルム min+4d+2 = min+30 と衝突し witness 構造が再び変化する見込み
  （d=7 の第5値は 310 = C + P2c + 鏡像の3組?）。pred³ 解析で拡張可能。
- ゲーム族 G_d(0,μ₄) の D∞・d∞（禁止構造が witness 4組になる d=6 など）は
  未計算（K2247 のスロット論法の一般化が必要）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
