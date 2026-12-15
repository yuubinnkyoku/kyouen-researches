# zn2tie: Z^n exact 2-tie classification + general rank-2 lattice band criterion (K2375)

Session: 2026-12-15 s0 fast lane (0330z session, second deliverable).
Decides K2374 next-task (c): the Z^n tie-direction classification.

## Propositions

- **P1 ROW-IDENTITY** (general rank-2 lattice L = Zd + Zu, pair {0,d},
  d primitive in L):
  `A(t*u + k*d) = d2*(k + t*rho - 1/2)^2 + t^2*h2 - d2/4`
  with d2 = d.d, rho = (u.d)/d2, h2 = |u|^2 - (u.d)^2/d2 >= 0,
  A_p = p.(p-d). Ambient-dimension-free (verified in Z^2 and Z^3);
  the k-square completion makes the u-representative choice invariant.
- **P2 F-SYMMETRY**: `dist(x +- 1/2, Z) = 1/2 - dist(x, Z)` for all
  real x, hence row minima obey M(-t) = M(t) and the witness band is
  symmetric: T- = -T+.
- **P3 LAT-BAND-CRITERION**: over L the exact-2-tie witness band is
  nonempty <=> min_{t>=1} M(t) > 0, i.e. for all t >= 1 with
  t^2*h2 <= d2/4: `d2*(1/2-dist(t*rho,Z))^2 + t^2*h2 > d2/4`.
  The exact T+ = min_{t>=1} M(t)/(2*t*(v.u)) matches an independent
  coordinate-box brute force (lattice membership by determinant
  divisibility; the brute never uses rho/h2/row machinery).
- **P4 COR-THALES-ONLY**: band nonempty <=> min off-pair A > 0, i.e.
  whenever any witness exists the Thales circle (lambda=0) is itself
  a witness (the band is symmetric around 0). Verified on census.
- **P5 ZN-2TIE (main theorem, any n >= 1)**: pair {q1, q1+d} in Z^n
  admits an exact 2-tie <=> d2 = 1 (axis unit vector).
  - (<=) Thales witness: off-pair
    A = (|p-q1|^2 + |p-q2|^2 - 1)/2 >= 1/2 > 0 (lambda_1(Z^n) = 1).
  - (=>) explicit O(1) certificates:
    - g >= 2: midrow killers q1 + k*(d/g): A < 0 and p-m parallel to
      d, so phi_w = A < 0 for EVERY w (w ⟂ d).
    - g = 1, d2 >= 2: for any i with d_i != 0 (a = |d_i| >= 1),
      e_i is not parallel to d, so L = Zd + Ze_i is rank 2 and
      the row-(+-1) minimizers
        p+ = q1 + e_i + k*.d, k* = round(1/2 - d_i/d2)
        p- = q1 - e_i + k'.d, k' = round(1/2 + d_i/d2)
      satisfy A = 1 - a <= 0, are off-pair, and
      (p+ - q1) + (p- - q1) - d is parallel to d, hence for every
      witness sphere (center q1 + d/2 + w, w ⟂ d):
        phi_w(p+) + phi_w(p-) = 2*(1-a) <= 0.
      So one of p+- is a strict violator, or (a = 1) both are extra
      ties. Row-1 closed form: M(1) = 1 - |d_i| (kit-verified).
  - Consequence: TIEDIR(Z^n) = the 2n axis directions; every other
    tie direction is a domain/sublattice phenomenon.
- **P6 SHORTEST-CONVERSE-FALSE**: in a general rank-2 lattice
  "d shortest => band nonempty" (Thales margin d2/2) but the converse
  fails: L = Z(2,0)+Z(0,1), pair {0,(2,0)}: band = (-1/4, 1/4)
  although (0,1) is shorter than (2,0). Orthogonal family
  Z(D,0)+Z(0,h): band always nonempty with T+ = h/(2D). The same
  pair has no 2-tie in Z^2 (midrow (1,0) in Z^2, A = -1): passing to
  sublattices creates 2-ties, the lattice analogue of K2374's domain
  phenomena.
- **P7 K2372/K2374 crosswalk**: for primitive d in Z^2 the criterion
  T+ equals the K2372 closed form (1 - s1*(d2 - s1))/(2*d2); the n=2
  census re-derives the K2374 TRICHOTOMY structure (d2=1 units:
  Thales; sign vectors: a=1 extra ties at lambda=0; everything else:
  strict violators or midrow), and box-brute band nonempty over Z^2
  <=> d2 = 1.

## Files

- scripts/zn2tie.py: self-contained, stdlib only, Fraction only,
  no float, no randomness, no time dependence.
- output/run{1,2,3}.log: three runs, byte-identical status lines
  (sha256 7e4fcf46...), ZN2TIE_OK checks=612448 failures=0.
- output/run{1,2,3}.err: empty (stderr clean).
- output/zn2tie-log.json: per-part check counts (byte-identical
  across runs).
- MANIFEST-sha256: sha256 of the other files (excludes itself).

## Run profile

- ~6.2 s per run (single core, CPython).
- checks=612448 failures=0; part A 605120 (row identity Z^2+Z^3
  censuses + F-symmetry), part B 1984 (criterion vs independent
  brute, 0 skipped boxes, 320 nonempty bands), part C 3457
  (certificates over Z^2 and Z^3 censuses + translation spot
  checks), part D 35 (sublattice phenomena), part E 248 (Z^2
  crosswalk), part F 1932 (w-grid sum identity in Z^3).

## Disclosed development bugs (both test-side, no false PASS)

1. extgcd returned g = -1 for negative inputs (v primitive check
   failed for 24 of 48 d in the K2372 crosswalk); fixed by sign
   normalization. Detected by the kit's own assertion before any
   publication.
2. Translation spot-check mixed coordinate frames (used the offset
   certificate p0 where the translated point q1+p0 was meant);
   fixed. Detected by the kit's own assertion.

## Epistemic state

Hand proofs for P1-P7 as stated; machine checks corroborate
identities, criteria, certificate values, and brute agreement on
finite censuses (boxes are corroboration; the theorem's negative
direction is covered for ALL w and ALL lambda by the explicit
certificates, not by box search). 11x11 empty board remains UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); scheduled-task run, no access to the user's
computer.
