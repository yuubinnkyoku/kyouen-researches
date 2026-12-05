# q=6 wall (all-full, Sigma=20) exact count N(m,20) on 4 x m, m=6..14

Date: 2026-12-05. This is the q=6 counterpart of K1701's q=7 all-full count
N(m,24), and it answers the future-work item K1701 records for the q=6 wall
cell ("IE 不適用・frontier DP 等の別手法が必要・未実施"). It also closes the
last existing cell of the q=6 mu+2 family: at m=13 the wall IS the mu+2 level.

## All-full lemma (q=6 version; same proof as K1701's q7 version)

At the wall (Sigma=20) every row holds exactly 5 = q-1 stones, so every empty
cell is row-blocked and maximal <=> safe. Violations can only come from
catalog circles: a row holds 5 < 6 = q stones (no horizontal line win), and a
non-horizontal line meets the 4 rows in <= 4 < 6 points. Hence

    N(m,20) = # of ordered 4-tuples (r0,r1,r2,r3) of 5-subsets of the m
    columns such that every catalog circle (>= 6 board points) holds <= 5
    stones.

Circle generation is verbatim from the published engine
(`search_mu6_census.js`, git blob e6dbad579dbcc9ed3c9ddbcbc1e07930f725ea94,
threshold 6), the same lineage as K1705's census.

## Results (finite complete counts)

| m | level (mu from K1662) | N(m,20) | H | R180 | V | D2 orbits | H-frac |
|---|---|---|---|---|---|---|---|
| 6 | mu+8 | 0 | 0 | 0 | 0 | 0 | - |
| 7 | mu+7 | 60 | 0 | 16 | 0 | 19 | 0 |
| 8 | mu+6 | 105,892 | 2 | 250 | 0 | 26,536 | 1.889e-5 |
| 9 | mu+4 | 17,506,883 | 69 | 4,911 | 301 | 4,378,041 | 3.941e-6 |
| 10 | mu+4 | 712,427,718 | 986 | 26,000 | 0 | 178,113,676 | 1.384e-6 |
| 11 | mu+3 | 14,293,008,281 | 7,765 | 129,115 | 5,311 | 3,573,287,618 | 5.433e-7 |
| 12 | mu+3 | 174,185,430,798 | 41,314 | 393,912 | 0 | 43,546,466,506 | 2.372e-7 |
| 13 | mu+2 | 1,532,384,662,044 | 170,050 | 1,314,102 | 36,500 | 383,096,545,674 | 1.110e-7 |
| 14 | mu+1 | 10,446,708,600,778 | 576,082 | 3,071,204 | 0 | 2,611,678,062,016 | 5.514e-8 |

H = horizontal-mirror-fixed (r0=r3, r1=r2), R180 = 180-degree-rotational
(r3=flip(r0), r2=flip(r1)), V = vertical-mirror-fixed (all rows
column-palindromic; possible only for odd m, since a palindromic 5-subset
needs the center column). D2 orbits = (N+H+V+R180)/4, the Burnside count for
the full dihedral-2 group {e, H, V, R180} — integral at every m.

### Observations (finite, m<=14)

* **m=6 has no wall configuration at all** (N=0): no maximal-safe config exists
  at mu+8 on 4x6. m=7 is the first wall column (N=60, and none of them is
  H- or V-symmetric).
* Adjacent growth ratios: x1764.9 (7->8), x165.3, x40.7, x20.06, x12.19,
  x8.797 (12->13), x6.817 (13->14) — monotonically decaying growth factor, the
  same qualitative shape as q7's N(m,24) ratios (x313, x71, x32, x19, x13,
  x9.9, x8.0, ...).
* H-fraction decays 1.889e-5 -> 5.514e-8 with per-column factors /4.79,
  /2.85, /2.55, /2.29, /2.14, /2.14, /2.01 -> approaching ~/2 per column, the
  same "fast early, near-geometric late" shape as q7's H-fraction (/46, /16,
  /7.4, /5.1, /4.0, /3.4, /3.0, /2.7, /2.5). At every m<=14 the q6 wall
  H-fraction is below q7's at the same m.
* V-fraction decays much faster than H-fraction (1.72e-5 at m=9, 3.72e-7 at
  m=11, 2.38e-8 at m=13; /46 then /15.6 per two columns).
* **Level interpretation**: with mu(4,m) = 12,13,14,16,16,17,17,18,19,19
  (m=6..15, K1662) and 20 for m>=16 (K0302, M_{4,6}=16), the wall is mu+2
  exactly at m=13 and mu+1 at m=14 (and m=15). Since mu(4,14)=19 makes
  mu+2 = 21 > 20 impossible, the mu+2 family exists only through m=13, and
  N(13,20) is its wall cell — the m=13 cell of K1701's cross-q prediction,
  now computed. N(14,20) is the first mu+1 wall cell. (The m=12 mu+2 cell
  is Sigma=19, a sub-wall level NOT covered by this sweep and still open.)
