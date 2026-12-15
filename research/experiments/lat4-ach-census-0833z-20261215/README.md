# lat4-ach-census-0833z-20261215 — rank-4 representative ach census kit [fast lane s11]

## What this is

Complete census of `ach(L)` (achievable on-set sizes of empty spheres,
definition as in K2380) for **12 representative rank-4 lattices**, by
exact Voronoi-cell growth, full face enumeration, and per-face on-set
census (ONSET-FACE reduction). Pure JavaScript, no dependencies:
this fast-lane session had no Python/Node, so the kit runs inside the
Vibe sandbox, executed byte-faithfully via a `new Function` loader.
All arithmetic is exact integer/rational arithmetic on JS numbers
with **every product guarded** (`assert |a*b| < 2^52`, which makes
float multiplication exact); any overflow throws visibly.
Deterministic: fixed Lehmer LCG, no time, no other randomness.
sha256 is self-tested against the known values of `""` and `"abc"`.

## Self-contained certification (hand proofs in item K2393)

- **(L1) ONSET-FACE** (K2386 L1): on-sets are constant on the
  relative interior of each tiling face, and every tiling face is a
  translate of a face of the Voronoi cell `P` of 0. Hence the census
  over all proper faces of `P` (interior relint sample per face,
  invariance re-checked) is the complete `ach(L)`; the cell interior
  gives the trivial size-1 on-set `{0}` (excluded, `r >= 2`).
- **(L2) growth**: `P = intersection of halfspaces x.v <= |v|^2/2`
  over lattice vectors `v`. Start from the 8 halfspaces of
  `+-basis` vectors (each contains `P` because `|x| <= |x-b_i|` on
  the cell of 0), add violated candidate halfspaces until none is
  violated. At termination, with the **adaptive candidate box**
  `|v|^2 <= 4*max|x|^2` over current vertices: any lattice `w` whose
  halfspace cuts `P` satisfies `|w| < 2|x|` for some vertex `x`
  (linear max over conv(P) + Cauchy-Schwarz), so `w` is in the
  scanned box; no candidate violated ⟹ `P_final` = true cell.
- **(L3) on-set window**: on-points `p` of `c` satisfy
  `|c-p| <= |c|` (0 is an on-point), so in basis coordinates
  `|alpha_i - c*_i| <= |c|*sqrt(Ginv_ii)`; the integer window around
  `c*` covers all on-points and the same sweep certifies emptiness
  (`min == R^2` exactly, everything else strictly greater).
- **(L4) faces**: vertices = feasible intersections of 4 facet
  planes; facet normals = active halfspaces tight on >= 4 vertices
  of affine rank 3 (two distinct parallel lattice Voronoi planes
  cannot share a facet); 2-faces = tight vertex sets of pairs of
  independent active halfspaces of affine rank 2; edges = vertex
  pairs sharing >= 3 tight halfspaces with tight-normal rank >= 3.
  Every face is found this way (completeness argument in the item).

## Lattices (12) and results

Bases below are the kit's integer bases `SB` with common
denominator `D` (lattice = `Z`-span of `SB[i]/D`); `A2A2`, `A4`,
`A4s` are realized in a higher-dimensional coordinate space
(`A2 ⊂ R^3`, `A4 ⊂ R^5`) with exact integer inner products — the
Gram-matrix route K2391 prescribed for det-class-5 lattices.

