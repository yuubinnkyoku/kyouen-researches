# K8438 kit: Theorem TT-POS-4-12 - Conjecture TT-POSITIVITY proved for t in [4,12]

Kit for `research/knowledge/items/K8438-caps-m4row-ttpos.md`.
Proves K8406's Conjecture TT-POSITIVITY for every t with 4 <= t <= 12,
on the corrected (and sharp) domain a >= max(6, t+1).

## Main claim

For every integer t in [4,12], every integer a >= max(6, t+1)
(t=4: a >= 6; t in [5,12]: a >= t+1), and every integer
v >= floor((a-1-t)/t) + 1:

    NumL_a(a,t,v) > 0.

Together with K8406 (t in {1,2,3}) this proves Conjecture TT-POSITIVITY
for all t in [1,12].

## Proof structure (machine-verified here)

- (P1) NumL = W*Q (K8406 T-FACTOR, published hand proof; re-verified
  per (t,a) by exact polynomial division, G1).
- (P2) W > 0 on the integer domain (hand: tv-m >= tv-(a-1-t) >= 1;
  G5).
- (P3) Substitution z := tv-(a-1-t): integer v >= thr+1 gives integer
  z >= 1, and every factor of the published Q formula becomes an
  integer linear form in (a,z), so G_t(a,z) := Q_{a,t}(v)|_{tv=a-1-t+z}
  is an integer bivariate polynomial (G2 cross-checks against the
  univariate Q formula on a 4080-point grid).
- (P4) Coefficients: for t in [5,12] every z-coefficient D_{t,k}(a) >= 0
  for all integers a >= t+3, with lead [z^{t-1}]G = 3t(a-5) > 0
  (G3 also verifies the lead identity, consistent with K8417 Q-LEAD:
  3t^t(a-5)/t^{t-1} = 3t(a-5)).  For t=4 the coefficients are >= 0 for
  all a >= 6 (the z^2 coefficient (a-6)(a-4)-type vanishes at a=6).
  Hence G > 0 for integers z >= 1, a >= t+3 (t=4: a >= 6).
- (P5) Exceptional rows a = t+1, a = t+2 for t in [5,12] (threshold+1
  = 1 there): Q_{a,t}(v) > 0 for all integers v >= 1 (G4).
- (P6) Conclusion (G5 census: 19,174 checks incl. sparse a=200/500/1000).
- Each positivity claim in G3/G4 is proved by a recursive monotonicity
  certificate: p(a) >= 0 for all integers a >= A0 follows from lead(p)>0,
  a recursive certificate that p' > 0 on all reals >= A1, p increasing
  on [A1,inf), and direct exact evaluation on [A0, max(A1,A0)].  This
  is a complete decision method (no floating point, no root sampling).

## Domain refinement (G6)

- The literal "a >= 6" phrasing of TT-POSITIVITY is FALSE: recorded
  counterexamples NumL(5,4,v) < 0 for all v >= 1 (t=4, a=5=t+1),
  NumL(6,10,1) = -50803200 (a=6 <= t), NumL(t,t,1) < 0 for t in {6,7}.
  At a=t every v=0 is a structural zero (t4 prefactor t-a=0 and every
  other term carries a tv factor); NumL(t,t,1) > 0 for t in [8,12].
- The corrected domain a >= max(6,t+1) coincides exactly with the
  K8406 G3 census domain (t in [1,10], a in [max(6,t+1),40],
  v in [thr+1,60]: exactly 18306 points, count re-verified in G6).

## Contents

- `scripts/verify_ttpos.py` - self-contained verifier (stdlib only,
  exact int/Fraction arithmetic, deterministic, fail-closed).
- `output/ttpos_verification.json` - gate results.
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_ttpos.py             # normal run, exit 0 = ALL PASS
python3 scripts/verify_ttpos.py --self-test # tamper detection (6/6 expected)
```

## Result

6 gates ALL PASS, 23,561 checks, ~4.2 s, deterministic (output md5
6bad9b5da26f30649398fd0cbc567444, byte-identical across runs).
Tamper detection 6/6 (Q formula t-factor drop, engine +1, coefficient
bound corrupted to a=t+2, exceptional-row start corrupted to v=0,
threshold off-by-one, boundary counterexample flip).

Gates: G1-TFACTOR 197 (exact division NumL/W, quotient equals the
published Q formula, t in [4,12] x a in [domain, t+22]),
G2-BSUB 4,080 (bivariate G vs univariate Q on grid),
G3-COEF 72 (all 72 z-coefficient nonnegativity certificates + lead
identities), G4-EXC 16 (exceptional rows), G5-CENSUS 19,174,
G6-BOUNDARY 22.

## Development notes (errors caught during construction)

- The first implementation of the univariate Q formula dropped the
  factor t on the C_t term; the G2 cross-check grid caught it because
  the two sides then disagreed everywhere except where
  (a-t-2v)*C_t = 0.  (The bivariate build was correct.)
- NumL_poly initially had a spurious v factor and sign error in the t4
  term; caught by G1 (division quotient mismatch at t=4, a=6).
- The census count formula initially used 61-thr instead of 60-thr
  (off-by-one against the recorded 18306).
