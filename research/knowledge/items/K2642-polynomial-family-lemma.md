---
id: K2642
title: "多項式族補題: すべての奇数 n ≥ 1 に対し k = n(n²+3)/4, w = n は族B 側 case D クラス（m = (n²+1)(n²+4)/2 ≈ n⁴/2・rung 構造 (c,H),(sx,b) は代数恒等式で全称保証）・m ≤ 10¹⁵ センサスの 97.2% を説明・純実現 18 クラスはすべて族"
kind: proof
status: proven
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- pell-equation
- eps1
aliases:
- Polynomial family lemma for the case-D channel (universal, elementary): for every odd n >= 1, setting k = n(n^2+3)/4 (odd integer), the pair (k, w) = (k, n) satisfies m^2 = (4k^2+1)(w^2+4) with m = (n^2+1)(n^2+4)/2, i.e. it is a family-B case-D candidate with 4k > w (span = 8k). Two algebraic identities hold for every odd n: (i) 4k^2+1 = (n^2+4)*((n^2+1)/2)^2, from u(u+3)^2+4 = (u+4)(u+1)^2 with u = n^2; (ii) c^2+H^2 = sx^2+b^2 = m^2 with c = (n^4+3n^2+4)/2, H = n^3+2n, sx = c-4, b = n^3+4n, from (u^2+3u+4)^2+4u(u+2)^2 = (u+1)^2(u+4)^2 with u = n^2. Parities: c = 2kn+2 and sx = 2kn-2 are 0 mod 4, H = 4k-n and b = 4k+n are odd, so the case-D rung structure rungs(c) = H, rungs(sx) = b exists for EVERY odd n (positive-y uniqueness on the circle). The k-column squarefree part equals sf(n^2+4) and the Pell solution (x, y) = (2k, a2*(n^2+1)/2) of x^2 - s*y^2 = -1 is exactly what the census scan at w = n captures
- Corollary (class density lower bound): m0(n) ~ n^4/2, so the family supplies Theta(M^{1/4}) family-B classes below m <= M; at M = 10^15 exactly the 3344 odd n <= 6687
- Machine verification: all identities and parity conditions verified in BigInt for every odd n <= 20001 (0 failures); the same identity check first breaks in float64 at n = 725 (4k^2 exceeds 2^53), so BigInt is required
- Finite observations at m <= 10^15 (NOT universal claims): 3344/3440 (97.2%) famB classes are family members, exactly matching the count of odd n with m0 <= 1e15 (no duplicates, no misses); 42/46 famA k-columns are family k's (n = 1..81 odd, n = 199; non-family columns k = 19 s=5, 11691 s=13, 109801 s=5, 686105 s=29); ALL 18 pure realizations are family members (w = 1, 7, 189, 197, 843, 1131, 2157, 2207, 2317, 2499, 2547, 3227, 3477, 4471, 4687, 4911, 5871, 6153); 4/5 gap-0 (W = D) classes are family (m = 85 is not); both max-n classes are family (famB w = 5567, famA k = 97309 = f(73)); the 96 non-family famB classes are cross-pairings of small-s (5, 13, 29, 61, ...) columns with small w (mostly w = 1, 3) across 30 k-columns; within the family the w2 minimum gap is 1796 (m = 25877, w = 15) while the gap-8 classes (m = 425, 1105) are non-family
relations:
- type: related
  target: K2641
  note: "the m <= 1e15 census is the empirical basis; the lemma in turn explains 97.2% of its famB classes and all 18 pure realizations"
- type: related
  target: K2635
  note: "the m <= 1e12 census already contained the family (655 classes, 6 pure realizations all family); this lemma isolates the structure"
- type: related
  target: K2634
  note: "narrows (h)'s effective target: family w2 classes stay far from threatening (min gap 1796 at m <= 1e15) and the gap-8 minima are non-family cross-pairings; a universal non-threat proof would reduce to the 26 non-family w2 classes at m <= 1e15"
