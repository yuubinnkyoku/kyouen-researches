# caps-m4row-ttpositivity-20270101 (K8407)

TT-POSITIVITY-T18: complete sign determination of NumL_a(a,t,v) for all t in
[1,8]. Fast lane, 2027-01-01 (0730z session, part 3).

## Theorem TT-POSITIVITY-T18 (universal)

For all integers t in [1,8], a >= max(6, t+1):

    NumL_a(a,t,v) = 0  iff  0 <= v <= floor((a-1-t)/t),
    NumL_a(a,t,v) > 0  for  v >= floor((a-1-t)/t)+1.

This proves the TT-POSITIVITY conjecture of K8406 for every t <= 8 (K8406 had
proved t in {1,2,3}; census support t in [1,10]) and, combined with K8406
BOARD-ZEROS, fully determines the sign of NumL_a(a,t,v) on all integer v >= 0
for t <= 8.

## Proof structure (hand + machine-complete certificates)

1. (H1, K8406 T-FACTOR) NumL_a(a,t,v) = W_{a,t}(v) * Q_{a,t}(v),
   W = prod_{m=0}^{a-1-t}(tv-m), deg_v Q = t-1.
2. (H2) Threshold substitution s := tv-(a-t). For integer v,
   v >= floor((a-1-t)/t)+1 iff s >= 0, and then W > 0 (each factor
   tv-m >= (a-t)-(a-1-t) = 1). So NumL > 0 iff P_t(a,s) > 0 where
   P_t(a,s) := t^{t-1} * Q_{a,t}((a-t+s)/t), a polynomial in s of degree t-1
   whose coefficients c_{t,i}(a) are pinned integer polynomials in a of
   degree <= t (verified in G1 as complete bivariate identities:
   grid (t+2) x (t+1) exceeds the pinned degrees (t, t-1)).
3. (M2, G2-CERTS) For every (t,i) a Taylor certificate exists at an integer
   base b in [6,14]: c_{t,i}(b+x) has all coefficients >= 0 and positive
   constant term, which proves c_{t,i}(a) > 0 for ALL a >= b. Hence
   P_t(a,s) > 0 for all s >= 0 and a >= A_t := max_i b_{t,i}.
   Found bases: t<=4: all 6 (manifest factorizations); t=5: A=7; t=6: A=8;
   t=7: A=9; t=8: A=10.
4. (M3, G3-EXCEPT) The only pairs with max(6,t+1) <= a < A_t are
   (a,t) = (t+1, t), t in [5,8]. For each, P_t(t+1, s) has a Taylor
   certificate at s_min = t-1 (the smallest admissible s), closing every
   exception: P_t(t+1, s) > 0 for all s >= t-1.
5. (M4) G4-ENGINE re-checks the full sign determination on the independent
   integer engine (finite support); G5-WPOS re-checks W > 0 beyond the
   threshold.

## Verifier

`scripts/verify_ttpositivity.py` (stdlib only, exact Fraction arithmetic,
deterministic, fail-closed). Gates (ALL PASS, ~4 s):

- G1-SUBST 328: pinned s-coefficients vs the T-FACTOR Q formula, complete
  bivariate identities per t (grid exceeds pinned degrees).
- G2-CERTS: Taylor certificate search per (t,i), bases recorded; t<=4 all 6.
- G3-EXCEPT: the four exceptions (6,5),(7,6),(8,7),(9,8) closed at
  s_min = 4,5,6,7 (all Taylor coefficients positive).
- G4-ENGINE 19,736 positives / 0 violations: full sign census on the engine,
  t in [1,8] x a in [max(6,t+1),45] x v in [0,70].
- G5-WPOS 9,734: W > 0 beyond threshold.
- Tamper T1..T6: pin corruption, engine +1, threshold shift, pin negation,
  wrong s_min, extra W factor - all detected (fail-closed).

## Relations

- Proves the TT-POSITIVITY conjecture of K8406 for t in [1,8].
- Depends on K8406 T-FACTOR (the Q formula and BOARD-ZEROS).
- OPEN: t >= 9 (the same certificate method applies per t; a uniform-t
  proof would need structural bounds on the c_{t,i}); Q_{a,t} closed forms
  for t >= 4; LOW-DIAG-NONNEG-V4 for j >= 6 (now the only remaining piece,
  since DK-ZEROS handles all structural zeros).
