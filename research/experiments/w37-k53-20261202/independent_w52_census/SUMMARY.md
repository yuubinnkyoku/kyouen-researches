# Census of m-ovoids of W(5,2)

**Status: VERIFIED (exhaustive computation) + PROVED (structure/counting).** No publication claim.

Space: W(5,2), the rank-3 symplectic polar space over F_2, generated from
`B(x,y) = x0y1-x1y0+x2y3-x3y2+x4y5-x5y4`. Points = the 63 nonzero vectors of F_2^6
(point index = bit = v-1), lines = totally isotropic 2-spaces, planes = maximal
totally isotropic 3-spaces.

Two definitions are used below and *kept separate throughout*:

* **(a) line sense** (GQ-style, the one used for W(3,q)): every **line** meets S in exactly m points.
* **(b) generator sense** (the classical polar-space sense): every **maximal subspace (plane)** meets S in exactly m points.

For W(5,2) these are genuinely different, because maximal subspaces are planes (7 points),
not lines (3 points).

## 1. The model (VERIFIED)

| quantity | value | check |
|---|---|---|
| points | 63 | `verify_geom.py` |
| lines | 315 | all size 3 |
| planes (maximal totally isotropic) | 135 | all size 7 (= PG(2,2) Fano) |
| lines / planes through a point | 15 / 15 | uniform |
| lines per plane, planes per line | 7 / 3 | 315·3 = 135·7 = 945 |
| collinearity graph | srg(63,30,13,15) | λ, μ computed exactly |
| spectrum | 30¹, 3³⁵, (−5)²⁷ | Hoffman bound α ≤ 9 |
| group | Sp(6,2), order 1 451 520 | 63 transvections t_a(x)=x+B(x,a)a, each exhaustively verified to be a B-isometry |

## 2. Double counting (PROVED)