* For m >= 16, M_{4,6}=16 (K0302) forces every maximal-safe config to the
  wall, so N(16,20) would equal the TOTAL number of maximal-safe
  configurations on 4x16 (the mu-level census total). Open; with this engine
  it costs ~50x the m=13 sweep.

## Method (scripts/wall_q6.js)

Per (r0,r1) pair, each circle id gets a stone budget NEED[id] = 5 - (stones in
rows 0,1). Circles with 2+2 stones in rows 0,1 (budget 1 for two row-2 points)
restrict r2 via a precomputed bitset A1; the remaining circles only constrain
r3 when rows 0-2 already hold >= 4 stones, giving per-circle pair masks
(<= 2 columns, machine-checked; the code throws if a circle ever has > 2
points in a row) with allowance k in {0,1}. k=0 columns are excluded; k=1
pairs become "forbid taking both" edges, counted exactly by inclusion-
exclusion over edge subsets (<= 12 edges; DFS fallback above that).

The sweep counts N, H, R180 in one pass; V comes from a restricted sweep over
palindromic 5-subsets (vcount mode). Slices [r0lo, r0hi) allow the m=12/13
runs to be split across invocations; published slice outputs sum to the
totals (see output/summary.json).

## Verification stack (all PASS)

1. **brute** (naive 4-tuple enumeration, same catalog): equals the fast count
   for m=6..10 in all of N/H/R/V (`output/brute_m*.json`).
2. **debug mode**: the inclusion-exclusion counter countR3 is compared
   against direct r3 enumeration on every non-rejected (i0,i1,i2) triple at
   m=8 (106,488 triples) and deterministic strides at m=9/10/11 (384,503 /
   673,851 / 872,786) — 0 mismatches (`output/debug_m*.json`).
3. **Independent Python** (`scripts/wall_q6_indep.py`): circles rebuilt from
   scratch by exact rational circumcenters (Fraction; a different
   construction than the algebraic-key engine) + plain 4-row DFS — exact
   match of N/H/R/V at m=6,7,8 (`output/indep_m*.txt`).
4. **Independent V counter** (`scripts/v_indep.py`, same independent
   catalog): V(9)=301, V(11)=5,311, V(13)=36,500 — all match the engine's
   sweepV (`output/v_indep_m*.txt`).
5. **Published-lineage cross-check**: the H wall counts equal K1705's
   published hfull census at every m=8..14 (2, 69, 986, 7,765, 41,314,
   170,050, 576,082) — an independent published lineage agreeing on all
   seven columns.
6. **Parity**: N-H, N-R, N-V are even at every m (involution pairing).
7. **Burnside**: (N+H+V+R180) = 0 mod 4 at every m (D2 orbit integrality).
8. **Two-host reproduction**: all 8 slices of m=12 and m=13 were first run
   on the producing host and re-run in full on a second host with identical
   N/H/R180/examples (ms is wall-clock and excluded from identity). The
   m=14 slices (14 slices of width 143) were produced on the publishing
   host only; their H sum equals the independently published K1705 value
   (576,082), and slice0's file is the run's captured stdout verbatim.

## Files

* `scripts/wall_q6.js` — count / vcount / brute / debug modes; circle
  generation verbatim from the published engine.
* `scripts/wall_q6_indep.py`, `scripts/v_indep.py`, `scripts/hmirror_indep.py`
  — independent Python implementations (hmirror_indep provides the
  Fraction-circumcenter catalog; copied from the K1705 experiment so this
  experiment is self-contained).
* `output/wall_q6_m{6..11}.json` — full-range counts (N/H/R180/V).
* `output/wall_q6_m12_slice{0..3}.json`, `output/wall_q6_m13_slice{0..3}.json`,
  `output/wall_q6_m14_slice{0..13}.json`
  — slice outputs (published bytes are the producing host's; the second host
  re-ran all 8 m=12/13 slices identically).
* `output/vcount_m13.json` — V(13) restricted sweep.
* `output/brute_m{6..10}.json`, `output/debug_m{8..11}.json`,
  `output/indep_m{6,7,8}.txt`, `output/v_indep_m{9,11,13}.txt` — verification.
* `output/summary.json` — totals, fractions, parity/Burnside checks.
* `checksums.txt` — sha256 of every file above.

## Scope and limits

* All counts are finite complete enumerations (computed), m = 6..14.
  N(15,20) (the other mu+1 wall cell) and N(16,20) (the mu cell = total
  maximal count on 4x16) are open.
* Completeness inherits the published catalog lineage (all Euclidean circles
  with >= 6 board points, algebraic-key method) and the published
  E-characterization of maximality; a correction there propagates here.
* The m=12 mu+2 sub-wall cell N(12,19) is out of scope for this sweep.
* ms fields in outputs are wall-clock metadata, not part of the counts.
* 11x11 empty board, 19 roots, two-stone root {60,27}, third move
  {100,108}, and all closure classes remain UNKNOWN at all times; this
  result consumes no verdict.
