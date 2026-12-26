# Round10 asymmetry audit of the 1670 new m4 covers (`asym-audit-round10`)

Scratch-only audit (no committed/tracked edits). All files under
`scratch/asym-audit-round10/`, total < 5 MB.

## Headline

**Genuinely asymmetric exact m=4 line covers of W(3,7) exist among the round9
trade-switch covers, with a rigorous trivial-stabilizer certificate.**

* Complete census of **all 1670** round9 new masks (both members of all 835
  complementary pairs), exhaustively enumerated on **two graphs**:
  * `G` = 200-vertex line-collinearity graph (2400 edges, 24-regular, 1600 triangles);
  * `I` = colored bipartite incidence graph (200 line vertices color0, 400 point
    vertices color1, 1600 line-point edges).
* Result (identical on `G` and `I` for **1670/1670** masks, every enumeration
  complete/exhausted, no cap hit):

  | Aut order | masks | complement pairs | share |
  |---:|---:|---:|---:|
  | **1 (trivial)** | **164** | **82** | 9.82 % |
  | 2 | 1340 | 670 | 80.24 % |
  | 4 | 166 | 83 | 9.94 % |

  Canonical members: 82 trivial / 670 order2 / 83 order4; complements give the
  same counts; both members of every complementary pair have the same order.
* The 164 trivial masks are the union of ten skew-CN profile classes
  `14,15,24,25,28,29,44,45,48,51` (five complement-paired class pairs).
  They include 82 canonical covers and their 82 complements.  Every mask of
  these ten classes is trivial, and no mask of the other 66 classes is.
* For a trivial incidence-graph automorphism group, any `g in Aut(W(3,7))`
  stabilizing `C` must be the identity (proof in §3). Therefore all **164 masks
  are exact m4 covers with trivial setwise stabilizer in Aut(W(3,7))**; in
  particular none is fixed by an involution or any other nonidentity
  collineation, so none belongs to an involution-fixed/known symmetric family.
* At least **10 pairwise non-isomorphic graph types** (the ten distinct
  new-only skew-CN profile classes) are represented among the asymmetric
  covers; the 164 masks form 82 complementary pairs.

Example witness (first independent discovery, canonical835 record index = pair_id 2):
`0xeab89ccd4e4e2714c3d9cc349c9d459e658670b63c51dcc98c4de49caea1d80f949cbf099499cc96d5686769d94ed65e978`
(profile class 44, overlap with Y0 = 45).  Second example, pair_id 100:
`0x1f6b0b5a8cb54b72c8be4a9aacaea4d784a4ef29e4365b0ea6b64d6655c23d66aab4d2a4b736c27b0c93e5262d452399161b`
(profile class 24, overlap Y0 = 50).

## 1. Geometry and exactness verification

Geometry rebuilt from tracked
`research/experiments/w37-3ovoid-plane-20261205/wplane.py` via `wplane.build(7)`:
400 points, 400 isotropic lines, 8 points per line, line indexing identical to
round9 (`prep_round9.py` asserted `geometry.json` lines == `wplane` iso_lines;
we additionally checked for every canonical witness that the recomputed lines
from the hex mask equal `canonical835["lines"]`).

For every one of the 1670 masks, `check_cover` recomputed:
* exactly 200 set bits / 200 distinct isotropic lines;
* point loads over all 400 points: every point lies on exactly **4** selected
  lines (`{4: 400}`), i.e. exact m=4 cover;
* line-collinearity graph: every pair of selected lines sharing a point is
  adjacent; 2400 edges, all 200 vertices degree 24 (no double counting).
Round9 root already certified 1600 triangles; `make_witness.py` recomputed
triangles=1600, adjacent CN hist and skew CN hist for the ten detailed
witnesses and they match the canonical835 metadata. Full records of all 1670
are distinct masks (1640-bit integers; complements XOR `2^400-1`).

