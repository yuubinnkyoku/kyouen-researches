# proof.md - pq-switch-tip-1045z-20261219

Derivations for the claims in README.md. All polynomial identities marked
[exact] are machine-verified in exact integer/resultant arithmetic by
`scripts/pqswitch.py` (Part 1-4 of the log); statements marked [numeric]
are float-model verifications.

## 0. Setup and half-angle coordinates

Model (K2662): (s1, s2) = (sin a, sin b), 0 < b < a, a = 2 phi_max,
b = 2 phi_min. Rungs:

    rung0 (0, 1)   rung1 (x1, h1) = (sin a, cos a)
    rung2 (x2, h2) = (sin b, cos b)
    rung3 (x3, h3) = (sin(a+b), |cos(a+b)|)
    rung4 (x4, h4) = (sin(a-b), cos(a-b))

The 18-point set is all sign variants (rung0 only y-sign); W = min span
over 5-subsets, D = the same on rotated coordinates (x-y, x+y); failure
<=> gap = D - W = 0. Throughout the band a + b < pi/2 [numeric, checked
at all sample points], so h3 = +cos(a+b).

Half-angle coordinates p = tan(a/2), q = tan(b/2), 0 < q < p < 1:

    sin = 2t/(1+t^2),  cos = (1-t^2)/(1+t^2)

With the common denominator Dn = (1+p^2)(1+q^2) the rung numerators are
[exact, Part 1 half-angle check]:

    x1: 2p(1+q^2)          h1: (1-p^2)(1+q^2)
    x2: 2q(1+p^2)          h2: (1-q^2)(1+p^2)
    x3: 2p(1-q^2)+2q(1-p^2)  h3: (1-p^2)(1-q^2)-4pq
    x4: 2p(1-q^2)-2q(1-p^2)  h4: (1-p^2)(1-q^2)+4pq

## 1. The seven condition polynomials

A band edge is a tie: some 5-subset has span equal to W and the subset's
rotation has span equal to D. Clearing denominators, each tie condition
becomes a polynomial in Z[p][q]. Six of the seven reduce to the
**root-pair-reciprocal quadratic** form

    a(p)(q^2 - 1) + b(p) q = 0,        (roots r, -1/r)

namely (a; b) [exact, Part 1]:

    E1  2x4 = x3        a = -p          b = 3p^2 - 3
    E3  2x2 = x3        a = p           b = 3p^2 + 1
    E4  2x4 = h2 + h3   a = 1 - 2p      b = 2p^2 + 2p - 2
    B   2x2 = h4 + h3   a = 1 - p^2     b = 2p^2 + 2
    T1  a = 2b          a = p           b = 2
    T2  2x2 = h2 + h3   a = 1           b = 2p^2 + 2p + 2

E2 (2x2 = x1 + x4) is the one exception, LINEAR in q:
(p^2+3) q - 2p = 0, i.e. q = 2p/(p^2+3).

Worked example (E4, new in this kit). 2x4 = h2 + h3 gives

    2[2p(1-q^2) - 2q(1-p^2)] = (1-q^2)(1+p^2) + (1-p^2)(1-q^2) - 4pq

which after expansion and collection is exactly

    2 [ (1-2p)(q^2-1) + (2p^2+2p-2) q ] = 0.

The other five are the same one-page calculation (Part 1 of the log
checks cleared-geometric-equation = const x registered-form for each).
Geometric meaning of the new pair: E4 and B are both the rung-3 column
subset K = rungs [1, 2, 3, 3, 4] (the +-h3 pair), whose span is

    span(K) = max(x3 - min(x1, x2, x4), max(h1, h2, h4) + h3),

so K becomes the binding competitor exactly when either x-side (E4) or
h-side (B) of this max ties W. T2 is the merged form of the same
condition on the degeneration line, where rung2 = rung4.

## 2. Universal lemma and proof

**Lemma.** Let F = a_F(q^2-1) + b_F q and G = a_G(q^2-1) + b_G q with
det = a_F b_G - b_F a_G. Then

    (i)  Res_q(F, G) = -(det)^2
    (ii) a_G F - a_F G = -det q
    (iii) b_G F - b_F G = det (q^2 - 1)

*Proof.* (ii) and (iii) are two-line expansions: the (q^2-1) parts cancel
in (ii) and the q parts cancel in (iii). For (i), F has roots
r, -1/r (product -1). Write F(r) = 0 as a_F(r^2 - 1) = -b_F r, i.e.
r - 1/r = -b_F/a_F. Then

    G(r)/r = a_G(r - 1/r) + b_G = -a_G b_F/a_F + b_G = det/a_F,

and since G(-1/r) = -G(r)/r^2, Res(F, G) = a_F^2 G(r)G(-1/r)
= a_F^2 (-G(r)^2/r^2) = -(det)^2. QED.

All 15 pairs among {E1, E3, E4, B, T1, T2} verified exactly (Part 2),
including both syzygies. Consequence: the exact switch locus of two
conditions is the single polynomial det = a_F b_G - b_F a_G, and every
pairwise resultant is a perfect square up to sign - the algebraic reason
each switch has exactly one relevant root.

## 3. Switch points [exact + Sturm]

- **sigma1 = E2 /\ E3.** Substitute q = 2p/(p^2+3) into E3 and clear
  (p^2+3)^2: p(5p^4 + 18p^2 - 3) = 0, so 5p^4 + 18p^2 - 3 = 0 [exact].
  Published form 25t^4 - 6t^2 - 15 (t = tan a = 2p/(1-p^2)), cleared by
  (1-p^2)^4, equals (5u^2+18u-3)(-3u^2+18u+5) with u = p^2 [exact];
  the cofactor has no root p in (0,1) [Sturm], so both forms give the
  same point in the canonical range: s1 = 0.689017322998188.
