# 2027-01-01 0830z fast lane (continued 5): J3-ROW-CLOSED + LEADFLIP-J3 (K8432)

## Context

Immediately after publishing K8430 (J2-BIVAR, commit b5314a56), the open
problem (c) was to apply the same bivariate method to the j=3 slice
(k=a-2 row).  This required a 4-coefficient Stirling reduction and a
top-4 coefficient pipeline over the six NumL product terms.

## What was done

1. **STIR-TOP4**: Delta^{a-2}P(0) needs [t^{a-2}], [t^{a-1}], [t^a],
   [t^{a+1}] with S(a+1,a-2) = C(a+1,4)+10C(a+1,5)+15C(a+1,6)
   (S(n,n-3) standard).  Pinned against direct forward differences.

2. **Top-4 coefficient pipeline (sympy)**: each NumL term is a product of
   factors Prod(t*c - r); its top-4 t-coefficients are
   c^n(-1)^s e_s{r/c}, s=0..3, with e_s built as a-polynomials via
   Newton's identities from Faulhaber sums (symbolic upper bound a-1).
   Products convolve top-4 lists; degree alignment shifts degree-a
   factors by one against degree-(a+1) factors.
   **Dev-time errors**: (1) fac_lin returned length-2 lists (IndexError);
   (2) the first version added degree-a and degree-(a+1) terms without
   the shift (11/66 pass -> after alignment fix 66/66);
   (3) sp.expand does not expand binomial() - had to use explicit
   polynomial formulas for C(a+1,k);
   (4) the two-base classification needed base (v+1)^(a-7), not (a-4):
   A1's s=3 factor reaches (v+1)^(a-7).

3. **J3-ROW-CLOSED**: D_j3(a,v) = (v+1)^(a-7) P3(a,v) + v^(a-4) Q3(a,v),
   P3 deg_a 6 / deg_v 7 (42 terms), Q3 deg_a 6 / deg_v 4 (30 terms).
   Cross-checked: per-v 14-unknown pins solved exactly for v in [1,12]
   (168 coefficients match), engine grid 256/256.

4. **LEADFLIP-J3**: p3_6(v) = (v^3/48)(v^3-3v^2-3v-1) = (v/6) p4(v) -
   the SAME cubic as j=2 governs the a^6 lead; q3_6(v) = -(v-1)^3/48.
   Same v*-boundary 1+cbrt(4)+cbrt(2); VDIR-J3 dichotomy identical.

5. **J3-SIGN (certificates)**: v=1 iff a>=11; v=2 iff a>=19; v=3 iff
   a>=50; v in [4,25] positive for ALL a>=5 (empty negative set).
   a in [5,999] enumerated exactly per v, a >= 1000 closed by monotone
   inequality certificates.  Thresholds 19 and 50 reproduce K8401
   STAIR-T0's A_3(v=2) and A_3(v=3) exactly (independent re-derivation,
   now universal over a >= 5 with the small-a side proved positive).
   v=1 threshold 11 is new (outside their v >= 2 domain).

## Kit

research/experiments/caps-m4row-j3row-20270101/: 6 gates ALL PASS,
25,532 checks, ~4.6 s, deterministic (output md5
7117064e688c52644ed34144a0ab29d5), tamper detection 7/7.

## Notes and caveats

- J3-ROW-CLOSED is machine-derived (symbolic pipeline) and pinned; the
  derivation is a proof modulo the K8400/K8406 engine definition, same
  epistemic status as K8430's J2-BIVAR.
- J3-SIGN is universal in a for v in [1,25]; v >= 26 un-enumerated
  (open (a)).
- check.py / build.py not run (scheduled task, no PC access).
- 11x11 empty board remains UNKNOWN; verdicts not consumed; WIN/LOSS
  judgment is the chain owner's prerogative.

## Next

- Open (b): j=4 slice with STIR-TOP5 (S(n,n-4) formula) and a top-5
  pipeline; a-degree grows as 2(j-1).
- Open (c): prove the universal-j LEADFLIP pattern
  (a^{2(j-1)} coeff = (v^j/c_j) f(v)).
- Open (d): theory of the threshold growth A_v^{(j)}.