Round9 already established that all 1670 masks lie outside the tracked maximal
symmetric catalog 27480 and that all 76 skew-CN profiles are new-only and all
1670 are unsplittable into two 2-covers.  This audit adds trivial geometric
stabilizers; it does not redo the catalog or split tests.

## 2. Exhaustive automorphism enumeration

Plain 1-WL from the trivial coloring is useless on a regular graph (it stays
at one color), so we implemented a complete individualization-refinement (IR)
enumerator (`common.enumerate_isomorphisms`, Python 3.12, bitset adjacency).

Algorithm for a graph `X` with initial coloring `cs = ct = c0` (all equal for
`G`; line/point colors for `I`):

1. At every search node jointly 1-WL refine source and target colorings:
   `new_color(v) = (old_color(v), multiset of old neighbor colors)` with color
   ids shared between the two copies.  Any isomorphism must preserve these
   colors inductively.  If a color has different multiplicity in source and
   target, prune.
2. If both colorings are discrete (N colors), the unique color-preserving
   bijection is a candidate; it is emitted only if it preserves adjacency
   **exactly on all vertices** (`phi(N(v)) = N(phi(v))`).  Every discrete leaf
   emits at most one isomorphism and every automorphism reaches a leaf.
3. Otherwise choose a smallest non-singleton source color class `C`, its first
   vertex `v`, and branch over **all** target `w in C`: any isomorphism maps
   `v` to exactly one `w`; individualize `v` and `w` with the same fresh color
   and recurse.
4. With `cs = ct`, the leaves are exactly `Aut(X)`, each once.  The recursion is
   exhaustive; `complete_exhaustive=True` records that the whole tree was
   traversed (no CAP truncation).

For every mask the enumerator ran on both `G` (200 vertices) and `I` (600
vertices) with a cap of 16 automorphisms.  The only counts observed were
1, 2 and 4, all with `complete_exhaustive=True`; no class was truncated.
Order-1 searches visit 201 nodes (root + one branch for each of the 200
possible images of a fixed vertex); only the identity branch survives, all
other 199 branches are pruned by refinement at depth 1/2.  Wall time for the
whole `ir_scan.py` (1670 masks x 2 graphs on 16 worker processes) was 574.6 s;
per-witness times in `witnesses/summary.json` are roughly 0.9-1.1 s for the
line graph and 2-7 s for the bipartite graph when uncontended/lightly loaded.
The raw event log is `results/ir_scan_raw_classids.jsonl`; the authoritative
one with true profile class of every member is `results/ir_scan_fixed.jsonl`.

### 2.1 Independent verification

* **Custom IR on the two graph models agrees 1670/1670**: order on the
  line-collinearity graph equals order on the colored bipartite incidence
  graph for every mask, and all counts are complete.
* **NetworkX 3.7 `GraphMatcher(G,G).isomorphisms_iter()` full exhaustion** on
  the line graph, run independently by us (`nx_verify.py`, no cap, no early
  exit; identity is yielded early, exhaustion time is the reported elapsed):

  | canonical835 rec index (=pair_id) | true class | overlap Y0 | NX autos | NX moved counts | NX elapsed |
  |---:|---:|---:|---:|---|---:|
  | 2 | 44 | 45 | 1 (identity only) | [0] | 138.79 s |
  | 17 | 14 | 59 | 1 (identity only) | [0] | 160.89 s |
  | 180 | 15 | 40 | 1 (identity only) | [0] | 121.39 s |
  | 100 | 24 | 50 | 1 (identity only) | [0] | 57.50 s |
  | 28 | 25 | 48 | 1 (identity only) | [0] | 237.10 s |
  | 34 | 28 | 42 | 1 (identity only) | [0] | 369.67 s |
  | 122 | 29 | 45 | 1 (identity only) | [0] | 83.75 s |
  | 183 | 45 | 38 | 1 (identity only) | [0] | 202.83 s |
  | 15 | 75 (order4 check) | 52 | 4 | [0,196,200,192] | 343.24 s |

  These eight trivial covers represent 8 of the 10 trivial profile classes
  (14,15,24,25,28,29,44,45).  Root/lead separately ran NetworkX on rows 2 and
  100 (58.37 s / 24.91 s, autos 1) and on rows 0,1,500 (autos 2), matching our
  results.  NetworkX jobs for class48 (rec 104), class51 (rec 189) and the
  colored bipartite graph were still running when the agreed timebox ended and
  were stopped; they are **not** counted as completed independent checks.  The
  eight-class NX line graph result plus the order4 row15 result confirm the
  custom enumerator on both symmetric and asymmetric cases.
