# The six known 4-ovoids (hemisystems) of W(3,7) occupy exactly **three** Sp(4,7)-orbits

`research/experiments/w37-k53-20261202/independent_hemi_orbits/`, 2026-12-02.
No git commands, no PDF/HTML. Everything written stays in this directory; the
inputs (board file, the six 4-ovoids, the 2-ovoid partition) are only *read*
from the sibling experiments and re-verified here.

## Bottom line

> **The six explicit 4-ovoids divide into 3 orbits under Sp(4,7), and the same 3
> orbits under the full collineation group PGSp(4,7). Each orbit is exactly one
> complementary pair {S, S^c}: complementation is realised *inside* the group, by
> an explicit verified involution. Nothing else among the six is equivalent: the
> answer is 3, not 6, and not 1.**

| class | sets | K4 (non-isotropic profile) | \|Stab_PSp\| | PSp-orbit size |
|---|---|---|---|---|
| A | P1+P2, P3+P4 | 12286 | 1 | 138 297 600 |
| B | P1+P3, P2+P4 | 12322 | 1 | 138 297 600 |
| C | P1+P4, P2+P3 | 13150 | 30 | 4 609 920 |

Consequences that follow from the same run (and are worth recording):

* **Every one of the three complementary pairs is internally equivalent.** The
  earlier invariant packages could not have decided this: `n_j` is *palindromic*
  and the "perp" profile maps `v -> 392 - v` under complementation, so **every
  line-based invariant is blind to S vs S^c by construction**. It took the group.
* **No group element relates different classes**, confirmed by the same complete
  enumeration (0 frames), so the `n_j / K4` separation is not merely an invariant
  separation but a genuine orbit separation.
* **The total number of hemisystems of W(3,7) is at least 281 205 120**
  (= 138 297 600 + 138 297 600 + 4 609 920), since the three orbits are disjoint
  and each is realised by the six witnesses. (The total number is still unknown;
  see §6.)
* Two of the three classes have **trivial PSp-stabiliser** and therefore orbit
  size |PSp(4,7)| = 138 297 600 — the group acts *freely* on them.

## 1. What was rebuilt and re-verified (independently of the earlier code)

`w37lib.py` builds W(3,7) from coordinates only:

* points = 1-dimensional subspaces of F_7^4, canonical representative = first
  nonzero entry 1, point ids = increasing base-7 value (0..399);
* lines = totally isotropic 2-spaces for `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`;
* `B` gives 400 isotropic + 2450 non-isotropic lines of PG(3,7) (2850 total).

| check | result |
|---|---|
| rebuilt isotropic lines vs the board file `independent_dfs/w37_board.txt` | identical (400/400, as point sets) |
| points per line / lines per point | 8 / 8 |
| a point pair on more than one line | 0 (max multiplicity 1) |
| collinearity degrees | 56 for all 400 points (srg(400,56,6,8)) |
| six 4-ovoids, `|S cap L|` over the 400 board lines | `{4: 400}` for all six |
| complements | P1+P2<->P3+P4, P1+P3<->P2+P4, P1+P4<->P2+P3 |
| `n_j`, K3, K4, K5 | reproduce the earlier numbers exactly: K4 = 12286 / 12322 / 13150 |

**Earlier-round linkage.** The K4 values of `independent_m_census37` are
reproduced digit for digit, which also confirms that the point labelling here is
the same one used by the whole w37-k53 programme.

## 2. The acting group is explicit (not a black box)

`stage2_group.py` builds actual 4x4 matrices over F_7 that satisfy
`M^T J M = J` (26 candidates, all verified), turns each into a permutation of the
400 points, and verifies **bijection + every one of the 400 board lines maps onto
a board line**. Then sympy's Schreier–Sims gives

```
|G| = 138 297 600 = |Sp(4,7)|/2 = |PSp(4,7)|
```

so `G` is *exactly* the projective image of Sp(4,7) — not a subgroup. (For q = 7
prime the collineation group of W(3,q) is PGSp(4,7) of order 276 595 200, twice
PSp; both are treated below.)

## 3. Method: complete enumeration instead of a hopeless random search

Random search over 2.8 x 10^8 elements is hopeless, and a BFS on the orbit of a
200-point set is hopeless too (the orbits have ~10^8 elements). Instead the whole
group is **enumerated exactly once**, by frames:

