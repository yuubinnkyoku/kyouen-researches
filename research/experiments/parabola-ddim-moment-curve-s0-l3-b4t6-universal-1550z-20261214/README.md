# L3 B4T6: universal symbolic proof for the 6-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214`
Verifier: `scripts/l3_b4t6.py` — prints `B4T6PROOF_OK checks=3668`;
two runs byte-identical on stdout and stderr; runtime < 1 s.

## Theorem B4T6

For every wedge pair `b >= e+1 >= 2` and every
`m >= m0(b,e) = 2b+e+7`, the grammar

```
T(b,e) = (0,0), (0,1)^b, (1,1), (1,2)^b, (1,1), (1,2)^e
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
G(b,e,m) = ((-1-b,-b), (1-e,1-e), (3,m-4-2b-e), (m-2-2b-e,4m)).
```

Total inc (exact closed form):

```
inc = (4b+2e+6)m - 2(b+2)(b+2e+3)
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the first `(1,1)`
push `2m-2b-4`; each first-`(1,2)` push (b of them) `2m-2b-4`; the
second `(1,1)` push and every second-`(1,2)` push (e of them)
`2m-4b-8`; every loop's per-step inc is t-INDEPENDENT; every step
inc >= 4).

Cap algebra — the FULLY FACTORED form, the SECOND consecutive
return of the pattern:

```
20m - inc = 2[(7-2b-e)m + (b+2)(b+2e+3)]
```

The intercept factors into linear forms `(b+2)(b+2e+3)` — the
K2334/K2335/K2336 pattern, returning immediately after K2340
(B4T7): two consecutive fully-factored templates, after the
irreducible intercepts of K2337 (B4T15) and K2339 (B4T9) and the
semi-factored bracket of K2338 (B4T12). The death law below uses
`Q = (b+2)(b+2e+3)` and `D = 2b+e-7`.

Consequences:

* **Immortality** iff `2b+e <= 7` — exactly 2 wedge pairs
  `(2,1),(3,1)`. Universal one-line algebra: the slope
  `2(7-2b-e) >= 0` and the intercept `2(b+2)(b+2e+3) > 0` (every
  monomial of `b^2+2be+5b+4e+6` is positive on `b >= 2, e >= 1`),
  so `20m > inc` for every `m >= 1` (per-pair oracles are ALSO run,
  each universal in m).
* **Death law** for `2b+e >= 8`: visible iff `m <= Q/D`, i.e.
  `death_m = floor(Q/D) + 1` (the K2330 R5 death law, proved for
  this template; exact death points verified for all 848 windowed
  wedge pairs with `m0 <= 110`, of which 844 have an EMPTY window
  `m* < m0` — finite sweep of the proved identity, disclosed).
* **Window classification** (universal integer algebra, D3b): with
  `Gfun(b,e) = Q - m0*D = -3b^2-2be-e^2+5b+4e+55`, the window is
  `[m0, m0+floor(Gfun/D)]`, nonempty iff `Gfun >= 0`, and a
  SINGLETON iff `0 <= Gfun < D`. `Gfun` is strictly decreasing in
  `b` (increment `-6b-2e+2 < 0`) and in `e` on the wedge
  (increment `-2b-2e+3 < 0`); `Gfun(5,1) = -2 < 0` kills all
  `b >= 5` (with both decrements); the exact tables for
  `b in {2,3,4}` give:
  * immortal pairs: exactly 2 — `(2,1)`, `(3,1)`;
  * windowed pairs: exactly 4 — `(3,2)` len 36, `(4,1)` len 12,
    `(4,2)` len 6, `(4,3)` len 2 (all with `m0 <= 110`; the
    2-point window of `(4,3)` is the SHORTEST window of the
    template series so far);
  * one-point windows: NONE — the closest is `(4,3)` with
    `Gfun = 6 = 1.5*D`.

So the template's ON-LATTICE census footprint at `m <= 110` is
exactly its **6 published groups (2 immortal rays + 4 windowed
rays + 1 QUASI ray), 0 further singletons, 0 off-lattice
groups** — and the quasi group is now itself a theorem (next
section).

## HEADLINE: the first quasi ray of the K2331 decomposition is
fully explained by a universal proof

The published census decomposes the 4-block leftover into 226
clean rays + 3 quasi rays + 26 singletons. The 6 groups of THIS
template are 5 clean rays + the quasi group `(2,1)` (kind quasi,
`n = 100`, `mlo = 10`, `mhi = 110`, `holes = [11]`,
`inc = [16,-56]`, `n_ray = 99`). The quasi group has an
ANOMALOUS PREFIX at `m = 10` (two points below the ray start), a
HOLE at `m = 11`, and a ray body `[12,110]`. All three parts are
now machine-checked structure:

* **The anomalous prefix is the E1b regime-exit state.** At
  `m = m0-2 = 10` the grammar does NOT stall: it completes and
  EXITS the family regime (E1b), reaching
  `X(2,1,10) = ((-3,-2),(0,0),(4,39),(41,41))` — byte-equal to
  the published `anomalous_prefix` record, replay-verified. The
  X-state total inc is `INC + 6m+4b+2e+6` (the E1c2 identity: all
  pre-final pushes follow the regime per-step formulas at `m0-2`
  — the degenerate push's inc EQUALS the regime formula there,
  an identity — and only the final push deviates, inc
  `8m+2e-2`); at `(2,1)` this predicts exactly the published
  prefix inc **180**.
* **The prefix is UNIQUELY (2,1), universally.** D3b(vii): the
  anomalous-prefix visibility function
  `f(b,e) = cap(m0-2) - X-inc = -6b^2-4be-2e^2+2b+4e+46` is
  strictly decreasing in `b` (increment `-12b-4e-4 < 0`) and in
  `e` (increment `-4b-4e+2 < 0`); `f(2,1) = 20 >= 0` and
  `f(3,1) = -12 < 0`, so the X prefix state is census-visible
  ONLY at `(2,1)` — no other wedge pair can ever produce a
  visible anomalous prefix. (R2b confirms: 1 of 66 grid pairs.)
* **The hole is the E1 edge, and it is inc-on-law.** At
  `m = m0-1 = 11` the grammar completes but the last `(1,2)`
  push annihilates BOTH block 1 and block 2 (each a singleton at
  the corner): the reached state is the 3-block
  `((-1-b,-b),(1-e,1-e),(4,4m))` — OUTSIDE the 4-block universe,
  hence the census hole. The last inc is `2e+4`, and
  `2e+4 == 2m-4b-8` at `m = m0-1` is an IDENTITY (E1c), so the
  total inc at `m0-1` equals the ray-law closed form
  (at `(2,1)`: `120 = 16*11-56`): the hole state is inc-on-law
  (R2b confirms it is IN the census for 7 of 66 pairs, with BFS
  inc == the closed form).
* **The ray body starts exactly at m0.** `n_ray = 99 =
  110-m0+1`, i.e. the ray is `[m0,110]` with the single hole at
  `m0-1` — the census edge law `mlo(ray) == m0` holds for the
  quasi group's ray body too (structural via E2/W2, 6/6 groups).

This is the first quasi ray of the decomposition to be reduced to
universal single-step lemmas: its slope/intercept, its prefix
state, its prefix inc, its hole, and the uniqueness of its prefix
are all machine-checked. The remaining 2 quasi rays of the census
are not covered by this kit.

## The lattice relation c = b and the doubly structural wedge

The census hull coordinates of this template are `(b,c,f)` (the
first `(1,2)`-loop count c and the second `(1,2)`-loop count f);
the family is DEFINED by `c = b` (K2335 precedent: the census
lattice relation as the family definition), with the wedge
`b >= f+1` (`e = f`). The wedge is STRUCTURAL (W2, universal):
off-wedge (`e >= b`) the block0/block1 gap `b+1-e <= 1 < 2` of G
is m-free, so G is not a valid block state for ANY m — the census
wedge is a theorem, as in K2336 (B4T18), K2338 (B4T12), K2340
(B4T7). Here the wedge is DOUBLY structural (W2 + D4b): it is
ALSO the L7 no-merge point (the final `(1,2)` push's singleton
`(2-e,2-e)` merges into block 0 exactly at `e = b`) and it places
the L6 loop range `t <= e-2` inside the `r_minus_s` link
`b >= t+2` with margin `b-e-1 >= 0`. Off-lattice grammars
`(b,c,f)` with `NOT(c = b and 1 <= f <= b-1)` are probed finitely
(R4, disclosed): 24 grammars in `[1,3]^3` — 15 stalled, 9
completed to a state OUTSIDE the family regime, 0 reached the
family state G (`c > b` fires the `(1,2)`-loop merge at
`t = b-1` mid-loop; `c < b` stops the first `(1,2)` loop before
its merge point; `f >= b` fires the L7 merge at `e = b`). Out of
scope, as in K2338/K2339/K2340.

## The IDENTICAL r_minus_s link pair (new structure)

Both `(1,2)` loops of this grammar are guarded by the SAME
loop-relative no-merge link `r_minus_s` (`b >= t+2`, the published
`Dom` plan): the first loop L4a (the wandering singleton
`(1-t,1-t)` would merge into block 0 `(-1-b,-1-b)` only at
`t = b-1`, the L4b merge) and the second loop L6 (the wandering
singleton would merge into block 0 only at `t = b-1` or `b+2`,
both excluded). This is the first template in the series whose
two loop-relative no-merge links are IDENTICAL — a strengthening
of K2339's three-fold r_minus_s use (three loops of the same
kind) and K2340's d_minus_s two-loop guard (two DIFFERENT links
of the same kind). The L4a corner `t = b-2` meets the link with
equality (link-tight, the L4b merge); the L6 corner `t = e-2`
meets it with wedge margin `b-e-1 >= 0` (D4b). Both merges of
the chain are TIGHT adjacency identities: the L4b singleton
`(1-b,1-b)` merges into block 0 with `-b = (-1-b)+1`; the L5
block2/3 adjacency is an identity; the L7 no-merge is exactly the
wedge. Per-step inc is t-independent in BOTH loops
(`2m-2b-4` and `2m-4b-8`), as in K2340 (contrast K2339's
t-dependent `(2,2)^f` loop).

## Edge structure

* `m = m0-1 = 2b+e+6` (E1, universal): the grammar completes (no
  skip) but the final `(1,2)` push annihilates BOTH block 1
  (singleton `(2-e,2-e)`) AND block 2 (singleton `(3,3)`); the
  reached state is the 3-block
  `((-1-b,-b),(1-e,1-e),(4,4m))`, last inc `2e+4`. The schema
  state G is NOT reached at m0-1. The identity `2e+4 == 2m-4b-8`
  at `m = m0-1` (E1c) puts the total inc ON the ray law — the
  census hole state is inc-on-law.
* `m = m0-2 = 2b+e+5` (E1b, universal): NO stall (as in
  K2336/K2338/K2340; contrast K2337/K2339 which stall at m0-2) —
  the grammar EXITS the family regime, and TWO cases converge to
  the same 3-block state
  `Y = ((-1-b,-b),(2-e,2-e),(4,4m))`:
  `e = 1`: the second `(1,1)` push degenerates (block 1 of M1 is
  `[2,3]` at `m = 2b+6`; the push empties it); `e >= 2`: L5
  (margin `e-2 >= 0`, tight at `e=2`) and the L6 pushes
  `t = 0..e-3` (margin `e-t-3 >= 0`, tight at `t = e-3`) stay
  inside their domains, and the push at `t = e-2` degenerates
  (block 2 of `N(e-2)` is the singleton `(3,3)`). The final
  `(1,2)` push on Y (universal in m, valid for all `m >= 2` on
  the wedge) fires with inc `8m+2e-2` (NOT the regime formula)
  and reaches
  `X = ((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1))`, the same
  exit shape as K2338/K2340's E1b X. The X-total is
  `INC + 6m+4b+2e+6` (E1c2, an identity; at `(2,1)`: 180, the
  published anomalous-prefix inc). The e=1 case is exactly the
  L5 margin -1 (the degeneration point).
* `G` is a valid block state iff `m >= 2b+e+7` (E2: block-2
  hi-lo identity `m-2b-e-7`) AND `b >= e+1` (W2), so the census
  edge law `mlo == m0` (K2331 step 5) is structural — and it
  extends to the QUASI group's ray body (`n_ray = 110-m0+1`).

## Proof architecture

1. **Single-step lemmas L1-L7** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,e,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution). The state chain
   `W -> B(t) -> E(t) -> M1 -> N(t) -> G`; both `(1,2)` loops are
   no-merge via the IDENTICAL published `Dom` `r_minus_s` link
   (`b >= t+2`); both merges are tight adjacency identities.
   `DomW` (wedge) subclasses the published `Dom` plan (published
   blob unmodified).
2. **Composition** (README-level, as in K2334-K2340): the worst
   corners are L2 @`t=b-1` (`m >= b+3`), L3 (`m >= b+5`), L4a
   @`t=b-2` (`m >= 2b+4`), L4b (`m >= 2b+5`), L5 (`m >= 2b+7`,
   margin `e`, tight at `e=1`), L6 @`t=e-2` (`m >= 2b+e+6`,
   margin 1), L7 (`m >= 2b+e+7 = m0`, margin exactly 0, TIGHT).
   All lemma domains are contained in the global domain
   `m >= m0` on the wedge; the L7 corner is tight (D4); the L6
   corner `t = e-2` sits inside the r_minus_s link with wedge
   margin `b-e-1 >= 0` (D4b, doubly structural).
3. **D1-D4**: inc telescope (Faulhaber `sum_shift`) and the norm
   identity independently verify the closed form; the cap
   algebra (with the fully-factored intercept), the window
   classification (D3b, including the `Gfun(5,1)` kill, the exact
   `b in {2,3,4}` tables, the non-existence of one-point
   windows, and the (vii) anomalous-prefix visibility function
   with its strict decrease and the `f(2,1)/f(3,1)` cut) and the
   composition margins are exact polynomial/integer identities.
4. **Finite tie-ins (disclosed as computation):** R1 replay grid
   2,244 points (`b in [2,12]`, `e in [1,min(b-1,11)]`,
   `m in [m0,m0+30] u {200,500,1000}`) with the published
   `sym_apply` (completion, state, per-step incs, total, norm
   telescope; 0 mismatches); R1b 66 edge points (m0-1 completes
   to the 3-block state, last inc `2e+4`, total ON the ray law)
   and 66 exit points (m0-2 completes to the regime-exit state
   X, last inc `8m+2e-2`, total == `INC+6m+4b+2e+6`, NO stall);
   R2 census biconditional 29,036 points over every wedge `(b,e)`
   with `m0 <= 110`, `m in [1,110]` (membership ⟺ `inc <= 20m`;
   BFS inc == closed form; 252 visible states over exactly 6
   visible pairs, matching D3b; the `<=` direction uses the bfs
   budget-completeness semantics — every prefix of the canon path
   has cumulative inc <= the total, so a sub-cap state is reached
   by bfs); R2b edge census biconditional on the grid (the X
   state at m0-2 is in the census for exactly 1 of 66 pairs —
   ONLY `(2,1)`, matching D3b(vii), BFS inc == the E1c2 identity
   value; the E1 3-block hole state at m0-1 is in the census for
   7 of 66 pairs with BFS inc == the closed form — the hole
   state is inc-on-law in the census itself); R3 tie-in with the
   published `b4-log.json` (6 canon groups: 5 pure rays with
   `mlo == m0` 5/5, inc == closed form, mhi == predicted
   (immortal 110 / windowed death-1), contiguous, no holes; PLUS
   the quasi group `(2,1)` with `mlo == m0-2`, `holes == [m0-1]`,
   `n_ray == 99 == 110-m0+1`, and `anomalous_prefix` EXACTLY the
   E1b exit state X(2,1,10) with inc 180 — state and inc
   byte-equal to the published record, replay-verified; 0
   off-lattice groups; visible set == R2's pairs); R4 off-lattice
   probe (24 grammars, disclosed above).

## Reproduction

```
cd scripts && python3 l3_b4t6.py   # < 1 s, prints B4T6PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the published
1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L7/W1/W2/E1/E1c/E1b/E1c2/E2 lemmas, D1-D4
  identities, D3b window classification INCLUDING the
  anomalous-prefix visibility function (vii), the 2 per-pair
  immortality oracles, and the one-line slope/intercept
  immortality algebra; the composition argument is the
  human-readable step described above (each stage
  machine-checked, the composition itself not formalized in a
  proof assistant — same disclosure grade as K2334-K2340).
* Finite (disclosed): the death sweep over all windowed pairs
  with `m0 <= 110`, R1/R1b/R2/R2b/R3, and the R4 off-lattice
  probe.
* The `c = b` lattice family with the structural wedge only (the
  census lattice relation as the family definition). Off-lattice
  grammars degenerate (R4 finite probe, disclosed, out of scope).
* The quasi ray `(2,1)` is fully explained; the OTHER 2 quasi
  rays of the K2331 decomposition are NOT covered by this kit.
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