* Optional colored-bipartite NetworkX job on row2 found the identity early but
  did not finish exhaustion within the timebox; the colored bipartite check is
  instead provided by our exhaustive custom IR (`complete=True`), which
  agrees with NetworkX line graph on all 8 completed trivial witnesses and on
  symmetric rows.

## 3. Why trivial incidence-graph Aut proves trivial stabilizer in Aut(W(3,7))

Let `C` be one of the 164 masks with order-1 colored incidence graph `I(C)`
(and hence also order-1 line-collinearity graph).  Suppose `g in Aut(W(3,7))`
satisfies `g(C) = C` setwise.  `g` permutes the 200 lines of `C` and the 400
points of `W(3,7)` and preserves line-point incidences, so it induces a
color-preserving automorphism of `I(C)`.  Since `Aut(I(C)) = 1`, `g` fixes every
line of `C` (setwise; in fact fixes each line and each point as vertices of `I`).
Because `C` is an exact m=4 cover, every point `p` lies on four lines of `C`,
whose intersection is `{p}`; `g` fixes each of those lines and hence fixes `p`.
All 400 points are covered, so `g` fixes every point.  The collineation group
`Aut(W(3,7)) = PΓSp(4,7) = PGSp(4,7)` (q=7 prime) acts faithfully on points, so
`g = 1`.  Thus `Stab_{Aut(W(3,7))}(C) = {1}`.  In particular no involution or
other nonidentity element fixes `C`, so `C` is not a member of any
involution-fixed or otherwise symmetric family.  The same conclusion follows
from order-1 line-collinearity Aut, since `g` also induces a graph automorphism
of `G(C)`.

The 164 masks are therefore certified **genuinely asymmetric** exact m4 covers.
No claim is made for the order-2/order-4 covers about whether their incidental
graph automorphisms are induced by geometric collineations; their stabilizers
could be smaller than their graph automorphism groups.  Only the order-1
certificates are used for the asymmetry claim.

## 4. Correlation with skew-CN profile classes (complete census)

Round9 partitioned the 1670 masks into 76 exact skew-common-neighbor histogram
profiles (computed after our witness reconstruction, the histogram is
invariant under graph isomorphism).  Recomputing the true class of every
complement member (`fix_complement_classes.py`) gives a striking exact law:

> **Aut order is constant on each of the 76 profile classes**, over all its
> masks (canonical and complement).  No class is mixed.  Complement maps
> classes in pairs with equal order.

* **Trivial order-1 classes (10 classes, 5 complement pairs, 164 masks):**
  `(14,15)`: 48 masks, overlap Y0 range [38,62];
  `(24,25)`: 34 masks, [36,64];
  `(28,29)`: 34 masks, [36,64];
  `(44,45)`: 24 masks, [38,62];
  `(48,51)`: 24 masks, [38,62].
* **Order-2 classes (54 classes, 1340 masks):** `0-13,16,18,20,21,26,27,32,
  33,36-43,46,47,49,50,52,53,56-73` (full per-class table in
  `results/class_census.json` and `results/summary.json`).
* **Order-4 classes (12 classes, 166 masks):** `17,19,22,23,30,31,34,35,54,
  55,74,75`.  All 166 are similarly complete order4 groups; for the
  representative row15, all three nonidentity elements are involutions with
  different fixed-point counts, i.e. the group is C2 x C2.  (Per-class moved
  patterns are recorded in `results/ir_scan_fixed.jsonl`.)