| name | description | det | ach(L) | f(P) | rho^2 | Delaunay cells (V,E,F,C)x# |
|---|---|---|---|---|---|---|
| Z4 | `Z^4` | 1 | {2,4,8,16} | (16,32,24,8) | 1 | 16-cell (16,32,24,8) x16 |
| A2A2 | `A2 ⊕ A2` | 9 | {2,3,4,6,9} | (36,72,48,12) | 4/3 | prism over triangle (9,18,15,6) x36 |
| Z2A2 | `Z^2 ⊕ A2` | 3 | {2,3,4,6,8,12} | (24,48,34,10) | 7/6 | (12,24,19,7) x24 |
| ZA3 | `Z ⊕ A3` | 4 | {2,3,4,6,8,12} | (28,62,48,14) | 5/4 | (12,30,28,10) x12 + (8,16,14,6) x16 |
| ZPYR | `PYR(1,1,1) ⊕ Z` | 1 | {2,3,4,5,6,8,10} | (36,74,52,14) | 13/16 | (10,21,18,7) x20 + (8,16,14,6) x16 |
| A4 | root lattice `A4` | 5 | **{2,3,4,5,6,10}** | (30,70,60,20) | 6/5 | **hypersimplex Δ(2,5) (10,30,30,10) x20** + simplex x10 |
| D4 | root lattice `D4` | 4 | {2,3,4,8} | (24,96,96,24) | 1 | 16-cell (8,24,32,16) x24 |
| D4s | `D4*` (24-cell Voronoi) | 1/4 | {2,3,4,8} | (24,96,96,24) | 1/2 | 16-cell x24 |
| A4s | `5·A4*` (integer basis) | 78125 | {2,3,4,5} | (120,240,150,30) | 10 | simplex (5,10,10,5) x120 |
| RND1 | random (LCG, guard det<=4096) | 1521 | {2,3,4,5,6,8} | (60,134,98,24) | 9605/1521 | (8,21,22,9) x16 + (6,13,13,6) x24 + (5,10,10,5) x20 |
| RND2 | random (LCG) | 576 | {2,3,4,5,6,7} | (72,150,102,24) | 151/36 | (6,13,13,6) x24 + (5,10,10,5) x20 + **(7,15,14,6) x28** |
| D4G | `Z(1/4,1/4,1/4,1/4) ⊕ Z(1,-1,0,0) ⊕ Z(0,1,-1,0) ⊕ Z(0,0,1,1)` | 1/4 | **{2,3,4,7,8,11,14,15,16}** | (16,32,24,8) | 13/16 | 16-cell x6 + **(15,34,28,9) x6 + (14,31,26,9) x2 + (11,28,26,9) x2** |

## Headline results (machine-verified here; scope caveats below)

1. **11, 14, 15 ∈ ach(4)** — all three via the single lattice **D4G**
   (Voronoi cell = 4-cube `f=(16,32,24,8)`, `rho^2 = 13/16`):
   the Delaunay tiling has 15-vertex cells x6, 14-vertex cells x2,
   11-vertex cells x2. Together with K2391 (7 ∈ ach(4), ASCENT),
   the rank-4 open list shrinks `{7,11,13,14,15} -> {13}`.
   Witnesses (alpha-coefficients, center `x/xd`, basis of the table):
   - `r=11`: vertex, `c* = (3,3,3,-5)/8`, `R^2 = 13/1024`, 11 on-points.
   - `r=14`: vertex, `c* = (-1,-1,-1,7)/8`, `R^2 = 13/1024`, 14 on-points.
   - `r=15`: vertex, `c* = (7,-1,-1,-1)/8`, `R^2 = 13/1024`, 15 on-points.
   - `r=7`: edge on-set, `c* = (80,16,16,-48)/128`, `R^2 = 9/1024`,
     8 edges of the 4-cube Voronoi cell have 7-point on-sets
     (an independent second witness of 7 ∈ ach(4), besides the
     ASCENT witness of K2391 and the 7-vertex cells of RND2).
   - `r=16`: vertex, the 16-cell coset points (also `Z^4`-style 16).
2. **ach(A4) = {2,3,4,5,6,10}**: the Delaunay cells of `A4` are the
   **hypersimplex Δ(2,5)** (10 vertices, f=(10,30,30,10)) x20 plus
   simplices x10. This gives a **new direct (non-product) witness
   of 10 ∈ ach(4)** (previously 10 = 5·2 only, PRODUCT-DOUBLING).
