# K2377 kit: R-TIE-ZN-ALLN — exact r-tie classification over Z^n for ALL n >= 1

Universal theorem (hand proof), machine-checked by this kit:

- **CELL-NEC**: an empty sphere through 0 with center c has
  |c_j| <= 1/2 for every j (else the axis unit point on that
  coordinate is strictly inside).
- **DECOMP (core)**: if |c_j| <= 1/2 for all j, then for every
  p in Z^n:
  `|p-c|^2 - |c|^2 = sum_j (p_j^2 - 2 p_j c_j) >= 0`,
  and the j-th term vanishes iff p_j = 0 (|c_j| < 1/2) or
  p_j in {0, eps_j} (c_j = eps_j/2).  Hence the sphere is EMPTY
  and its on-set is exactly the vertex set of the axis unit
  k-cube (S = {j: |c_j| = 1/2}, k = |S|), r = 2^k.
- **R-TIE-ZN-ALLN**: achievable r over Z^n (r >= 2) is exactly
  {2^k: 1 <= k <= n}; every exact r-tie on-set is an axis unit
  k-cube; the center family of a fixed on-set is the relative
  interior of an (n-k)-face of the Voronoi cube [-1/2,1/2]^n.
  Proves the K2376(a) conjecture for ALL n (Z^4 included:
  r in {2,4,8,16}).
- **Corollaries**: r=2 iff axis unit pair (FOURTH independent
  proof of the K2374/K2375 main theorem, TIEDIR(Z^n) = 2n);
  r = 2^n iff unit n-cube (PARITY-BOUND equality case);
  K2374's admissible band (-1/2,1/2) = the free-coordinate
  range; the circumsphere (free coords 0) is the minimal-R
  witness with R^2 = k/4 (K2375 COR-THALES-ONLY consistency).

## Kit structure

- `scripts/znrtie.py` — stdlib only, exact integer arithmetic
  (centers on a 1/6 grid scaled by 6, per-coordinate term table),
  no float, no randomness, deterministic.
  - part A (280): term lemma on two independent scales (1/6,
    1/12): per-coordinate nonnegativity + exact zero-mask.
  - part B (13): CELL-NEC necessity (|c_j| > 1/2 forces an
    inside point; full-center Fraction instances).
  - part C (12222): full-grid sweeps n=1..4 (all 7^n centers of
    the closed Voronoi cube on a 1/6 grid; on-set == predicted
    cube vertices, emptiness, 0 on the sphere, r = 2^|S|) +
    n=5 strata representatives ({-1/2,0,1/2}^5: every face
    stratum hit exactly once) + on-set census per r
    (r = 2^k -> C(n,k)*2^k cubes with 0 as a vertex; n=3 gives
    the 12 squares / 8 cubes of K2376; n=4 gives 8/24/32/16;
    n=5 gives 10/40/80/80/32).
  - part D (142): k-cube circumsphere witnesses up to n=6
    (empty, exact on-count 2^k) + COR-THALES-MIN (R^2 = k/4 +
    sum of free c_j^2, minimized at the circumsphere) + the
    K2374 band crosswalk (axis pair {0,e1}: on-set {0,e1} for
    |t| < 1/2, squares at t = +-1/2) + TIEDIR axis check +
    PARITY-EQ census.
  - part E (6224): independence cross-check of the scaled
    integer F against direct Fraction arithmetic (sign equality
    + on-set equality) for sample centers, n=2..4.

## Run

```
python3 scripts/znrtie.py
```

Expected output (from the root of this kit directory):

```
part A: term lemma (scales 1/6 and 1/12)
part B: CELL-NEC necessity
part C: full-grid sweeps n=1..4 + n=5 strata
part D: witnesses n<=6 + thetas-min + K2374 band crosswalk
part E: Fraction direct cross-check
ZNRTIE_OK checks=18884 failures=0
```

Runtime ~4.5 s.  Three runs are byte-identical (see
output/run{1,2,3}.log, sha256 in MANIFEST-sha256; .err empty).
Output values are written to output/znrtie-log.json.

## Development disclosure

One in-development bug, caught by the kit's own assertion before
publication, no false PASS: a tally patch made the sweep's local
counter reuse the dimension parameter (`n += 4` mutating `nd`),
which the `zero-on` assertion detected immediately (3038
failures, all fail-direction); fixed by separating the counter
variable.  The published script is the fixed version and was
re-run three times byte-identically afterwards.
