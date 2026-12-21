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
The next predicted type is 9/1 member 6 (max chord ~5.77e9, far beyond range;
now pinned down EXACTLY as f10 = (2767633595, 4023563079, 4971752607,
5766072157), first board m10 = 5,766,072,158 — see the Amendment section);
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

## IE depth-5 search (K2055 M1 extension) — COMPLETED

`depth5_search4.js` extends the K2055 depth-5 exhaustive search (5-sets of
distinct catalog circles with u_r <= 7 on all rows) to the 17-template catalog
with 9 reflection representatives. **All 9 representatives completed with
found = 0** (session 3, 2026-12-10; see output/depth5_all_reps.log and
output/depth5_summary.json). Hence M1 ("IE depth <= 4") extends to the
17-template catalog for all m <= 152,000,001, conditional on the census range,
by the same L1..L5 + D1 structure as K2055. The session-2 partial run (rep 0
only, killed by an environment reset) had already reported rep 0 with found 0
and 881,556 depth-4 nodes; the session-3 rerun reproduces those numbers
exactly (calibration).

## Amendment (session 3, 2026-12-10): depth-5 completed, f10 exact, mod-27 classification, window exclusions, f8 period, unconditional closed forms

Six additions, all in this kit:

1. **Depth-5 DFS completed** (above): 9 reps, found 0 each.
2. **f10 = 9/1 member 6 pinned down exactly** (K2063):
   (2767633595, 4023563079, 4971752607, 5766072157), Pell pair
   (M,L) = (1499219281, 474094764), first board m10 = 5,766,072,158.
   Verified by `scripts/f10_member6.py` (Pell, both exact chord equations,
   family equation; members 1-5 match f2/f3/f4/f7/f9). UNCONDITIONAL
   existence; C8(m) gains the lower-bound term 2*[m-5766072157]_+ for
   m >= 5766072158. The 19-type offset algebra
   (`scripts/offset_algebra_19.py`, output/offset_algebra_19.json) passes
   ALL CHECKS (Q1/Q2/L3/S16/U over all 171 pairs); f10's 2-share |d| set is
   {L, M, 3M, 9L} = {474094764, 1499219281, 4497657843, 4266852876},
   the same structure as f9's. Conditional on no further new slope below
   m10 (NOT proven), K(m) would gain
   2*[max(0,m-6240166921)+max(0,m-7265291438)+max(0,m-10032925033)+max(0,m-10263730000)]
   and regime 10 constants C10 = 10^4*74/19, c10 = 144 + 1444/37 would apply.
3. **mod-27 signature classification** (K2064): the forced linear congruences
   sa - 2sb + sc = 19, sb - 2sc + sd = 19 (mod 27) admit EXACTLY 4 signature
   classes; the census templates and f10 realize 3 of them, and (19,0,0,19)
   is the unique unobserved class. Necessary conditions for it:
   b = c = 0 (mod 9), a = d = +-37 (mod 81); solvable mod 243 (2916 classes,
   witness (37,0,9,37)), so no 3-adic local obstruction. Moreover NONE of the
   four known infinite families (9/1, 47/6, 53/12, 181273/40152) can ever
   produce it: 9|b and 9|c force (A/g)M = 0 and BL = 0 (mod 9), which
   contradicts the family equation Q M^2 - P L^2 = 8 mod 9 for each slope
   (scripts/mod27_families_exclusion.py, ALL FAMILY EXCLUSIONS PASS).
   So if (19,0,0,19) is realizable at all, it requires a NEW slope —
   an explicit open problem. Refined further (both in K2064 and its
   scripts): a biconditional characterization
   (scripts/sig19_characterization.py — 27|A with 9∤B ⟺ 9|L, 9|B with 3∤A
   ⟺ 9|M, and 27|A ∧ 9|B families are empty) and a window-complete scan
   of ALL eligible slopes A <= 10000 (scripts/eligible_slope_scan.py:
   797,219 eligible slopes, 677,426 locally empty, 92,082
   congruence-empty, 27,711 scanned to L <= max(3e8, window), 0 members —
   so (19,0,0,19) cannot be realized inside the C8 window by any eligible
   slope with A <= 10000; realizability stays open only for A > 10000).
   See scripts/mod27_signature_class.py, output/mod27_signature_class.txt,
   output/sig19_characterization.txt, output/eligible_scan_10000_summary.txt,
   output/eligible_scan_1500.log.
