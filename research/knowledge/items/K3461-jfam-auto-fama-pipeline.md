---
id: K3461
title: "J-FAM-AUTO-KDIV/MN（族方程式の自動恒等式）+ FAMA-NEC の除数レベル完全分解 + Family A 多重度の構造（MULT-STRUCT）"
kind: proposition
status: proved
topics:
  - family-equation
  - universal-identity
  - 2-adic
  - multiplicity-structure
  - complete-enumeration
  - theorem-regression
aliases:
  - J-FAM-AUTO-KDIV
  - J-FAM-AUTO-MN
  - FAMA-NEC-2ADIC-DECOMP
  - FAMA-PARITY-2ADIC
  - MULT-STRUCT
relations:
  - depends_on K3448
  - depends_on K3449
  - depends_on K3452
  - depends_on K3460
artifacts:
  - research/experiments/multstruct-1250z-20261226/
scope:
  jMax: 8
  hMax: 399
  familySolutionsChecked: 13091
evidence:
  - type: hand-proof
    claims: [J-FAM-AUTO-KDIV, J-FAM-AUTO-MN, FAMA-PARITY-2ADIC, FAMA-A1ODD-AUTO, FAMA-NEC-2ADIC-DECOMP]
  - type: full-enumeration
    tool: multstruct kit scripts (出版済み ksmall-lib.js の verifyTB/whyTB)
---

# J-FAM-AUTO と FAMA-NEC の除数レベル機構・Family A 多重度の構造

## 記号

k = jh+1（族 j・K-DIV-H K3448）。族方程式は
(t 側) F := jt + k, (b 側) G := jb + k とおくと

  F·G = k·R,   R := k² + (k−1)²

と書け、F ≡ G ≡ k (mod j)（逆にこの合同を満たす除数分割が (t,b) を与える）。
N(h,j) := kR。j = 1（Family A）では A := h+1 = k, Q := 2A²−2A+1 = R で
N = A·Q, Q 奇, gcd(A, Q) = 1（Q ≡ 1 (mod A)）, v₂(N) = v₂(A)。

## 主張 1: J-FAM-AUTO-KDIV（全称・初等・証明済み）

族方程式の任意の整数解 (t, b) に対し **k | tb**。

証明: j²·tb = (F−k)(G−k) = FG − k(F+G) + k² = kR − k(F+G) + k²
= k(R − F − G + k)。よって k | j²·tb。k = jh+1 なので
gcd(k, j) = gcd(1, j) = 1、ゆえに k | tb。∎

## 主張 2: J-FAM-AUTO-MN（全称・初等・証明済み）

同じ仮定の下、m := tb/k（主張 1 で整数）・n := 2kh² とおくと
**m + n = (t+h)(b+h)** が恒等的に成立する。

証明: j²·((t+h)(b+h)) = j²tb + jh(F + G − 2k) + j²h²。
j²(m + n) = (R − F − G + k) + 2kh²j²。差 D·j² := j²(m + n − (t+h)(b+h)) は

  D·j² = (1−k)(R − F − G + k) − jh(F + G − 2k) + 2kh²j² − j²h²

だが F + G の係数は −1 + k − jh = 0（k = jh+1）で消え、

  D·j² = (1−k)R + k(1−k) + 2hkj + 2kh²j² − j²h²

1−k = −jh と jh = k−1, j²h² = (k−1)² を代入して整理すると

  D·j² = (k−1)·[−k² − (k−1)² + k + (k−1)(2k−1)] = (k−1)·0 = 0。∎

系: 出版済み jfam.js の kdiv フィルタと mn フィルタは冗長
（族方程式を満たせば自動成立）。実装上の検証として残す意義は
回帰検査のみ。

## 主張 3: FAMA-PARITY-2ADIC（j = 1・h ≡ 3 (mod 4)・証明済み）

t = F − A, b = G − A（A 偶）より t ≡ F, b ≡ G (mod 2)。パリティ
フィルタ t ≡ b (mod 2) は F ≡ G (mod 2) と同値。N = A·Q が偶数
（A 偶）なので F, G が両奇なら FG 奇で矛盾。よって

  パリティ通過 ⟺ F, G とも偶 ⟺ **1 ≤ v₂(F) ≤ v₂(A) − 1**

（v₂(N) = v₂(A)、Q 奇）。2-進内部 {1, …, v₂(A)−1} は v₂(A) ≥ 2
（h ≡ 3 mod 4 ⟹ A ≡ 0 mod 4）で初めて非空。∎

## 主張 4: FAMA-A1ODD-AUTO（j = 1・h ≡ 3 (mod 4)・証明済み）

パリティ通過なら t, b は偶数。h 奇より A1 = tb + h² ≡ 0 + 1 = 1
(mod 2)。A1-odd フィルタも自動。∎

## 主張 5: FAMA-NEC-2ADIC-DECOMP（j = 1・証明済み・FAMA-NEC の独立証明）