- **sigma2 = E3 /\ B.** det(E3,B) = 3p^4 + 2p^3 - 2p^2 + 2p - 1;
  unique root in (0,1): p = 0.520072913415584,
  s1 = 0.818705714785426. High edge switches E3 -> B.
- **sigma3 = E1 /\ E4.** det(E1,E4) = 4p^3 - 5p^2 - 4p + 3; unique root
  p = 0.542010238147186, s1 = 0.837873968787400. Low edge switches
  E1 -> E4.
- Order sigma1 < sigma2 < sigma3 < s1* [Sturm].

At each switch the two curves' s2 values coincide to ~1e-16 [numeric],
and the regime map shows the low/high edge verdicts flipping exactly
across sigma1, sigma2, sigma3 [numeric, Part 5].

## 4. The band tip [exact + numeric]

**Two independent algebraic routes to the tip.**

- Route 1 (degeneration): T1 (a = 2b) meets the merged K-tie T2 where
  det(T1,T2) = 2(p^3 + p^2 + p - 1) = 0.
- Route 2 (edge crossing): the low-edge E4 branch and high-edge B branch
  cross where det(E4,B) = 2(p - 2)(p^3 + p^2 + p - 1) = 0 [exact
  factorization], and p = 2 is outside (0,1).

Both give p* = the unique root in (0,1) of **p^3 + p^2 + p - 1 = 0**
[Sturm]: p* = 0.543689012692076. At (p*, q*) with q* from T1
(q* = 0.254269016172462): T1 = T2 = E4 = B = 0 simultaneously [exact as
polynomial identities; numeric ~1e-16].

**s1 coordinates.** s1 = 2p/(1+p^2) <=> s1 p^2 - 2p + s1 = 0. The
resultant Res_p(p^3+p^2+p-1, s1 p^2 - 2p + s1) = 4(s1^3 + 2 s1^2 - 2)
[exact, Part 4], so

    s1* = the unique real root of s1^3 + 2 s1^2 - 2 = 0
        = 0.839286755214161...

(The other switch points' s1 resultants are in the log: sigma1 gives
16s1^4+24s1^2-15, etc.)

**s2 coordinate.** T1 turns the tip cubic into a sextic in q,
q^6 + 2q^5 - 7q^4 + 4q^3 + 7q^2 + 2q - 1 = 0 [exact substitution], and
z = s2^2 with s2 = 2q/(1+q^2) means z(1+q^2)^2 - 4q^2 = 0. The resultant
is exactly 4096 (4z^3 - 8z^2 + 6z - 1)^2 [exact], so

    z = s2*^2 is a root of 4z^3 - 8z^2 + 6z - 1,
    s2* = 0.477656250512816...

(The perfect square reflects that z is an even function of q.)

**Band pinch [numeric].** For sigma3 < s1 < s1* the band is the interval
[s2_E4(s1), s2_B(s1)] between the two K branches; the curve-difference
s2_E4 - s2_B changes sign exactly at s1* (crossing found at
0.839286755214161, diff 1.1e-16 from the Sturm value), the midpoint of
the two curves is a failure for s1 = s1* - eps and not for s1 = s1* + eps
for eps down to 1e-9, and dense targeted scans find failures up to
s1 = 0.8392867 and none from 0.83928676 upward (grid resolution 5e-6).
Dense full-range scans find no failure for s1 in {0.8394, 0.842, 0.845,
0.85, 0.87, 0.90, 0.94, 0.95}.

## 5. Erratum of the published tip 0.838920650

The published detection (K2662 / pqedge.py) used an M=120 grid in s2 plus
bisection on band existence over [0.82, 0.85]. Replicating that procedure
reproduces 0.838920650 exactly [numeric, Part 6]. Mechanism: near the tip
the band width shrinks like ~15(s1* - s1) while the M=120 grid spacing is
~s1/120 ~ 7e-3; the grid loses the band when the width drops below the
spacing, i.e. at s1 ~ 0.83892 - a detection artifact. Since failures
demonstrably exist at 0.8390, 0.8392, 0.83925, 0.83928 (all above the
published value), 0.838920650 cannot be the band end. The K2662 text
"tip ~ 0.838920650 (M=120 artifact possible)" is hereby resolved: the
artifact is confirmed, the true supremum is s1* = 0.839286755... =
the real root of s1^3 + 2 s1^2 - 2.

## 6. Convention subtlety at the tip [numeric, both conventions]

The tip lies on the degeneration line a = 2b, where rung2 = rung4.

- 18-point multiset convention (rung2 and rung4 kept as two entries even
  though they coincide): the merged K-tie T2 is realized and the tip
  point IS a failure (gap ~ 1e-16).
- Deduplicated point set (the published pqedge.py convention; rung2 =
  rung4 collapse to one point, 16 points): the K witness needs rungs
  [1,2,3,3,4] as five entries and collapses; no other subset ties
  (gap = 0.602), so the tip point is NOT a failure. The failure band is
  then open at the top and s1* is its supremum, not a maximum.

Both conventions agree everywhere off the degeneration line, and in both
the band is empty for every tested s1 > s1*. The earlier probe's
"gap 4.4e-16 at the tip" was the multiset convention showing through
float non-collision of rung2/rung4.

## 7. What remains open

- A universal proof that for s1 > s1* (and generally, that the seven
  conditions exhaust the band) requires enumerating all competitor
  subsets; that is the long-lane root proof, not this kit. Everything
  above s1* is verified only on deterministic grids/samples.
- sigma2, sigma3 s1-values as minimal polynomials are given by their
  resultants (16s1^4-32s1^3+48s1^2+32s1-48 and
  32s1^3-24s1^2-31s1+24 up to constants); irreducibility over Q not
  examined here.
