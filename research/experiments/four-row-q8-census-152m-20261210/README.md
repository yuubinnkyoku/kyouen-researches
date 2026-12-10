# 4×m q=8 circle census to max chord 1.52e8 — 17 templates, a new Pell slope, and exact-arithmetic lessons

Date: 2026-12-10. Lane: 4xm q8 fast lane. Item: K2058.

## Result

Finite COMPLETE enumeration of all 4-row 8-point-circle chord templates
(W0,W1,W2,W3) with maximum chord <= 152,000,000 finds exactly **17 templates**:
the local family (1,3,3,1), seven previously known increasing templates and
their mirrors, and **three new increasing templates** with their mirrors:

- f7 = (1919303, 2790267, 3447819, 3998665) — 9/1 Pell family member 4,
  first board m7 = 3,998,666.
- f8 = (5371183, 43796547, 61704339, 75476575) — **first member of a NEW
  Pell slope A/B = 181273/40152** (g=1, L=223, M=291, P=31247717425,
  Q=18350252593, D=PQ=573403507703437533025 non-square => infinite family
  by the K0317 foliation theorem), first board m8 = 75,476,576.
- f9 = (72882971, 105956667, 130926327, 151843969) — 9/1 family member 5
  (Pell pair (M,L) = (39480499,12484830)), first board m9 = 151,843,970.

Hence, with [x]_+ = max(0,x), for every 1 <= m <= 152,000,001:

```
C8(m) = [m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+ + 2[m-1067653]_+
      + 2[m-1893727]_+ + 2[m-3998665]_+ + 2[m-75476575]_+ + 2[m-151843969]_+
```

This is a finite complete classification (not a universal claim about all m).
The next predicted type is 9/1 member 6 (max chord ~5.77e9, far beyond range);
47/6 and 53/12 member-2 max chords have 73 and 127 digits; whether any further
NEW slope has a first member below 9/1 member 6 is open.

## Method

Template <=> c1: W2^2 = 2*W1^2 - W0^2 - 8 and c2: W3^2 = 2*W2^2 - W1^2 - 8
(equivalently W_r^2 = A + B*r - 4r^2). For q = W1, (W0,W2) runs over the
representations of n = 2(q-2)(q+2) = W0^2 + W2^2; parity is automatic (no
mixed-parity templates exist). Each representation gives candidate templates
(x,q,y,*) and (y,q,x,*); c2 fixes the fourth chord. The representations are
enumerated by Gaussian-integer conjugate splitting of the factorization of
n (smallest-prime-factor sieve; Cornacchia for p = 1 mod 4). Complexity
O(N polylog); B=1.52e8 runs in ~100 s single-core with ~350 MB.

## Exactness (the 2^53 lesson) — READ THIS BEFORE REUSING THE FLOAT CODE

The Gaussian products inside `repsOf` are exact for all n in range: every
product of components in the combination tree is bounded by sqrt(n1*n2) <=
sqrt(n) < 2.15e8 < 2^53. BUT:

- the c2 check `2*y*y - q*q - 8` exceeds 2^53 once 2*W2^2 > 2^53
  (W2 > 6.7e7), so double rounding silently rejects true templates;
- the rep dedupe key `hi*1e8+lo` exceeds 2^53 once hi > 9e7.

Both failure modes were OBSERVED: the float enumerator at B=1.52e8 found the
9/1 member-5 tuple but LOST ITS MIRROR (16 instead of 17 templates), and the
B=1e8 float census, while it happened to find all 15 templates correctly,
could not guarantee completeness for chords in (6.7e7, 1e8]. The exact
enumerators (`census_reps_exact.js`, `census_reps_w2_exact.js`) fix both:

- dedupe key = hi alone (valid because lo = sqrt(n - hi^2) is determined);
- c2 check via exact 28-bit-split pair arithmetic (`sqPair`/`c2exact`):
  squares < 2^56 are kept as (hi,lo) pairs with hi*2^28+lo, compared exactly.

Calibration: B=3000 vs direct double loop, B=1e7/B=1e8 vs the float version
and the published 11-template K0317 census, and a fully independent W2-loop
enumerator (representations of 2*W2^2-8 give (W1,W3); c1 rearranged fixes W0).
At B=1.52e8 the two exact enumerators agree byte-for-byte on all 17 templates
(q_valid and rep counts identical). See output/census_calibration.txt.

## Offset algebra (17 templates, exact)

