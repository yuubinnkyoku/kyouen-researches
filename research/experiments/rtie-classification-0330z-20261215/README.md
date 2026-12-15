# rtie: exact r-tie classification over unrestricted lattices (K2376)

Session: 2026-12-15 s0 fast lane (0330z session, third deliverable).
Decides the r-side of K2375 next-task (b) for Z^2 and Z^3.

An EXACT r-TIE over Z^n: a sphere whose boundary contains exactly
r lattice points and whose open interior contains none. (r = 2 is
exactly the K2374/K2375 exact 2-tie.)

## Propositions

- **P1 CHORD-MIDPOINT / PARITY-BOUND (hand)**: if p, q are distinct
  lattice points on a sphere (center c, radius R), the chord
  midpoint m = (p+q)/2 satisfies |m-c|^2 = R^2 - |p-q|^2/4 < R^2.
  Hence a same-parity pair (p = q mod 2, m a lattice point) is
  strictly inside, so an empty sphere's boundary points have
  pairwise DISTINCT parities and **r <= 2^n**. Equality is achieved
  by the axis unit k-cube corners (2^k points, any k <= n): the
  cube-circumcenter sphere is empty with exactly 2^k lattice points
  on it (verified n in {2,3,4}, k <= n).
- **P2 R-TIE-Z2 (hand)**: over Z^2 the achievable r are EXACTLY
  - r = 2: axis unit pair (a THIRD independent proof of the K2374
    main theorem, this time via covering radius: nearest lattice
    point by coordinate rounding is within sqrt(2)/2, so an empty
    circle has R <= sqrt(2)/2; any 3 boundary points are pairwise
    <= sqrt(2), and any 3 lattice points with pairwise squared
    distances in {1,2} are three corners of a unit square (16 such
    triples, all enumerated), forcing the 4th corner on, R^2 = 1/2,
    exactly 4 boundary points);
  - r = 4: the four corners of a unit square;
  - r = 3 or r >= 5: IMPOSSIBLE.
  Diagonal pairs die because a circle through (0,0),(1,1) with
  center (t,1-t), t != 1/2 has one of (1,0),(0,1) strictly inside,
  and t = 1/2 is the square circle (4 on).
- **P3 R-TIE-Z3 (hand skeleton + computed-complete)**: over Z^3
  the achievable r are EXACTLY {2, 4, 8}:
  - r = 2: axis unit pair (K2375 ZN-2TIE; Thales center verified);
  - r = 4: four corners of an axis-plane unit square (12 squares
    containing a given corner point; the square's center line has
    an open emptiness interval, generic on-count 4);
  - r = 8: eight corners of a unit cube (8 cubes containing a given
    corner point; reached both from rank-3 cospheric sets with the
    cube center, and from the square family at its two cube
    positions, and from the {1,2,3}-type cube-corner triangle
    family whose emptiness interval is the single cube position);
  - r in {3,5,6,7}: IMPOSSIBLE.
  Hand skeleton: empty sphere => R <= sqrt(3)/2, so any 3 boundary
  points are pairwise <= sqrt(3); the only possible squared-side
  triples in Z^3 are {1,1,2} (axis half-square) and {1,2,3} (cube
  corner triangle); {1,2,2},{2,2,2},{2,2,3},{1,3,3},{2,3,3} are
  impossible (parity/dot integrality) and {2,2,4} forces the chord
  midpoint (1,0,0)-type point strictly inside. The kit performs a
  COMPLETE enumeration of all candidate on-sets (B containing 0,
  inside the 2R-ball neighborhood, pairwise <= sqrt(3), pairwise
  distinct parities, cospheric) with exact emptiness/on-count
  checks, confirming {4,8} and the witness structures.
- **P4 HYPERCUBE-LOWER (computed)**: for n in {2,3,4} and every
  k <= n the axis k-cube corner sphere is empty with exactly 2^k
  lattice points on it. General-n conjecture (next task):
  achievable r over Z^n = {2} u {2^k : 2 <= k <= n}.

## Files

- scripts/rtie.py: self-contained, stdlib only, Fraction only,
  no float, no randomness, deterministic.
- output/run{1,2,3}.log: three runs, byte-identical
  (sha256 996219f9...), RTIE_OK checks=1672 failures=0.
- output/run{1,2,3}.err: empty.
- output/rtie-log.json: per-part check counts.
- MANIFEST-sha256: sha256 of the other files (excludes itself).

## Run profile

- ~2.5 s per run. checks=1672 failures=0:
  part A 64 (chord-midpoint identity + strictness, covering-radius
  grids, 16-triple unit-square lemma, diagonal-pair lemma, unit
  square circle), part B 47 (Z^2 pair families incl. exact
  emptiness intervals, cospheric |B|>=3 enumeration, achievable
  {2,4}, r=2 directions = axis only, r=4 on-sets = the 4 unit
  squares containing 0), part C 2453 (Z^3 axis Thales, non-axis
  K2375 certificate sum identity over center grids, complete
  candidate on-set enumeration: achievable {4,8}, r=4 = 12 axis
  squares, r=8 = all 8 adjacent unit cubes, no other r),
  part D 36 (hypercube lower bound n<=4 + parity distinctness +
  r <= 2^n).

## Disclosed development bugs (test-side, no false PASS)

1. The r=8 witness check initially expected only the positive
   unit cube; the enumeration found all 8 unit cubes having 0 as
   a corner (correct; fixed the expectation).
2. The Z^2 triangle-lemma coverage threshold was guessed at 50;
   the true complete count is 16 (the enumeration is complete;
   fixed the assert to the exact count).
Both detected by the kit's own assertions before publication.

## Epistemic state

P1/P2 hand-proved; P3 hand skeleton + complete finite enumeration
(the candidate on-sets are bounded by the pairwise <= 2R <= sqrt(n)
argument and the parity bound, so the enumeration is exhaustive);
P4 computed. 11x11 empty board remains UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout, fast-lane
convention); scheduled-task run, no access to the user's computer.

## Significance

- K2374's main theorem gets a third, purely geometric proof
  (covering radius), independent of the THIGH row machinery and of
  K2375's certificates.
- The kyouen game's namesake configuration: over the unrestricted
  lattice the ONLY exact 4-tie is the unit square (COR-KYOEN).
- PARITY-BOUND r <= 2^n with equality at hypercubes: a sharp
  general dimension-free bound; the Z^n conjecture
  r in {2} u {2^k} is the natural next target (K2376 next task).