All trivial masks have Y0 overlap in **[36, 64]** (canonical members and
complements each range [36,64]); none contains Y0 (overlap 100) and none is
disjoint from it.  Their splits into two 2-covers are UNSAT for all 1670 by
round9, so these asymmetric covers are also unsplittable individually; this
does not by itself give a new 2-cover or fixed-Y0 extension.

Class-id note: `ir_scan_raw_classids.jsonl` copied the canonical member's
class id to the complement row.  `ir_scan_fixed.jsonl`, `summary.json`,
`class_census.json`, `classification_all1670.tsv` and `asymmetric_164_*`
contain the true class of every mask.  In particular row100 canonical is class
**24**; its complement is class **25** (they are a complement-paired class
pair).  Root's "row100 class25" refers to the complement member.

## 5. Files

Scripts:
* `common.py` — wplane geometry (tracked wplane.py), cover checker, WL
  refinement, exhaustive IR enumerator.
* `ir_scan.py` — 16-process full classification of all 1670 masks on line and
  colored incidence graphs (`CAP=16`; complete flags recorded).
* `fix_complement_classes.py` — recompute complement skew-CN histograms and true
  profile classes; writes `results/ir_scan_fixed.jsonl`, `class_census.json`.
* `summarize.py` — builds all final aggregates/lists (`results/summary.json`,
  `asymmetric_164_*`, `classification_all1670.tsv`).
* `make_witness.py` — detailed witness JSON per representative (lines, loads,
  edges, adjacency bitmasks, point->lines, profiles, full custom IR counts and
  embedded NX results).
* `nx_verify.py` — independent NetworkX GraphMatcher exhaustive counter.

Results:
* `results/summary.json` — authoritative machine-readable summary, per-class
  census, 10 representatives, all 82 trivial pairs with masks/overlaps.
* `results/class_census.json` — per true profile class counts/orders/overlaps.
* `results/classification_all1670.tsv` — one row per mask: mask order, pair_id,
  member, hex, true class, canonical class, overlap Y0, line/bip Aut order,
  nodes, elapsed, class order tag.
* `results/asymmetric_164_masks.jsonl.gz` — all **164** trivial-certified masks:
  hex, sha256, **lines (200 each)**, true class, overlap Y0, Aut records.
* `results/asymmetric_164_hex.txt` — same 164 masks as plain hex lines.
* `results/ir_scan_fixed.jsonl` — raw per-mask full records (true classes).
* `results/ir_scan_raw_classids.jsonl` — original raw log (complement class
  field inherited from canonical; retained only for provenance).
* `results/nx_row*_line.json` — completed independent NX results (8 trivial
  classes + row15 order4).
* `witnesses/witness_row{2,17,28,34,100,104,122,180,183,189}.json` — one
  detailed canonical witness per trivial profile class
  (`summary.json` lists class, hex, overlap, checks).
* `witnesses/summary.json` — compact table of the ten detailed witnesses.

## 6. Limitations / honest scope

* Timebox ~25 min; full 1670 IR census took ~9.6 min wall on 16 workers, plus
  independent NX checks.  Optional NX checks for classes 48/51 and colored-NX
  exhaustion were stopped and are not claimed.
* The census is exhaustive for the 1670 round9 masks only, not for all m4
  covers of W(3,7).  It proves existence of at least 164 asymmetric masks
  (82 complementary pairs, 10 graph-profile types); it does not claim these
  are all asymmetric m4 covers.
* Asymmetry here means trivial setwise stabilizer in Aut(W(3,7)).  We did not
  determine which isomorphic/Sp orbits the 164 covers fall into, nor the
  actual stabilizers of the order2/4 covers.
* No commits or tracked edits were made; all artifacts are in this scratch
  directory, <5 MB.
