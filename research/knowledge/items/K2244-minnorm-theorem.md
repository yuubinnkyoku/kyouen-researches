---
id: K2244
title: "最小ノルム定理（一般 d・完全証明）: 2d 個の相異なる整数で Σt=0 の Σt² 最小値は d(d+1)(2d+1)/3（=2Σ_{j=1}^d j²）、等号 witness は {±1,…,±d} のみ。証明: 最小化集合 T を極大連続ブロック分解（r 個）すると (i) r=1（2d 連続整数）は和 ≡ −d (mod 2d) ≠ 0 で零和不可、(ii) r≥3 は最初のブロック top u と最後のブロック bottom v の交換 (u,v)→(u+1,v−1)（u+1,v−1 ∉ T・零和保存・Σt² を 2(u−v+1)<0 だけ厳密減少）で矛盾、(iii) r=2 は同じ交換で v−u≥3 が排除され v−u=2（ギャップ1）のみ。このとき T={g−ℓ₁,…,g−1}∪{g+1,…,g+ℓ₂}・ℓ₁+ℓ₂=2d で、零和から g=−k(2d+1)/(2d)（k=|ℓ₁−d|≤d−1）。g∈ℤ と gcd(2d,2d+1)=1 より 2d|k だが k<2d なので k=0 → ℓ₁=ℓ₂=d・g=0 → T={±1,…,±d}。機械検証: V1 は d=3..7 で Σt²≤d(d+1)(2d+1)/3 かつ零和の 2d 点集合を枝刈り完全列挙（|t|≤⌊√target⌋ 全域・健全な下限枝刈り）し各 d ちょうど1組（witness のみ）、V2 単一ブロック和≡−d (mod 2d) を d=1..20、V3 2ブロックgap-1の零和解の整数性⟺ℓ₁=ℓ₂=d・g=0 を d=1..20 全組、V4 交換の厳密減少量・零和・相異の保存を d=2..8。ALL PASS。帰結: 各次元 d の最初の非自明ゲームは G_d(0, d(d+1)(2d+1)/3)（禁止={±1,…,±d} のみ・D∞=1・s(n)=2n for n≥d）が全 d で確定"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- minimal-norm theorem (all d, fully proved): the minimum of sum t^2 over 2d distinct zero-sum integers is d(d+1)(2d+1)/3, attained only by {+-1,...,+-d}
- proof structure: block decomposition of a minimizer; single block impossible (sum = -d mod 2d); r>=3 excluded by the end-block exchange (u,v)->(u+1,v-1) which preserves zero sum and strictly decreases sum t^2 by 2(v-u-1); r=2 forces a single gap, and integrality of the gap position g = -k(2d+1)/(2d) forces the symmetric configuration
- machine verification V1-V4 ALL PASS: exhaustive pruned enumeration for d=3..7 finds exactly one qualifying set (the witness); block-sum congruence, gap-1 integrality equivalence, and exchange decrease verified for d up to 20
- consequence (all d): the first non-trivial game in each dimension is G_d(0, d(d+1)(2d+1)/3) with forbidden set {+-1,...,+-d} only, D_inf=1, s(n)=2n for n>=d
relations:
- type: extends
  target: K2243
  note: "K2243 では d=3,4,5 の機械確定+一般 d は予想（証明概略）扱いだった最小ノルム公式を一般 d の完全証明に昇格"
- type: related
  target: K2241
  note: "d=3 の最小 c=28（witness {±1,±2,±3}・偶数 c<28 全剛性）が定理の d=3 instance"
- type: related
  target: K2240
  note: "骨格定理と合わせ、各次元 d の最初の非自明ゲーム G_d(0, d(d+1)(2d+1)/3) の s(n)=2n（n≥d）が全 d で確定"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/minnorm_general_proof.py
  role: verifier
  note: "V1: d=3..7 枝刈り完全列挙（零和∧Σt²≤d(d+1)(2d+1)/3 は witness のみ）・V2: 単一ブロック和の合同・V3: 2ブロックgap-1の整数性同値・V4: 交換の減少量・零和・相異保存"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/minnorm_proof_check.log
  role: data
  note: "機械検証ログ（ALL PASS・d=7 の完全列挙 10,427→修正後は各 d 1組）"
---

## 定理

d ≥ 1 とする。2d 個の相異なる整数 t で Σt = 0 を満たすものの Σt² の最小値は
**d(d+1)(2d+1)/3**（= 2Σ_{j=1}^d j²）であり、等号を達成するのは
T = {±1, …, ±d} のみである。