- type: related
  target: K2631
  note: "the rung structure (c, H), (sx, b) of every family class is now unconditionally guaranteed by algebraic identities, not just observed"
artifacts:
- path: research/experiments/cased-census-1e15-2150z-20261218/proof.md
  role: proof
  note: "§8 補題 P の全文（代数恒等式 2 本の証明・偶奇・rung 一意性・系 P'（Θ(M^{1/4}) 密度）・BigInt 機械検証・有限観測の全数値）"
- path: research/experiments/cased-census-1e15-2150z-20261218/README.md
  role: doc
  note: "多項式族補題の要約と有限観測表"
- path: research/experiments/cased-census-1e15-2150z-20261218/outputs/famB-1e15.jsonl
  role: data
  note: "族B 3440 クラス（族 3344・族外 96 の識別は k = w(w^2+3)/4 で機械検証可能）"
- path: research/log/2026-12-18-coset-t1-gap-mechanism-1530z.md
  role: log
  note: "追補 9（2150z）: 成果 13（補題の発見と検証）"
---

## 命題

**補題 P（多項式族・全称）**. すべての奇数 $n \ge 1$ に対し、
$k = n(n^2+3)/4$（奇数）とおくと:

1. $4k^2+1 = (n^2+4)\left(\frac{n^2+1}{2}\right)^2$
   （代数恒等式 $u(u+3)^2+4 = (u+4)(u+1)^2$, $u = n^2$）、
2. $m = \frac{(n^2+1)(n^2+4)}{2}$（奇数）は $m^2 = (4k^2+1)(n^2+4)$ を満たし、
   $(k, n)$ は族B 側 case D クラス候補（$4k > n$・span $= 8k$）、
3. $c = \frac{n^4+3n^2+4}{2} \equiv 0 \pmod 4$, $H = n^3+2n$（奇数）が
   $c^2+H^2 = m^2$、$sx = c-4 \equiv 0 \pmod 4$, $b = n^3+4n$（奇数）が
   $sx^2+b^2 = m^2$
   （代数恒等式 $(u^2+3u+4)^2+4u(u+2)^2 = (u+1)^2(u+4)^2$, $u = n^2$）、
4. ゆえに case D の rung 構造 $\mathrm{rungs}(c) = H$,
   $\mathrm{rungs}(sx) = b$ が存在する（円上の正の $y$ は $x$ に対し一意）。

**系 P'**. 族は $m \le M$ に $\Theta(M^{1/4})$ 個の族B クラスを供給する
（$m_0(n) \approx n^4/2$）。

証明は初等（2 本の代数恒等式の展開確認・偶奇計算）で
`cased-census-1e15-2150z-20261218/proof.md` §8 に全文がある。
kind: proof / status: proven（補題 P・系 P' のみが全称。
被覆率・純実現の族内性などの有限観測は全称主張ではない）。

## 対象範囲

- 補題 P・系 P': すべての奇数 $n \ge 1$（全称）。
- 有限観測: $m \le 10^{15}$ のセンサス（K2641）に対する族識別
  （$k = w(w^2+3)/4$）。

## 現在の根拠

- 証明: proof.md §8（恒等式は両辺展開で一致・BigInt 検証で補強）。
- 機械検証: 奇数 $n \le 20001$ の全恒等式・偶奇・$4k > n$ が
  BigInt で 0 失敗（float64 は $n = 725$ で最初に破綻）。
- センサスとの一致: 族クラス数 3344 = 奇数 $n \le 6687$ の個数と厳密一致
  （捕捉過不足なし・K2641 の完全センサス上の機械検証）。

## 限界

- 族外クラスの構造（小 $s$ 列の交差ペアリング）の全称分類は open。
- 「純実現はすべて族」は $m \le 10^{15}$ の有限観測であり、
  族外純実現の不存在は未証明。
- (h) の全称解決には至らない（族内 w2 の gap ≥ 1796 も有限観測）。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
