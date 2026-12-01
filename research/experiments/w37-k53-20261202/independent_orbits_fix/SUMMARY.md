# W(3,7) — the 86 triple orbits, rebuilt and verified from scratch

**Question.** The k = 53 sweep reduces the 10,586,800 unordered point triples of W(3,7)
to 86 representatives. Is that partition real? The premise was never verified, the
generator files were deleted, and two recorded numbers contradicted each other
(Burnside over a 235,200-element set gave **96** orbits, the BFS gave **86**; since a
subgroup can only *increase* the orbit count, the recorded group looked unclosed).

**Answer.** The 86-rep reduction is **correct**. There are exactly **86** orbits of
unordered triples under the full spread stabiliser (|K| = 235,200), the 86 stored reps
are exactly one per orbit, and the "96" was an arithmetic bug in the Burnside
fixed-point count (present in `orbits_q7.c` and reproduced here before being fixed).

Everything below was re-derived in this directory from coordinates; nothing is taken
from the deleted `.bin` files. `orbits_rebuild.c` (C) and `verify_independent.py`
(separate Python implementation) must both pass for the statement to stand.

---

## 1. Geometry (rebuilt, then matched against the stored board)

`points = 1-dim subspaces of F_7^4` (canonical rep: first nonzero entry 1, ids in
lexicographic order); `lines = totally isotropic 2-spaces` for
B(x,y) = x0y1 − x1y0 + x2y3 − x3y2 over F_7.

| check | result |
|---|---|
| points / lines | 400 / 400 |
| points per line, lines per point | 8 / 8 |
| every point has 57 orthogonal points (incl. itself) | yes |
| srg parameters | srg(400, 56, 6, 8) — λ = 6, μ = 8 uniform |
| pairs on more than one line | 0 |
| rebuilt line list vs `independent_dfs/w37_board.txt` | **identical, index for index** |

The last line matters: it proves the line indices in `spread_w37.txt` mean the same
thing here as in the k = 53 sweep.

## 2. The spread

`spread_w37.txt` = 50 line indices. Verified: 50 distinct lines, pairwise **disjoint**
point sets, union = **all 400 points**. So it is a genuine spread (q²+1 = 50 lines).

## 3. Generators and the group

`gens.txt` holds 10 permutations of the 400 points (g0…g9). Each was verified twice
independently (C and Python) for **all three** properties — the earlier
`check_group.py` checked only bijection + spread and never collinearity, which is the
gap that is now closed:

| property | C | Python |
|---|---|---|
| bijection on the 400 points | OK (10/10) | OK (10/10) |
| **every one of the 400 lines maps onto a line** | OK (10/10) | OK (10/10) |
| spread maps to itself as a set | OK (10/10) | OK (10/10) |

Group K = ⟨g0,…,g9⟩, computed by closure:

* **|K| = 235,200**;
* **closure certificate**: all |K| × 10 = **2,352,000** products k·g were formed and
  every one lies in K → K is closed, hence a genuine group;
* **every one of the 235,200 elements** was verified to be a bijection, to map all 400
  lines onto lines and to preserve the spread (0 failures). So K ≤ Stab(spread) and
  every element is a collineation of W(3,7);
* |K| = 235,200 divides |PGSp(4,7)| = 276,595,200 with quotient **1176** — exactly the
  number of spreads found by the earlier exact-cover enumeration.

That last coincidence also resolves the *other* recorded "tension". The old note
compared 235,200 with |PSp(4,7)| = 138,297,600 (quotient 588, contradiction with
1176 spreads). But the collineation group of W(3,q) is **PΓSp = PGSp** of order
276,595,200, twice PSp (a collineation preserves the polarity only up to a scalar).
With PGSp the numbers agree: 276,595,200 / 235,200 = 1176. Moreover
#spreads ≥ 1176 (enumerated) forces |Stab| ≤ 276,595,200/1176 = 235,200, and K is a
subgroup of that order, so **K = Stab(spread)** (up to the transitivity question; the
orbit statement below does not depend on it).

### Why the old generator search could not work (root cause, worth recording)

`stab_q7.c` enumerated 7,683,200 "frames" — images of a basis (p0,q0,p1,q1) with
p0,q0 on one spread line and p1,q1 on another — and kept those whose *unique linear
map* is a similitude, then checked the spread. That test is wrong in principle:
**4 points do not determine a projectivity**; they determine it only up to the
diagonal torus (the 400-odd linear maps that agree on the four basis points differ by
a non-scalar diagonal map). The "canonical" representative (basis points ↦ canonical
rep vectors) is therefore *not* a scalar multiple of the actual symmetry, and the
similitude test throws away almost all of them. That is why only **1302** elements
were found, why their orders (4, 8, 24, 25, 50) do not divide 1302, and why 58 of 60
random products of the 1302 fall outside the set. The 1302-element set is a *seed
set*, not a group — but it is rich enough that its closure is the full K = 235,200
(stage 6 of the log). The BFS orbits never depended on the frame list: they only need
the permutations, and the ones used here are verified.