```
p*  = a fixed point of S                       (so g(p*) must lie in the target T)
E1  = canonical rep of the point g(p*)         (400 choices)
F1  = g(f1), any of the 2058 vectors with B(E1,F1) != 0
E2  = g(e2), any of the 48 nonzero vectors of W = <E1,F1>^perp
F2  = g(f2), one of the 7 vectors in W with B(E2,F2) = B(E1,F1)
```

`400 * 2058 * 48 * 7 = 276 595 200 = |Sp(4,7)|` — the count is exact and the
program prints it, so **completeness is certified by the arithmetic, not assumed**.
Every projective collineation occurs exactly twice (g and -g). For each frame
`M = [E1|F1|E2|F2]` a two-point fingerprint of S is tested, and a full 200-point
test follows only on a fingerprint match.

All 6 x 6 cases were run (6 processes, `frame_search.c`, ~6 min each). Total
frames seen across the six runs: 6 x 276 595 200. **512 frames survived, all 512
were re-verified in Python** (`stage4_verify.py`, `stage5_summary.py`): the
induced permutation is a bijection, maps every board line onto a board line, and
maps S *exactly* onto the declared T. Verdict: 512/512 OK, 0 failures.

## 4. The equivalence table (frames; 2 frames = 1 group element)

| S \ T | P1+P2 | P1+P3 | P1+P4 | P2+P3 | P2+P4 | P3+P4 |
|---|---|---|---|---|---|---|
| P1+P2 | **4** | 0 | 0 | 0 | 0 | **4** |
| P1+P3 | 0 | **4** | 0 | 0 | **4** | 0 |
| P1+P4 | 0 | 0 | **120** | **120** | 0 | 0 |
| P2+P3 | 0 | 0 | **120** | **120** | 0 | 0 |
| P2+P4 | 0 | **4** | 0 | 0 | **4** | 0 |
| P3+P4 | **4** | 0 | 0 | 0 | 0 | **4** |

Every non-zero entry is consistent (a coset of the stabiliser always has the same
size, and the table is symmetric), and every zero was established by a *complete*
search, not by sampling. So *S ~ T is decided for all 36 ordered pairs.*

Stabiliser orders (frames/2): `|Stab_PGSp| = 2, 2, 60, 60, 2, 2` and
`|Stab_PSp| = 1, 1, 30, 30, 1, 1` for P1+P2, P1+P3, P1+P4, P2+P3, P2+P4, P3+P4.
The PSp/not-PSp split is decided by `lam = B(E1,F1)` modulo squares
(PSp <=> lam in {1,2,4}); the two frames of one element always carry the same lam,
so this is well defined. Orbit sizes follow by orbit–stabiliser:

* under PSp(4,7) (image of Sp(4,7)): 138 297 600 / 138 297 600 / 4 609 920;
* under PGSp(4,7) : 138 297 600 / 138 297 600 / 4 609 920 (the same, because
  `|Stab_PGSp| = 2|Stab_PSp|` in all three classes).

## 5. Complement witnesses — explicit, verified, and inside PSp

For each class one complement-swapping element was found **in PSp** (so the
equivalence survives even if one insists on the symplectic group, not the larger
collineation group). `witnesses.json` holds the 4x4 matrix (as the four columns
E1|F1|E2|F2) *and* the full 400-point permutation; `stage4_verify.py` recomputes
the permutation from the matrix and checks it against the board from scratch.

| witness | lam | in PSp | verified | structure |
|---|---|---|---|---|
| P1+P2 -> P3+P4 | 4 | yes | perm is a collineation, image = P3+P4 | **g^2 = identity** |
| P1+P3 -> P2+P4 | 1 | yes | perm is a collineation, image = P2+P4 | **g^2 = identity** |
| P1+P4 -> P2+P3 | 4 | yes | perm is a collineation, image = P2+P3 | g^2 in Stab(S), g^2 != id |

Since g(S) = S^c always implies g(S^c) = S, one has g^2 in Stab(S) automatically;
in classes A and B the stabiliser is trivial, so **the complement swap is an
involution** there. This is a genuine structural statement: *the complement of a
hemisystem is not an abstract "other" object — for these three classes it is
reached by an involution of PSp(4,7)*.

## 6. Task 3 — 4-ovoids from *other* 2-ovoid partitions

Honest and precise answer, in two halves:

