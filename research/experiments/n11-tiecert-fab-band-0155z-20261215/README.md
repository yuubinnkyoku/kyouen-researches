# tiecert-fab-band (K2367 kit, 11x11 long lane)

General, domain-independent exact-2-tie certificate engine for an
arbitrary lattice pair {q1, q2} and arbitrary rational witness shift
lambda. Implements K2364 next-task (d) (the F(a,b) non-interference
certificate on the 11x11 long lane) and K2366 next-task (d) (the
band-endpoint O(1) test), cross-validates the general engine against
the published K2364 (tm2-log.json) and K2366 (band-log.json) machine
results, then applies it to the 11x11 board {0..10}^2 as a band
census (new computed knowledge).

## Framework (exact arithmetic only: Fraction + Q(sqrt(D)); no floats)

- DISK IDENTITY: for every p in Z^2 and shift lambda,
  |p-s|^2 - R^2 = A_p - 2*lambda*B_p with d = q2-q1, v = (-d_y, d_x),
  m = (q1+q2)/2, A_p = (p-q1).(p-q2), B_p = v.(p-q1),
  s = m + lambda*v, R^2 = d2/4 + lambda^2*d2. {q1, q2} is an exact
  2-tie over domain D at lambda iff q1, q2 in D and
  A_p - 2*lambda*B_p > 0 for every other p in D. K2364 theorem A's
  F(a,b) = 4*A_p + (d^2+16)*(a-1) is the special case
  lambda = lambda0 = -(d2+16)/8 with B_p = a-1.
- ROW PARAMETERIZATION: B_p takes values t in g*Z (g = gcd(d)); on
  row t, p = p0(t) + b*dp and A_p is an integer quadratic in b whose
  unconstrained real minimum is exactly t^2/d2 - d2/4 (identity). Any
  row with a disk point lies in the REAL WINDOW
  [d2*(lam - sqrt(lam^2+1/4)), d2*(lam + sqrt(lam^2+1/4))]
  (exact integer surd floors); one-sided domains (metallic H) whose
  row vertex lies above the real boundary additionally satisfy the
  tighter BOUNDARY WINDOW (a QS-quadratic in t, rational-enclosure
  superset then exact per-row check). The per-row feasible lattice
  minimum of A is O(1) (vertex neighbours + endpoints), so the band
  endpoints
      T_minus = max{A_p/(2*B_p) : p in D, B_p < 0}  (origin-seeded),
      T_plus  = min{A_p/(2*B_p) : p in D, B_p > 0}  (phi_+ termination)
  and the disk enumeration are exact and need only a handful of rows
  even for the huge metallic instances (structural improvement over
  re-running a disk sweep).
- NON-PRIMITIVE d (g >= 2): intermediate segment points have
  A < 0, B = 0, so they lie strictly inside every witness disk: the
  band is empty for any convex domain containing the pair (midrow
  argument; machine-checked).
- LAMBDA0-MARGIN: lambda0 - (-q1.q2/2) = margin/2 identically for
  every pair (margin = q1.q2 - (d2+16)/4). On the metallic domain the
  origin binds T_minus (ORIGIN-EDGE), hence lambda0 in band iff
  margin > 0; on the 11x11 board this is measured, not assumed (B2).

## Parts

- selftests: surd floors, QS sign/floor, quadratic root windows vs
  brute; engine band vs brute on Board(6) (all 1176 pairs); engine
  disk scan vs independent column-wise brute on small metallic
  instances (20 shifts).
- part A: identities (disk, row, real-min, margin, midrow, Lagrange).
- part X1: K2364's 22 brute instances re-certified by the general
  engine: exact tie/violator lists reproduced.
- part X2: K2366's 180 band rows reproduced: t_low/t_high/nonempty/
  lam0_in/margin exact match, including mirror amax_hi (44 rows).
- part X3: K2366's 350 disk-scan rows: verdicts from the engine's
  own band; the 328 complete rows' tie/strict counts match exactly;
  the 22 incomplete rows are verified by direct O(1) witnesses.
- part B1 (new): 11x11 board band census over all C(121,2) = 7260
  pairs. g = 1: 4492 pairs, band non-empty 220, lambda0 in band 20
  (det >= 0 pairs only: pos 10/1968, zero 10/299, neg 0/4993).
  g >= 2: 2768 pairs, ALL midrow-violating (band empty). margin > 0
  on 5912 pairs.
- part B2 (new): the ORIGIN-EDGE law is near-absent on the board
  (origin binds T_minus on 2/4993 negative-B pairs, T_plus on
  1/1968 positive-B pairs) and the lambda0-MARGIN law
  (lambda0 in band iff margin > 0) holds only 1364/7260 (= 31/165).
  The law is a metallic-domain-specific law, not a board law; board
  certificates must compute band endpoints directly.
- part B3 (new): measured cost on a fixed 303-pair sample: engine
  verdict == brute verdict 303/303; evaluations engine 53999
  (15706 rows) vs brute 36663, ratio 4909/3333 (~1.47). On a
  bounded board the row certificate is MORE expensive than point
  evaluation; its value is domain-independence, unbounded domains
  and theory.

## Script

`scripts/tiecert.py` - stdlib only, no floats. Usage:
`python3 tiecert.py expected_metallic.json <out.json>` (~6-7 s/run).
`scripts/expected_metallic.json` - expected K2364/K2366 rows
(source git blob SHAs recorded in the file).

## Output

- run{1,2,3}.log: `TIECERT_OK checks=32958 failures=0`
  (byte-identical across the 3 runs; stderr empty).
- tiecert-log.json: machine-readable log. Epistemic header: the
  11x11 empty board is UNKNOWN; no game verdict is consumed or
  produced by this kit.

## Development bugs disclosed and fixed

All three were caught by the kit's own cross-validation parts
(X1/X2/X3) and the Board(6) brute selftests:

1. QS.sign() missed a sign case (x > 0, y < 0 comparison).
2. Board.brange() lower end computed as -(c0 // dc) instead of
   ceil((0-c0)/dc).
3. mirror amax_hi used a fixed-offset coordinate transform;
   replaced by directly solving the (e1, e2)-coordinates of the XY
   point (a = det(p,e2)/det(e1,e2), b = det(e1,p)/det(e1,e2)).