3. **ach(A4*) = {2,3,4,5}** (via the integer basis `5·A4*`): all 120
   Delaunay cells are simplices; `A4*` realizes no value above 5.
4. **ach(D4) = ach(D4*) = {2,3,4,8}**: Voronoi 24-cell, Delaunay
   16-cell, confirming K2380's D4 census and extending it to the
   dual; 16 ∉ ach (the parity bound 2^4 = 16 is not reached).
5. **Product cross-check (K2383 PRODUCT-ACH)**: the decomposable
   lattices `Z4`, `A2A2`, `Z2A2`, `ZA3`, `ZPYR` are census-verified
   to equal the product-set predictions
   (`{2,4,8,16}`, `{2,3,4,6,9}`, `{2,3,4,6,8,12}` (x2),
   `{2,3,4,5,6,8,10}`) **exactly, with no extra and no missing
   value** — enforced as hard checks in the kit. This is an
   independent machine verification of PRODUCT-ACH at rank 4.
6. **C\* = relevant**: the class-minima pool (growth accelerator
   only, never used for correctness) coincided with the relevant
   vectors (facet normals) in **all 12 lattices** — machine support
   for the classical characterization of relevant vectors as
   minimal vectors of their cosets.
7. **Falsified hypothesis**: a pre-run guess that generic rank-4
   lattices would have `ach = {2,3,4,5}` (all Delaunay cells
   simplices) is **false**: RND1 has 8-vertex Delaunay cells and
   RND2 has 7-vertex cells. Generic rank-4 Delaunay tilings are
   not simplicial. RND ach values are observations (no expectation
   enforced).

## Scope and epistemic status (important)

- **Per-lattice values are complete determinations**: for each of
  the 12 lattices, `ach(L)` is fully decided by L1-L4 (universal
  over that lattice: growth certificate + full face enumeration).
- **The rank-4 statement is a finite census, not a universal
  theorem**: `ach(4) ⊇ {2,...,12,14,15,16}` over these witnesses;
  **13 is the only value with no rank-4 witness found** (open:
  either a non-represented lattice achieves it, or a no-go theorem
  is needed). PARITY-BOUND-ALL-LAT (K2380) caps `r <= 16`.
- 11×11 empty-board: UNKNOWN (unchanged). No verdicts consumed.
  check.py/build.py not run (no repo checkout in this session;
  fast-lane convention, disclosed).

## How to run

In a Vibe sandbox (run_typescript), read the script and execute it
byte-faithfully; the script writes its own outputs via
`tools.file_system`:

```js
const r = await tools.file_system.read_file({ path: "scripts/lat4_ach_census.js" });
const fn = new Function("tools", "RUNIDX", "FILTER", "OUTDIR",
  "return (async () => {\n" + r.content + "\n})();");
await fn(tools, 1, "", "<kit dir>");
```

`FILTER` restricts to lattices whose name contains the substring.
Runtime ~5.5 s per full run. Output:
`output/lat4census-log.json` (identical across runs),
`output/run<RUNIDX>.log`, `output/run<RUNIDX>.err` (empty).

## Files

- `scripts/lat4_ach_census.js` — the census (exact, guarded,
  deterministic, sha256 self-test).
- `output/lat4census-log.json` — full results: per-lattice basis,
  det, f-vector, facet sizes, rho^2, cell types, on-set histograms,
  witnesses (alpha-coefficients + R^2 + on-sets) for the open-list
  values, ach union, open-value hits, notes.
  sha256 `0a701aa8d47cc5276020bd7b45fe511d3093a24a47038ec8fb33c9b4fb5f2be1`,
  43254 bytes, byte-identical across 3 runs.
- `output/run{1,2,3}.log` — stdout of the 3 runs (identical):
  `LAT4CENSUS_OK checks=52645 failures=0`.
- `output/run{1,2,3}.err` — empty.
- `MANIFEST-sha256` — sha256 of all kit files (manifest itself
  excluded).
