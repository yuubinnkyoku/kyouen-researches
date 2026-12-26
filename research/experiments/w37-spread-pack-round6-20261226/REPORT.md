# Round 6 / spread-pack: pairwise disjoint spreads in W(3,7)

## Bottom line

**There are no two line-disjoint spreads in W(3,7), and therefore no
k-packing of spreads for any k >= 2 (in particular k = 3 and k = 4).**
Consequently this route produces **0** new 2-cover profiles, **0** splittable
m4 covers visible as four pairwise disjoint spreads, and **0** candidates.
Every hit of the known 2-cover catalog is one of the already-known
non-bipartite profiles (`H_A`, `H_B`, `Y0_type`).

This is an independent computational confirmation of existing repository
knowledge (K1663, K1717, K1691) and of the Ball-Govaerts-Storme theorem for
prime q.  It is a negative result, not a new object.

Terminology: two spreads are "disjoint" here in the standard line-set sense:
they share **no line**.  They cannot be disjoint as point sets, since each
spread covers all 400 points once; the CP-SAT model encodes exactly
`sum_c x[c,L] <= 1` for every line L.

## Independent results

### 1. CP-SAT, two spreads (the full model, no symmetry breaking)

`solve_k2.py`: binary `x[c][L]`, c in {0,1}, L in 0..399.

- each color is a spread: for every point p,
  `sum_{L through p} x[c][L] == 1` (400 equalities per color);
- line-disjointness: for every line L, `x[0][L] + x[1][L] <= 1`.

No symmetry constraint at all was imposed in the primary run (800 booleans,
1200 constraints).  OR-Tools CP-SAT 9.15.6755, 16 workers:

| run | k | symmetry | status | wall s | branches | conflicts |
|---|---|---|---|---|---|---|
| k2_full_no_symmetry | 2 | none | **INFEASIBLE** | 24.040 | 220713 | 53410 |
| k2_x00 | 2 | x[0][0]=1 | **INFEASIBLE** | 11.050 | 121653 | 33518 |
| k4_x00 | 4 | x[0][0]=1 | **INFEASIBLE** | 13.163 | 201404 | 54624 |

All three finished well inside their limits (180 s / 90 s / 45 s), with
`StatusName = INFEASIBLE` meaning the complete model was proved infeasible,
not a timeout.  The k=4 run is a 1600-boolean, 2000-constraint model (four
1-cover colors plus at-most-one color per line).  Since k=2 is already
infeasible, k=3 and k=4 are infeasible by monotonicity as well; the k=4 run
was an explicit short confirmation.  `x[0][0]=1` is WLOG by transitivity of
PSp(4,7) on the 400 lines (already recorded in K1717); the unconstrained k=2
run does not even use that assumption.

### 2. Exact-cover DFS (independent of CP-SAT)

`exactcover.py`: bitset Algorithm X with MRV on the 400 points.  A branch
picks an uncovered point, tries every available line through it, removes the
8 covered points and every line meeting the chosen line (and the chosen line
itself).  Every leaf is verified independently to be 50 distinct lines with
all 400 point loads equal to 1.

- **Fixed-spread exhaustive check** (`exactcover.py fixed`, saved in
  `exactcover_fixed.json`): first spread found in 61 nodes
  (sha256 of sorted line indices
  `7244afca1e646cce6d8f137f115b3b8af74420723c69e313c1e38ae39d629b67`).
  The other 350 lines were then searched exhaustively for a spread with no
  common line: **0 solutions, search exhausted** (`hit_cap=false`), 94,269
  nodes, 1.085 s.  This reproduces K1663's fixed-spread negative (their
  search tree had 29,349 nodes / 176 s; node counts depend on branching
  order, verdict identical).
- **Full enumeration of ALL spreads** (`exactcover.py all 20000000`, saved
  in `exactcover_all.json`, 525 KB including all spreads): search complete,
  node cap NOT hit.  Two runs gave the identical deterministic count
  1,425,967 nodes, in 33.647 s and 21.211 s respectively.
  - **1,176 spreads** found, all 1,176 distinct, all 50 lines, all verified
    loads `{1:400}`, all unique.
  - All `C(1176,2) = 690,900` pairs checked for line intersection:
    **intersection size 0 (disjoint pairs): 0**;
    intersection size 1: 176,400 pairs;
    intersection size 8: 514,500 pairs.
  - Equivalently every spread shares 8 lines with exactly 875 other spreads
    and 1 line with the remaining 300; every pair meets.
  - sha256 of the sorted, flattened 1176 x 50 line-index list:
    `be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc`.
  - This total agrees with the independent tracked lane's Klein-dual count of
    **1,176 elliptic ovoids of Q(4,7)** (q^2(q^2-1)/2 = 1176); that lane also
    found 0 disjoint pairs among all 690,900 ovoid pairs.  Our enumeration is
    on the W(3,7) line side directly and closes the "268 random pool" gap of
    that lane.

The CP-SAT UNSAT proof covers every possible first spread at once; the full
exact-cover enumeration independently lists every spread and checks every
pair, so the negative does not rest on a solver or symmetry assumption.

### 3. Audit of known 2-covers: profiles and bipartiteness