* **Proved here (closure):** for every g in PSp(4,7), the partition
  `g(P) = {g(P1),...,g(P4)}` is again a 4-partition into 2-ovoids, and its six
  unions are `g(Pi) u g(Pj) = g(Pi u Pj)`, i.e. **group images of the six sets
  above**. Hence *every* 4-partition in the Sp(4,7)-orbit of the known partition
  produces exactly the same three classes — no new class. (The stabiliser of the
  partition is the subgroup generated by whatever fixes it; the statement does not
  need its order.)
* **Open here:** whether some 4-partition into 2-ovoids *outside* that orbit
  exists, and whether its unions would fall into new classes. No search for
  further 2-ovoid partitions was run in this experiment, so nothing is claimed
  about them. The same applies to 4-ovoids that are not unions of two 2-ovoids at
  all — the existence of such objects is untouched by this work.

## 7. What is proved, and what is not

**Proved (finite computation, every step re-verified from coordinates):**

1. The board file is a GQ(7,7) isomorphic to the coordinate model of W(3,7)
   (identical line sets); the six sets are 4-ovoids (400 lines, 4 points each).
2. The 26 explicit symplectic matrices generate a group of order exactly
   138 297 600 = |PSp(4,7)|, the full projective image of Sp(4,7); every generator
   is verified to be a collineation of the board.
3. Among the six sets there are **exactly 3 orbits**, and the complete 36-pair
   enumeration decides every pair: the classes are {P1+P2,P3+P4}, {P1+P3,P2+P4},
   {P1+P4,P2+P3}. This is a decision, not a bound: 0 frames means no element
   exists, since the enumeration is exhaustive (certified by the exact count
   276 595 200 = |Sp(4,7)|).
4. The three classes are distinguished independently by K4 = 12286 / 12322 /
   13150 (reproducing the previous round) — and now also by the group itself.
5. Stabiliser orders, orbit sizes, and the lower bound 281 205 120 on the total
   number of hemisystems of W(3,7).

**Not proved / open:**

* The **total** number of 4-ovoids of W(3,7) (and the total number of orbits).
  This experiment only settles how many orbits the six known ones occupy. What it
  adds is that the three orbits are huge (138M, 138M, 4.6M), so the known
  hemisystems are a vanishing fraction of the total if the total is large.
* Whether an inequivalent 2-ovoid partition exists (see §6).
* No claim is made about 4-ovoids of W(3,q) for q != 7, nor about the
  classification of hemisystems in the literature.

**Caveat on "Sp(4,7)".** Sp(4,7) acts on the 400 points through PSp(4,7)
(kernel {+-I}), order 138 297 600; the full collineation group is PGSp(4,7) of
order 276 595 200. Both were computed: **the orbit partition is the same** and the
orbit sizes coincide, so the answer does not depend on which of the two one means.

## 8. Files

| file | content |
|---|---|
| `w37lib.py` | independent model: points, lines, B-form, symplectic matrices, invariants |
| `stage1_verify.py` -> `stage1.log`, `geometry.json`, `six_sets.json` | board rebuild + 6 sets + n_j/K4 + spectra |
| `stage2_group.py` -> `stage2.log`, `group.json` | 26 verified collineations, generators as 400-perms, group order |
| `frame_search.c` | the complete frame enumeration (C, prints the exact frame count) |
| `targets_S*.txt`, `hits_S*.txt` | inputs and raw hits of the six complete runs |
| `stage4_verify.py` -> `stage4.log`, `equivalence.json` | witness re-verification (PSp/PGSp split) |
| `stage5_summary.py` -> `stage5.log` | final bookkeeping, involution check |
| **`ovoids.json`** | the six 4-ovoids (200 point ids each), histograms, n_j, K4, complement map, class |
| **`orbits.json`** | the answer: 3 orbits, classes, stabilisers, orbit sizes, frame table, lower bound |
| **`witnesses.json`** | all 512 verified frames: matrix (E1,F1,E2,F2), lam, in_PSp, 400-point permutation |

Reproduce: `python stage1_verify.py` (~22 s), `python stage2_group.py` (~8 s),
`gcc -O3 -o frame_search.exe frame_search.c` then six runs of
`./frame_search.exe targets_S<i>.txt hits_S<i>.txt` (~6 min each, parallel),
`python stage4_verify.py`, `python stage5_summary.py`.
