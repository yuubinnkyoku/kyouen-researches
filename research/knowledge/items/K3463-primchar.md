---
id: K3463
title: "PRIM-CHAR: primitivity フィルタの除数論的特徴付け（p | A1 ⟺ F ≡ 1 (mod p)・二重根）と Family A pre-ladder 条件の完全明示化（MULT-STRUCT-2）"
kind: proposition
status: proved
topics:
  - primitivity
  - family-equation
  - multiplicity-structure
  - divisor-theory
aliases:
  - PRIM-CHAR-1
  - PRIM-CHAR-GENERAL
  - MULT-STRUCT-2
relations:
  - depends_on K3461
  - depends_on K3462
artifacts:
  - research/experiments/phase2adic-1310z-20261226/
scope:
  jMax: 8
  hMax: 399
evidence:
  - type: hand-proof
    claims: [PRIM-CHAR-1, PRIM-CHAR-GENERAL, MULT-STRUCT-2]
  - type: full-enumeration
    tool: prim-char-check.js (j=1 h<=399: 354/354 agree; j=1..8 h<=240: 755/768, 13 exceptions all p | gcd(j,h))
---

# PRIM-CHAR: primitivity の除数論的特徴付け

## 記号（K3448/K3461/K3462 と共通）

k = jh+1, R = k² + (k−1)², N = kR。族 j の候補は除数分割 F < G
（F ≡ G ≡ k mod j）・t = (F−k)/j, b = (G−k)/j。A1 = tb + h²、
primitivity フィルタは gcd(A1 mod 2h, 2h) = 1。

## 主張 1: PRIM-CHAR-1（j = 1・h ≡ 3 (mod 4)・全称・証明済み）

**primitivity 通過 ⟺ gcd(F − 1, h) = 1**。

証明: 奇素数 p | h とする。A = h+1 ≡ 1 (mod p)・h² ≡ 0 (mod p) より

  A1 = (F−A)(G−A) + h² ≡ (F−1)(G−1) = N − (F+G) + 1 (mod p)。

N = A·Q で Q = 2A²−2A+1 ≡ 2−2+1 = 1 (mod p) なので N ≡ 1 (mod p)。
よって A1 ≡ 2 − (F+G) (mod p)。p | A1 ⟺ F+G ≡ 2 (mod p)。
F は p と互いに素（p | F なら FG ≡ N ≡ 1 で矛盾）なので
G ≡ N/F ≡ 1/F (mod p) を代入すると

  F + 1/F ≡ 2 ⟺ (F−1)² ≡ 0 (mod p) ⟺ F ≡ 1 (mod p)（二重根）。

p = 2 は A1 奇（K3461 FAMA-A1ODD-AUTO）で自動。以上より
gcd(A1, 2h) = 1 ⟺「どの奇素数 p | h も F ≢ 1 (mod p)」⟺
gcd(F−1, h) = 1（F は偶数なので F−1 は奇数）。∎

## 主張 2: PRIM-CHAR-GENERAL（p | h・p ∤ j・全称・証明済み）

同じ結論が一般 j で成り立つ: p | h・p ∤ j なら **p | A1 ⟺ F ≡ 1
(mod p)**。

証明: k = jh+1 ≡ 1 (mod p) より R = k²+(k−1)² ≡ 1 (mod p)・
N = kR ≡ 1 (mod p)。j² は p で可逆なので

  j²·A1 = (F−k)(G−k) + j²h² ≡ (F−1)(G−1) ≡ 2 − (F+G) (mod p)

となり、以下主張 1 と同一の論法で (F−1)² ≡ 0 (mod p)。∎

注意: p | h かつ p | j の場合は j² が可逆でなく帰着しない
（別機構・下記 13 例・未解決）。

## 主張 3: MULT-STRUCT-2（j = 1・h ≡ 3 (mod 4)・K3461 の精緻化）

Family A の band h の witness は、N = (h+1)·Q の除数 F の明示条件

  (W) 2(h+1) ≤ F < √N（window）
  (P) 1 ≤ v₂(F) ≤ v₂(h+1) − 1（2-進内部・K3462 S1）
  (X) gcd(F − 1, h) = 1（primitivity・主張 1）

を満たすものと 1:1 対応し（A1-odd・k | tb・MN は自動・K3461）、

  mult(h,1) = #{F | N : (W) ∧ (P) ∧ (X)} − ladderFails(h)。

h = 223: #{(W)(P)(X)} = 33・ladderFails = 6・mult = 27（K3460 記録）。
primitivity まで含めて pre-ladder 条件がすべて除数の明示的条件と
なった。多重度の残る謎は幾何ラダー（h ≤ 399 で 16/280）のみ。

## 機械検証（phase2adic キット prim-char-check.js）

- j = 1・h ≡ 3 (mod 4)・h ∈ {3..399}: parity+A1odd 通過 354 候補に
  対し予測（gcd(F−1, h) = 1）と完全一致（agree 354・disagree 0・
  primitivity 排除 74 = 74・K3461 センサスと同じ 74）。
- j ∈ {1..8}・h ∈ {4..240}: 768 候補中 755 一致。13 の不一致は
  すべて actualPass=false・predPass=true で、奇素数 p | gcd(j, h)
  （j=3: h=57,117,153,213,225・j=5: h=35・j=6: h=42 など）。
  主張 2 のスコープ（p ∤ j）外の別機構であり、予測が「過剰に通す」
  方向にだけ外れる（killedActual 153 ≥ killedPred 140）。

## 未解決・次課題

1. p | gcd(j, h) のときの primitivity の機構（13 例・j ≤ 8・
   h ≤ 240）。t = (F−k)/j の p 付値が F mod p 単独で決まらない。
   → K3464 で解決: PRIM-CHAR-2。A1 = tb + h² より p | A1 ⟺ p | tb
   （定理 A・1 行証明）で primitivity ⟺ A1 奇 ∧ gcd(tb, odd(h)) = 1
   （全 j・閉形式）。TB-SUM 恒等式 t + b ≡ h (mod j) より
   p | gcd(j,h) では t ≡ −b (mod p) で p | t ⟺ p | b
   （XOR 普遍的不在）・F ≡ 1 (mod p) は強制。13 例はすべてこの機構。
2. 幾何ラダー失敗（classSize+y3-int・16/280）の理論（K3461
   未解決 2 と共通）。MULT-STRUCT-2 によりこれが最後の謎。
   → K3466 で解決: LADDER-CLASS。失敗はすべてクラス過剰
   （inClass ∈ {4,5,6}・h ≤ 9999 の 19011 候補全数検証）で
   witness ⟺ inClass = 3。mult(h,1) = #{(W)(P)(X)} −
   #{inClass ≠ 3} に完全還元。残るのはクラス過剰の除数論的
   特徴付け。
3. 多重度の非有界性（K3452 未解決 2）: MULT-STRUCT-2 で数える
   対象は明示された。ラダー失敗の下界制御が鍵。
4. 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