Every point lies on 15 lines and on 15 planes. Summing incidences m·(#blocks) = |S|·15:

* (a) |S| = 315m/15 = **21m**, and |S| ≤ 63 ⟹ m ∈ {0,1,2,3}.
* (b) |S| = 135m/15 = **9m**, and |S| ≤ 63 ⟹ m ∈ {0,…,7}.

So definition (a) admits at most four m values, and only m=1,2 can be non-trivial
(m=2 is the complement of m=1 because a line has 3 points).

## 3. The census (VERIFIED — exhaustive)

Search: complete backtracking over the 63 points for every m, with sound pruning
(per-block partial counts ≤ m, partial count + undecided < m ⟹ prune, saturated blocks
force exclusion, plus an exactness check at the leaf). Node counts in `counts.txt`.
Every emitted set was re-checked against **all** 315 lines / 135 planes by an independent
Python implementation: 0 failures. Counts are exact numbers of sets, not orbits.

| def | m | \|S\| | exists | count | # orbits | orbit sizes |
|---|---|---|---|---|---|---|
| (a) lines | 0 | 0 | yes | 1 | 1 | 1 |
| (a) lines | 1 | 21 | **no** | 0 | – | – |
| (a) lines | 2 | 42 | **no** | 0 | – | – |
| (a) lines | 3 | 63 | yes | 1 | 1 | 1 |
| (b) planes | 0 | 0 | yes | 1 | 1 | 1 |
| (b) planes | 1 | 9 | **no** | 0 | – | – |
| (b) planes | 2 | 18 | **no** | 0 | – | – |
| (b) planes | 3 | 27 | **yes** | **13384** | **3** | 28, 1260, 12096 |
| (b) planes | 4 | 36 | yes | 13384 | 3 | 28, 1260, 12096 |
| (b) planes | 5 | 45 | **no** | 0 | – | – |
| (b) planes | 6 | 54 | **no** | 0 | – | – |
| (b) planes | 7 | 63 | yes | 1 | 1 | 1 |

Consistency: count(m) = count(7−m) for definition (b) (complementation is a bijection on
m-ovoids, 3 ↔ 4 and 2 ↔ 5, 1 ↔ 6, 0 ↔ 7) — satisfied exactly (13384 = 13384, 0 = 0, 1 = 1).

**Definition (a) has no non-trivial m-ovoid at all.** The only m-ovoids are the empty set
and the whole point set. In particular there is **no 1-ovoid** (no 21-point set meeting every
line once) — see §5.

## 4. The three classes of 3-ovoids, definition (b) (VERIFIED)

The 13 384 3-ovoids fall into exactly **three** Sp(6,2)-orbits. The classes are separated by
Sp-invariants (the multiset of line-intersection sizes — manifestly invariant):

| orbit size | \|Stab\| | lines meeting S in 0/1/2/3 points | edges of induced collinearity graph on S | rep mask |
|---|---|---|---|---|
| 28 | 51 840 | 0 / 270 / 0 / 45 | 135 (10-regular on 27 pts) | see `classify.json` |
| 1260 | 1 152 | 32 / 174 / 96 / 13 | 135 (10-regular) | see `classify.json` |
| 12096 | 120 | 40 / 150 / 120 / 5 | 135 (10-regular) | see `classify.json` |

Because the three invariants are pairwise different, the three orbits are pairwise
non-isomorphic **under the full group Sp(6,2)**, not merely under the generating subgroup.
(The invariant argument also gives the upper bound rigorously: orbits of the verified
subgroup H ≤ Sp(6,2) refine Sp(6,2)-orbits, so #Sp-orbits ≤ 3, while distinct invariants give ≥ 3.)

## 5. The ovoid control (PROVED + VERIFIED)

A 1-ovoid in the **line** sense would be a set of 21 points meeting every line exactly once;
then no two of its points could be collinear, i.e. it would be a **cap** of the collinearity graph.

* Analytic (PROVED): the Hoffman bound on srg(63,30,13,15) with smallest eigenvalue −5 gives α ≤ 63·5/35 = 9 < 21.
* Computational (VERIFIED): exact maximum cap by exhaustive branch and bound = **7**.

Hence **W(5,2) has no ovoid in the line sense**, as the classical theorem
(W(2n+1,q) has ovoids only for n=1, q even) predicts. This is the requested control and it passes.

For **definition (b)** the ovoid candidate has 9 points; the census shows there is none either
(m=1 count = 0), which is the rank-3 case of the same classical theorem.

## 6. Literature comparison (Ceria–Pavese, arXiv:2207.01128)

The paper "The m-ovoids of W(5,2)" (arXiv:2207.01128, also Innovations in Incidence Geometry)
states that W(5,2) has m-ovoids **iff m = 3** and that there are **exactly three pairwise
non-isomorphic examples**, the first coming from an elliptic quadric Q⁻(5,2) polarizing to W(5,2).

* Their definition is the **generator/plane** one, i.e. our definition (b) — confirmed by the
  sizes (a 3-ovoid has 27 = 9·3 points, matching our |S| = 9m) and by the phrase "m-ovoids" in the
  polar-space sense.
* Our census reproduces the classification: **13384 3-ovoids in exactly 3 orbits**.
* Their "iff m = 3" is consistent with our table restricted to non-trivial m ≤ 3
  (m = 1, 2 do not exist). The m = 4 case is not a counterexample: it is the complement of m = 3.

**HEURISTIC (not verified):** which of the three classes is the elliptic-quadric one. The orbit of
size 28 is the natural candidate (it is the only class in which *no* line meets S in exactly 2
points, and it has the largest stabilizer), but this identification was not checked against the
quadric's defining equation. Note the class is *not* a cap: it contains 45 lines of W(5,2).

## 7. Reproduce

```
gcc -O2 -o w52.exe w52.c && ./w52.exe     # ~3 s, writes sols_*.txt and counts.txt
python verify_geom.py                     # independent model check + re-verification
python classify.py                        # orbits + exact maximum cap  (~15 s)
python make_census.py                     # -> census.json
```

Files: `census.json` (machine-readable census + classes), `classify.json` (orbits, representatives,
invariants), `verify_geom.json` (model verification), `sols_*.txt` (all solution masks),
`counts.txt` (node counts), `w52.c`, `verify_geom.py`, `classify.py`, `make_census.py`.

## 8. Honest labels

* **PROVED**: |S| = 21m / 9m by double counting; Hoffman bound α ≤ 9; a line-1-ovoid would be a 21-cap;
  the exhaustiveness of the backtracking (sound pruning, complete branching); the invariant separation
  of the three classes.
* **VERIFIED (exhaustive computation)**: all counts in the table; 0 re-verification failures over
  all 13 384 + 13 384 + 1 + 1 sets against all 135 planes / 315 lines; exact maximum cap = 7;
  the transvections are isometries and act transitively on the 63 points.
* **NOT verified / open here**: the identification of the elliptic-quadric class (HEURISTIC);
  the order |⟨t_a⟩| = 1 451 520 is taken from the classical transvection-generation theorem
  (each generator was verified to lie in Sp(6,2); no independent group-order computation was run).
* **Not attempted**: m-ovoids of W(5,q) for q > 2, higher-rank analogues, or the W(3,7) transfer.