## 4. Triple orbits — the verified statement

> **The orbits of unordered point triples of W(3,7) under K = Stab(spread)
> (|K| = 235,200, generated by the ten verified collineations g0…g9) partition all
> C(400,3) = 10,586,800 triples into exactly 86 orbits, of sizes**
>
> 400×3, 800×2, 19,600×6, 39,200×15, 58,800×2, 117,600×33, 235,200×25
>
> **(sum = 10,586,800 = C(400,3) exactly; 3+2+6+15+2+33+25 = 86).**

How it was established (three independent ways):

1. **Explicit BFS** over all unordered triples, bitset indexed by the combinadic rank
   in [0, 10,586,800) (1.3 MB), using the 10 generators. Every triple received exactly
   one orbit id; the bitmap popcount = 10,586,800 and the sizes sum to 10,586,800,
   so the orbits are a genuine partition.
2. **Burnside over all 235,200 elements** (no BFS involved):
   (1/|K|)·Σ_g f₃(g) = 20,227,200 / 235,200 = **86** exactly, integer.
   **The old 96 came from a bug**: the fixed-point DP used ∏(1−x^l)^(−c_l), which
   allows the same cycle to be picked repeatedly, instead of ∏(1+x^l)^{c_l}. For the
   identity alone this counts C(402,3) = 10,747,200 fixed triples instead of
   C(400,3) = 10,586,800. Corrected values: m = 2 → 9 (not 10), m = 3 → **86**
   (not 96), m = 4 → **4968** (not 5194), m = 5 → 356,799 (not 375,643),
   m = 6 → 23,327,930 (not 25,149,144). *(Any downstream number quoting 96, 5194 or
   "300 random 4-subsets hit 293 orbits" should be re-derived.)*
3. **Orbit–stabiliser certificate**: for each of the 86 reps, |K|/|Stab_K(rep)| was
   computed by scanning all 235,200 elements — it reproduces the BFS orbit size for
   **86/86** reps (0 mismatches). Python additionally re-ran a BFS for the small
   orbits: sizes 400, 400, 400, 800, 800 — exactly the small part of the multiset.

## 5. The stored 86 representatives

`reps_m3_stored.txt` (identical to `independent_q7_machinery/reps_m3.txt` and
`independent_dfs/reps_m3.txt`): 86 triples, all valid, and

* each of the 86 lies in a **distinct** orbit of K: **86 distinct orbits**;
* they cover **all 86** orbits: 0 orbits missed;
* therefore they are **exactly one representative per orbit** — neither refinement nor
  coarsening is possible, the two decompositions coincide.

Stronger still: my BFS's own canonical (colex-first) representatives came out
**byte-identical** to `reps_m3_stored.txt` (both sha256
`dfd4deab61cf471826f5223ffcd2e60be094a970bf5815142e879fe9959ff3eb`, 769 bytes), even
though this run used a *different* generating set (10 seeds, not the old 4). So the
stored list is exactly the canonical transversal of the 86 orbits.

## 6. Does 86 suffice for the k = 53 sweep? — **Yes**

Any group used to transport solutions inside the sweep must consist of collineations
preserving the spread, i.e. must be a subgroup of Stab(spread) = K. A subgroup has
*finer* orbits, so it needs *at least* 86 reps. Since the stored 86 are one per K-orbit,
they are also one per orbit of every subgroup of K, and every triple is K-equivalent
(hence Stab-equivalent) to exactly one of them. **The orbit reduction of the k = 53
sweep is sound and complete in its coverage; its only open issue is search budget.**

## 7. Files

| file | contents |
|---|---|
| `orbit_report.json` | orbit count, full size list, multiset, sum, hashes, corrections, verdict |
| `gens.txt` | the 10 verified generators (each: 400 entries, perm[p] = image of p) |
| `verification.log` | full C log (stages 1–9) + independent Python log + sha256 |
| `reps_orbits.txt` | the 86 canonical (colex-minimal) orbit representatives |
| `orbit_sizes.txt` | orbit id → size, all 86 |
| `reps_m3_stored.txt`, `spread_w37.txt` | copies of the inputs used |
| `orbits_rebuild.c` | the C rebuild (stages 1–9, all assertions/certificates) |
| `verify_independent.py` | independent Python geometry + generator + rep verification |

Reproduce: `gcc -O2 -std=c11 -o orbits_rebuild.exe orbits_rebuild.c` then
`./orbits_rebuild.exe ../independent_dfs/w37_board.txt spread_w37.txt reps_m3_stored.txt`
(≈18 s) and `python verify_independent.py` (≈4 s).
