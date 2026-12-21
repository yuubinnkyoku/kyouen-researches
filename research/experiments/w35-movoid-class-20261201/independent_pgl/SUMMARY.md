# PGL(4,5) classes of 2-ovoids of W(3,5) — independent experiment

**Question.** The 4,950,000 2-ovoids of W(3,5) (156 points, 156 totally isotropic lines for
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2` over F_5) are a single orbit under nothing known: the
prior experiments found **at least 5 orbits under PSp(4,5)** (order 4,680,000).  Here the group is
enlarged to the **full collineation group PGL(4,5)** (order 29,016,000,000), which is the
coding-theory question: a 2-ovoid is a `[52,4,40]_5` projective two-weight code, and two such
sets are code-equivalent exactly when a collineation of PG(3,5) carries one to the other.

## Answer

* The six recorded examples occupy **3 PGL(4,5)-classes**, and these are exactly the three
  PSp(4,5)-orbits they come from.
* **The PSp-orbits do not fuse under PGL(4,5)** for the three orbits represented
  (`psp_orbits_fused = false`):
  | PGL class | members | PSp orbit |
  |---|---|---|
  | 1 | `stored`, `new1` | 0 |
  | 2 | `new2` | 1 |
  | 3 | `new3`, `new4`, `new5` | 2 |

## Board (verified)

156 projective points (canonical lexicographic labelling), 156 totally isotropic lines
(GQ(5,5): 6 points per line, 6 lines per point, no triangles, 2340 isotropic pairs each on exactly
one isotropic line), 156 planes `p^perp` of 31 points; `B` alternating, skew-symmetric, bilinear.
All six examples re-verified as 2-ovoids (`line_histogram = {2: 156}`).

## Deciding invariants (all PGL(4,5)-invariant)

A collineation maps lines to lines and planes to planes, so all PG(3,5)-incidence data of a point
set is a PGL-invariant.  Computed per example:

1. **multiset of `|S ∩ L|` over all 3906 lines of PG(3,5)** — separates PSp orbit 1:
   * `new2`: `{0:1410, 1:2160, 2:4950, 3:2160, 4:1410}`
   * all others: `{0:1320, 1:2520, 2:4410, 3:2520, 4:1320}`
   ⟹ `new2` is **not** PGL-equivalent to anything in PSp orbits 0 or 2.
2. **multiset of `|S ∩ π|` over the 156 planes** — *identical* for all six:
   52 planes with 7 points, 104 with 12 points.  (Does not separate.)
3. **design of the 104 "twelve-planes"** (`|S ∩ π| = 12`): pair-incidence profile identical for
   all (`{4:294, 5:504, 6:528}`), but the **multiset of the internal line patterns** of the
   twelve-planes (for each such plane, the multiset of `|S ∩ L|` over its 31 lines) differs:
   * PSp orbit 0 has **8** plane types, including `((0,15),(1,75),(2,225),(3,45),(4,105))` ×4,
     `((0,30),(1,45),(2,225),(3,75),(4,90))` ×8, `((1,135),(2,135),(3,105),(4,90))` ×8;
   * PSp orbit 2 has **5** plane types, e.g. `((0,15),(1,90),(2,180),(3,90),(4,90))` ×44 and
     `((0,60),(2,180),(3,180),(4,45))` ×6, and none of the three orbit-0 types above.
   ⟹ PSp orbits 0 and 2 are **not** PGL-equivalent.  (The same profiles are equal inside each
   orbit, which is the expected consistency check — those pairs are PSp-equivalent.)

## Arithmetic obstruction (independent of the examples)

`4,950,000 = 2^4 · 3^2 · 5^5 · 11`, while `|PGL(4,5)| = 2^9 · 3^2 · 5^6 · 13 · 31` and
`|PSp(4,5)| = 2^6 · 3^2 · 5^4 · 13`.  Since `11 ∤ |PGL(4,5)|`, no single orbit can exhaust the
4,950,000 2-ovoids: there are **at least 2 PGL classes** (and, for the same reason, at least 2
PSp classes — the prior experiments give ≥ 5).

## Method / what is and is not decided

* Negative direction is **complete**: differing PG-incidence invariants prove inequivalence.
  Equal invariants are only necessary conditions, but inside each bucket the examples are already
  PSp-equivalent, so nothing is left undecided for these six sets.
* A constructive backtracking search over PGL(4,5) was implemented (`pgl_search.py`): it
  enumerates images of a point frame inside `S'` and prunes with the linear image of the plane
  spanned by three frame points (a valid, scale-free condition).  **Caveat:** a collineation is
  determined by a **5-point** frame; with 4 points a diagonal scaling stays free, so the 4-point
  search is *incomplete* and its negative answers are **not** used as evidence.  Its one verified
  positive result is reported: an explicit invertible matrix mapping `new3` bijectively onto
  `new4` (verified pointwise on all 52 points) — consistent with both lying in PSp orbit 2.
* Scope: only 3 of the ≥ 5 PSp orbits are represented (their sizes are 1,170,000 + 780,000 +
  780,000 = 2,730,000 of 4,950,000).  Whether the remaining PSp orbits fuse with these or with
  each other is **not** decided here; the total number of PGL classes is ≥ 2 and unknown.

Files: `invariants.py` (board + invariants + result.json), `pgl_search.py` (constructive
attempt), `result.json`.