## 証明

{±1,…,±d} は零和で Σt² = 2Σ_{j=1}^d j² = d(d+1)(2d+1)/3 なので、
最小値はこれ以下。Σt² ≤ d(d+1)(2d+1)/3 を満たす零和集合は座標が
有界なので有限個であり、最小化集合 T が存在する。
T をソートして極大連続ブロックに分解する（r 個のブロック）。

**(i) r = 1**: T = {a, a+1, …, a+2d−1}。和 = 2da + d(2d−1) ≡ −d (mod 2d)。
1 ≤ d ≤ 2d−1 より −d ≢ 0 (mod 2d) なので零和不可能。矛盾。

**(ii) r ≥ 3**: 最初のブロックの top を u、最後のブロックの bottom を v。
間のブロックが (u, v) 内の要素を含むため v−u ≥ 3。
ブロック端の定義より u+1 ∉ T・v−1 ∉ T。
交換 T′ = T∖{u,v} ∪ {u+1, v−1} は 2d 相異点（u+1 ≠ v−1・どちらも T 外）
・零和（(u+1)+(v−1) = u+v）を保ち、
Σt² の変化は (u+1)²+(v−1)²−u²−v² = 2(u−v+1) < 0 で厳密に減少。
T が最小でないことになり矛盾。

**(iii) r = 2**: (ii) と同じ交換により v−u ≥ 3 は排除されるので v−u = 2
（ブロック間のギャップはちょうど1）。T = {g−ℓ₁, …, g−1} ∪ {g+1, …, g+ℓ₂}
と書ける（g = v−1 ∈ ℤ・ℓ₁+ℓ₂ = 2d・ℓ₁,ℓ₂ ≥ 1）。
零和条件から
  0 = ΣT = 2dg + (ℓ₂(ℓ₂+1) − ℓ₁(ℓ₁+1))/2、
すなわち 4dg = ℓ₁(ℓ₁+1) − ℓ₂(ℓ₂+1)。
WLOG ℓ₂ ≥ ℓ₁ とし ℓ₁ = d−k, ℓ₂ = d+k（0 ≤ k ≤ d−1）とおくと
  4dg = −2k(2d+1)、g = −k(2d+1)/(2d)。
g ∈ ℤ と gcd(2d, 2d+1) = 1 より 2d | k。0 ≤ k ≤ d−1 < 2d なので k = 0、
すなわち ℓ₁ = ℓ₂ = d・g = 0・T = {±1, …, ±d}。∎

## 機械検証（scripts/minnorm_general_proof.py・ALL PASS）

- **V1**（d=3..7）: Σt² ≤ d(d+1)(2d+1)/3 の各要素は |t| ≤ ⌊√target⌋。
  [−m, m] 全域の 2d 部分集合のうち零和かつ Σt² ≤ target を枝刈りDFS
  （平方和下限・和の到達可能性の健全な枝刈り）で完全列挙:
  **各 d ちょうど1組・witness {±1,…,±d} のみ**（d=6: 182・d=7: 280）。
- **V2**（d=1..20）: 単一ブロック（2d 連続整数）の和は ≡ −d (mod 2d) ≠ 0。
- **V3**（d=1..20・全 (ℓ₁,ℓ₂) 組）: 2ブロック gap-1 構造の零和解 g が
  整数となるのは ℓ₁ = ℓ₂ = d（このとき g=0・T={±1,…,±d}）のみ。
- **V4**（d=2..8・ランダム配置 200×7）: 交換 (u,v)→(u+1,v−1) の
  Σt² 変化 = 2(u−v+1) < 0・零和保存・相異保存を確認。

## 帰結（全 d で確定）

各次元 d の固定ノルムゲーム G_d(0,c) の最初の非自明（非剛性）ゲームは
c = d(d+1)(2d+1)/3 で、禁止集合は {±1,…,±d} のみ。このゲームは
D∞ = 1（droppable のうち任意の1点・全禁止と交わる）で
s(n) = 2n for n ≥ d（骨格定理・K2240）。
d=3 では c=28（K2241・全走査で c<28 全剛性と整合）、d=4 では c=60
（K2243・全走査で c<60 全剛性と整合）。

## 限界

- 定理は全称（紙証明+機械検証）。V1 の完全列挙は d ≤ 7（証明は全 d をカバー）。
- 2番目に小さい c の一般公式（d=3 では 34・d=4 では 68）は本項の対象外。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