4. **Known-slope window exclusion, both parities** (K2058 amend (B)):
   scripts/known_slopes_finite_check.py scans the family equation
   QM^2 - PL^2 = 8 completely for each of the four known slopes over the
   window 152,000,000 < max chord <= 5,766,072,156 (= f10's chord) and
   finds NO member (9/1 scanned to L = 640,674,684 — exactly generations
   1-5 below f10, theorem-consistent; 47/6, 53/12, 181273/40152 similarly
   complete). scripts/even_parity_check.py doubles every even-parity
   template to a QM'^2 - PL'^2 = 2 solution and scans those completely
   (0 in window, 0 in census range — consistent with the census having no
   even template). Cross-validation: the same scans at census-B
   re-discover every census member exactly. Hence within
   [151843970, 5766072158) the value C8(m) = 16 can fail ONLY if a NEW
   slope's first member (either parity) appears there. See
   output/known_slopes_finite_check.log, output/even_parity_check.log.
5. **f8 continued-fraction period completed** (K2058 amend (C)):
   scripts/cf_f8.py runs the CF of sqrt(D = PQ = 573403507703437533025)
   with native ints at ~1.4M steps/s and completes the period in ~10 s:
   **p = 14,097,669 (odd)**, so the norm-1 fundamental unit exceeds
   phi^(2p-1)/sqrt(5) > 10^5,892,542 and the same-orbit second f8 member is
   astronomically beyond any census. Cross-validated: D=640 (period 12),
   47/6 D=4096105 (period 112), 53/12 D=4032145 (period 103) all reproduce
   the K0317 published units exactly. The f8 member-1 mod-27 orbit
   (scripts/f8_orbit_mod27.py) cycles with period 9 over the same 3
   signature classes and never hits (19,0,0,19). See output/cf_f8.log,
   output/cf_f8_validation.txt, output/f8_orbit_mod27.log.
6. **20-type offset algebra and UNCONDITIONAL closed forms** (K2058 amend
   (G)): scripts/offset_algebra_20.py extends the pair-intersection
   verification to 20 types / 861 pairs including the 9/1 7th generation
   f11 = (105097193639, 152789440335, 188795672739, 218958897997)
   (first board m7' = 218,958,897,998) — ALL CHECKS PASS, and f11 has no
   cross-family 2-share either. scripts/closed_form_kterms.py verifies
   the general closed form for EVERY member of EVERY slope family:
   the 2-share |d| set is exactly {2AL, 2(3B/g)M, 2(A/g)M, 2BL} and the
   K-term thresholds are d + {AL, (3B/g)M, (A/g)M, BL}
   (S = d is unconditional); for 9/1 this is {2L, 2M, 18L, 6M} with
   thresholds {10L+M, 9L+2M, 18L+M, 9L+4M} — matching f9/f10/f11
   machine values exactly. scripts/center_distinctness.py proves the
   four center values are pairwise distinct UNCONDITIONALLY (a
   coincidence would force Qp^2 - Pq^2 ∈ {2,8}, excluded by an
   explicit mod-3 / negativity case analysis; verified symbolically on
   8295 reduced (A,B) and end-to-end on 10 real members), so the closed
   form needs no extra hypothesis. Conditional regime-11 machinery for
   the next window: K_f11(m) = 2*[max(0,m-236962014199) + max(0,m-275889750176)
   + max(0,m-380986943815) + max(0,m-389751454534)] (all thresholds above
   m7', inert in [m10, m7')), C11 = 10^4*82/21, c11 = 160 + 1764/41.
   See output/offset_algebra_20.json, output/closed_form_kterms.txt,
   output/center_distinctness.txt, output/gen6_91_verify.txt.

Also added: `scripts/pell_unit_cf.js` — BigInt continued-fraction Pell-unit
solver, calibrated on D0=10 (19+6*sqrt(10)), D0=61, and the 47/6 and 53/12
kernels D0=4096105 / D0=4032145, reproducing the K0317 foliation-report units
EXACTLY (periods 112 and 103). A 120 s probe did not reach the f8 KERNEL
period (D0 = 22936140308137501321, scale heuristic ~2.6e8), but the
family-relevant discriminant D = PQ was completed directly by cf_f8.py
(item 5), which supersedes the kernel search: f8 member 2 is out of reach
regardless of which order the period is taken in.

## Files

- scripts/census_reps_exact.js — primary exact enumerator (W1 loop)
- scripts/census_reps_w2_exact.js — independent exact enumerator (W2 loop)
- scripts/census_reps_float_legacy.js — original float enumerator (inexact
  above ~6.7e7; kept to document the 2^53 failure)
- scripts/brute_check.js — direct double-loop enumerator (small B)
- scripts/offset_algebra_17.py — pair-intersection structure verification
- scripts/normal_form_families.py — normal forms, slopes, members, mod-27
- scripts/depth5_search4.js, scripts/run_all_reps4.sh — 17-type depth-5 DFS
- scripts/f10_member6.py — 9/1 member 6 (f10) exact verification
- scripts/offset_algebra_19.py — 19-type pair-intersection verification
- scripts/mod27_signature_class.py — mod-27 signature class classification
- scripts/mod27_families_exclusion.py — the four known families never give (19,0,0,19)
- scripts/sig19_characterization.py — biconditional characterization of (19,0,0,19)
- scripts/eligible_slope_scan.py — eligible-slope (A <= 10000) window-complete exclusion
- scripts/known_slopes_finite_check.py — known-slope odd-parity window exclusion
- scripts/even_parity_check.py — known-slope even-parity window exclusion
- scripts/cf_f8.py — fast CF of D = PQ (f8 period p = 14,097,669)
- scripts/f8_orbit_mod27.py — f8 member-1 orbit mod 27 (period 9, 3 classes)
- scripts/offset_algebra_20.py — 20-type (incl. f11) pair-intersection verification
- scripts/closed_form_kterms.py — general closed form of 2-share offsets / K-term thresholds
- scripts/center_distinctness.py — unconditional pairwise-distinctness of the 4 center values
- scripts/gen6_91_verify.py — 9/1 generations 1-8 + mod-27 signature cycle (period 9)
- scripts/pell_unit_cf.js — BigInt CF Pell-unit solver (f8 kernel tool)
- output/census_152m_output.txt — the 17 templates + run summary
- output/census_calibration.txt — calibration and cross-check record
- output/offset_algebra_17.json, output/normal_form_families.txt
- output/depth5_all_reps.log, output/depth5_summary.json — 9-rep DFS record
- output/f10_member6.txt, output/offset_algebra_19.json,
  output/mod27_signature_class.txt, output/mod27_families_exclusion.txt
- output/sig19_characterization.txt, output/eligible_scan_10000_summary.txt,
  output/eligible_scan_1500.log
- output/known_slopes_finite_check.log, output/even_parity_check.log
- output/cf_f8.log, output/cf_f8_validation.txt, output/f8_orbit_mod27.log
- output/offset_algebra_20.json, output/closed_form_kterms.txt,
  output/center_distinctness.txt, output/gen6_91_verify.txt
- MANIFEST-sha256

## Reproduce

```sh
node --max-old-space-size=1000 scripts/census_reps_exact.js 152000000
node --max-old-space-size=1000 scripts/census_reps_w2_exact.js 152000000
python3 scripts/offset_algebra_17.py
python3 scripts/normal_form_families.py
node scripts/brute_check.js 3000
bash scripts/run_all_reps4.sh   # ~1-2 h single core
python3 scripts/f10_member6.py
python3 scripts/offset_algebra_19.py
python3 scripts/offset_algebra_20.py
python3 scripts/closed_form_kterms.py
python3 scripts/center_distinctness.py
python3 scripts/gen6_91_verify.py
python3 scripts/mod27_signature_class.py
python3 scripts/mod27_families_exclusion.py
python3 scripts/sig19_characterization.py
python3 scripts/cf_f8.py            # ~10 s; writes cf_f8.log
python3 scripts/f8_orbit_mod27.py   # ~19 s
python3 scripts/known_slopes_finite_check.py   # ~35 min (9/1 window scan)
python3 scripts/even_parity_check.py           # ~3 min
python3 scripts/eligible_slope_scan.py 10000 300000000  # ~5 min total
```

## Epistemic status

- 17-template census for max chord <= 1.52e8: finite complete enumeration,
  dual-independent, exact arithmetic. Not a claim about larger chords.
- f8 infinite family: UNIVERSAL (foliation theorem, D non-square).
- 9/1 members 1-5 identification: exact Pell algebra.
- Depth-5 (M1) extension to the 17-template catalog: machine proposition,
  conditional on the census range (all 9 reps found 0).
- f10 existence, m10, the C8 lower-bound term: UNIVERSAL (K2063).
- Known-slope window exclusion (both parities, up to f10's chord) and the
  eligible-slope (A <= 10000) window-complete scan: finite complete
  machine scans. Within [151843970, 5766072158), C8(m) = 16 can fail only
  via a NEW slope's first member — open, not proven absent.
- f8 same-orbit member 2 beyond 10^5,892,542: UNIVERSAL (CF period
  p = 14,097,669 of D = PQ).
- Closed form of 2-share offsets / K-term thresholds, S = d, and pairwise
  distinctness of the 4 center values: UNIVERSAL for every member of
  every slope family (K2058 amend (G)).
- mod-27 classification (exactly 4 classes), the (19,0,0,19) necessary
  conditions, slope-level obstruction, biconditional characterization:
  UNIVERSAL (K2064). Integer realizability of (19,0,0,19): OPEN (no
  3-adic local obstruction; requires a new eligible slope, A > 10000 for
  the C8 window).
- K(m) closed form and regime constants: conditional on the census range
  (regime 10/11 further conditional on no new slope below m10 / m7');
  offset-algebra structure machine-verified for all 136 / 171 / 861 pairs
  (17 / 19 / 20 types).
- Next-type prediction beyond 1.52e8: open. 9/1 member 6 is now EXACT
  (f10, max chord 5,766,072,157, K2063 — unconditional existence);
  unknown whether another new slope appears first.
