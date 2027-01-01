# 2027-01-01 0830z fast lane (continued 4): J2-BIVAR + LEADFLIP + VDIR (K8430)

## Context

Direct continuation of K8429 (J2-ROW-CLOSED, commit f739829).  The K8429
log left open problem (d): compress the per-(a,v) closed form of the j=2
slice into a bivariate two-base form, and the v >= 4 region was completely
unexplored (K8429 closed v in {0,1,2,3} only).

## What was done

1. **Per-v collapse structure**: for fixed v, every term of the K8429 form
   is poly(a)poly(v)(v+1)^(a-j) or poly(a)poly(v)v^(a-m), so
   D_v(a) = (v+1)^(a-6) P_v(a) + v^(a-3) Q_v(a) with P_v, Q_v quartic in a
   (10 unknowns, solved exactly from a in [5,14] for each v in [2,12]).

2. **v-direction fitting**: p_i(v), q_i(v) are v-polynomials.
   p_0, p_3, p_4, all q_i fit at v-degree <= 5, but **p_1, p_2 required
   v-degree 6** (degree-5 fit failed - the actual dev-time error, now
   permanently detected by kit tamper T2).  All 10 coefficients verified
   on v in [9,12] beyond the fit window v in [2,8].

3. **Symbolic derivation (sympy, data-analysis env)**: rebuilt the K8429
   closed form symbolically and classified every expanded term by whether
   term/(v+1)^(a-6) or term/v^(a-3) is a polynomial.  All terms classify
   (0 unclassified); the derived P (deg_a 4, deg_v 6) and Q (deg_a 4,
   deg_v 3) match the fitted coefficients exactly.  **Dev-time error**:
   the first symbolic run reported "P mismatch" with difference
   -8.88e-16*a*v^3 - a float contamination from Python int division
   (84/6 -> 14.0) inside the e2 polynomial helper; sympy Integer coercion
   fixed it.  Numeric substitution checks were passing all along, so the
   float was symbolic-processing-only.  Lesson: in exact-identity work,
   check atoms(Float) before trusting a mismatch report.

4. **LEADFLIP**: p_4(v) = (v^2/8)(v^3-3v^2-3v-1).  The cubic has its
   unique real root at v* = 1+cbrt(4)+cbrt(2) in (3,4) (shifted form
   w^3-6w-6, Cardano check).  So the a^4-coefficient of P is negative
   exactly on v in {1,2,3} and positive for all v >= 4.

5. **VDIR-DICHOTOMY**: v <= 3 rows are eventually negative (K8429
   A_1=3, A_2=4, A_3=32); v >= 4 rows are eventually positive (the
   exponential part (v/(v+1))^(a-3)(v+1)^3 Q_v vanishes, P_v ~ p_4 a^4
   with p_4 > 0).  The v-direction staircase terminates at v=3.

6. **A5-NEG**: at a=5 the form collapses to a single v-polynomial:
   (v+1) D_v(5) = -8v(7v^3+11v^2+v-3) < 0 for all v >= 1
   (g5(1)=16, g5' = 21v^2+22v+1 > 0).  The a=5 row (k=4, the smallest
   AK1-UNIV row) is universally negative in v.  Engine-tied exactly.

7. **NEGFUN (machine certificate)**: for every v in [4,60],
   D_v(a) < 0 iff a = 5.  a in [6,999] enumerated exactly (Fraction),
   a >= 1000 by monotone inequality certificate
   (P_v(a) >= (p4/2)a^4, exp part <= (p4/4)a^4).  All 57 certificates
   pass.  Sign map of the j=2 slice is now complete except the
   un-enumerated finite part for v >= 61.

## Kit

research/experiments/caps-m4row-j2bivar-20270101/: 7 gates ALL PASS,
58,744 checks, ~7.0 s, deterministic (output md5
3a72a858220c1d3fd1791c1958c573e8), tamper detection 8/8.

## Notes and caveats

- J2-BIVAR is proved as a consequence of K8429's closed form (which is
  itself proved); the symbolic classification is the proof of the
  consequence, the per-v pins and numeric grids are cross-checks.
- J2-NEGFUN is universal in a for each v in [4,60] but only enumerated
  up to v=60; v >= 61 is eventual-positive by VDIR but the finite part
  is not enumerated (open problem (a)).
- check.py / build.py not run (scheduled task, no PC access).
- 11x11 empty board remains UNKNOWN; verdicts not consumed; WIN/LOSS
  judgment is the chain owner's prerogative.

## Next

- Open (c): apply the same bivariate method to the j=3 row (k=a-2),
  where STIR-TOP needs a 4-coefficient version (S(a+2,a-2)).
- Open (d): structural origin of the a=5 factorization coefficients.
- K8430 slot to be re-confirmed against latest main before push
  (parallel lanes).