(i) **h ≡ 1 (mod 4)**: v₂(A) = 1 で 2-進内部が空 → パリティ
フィルタが window 候補を全て排除。
(ii) **h 偶**: A 奇・Q 奇 → N 奇 → F, G とも奇 → t = F−A, b = G−A
とも偶 → tb ≡ 0 (mod 4) かつ h² ≡ 0 (mod 4) → A1 偶 → A1-odd
フィルタが全候補を排除。
(iii) ゆえに Family A の witness は **h ≡ 3 (mod 4) のみ**で
発生する。これは FAMA-NEC（K3449）の、K-2ADIC の k ≡ 0 (mod 4)
経路とは独立な除数レベルの証明になっている。∎

## 主張 6: MULT-STRUCT（j = 1・h ≡ 3 (mod 4)）

Family A の band h の witness は、除数 F の条件

  (W) 2(h+1) ≤ F < √N（window: t > h, b > t）
  (P) 1 ≤ v₂(F) ≤ v₂(A) − 1（パリティ・主張 3）
  (X) kx(F) := ((F−A)(N/F−A) + h²) mod 2h が 2h と互いに素（primitivity）
  (L) 幾何ラダー（disc 平方・y3 整合/順序・classSize = 3・wantMatch・D 恒等式）

のすべてを満たすものと 1:1 対応する（A1-odd・k|tb・MN は自動・
主張 1, 2, 4）。したがって

  mult(h, 1) = #{F | N : (W) ∧ (P) ∧ (X)} − ladderFails(h)。

h = 223 では #{(W)∧(P)∧(X)} = 33・ladderFails = 6・mult = 27
（K3460 の記録）。多重度の豊かさの源泉は、2-進内部の広さ
（A = 224 = 2^5·7 → v₂(A) − 1 = 4）と Q の除数の多さ
（Q = 99905 = 5·7·13·29·53, τ(Q) = 32）。

## 機械検証・有限センサス（multstruct キット）

- auto-identity-check: j ∈ {1..8}・h ∈ {4..240} の族方程式の
  **フィルタなし全 13091 解**（F < G・F ≡ G ≡ k mod j）のうち
  t, b ≥ 1 の 4171 解すべてで I1 (k | tb)・I2 (MN 恒等式)・
  I3 (m ≥ 1) の違反 0（全称主張は上記の紙の証明による。
  機械検証は t, b ≥ 1 の範囲）。
- j = 1・全 h ∈ {4..240}（FAMA-NEC 分解の実測）:
  h ≡ 0 (mod 4): window 113 → A1-odd 113/113 排除・witness 0。
  h ≡ 1 (mod 4): window 251 → パリティ 251/251 排除・witness 0。
  h ≡ 2 (mod 4): window 123 → A1-odd 123/123 排除・witness 0。
  h ≡ 3 (mod 4): window 365 → パリティ 193 → primitivity 41 排除
  → ラダー 11 排除 → witness 141。
  witness 総数 141 = J-COVERAGE（K3449・84）+ J8-CROSS-240
  （K3460・57）と完全一致。
- j = 1・h ≡ 3 (mod 4)・h ∈ {3..399}（100 帯）のパイプライン:
  2450 候補 → 698 window → 354 パリティ → 280 primitivity →
  264 witness。A1odd/kdiv/mn の排除は 0（自動性の実装確認）。
  ラダー失敗 16 はすべて classSize+y3-int 段階。
- j ∈ {2..8}・h ∈ {4..240}: kdiv/mn 排除は 7 族すべて 0
  （kx 排除は 15/14/30/14/10/16/13）。witness 総数
  68/85/116/33/23/29/45 は出版済み被覆数（J-COVERAGE +
  J8-CROSS-240）と完全一致。

## 未解決・次課題

1. primitivity フィルタ (X) の除数論的特徴付け（2h の各素因子に
   対する F の合同条件への分解）。j = 1 で 74/428（h ≤ 399）を落とす
   実質的フィルタ。
   → K3463 で解決: PRIM-CHAR-1。奇素数 p | h で A ≡ Q ≡ 1 (mod p) より
   p | A1 ⟺ (F−1)² ≡ 0 (mod p) ⟺ F ≡ 1 (mod p)（二重根）。
   primitivity ⟺ gcd(F−1, h) = 1（j=1・354 候補と完全一致）。
   一般 j は p ∤ j で同型（p | gcd(j,h) の 13 例は別機構・未解決）。
2. ラダー失敗（classSize+y3-int）の理論: 16/280（h ≤ 399）。
   classSize ≠ 3 の古典的意味は未解明。
3. 多重度の非有界性（K3452 未解決 2）: MULT-STRUCT により
   「A の 2-進内部の広さ × Q の除数構造」に帰着したが、
   ラダー失敗の下界制御が無く未解決。
4. (j mod 2, h mod 4) 平面の完全な 2-進分解（j = 1 の
   FAMA-NEC-2ADIC-DECOMP の一般 j 版。j = 2..8 の killedA1
   210/122/103/55/112/72/71 の h 側クラス別内訳は未整理）。
   → K3462 で解決: PHASE-2ADIC が 16 セル完全分解（禁止 10 セルは
   O1 パリティ空内部・O2 A1-odd 偶強制・O3 パリティ付値矛盾で全滅・
   許容 6 セルは S1 2-進内部 / S2 正当付値で特徴付け）。
5. 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