`scan_known.py` (result `known_scan.json`).  For a 100-line set with all
point loads 2, the derived graph H (100 lines, edge = share a point) is
simple 8-regular.  It is a union of two disjoint spreads iff H is bipartite
with a component-wise orientation giving color classes of size 50; any such
class is 50 pairwise disjoint lines covering 400 = 50*8 incidences, hence a
spread.  Profile labels use the exact non-adjacent common-neighbour
histogram of `new2covers-round6/validate.py`.

- Catalog `new2covers-round6/catalog.json`: 15,047 entries in total.
  Only **15** are complete 100-line 2-covers, and all 15 are distinct:
  `Y0` (1) plus `round5` (14).  Their profiles:
  `Y0_type` 1, `H_A` 8, `H_B` 6.  **Bipartite: 0 of 15; balanced 50/50
  split: 0 of 15.**
- The other catalog groups (`p5` 872, `p5_02` 872, `p3_00` 2683, `p3_01`
  10583, `B_pseudo` 10, `C_outer` 12) store **200-line items = paired halves
  of m4-search seeds**, not 100-line 2-covers (e.g. `p5[0]` first half
  loads {0:35,1:96,2:152,3:68,4:49}, second half the complementary
  4-load).  They are outside the bipartite-2-cover test.
- Raw `new2covers-round6/seeds*/` files: 590 files parsed, 14 valid 100-line
  2-covers (all already among the 15 distinct above), profiles `H_A` 8,
  `H_B` 6, bipartite 0, splittable 0.
- No new profile appears: no valid 2-cover outside `H_A`, `H_B`, `Y0_type`
  was seen, and none of them is a union of spreads.

## Why this agrees with the existing record

- `research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md`: the
  explicit W(3,7) 2-cover has derived graph H 8-regular, triangle-free and
  **non-bipartite**, hence is not a union of two disjoint spreads; it cites
  Ball-Govaerts-Storme via K1692 and the earlier K1663 search.
- `research/knowledge/items/K1663-point-line-asymmetry-movoid.md` section
  (4): complete exact-cover peel for q=7 (fixed first spread, remaining 350
  lines) exhausted with no spread, and independent W(3,q)/Q(4,q) census.
  The present report reruns that test with a different code path and extends
  it to a complete enumeration of all 1,176 spreads.
- `research/knowledge/items/K1691-q91-literature-status.md`: records Ball,
  Govaerts, Storme, "On ovoids of parabolic quadrics", DCC 38 (2006)
  131-145, Thm 8 (prime q spreads are regular) and the derived statement
  that W(3,p) has no two disjoint spreads; K1691 notes the derivation is the
  reporter's reading, whereas our finite computational statement for q=7
  is independent of that reading.
- `research/experiments/w37-lineside-independent-20261205/outputs/`:
  `spreads.json` records 268 sampled spreads / 35,778 pairs / 0 disjoint,
  30 complete fixed-spread searches (327,702 nodes, 142.2 s) / 0 found, and
  an ILP max packing of 1 on that pool; `q4q_ovoids.json` records 1,176
  elliptic Q(4,7) ovoids, 690,900 pairs, 0 disjoint.

Theoretical reading: for prime q, every ovoid of Q(4,q) is an elliptic
quadric, and two elliptic quadrics of Q(4,q) meet (in the nonsingular
isotropic points of a plane section), so dual W(3,q) spreads always meet.
The computation above is the q=7 instance: all 1,176 pairwise intersections
are 1 or 8 lines, never 0.

## Files and reproduction

All files are new and only under `scratch/spread-pack-round6/`.
`PYTHONDONTWRITEBYTECODE=1` was set; no tracked file was edited.

- `common.py`: wplane.build(7) geometry cache, adjacency, profile2,
  bipartition helpers.
- `solve_k2.py`: CP-SAT models; `python solve_k2.py k2_full 180` etc.
  Logs `k2_full.log`, `k2_sym.log`, `k4.log`; results `cpsat_results.json`.
- `exactcover.py`: `verify_spread`, `fixed`, `all` modes; result JSONs above.
- `scan_known.py`: catalog/seed audit; `known_scan.json`.
- `geom.json`: 32 KB regenerable wplane geometry cache (deleted after run;
  scripts rebuild it in about 3.2 s).

## Limits / honest notes

- CP-SAT status INFEASIBLE is a solver certificate; the separate exact-cover
  enumeration does not rely on CP-SAT and is fully reproducible.
- `exactcover.py fixed` on one spread alone is only one fixed-spread check;
  the global negative comes from the unconstrained CP-SAT run and from the
  complete enumeration of all 1,176 spreads.
- The tracked explicit spread in `outputs/spreads.json` uses the independent
  lane's line labelling, which is not the wplane line order, so its index
  list does not verify directly against wplane indices.  It was not used as
  input: our first spread and all 1,176 spreads were generated and verified
  from wplane geometry.  The tracked file was used only for its recorded
  metadata (counts and search results quoted above).
- No candidate/new profile is claimed.  This lane closes the DeepSeek round6
  spread-packing suggestion as impossible for W(3,7); m4/2-cover searches
  must use non-spread-union constructions, as the existing H_A/H_B/Y0_type
  objects already do.
