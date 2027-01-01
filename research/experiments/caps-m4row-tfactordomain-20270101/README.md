# caps-m4row-tfactordomain-20270101

K8423 T-FACTOR-DOMAIN / T-FACTOR-UNIV kit (0830z fast lane, 2027-01-01).

## What this settles

K8406 published Theorem T-FACTOR with domain claim "all integers a >= 2,
1 <= t <= a-1", but its machine gate G1 only checked a >= 6. K8417 observed
integer-point failure witnesses (t,a,v) = (1,2,1), (1,3,2), (2,3,2) and
flagged the domain claim for re-confirmation. This kit settles the domain
exactly, repairs the claim in the strongest possible form, and pins the
failure structure:

1. **DIVISIBILITY (universal)**: W_{a,t}(v) = prod_{m=0}^{a-1-t}(tv-m)
   divides NumL_a(a,t,v) as a polynomial in v for ALL a >= 2, 1 <= t <= a-1.
   The K8406 covering argument is valid universally; only the quotient
   formula was domain-limited.

2. **T-FACTOR-DOMAIN (universal)**: the published quotient formula Q_pub is
   exact (NumL/W == Q_pub as polynomials) **iff a >= 4**. The failure set is
   exactly F = {(1,2), (1,3), (2,3)} (machine-complete for a in [2,50],
   hand proof for all a). This makes the K8404 T1-CLOSED-FORM boundary
   (t=1 valid iff a >= 4) a special case of a structural t1/t2 term-quotient
   condition, not a t=1-specific accident.

3. **T-FACTOR-UNIV (corrected universal theorem)**: with the single
   modification
     A*_{t,a} = prod_{i=max(0,min(4-t,a-t))}^{3}(tv-i),
     B*_{t,a} = prod_{i=max(0,min(4-t,a-t))}^{2}(tv-i),
   the identity NumL = W * Q* holds for ALL a >= 2, 1 <= t <= a-1, where
   Q* = (4A* + 2(t-1)t B*) L_t + t(a-t-2v) C_t - 2 D_{a,t} - (t-1)t E_{a,t}.
   For a >= 4, min(4-t, a-t) = 4-t, so Q* = Q_pub: the published formula is
   recovered exactly on its valid domain and extended to a in {2,3}.

4. **Failure structure (pinned)**: true quotients
     (1,2): NumL_2(2,1,v)/v         = 4v^3 - 24v^2 + 40v - 21
     (1,3): NumL_3(3,1,v)/(v(v-1))  = 4v^2 - 24v + 30
     (2,3): NumL_3(3,2,v)/(2v)      = 8(v-2)(2v-1)^2
   difference polynomials (exact factorizations)
     (1,2): NumL - W*Q_pub = 4v(v-3)(v^2-3v+1)
     (1,3): NumL - W*Q_pub = 4v(v-1)(v-3)^2
     (2,3): NumL - W*Q_pub = 64v(v-1)^3
   witnesses (1,2,1): -1 vs -9, (1,3,2): -4 vs -12, (2,3,2): 0 vs -128,
   and accidental integer coincidences of the two sides exactly at
   (1,2): v in {0,3}; (1,3): v in {0,1,3}; (2,3): v in {0,1}.

5. **Corollaries survive**: BOARD-ZEROS and DK-ZEROS hold for ALL a >= 2
   (a in {2,3} verified directly on the engine, no T-FACTOR needed), so the
   K8406 corollaries are unaffected by the domain repair.

## Hand proof skeleton (per-term multiset bookkeeping)

Write each of the six NumL terms as a product of linear forms (tv-m) using
N-j = tv-(j-t), and take multiset differences against W's exponent interval
[0, a-1-t] (the linear forms are pairwise coprime, so quotients are
products over multiset differences):

- t3, t4, t5, t6: the claimed quotients -2tv*C, (a-t)t*C, -2D, -(t-1)t*E
  arise for ALL a >= 2 (the j-ranges [1,a-1] and i-ranges always cover
  [0, a-1-t] with the correct leftovers [1-t,-1] / [a-t,a-1] / [a-t,a-2]).
- t1, t2: the quotient is
  [max(0,min(4-t,a-t)), 3] resp. [max(0,min(4-t,a-t)), 2] (times the
  negative-part L exponents [4-t,-1] when t >= 5). For a >= 5 the j-part
  [4-t, a-1-t] absorbs [0, a-1-t] and the i-part survives whole; for a = 4
  the j-part is empty and the leftover is exactly [4-t,3]/[4-t,2]; for
  a <= 3 the leftover is [a-t,3]/[a-t,2] instead, which is the sole source
  of the domain defect. Q* == Q_pub iff a >= 4; for the three pairs
  a <= 3 the difference Q*-Q_pub = L*P*[4A+2(t-1)tB] (P = the extra factor
  product) is nonzero by direct evaluation.

## Verification

`scripts/verify_tfactordomain.py` (stdlib only, exact Fraction arithmetic,
deterministic, fail-closed). 7 gates ALL PASS (~94 s, 51,150 checks),
byte-identical re-run (output md5 28564df2b66cf693e3008c6ec7f0c7da):

- G1-DIV 1225: exact division remainder zero, all (t,a), a in [2,50].
- G2-UNIV 1225: quotient == Q* (corrected formula) for ALL a in [2,50].
- G3-DOMAIN 1225: quotient == Q_pub iff a >= 4; failure set exactly F;
  true-quotient pins; factored forms; difference-polynomial factorizations.
- G4-TERM 4680: per-term quotient identities (the multiset bookkeeping)
  for all six terms, all (t,a), a in [2,40].
- G5-ENGINE 39780: independent integer path; engine == W*Q* everywhere;
  engine == W*Q_pub exactly off F (coincidences pinned); witness pins.
- G6-ZEROS 2762: BOARD-ZEROS + DK-ZEROS for ALL a in [2,30] (small-a direct).
- G7-INTERP 153: independent polynomial path via Newton interpolation from
  engine values (deg_v NumL <= max(a,4) note: deg_v NumL_2(2,1,v) = 4 > a).

Tamper tests 7/7 detected (published-lower-limit corruption for a<=3, true
quotient +1, witness +1, engine +1, polynomial +1, domain boundary a>=5,
per-term t5 corruption). check.py/build.py not run (PC unreachable,
scheduled task).
