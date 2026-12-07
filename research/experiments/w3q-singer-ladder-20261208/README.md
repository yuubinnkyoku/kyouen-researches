# Singer-invariant m-ovoid ladder for W(3,q) and Q(4,q)

Exhaustive census of the `m`-ovoids and `m`-covers of `W(3,q)` that are invariant
under the projective Singer cycle, for `q = 3, 5, 7` completely and for
`q = 11, 13` on targeted cells.

The knowledge claim is in `research/knowledge/items/K1822-singer-invariant-ovoid-closed-forms.md`.
This README records the method, the reproduction commands, and the failures.

## Setup

`W(3,q)`: points are the 1-dimensional subspaces of `F_q^4`, lines are the totally
isotropic 2-spaces for `B(x,y) = x0y1 − x1y0 + x2y3 − x3y2`. Prime `q` only.

A Singer cycle is an element `g` of `Sp(4,q)` of order `q²+1`. Its projective image has
order `(q²+1)/2` and acts freely on points and on lines, giving `2(q+1)` orbits of size
`(q²+1)/2` on each side. An orbit union is an `m`-ovoid only when it uses exactly `2m`
orbits, because `|m-ovoid| = m(q²+1)`.

## Two closed forms

```
point side, m-ovoids of W(3,q):    C((q+1)/2, m/2)  for even m,  0 for odd m
line side,  m-ovoids of Q(4,q):    1 at m = 0,1,q,q+1;  2(q-1) at m = (q+1)/2;  0 else
```

Observed:

| q | point side (m = 0,1,2,...) | line side (m = 0,1,2,...) |
|---|---|---|
| 3 | 1, 0, 2, 0, 1 | 1, 1, 4, 1, 1 |
| 5 | 1, 0, 3, 0, 3, 0, 1 | 1, 1, 0, 8, 0, 1, 1 |
| 7 | 1, 0, 4, 0, 6, 0, 4, 0, 1 | 1, 1, 0, 0, 12, 0, 0, 1, 1 |
| 11 | m=1→0, 2→6, 3→0, 4→15 | m=1→1, 2→0, 3→0, 6→20 |
| 13 | m=1→0, 2→7, 3→0 | m=1→1, 2→0, 3→0 |

`2(q−1) = 4, 8, 12` at `q = 3, 5, 7` predicts `20` at `q = 11`, which the run confirms.

Consequence: the `(q+1)/2` Singer-invariant 2-ovoids are pairwise disjoint and partition
the points (the `m=4` count equals the number of pairs), so every even invariant `m`-ovoid
is a union of `m/2` of them. That generalises the `q=7` four-block partition of K1750 to
`q = 3, 5, 11`; `q = 13` has only the block count `7` checked, not `m=4`.

## Prior ownership

The `q=7` row is **not new**. K1697 recorded it first (with a wrong zero row on the line
side), K1707 and K1708 corrected it, and K1708 gives the complete table
`point 1,0,4,0,6,0,4,0,1 / line 1,1,0,0,12,0,0,1,1` for all five classes of order-25
elements. This run reproduces those numbers with an independent implementation, which is a
useful control but not a new result. The new content is the two closed forms and the
`q = 3, 5, 11, 13` rows.

## Verification

- Every reported solution is re-checked by the slow verifier in `geo.py`
  (`check_ovoid`, `check_cover`): no bit tricks, all 400 lines / all 400 points counted.
  `verification_all_ok = true` in the output.
- Parameters are **measured, not assumed**: `census_by_m` enumerates `2m`-orbit unions and
  records the constant that is actually attained (`attained_constants`). All cells attain
  exactly `m` (`constant_consistent = true`).
- Complement symmetry `m ↔ q+1−m` holds in every complete table, as it must.
- Orbit structure checked per `q`: `2(q+1)` orbits of `(q²+1)/2` on both sides.
- Deterministic output (fixed seed, no timing fields). Two runs are byte identical:
  `sha256 = 76b7b9959a39f86c6cf9dd7d9acb85afc500eaaf4fa1bb20a1065b66e534e955` (LF endings; the script writes the file itself, so the hash does not depend on shell newline translation).

## Failures and traps

- **Indexing trap (self-caught).** The first version enumerated unions of `m` orbits and
  labelled them by `m`, but an `m`-ovoid needs `2m` orbits. With the wrong index the
  `q=11` row appeared to contradict the closed form (it reported a 2-ovoid count of 0 where
  the answer is 6). The fix was to enumerate `2m` orbits and to record the attained constant
  instead of assuming it. This is the second time in this line of work that a labelling error
  looked like a geometric finding, so the output now carries the measurement.
- **`q=13` is expensive to build.** `geo.build` is `O((q+1)(q²+1))` in points; `q=13` takes
  about 50 s and `q=11` about 10 s. Larger `q` (`17, 19`) would need `O(n²)` avoidance in
  more places; not attempted here.
- **`m=4` at `q=13` is out of reach** by brute enumeration of orbit unions
  (`C(28,8) = 3.1e6` is feasible but was not run), so the partition claim stops at `q=11`.
- The closed forms are observations at five values of `q`, not a theorem. In particular no
  reason is given for odd `m` always being zero.
- Non-prime `q` is not covered by this model. `q = 9` matters because `(q+1)/2 = 5` is odd.

## Reproduction

```sh
cd research/experiments/w3q-singer-ladder-20261208
python run_all.py            # writes output/singer_ladder.json with LF endings
# two runs must be byte identical; the sweep takes several minutes, q=13 dominating
sha256sum output/singer_ladder.json
```

Python 3 only, no third-party packages. `geo.py` also runs standalone
(`python geo.py <q>`) to print the point and line counts.