`offset_algebra_17.py` verifies over all 136 template pairs: no same-row chord
collisions (Q1); 2-shared lattice points occur ONLY for tuple x mirror within
a family and local x local (Q2); per-family 2-share |d| sets are
triangle-free (L3); 1-share offset counts are 16 per distinct-template pair,
8 per same-type pair, 0 for tuple x mirror and local x local (S16); all
2-share u-vectors are (3,4,4,3) or (4,3,3,4) (U). ALL CHECKS PASS.

Consequences (conditional on the census range):

```
K(m) = [m-4]_+ + [m-6]_+                            (local x local)
 + 2[m-79]_+ +2[m-92]_+ +2[m-127]_+ +2[m-130]_+     (f2)
 + 2[m-3001]_+ +2[m-3494]_+ +2[m-4825]_+ +2[m-4936]_+          (f3)
 + 2[m-113959]_+ +2[m-132680]_+ +2[m-183223]_+ +2[m-187438]_+ (f4)
 + 2[m-1164235]_+ +2[m-1378747]_+ +2[m-1824212]_+ +2[m-1879954]_+ (f5)
 + 2[m-2119219]_+ +2[m-2791531]_+ +2[m-2889650]_+ +2[m-3215494]_+ (f6)
 + 2[m-4327441]_+ +2[m-5038346]_+ +2[m-6957649]_+ +2[m-7117708]_+ (f7)
 + 2[m-84430471]_+ +2[m-110529271]_+ +2[m-115900454]_+ +2[m-128227018]_+ (f8)
 + 2[m-164328799]_+ +2[m-191324468]_+ +2[m-264207439]_+ +2[m-270285466]_+ (f9)
```

Within m <= 152,000,001 only the f2..f8 terms and the first f9 term's
predecessors are active; every f9 term is inactive (the smallest f9 2-share
threshold is 164,328,799). The K2053 regime machinery then extends to the
new catalog: with k families N-active, eps*m^6 -> -10^4*(8k-6)/(2k-1) and the
V7 residual constant c_k = 16(k-1) + 4(2k-1)^2/(4k-3):

- regime 7 (m in [3998666, 75476575]):  C7 = 10^4*50/13, c7 = 96 + 676/25
- regime 8 (m in [75476576, 151843969]): C8 = 10^4*58/15, c8 = 112 + 900/29
- regime 9 (m >= 151843970, within census validity): C9 = 10^4*66/17,
  c9 = 128 + 1156/33. NOTE: in the initial window
  m in [151843970, 164328799) the f9 2-share terms are still inactive, so
  K ~ 58m there while N ~ 17m (same boundary effect as regime 2 at
  m in [74,79]); the asymptotic constants apply away from the window.

## IE depth-5 search (K2055 M1 extension)

`depth5_search4.js` extends the K2055 depth-5 exhaustive search (5-sets of
distinct catalog circles with u_r <= 7 on all rows) to the 17-template catalog
with 9 reflection representatives. Status at publication: running; results
will be recorded in the session log and the K item as an amendment.

## Files

- scripts/census_reps_exact.js — primary exact enumerator (W1 loop)
- scripts/census_reps_w2_exact.js — independent exact enumerator (W2 loop)
- scripts/census_reps_float_legacy.js — original float enumerator (inexact
  above ~6.7e7; kept to document the 2^53 failure)
- scripts/brute_check.js — direct double-loop enumerator (small B)
- scripts/offset_algebra_17.py — pair-intersection structure verification
- scripts/normal_form_families.py — normal forms, slopes, members, mod-27
- scripts/depth5_search4.js, scripts/run_all_reps4.sh — 17-type depth-5 DFS
- output/census_152m_output.txt — the 17 templates + run summary
- output/census_calibration.txt — calibration and cross-check record
- output/offset_algebra_17.json, output/normal_form_families.txt
- MANIFEST-sha256

## Reproduce

```sh
node --max-old-space-size=1000 scripts/census_reps_exact.js 152000000
node --max-old-space-size=1000 scripts/census_reps_w2_exact.js 152000000
python3 scripts/offset_algebra_17.py
python3 scripts/normal_form_families.py
node scripts/brute_check.js 3000
bash scripts/run_all_reps4.sh   # ~1-2 h single core
```

## Epistemic status

- 17-template census for max chord <= 1.52e8: finite complete enumeration,
  dual-independent, exact arithmetic. Not a claim about larger chords.
- f8 infinite family: UNIVERSAL (foliation theorem, D non-square).
- 9/1 members 1-5 identification: exact Pell algebra.
- K(m) closed form and regime constants: conditional on the census range;
  offset-algebra structure machine-verified for all 136 pairs.
- Next-type prediction beyond 1.52e8: open (9/1 member 6 at ~5.77e9 is the
  earliest known candidate; unknown whether another new slope appears first).