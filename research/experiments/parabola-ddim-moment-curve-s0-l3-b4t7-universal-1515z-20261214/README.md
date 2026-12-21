# L3 B4T7: universal symbolic proof for the 7-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214`
Verifier: `scripts/l3_b4t7.py` — prints `B4T7PROOF_OK checks=5139`;
two runs byte-identical on stdout and stderr; runtime < 1 s.

## Theorem B4T7

For every wedge pair `b >= d+1 >= 2` (so `d >= 1`) and every
`m >= m0(b,d) = b+3d+9`, the grammar

```
T(b,d) = (0,0), (0,1)^b, (1,1), (1,2)^d, (2,2), (2,3)^d, (2,2), (2,3)^d
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
G(b,d,m) = ((-1-b,-1-b), (-d,2-d), (4,m-b-3d-5), (m-b-3d-3,4m)).
```

Total inc (exact closed form):

```
inc = (2b+6d+8)m - 6bd - 6b - 6d^2 - 30d - 24
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the `(1,1)` push
`2m-2b-4`; each `(1,2)` push `2m-2b-4` (independent of `t`); the first
`(2,2)` push and every first-`(2,3)` push (d of them)
`2m-2b-2d-8` (independent of `t`); the second `(2,2)` push and every
second-`(2,3)` push (d of them) `2m-2b-4d-12` (independent of `t`);
every step inc >= 4).

Cap algebra — the FULLY FACTORED form, returning to the series:

```
20m - inc = 2[(6-b-3d)m + 3(d+1)(b+d+4)]
```

The intercept factors into linear forms `(d+1)(b+d+4)` — the
K2334/K2335/K2336 pattern, returning after the irreducible intercepts
of K2337 (B4T15) and K2339 (B4T9) and the semi-factored bracket of
K2338 (B4T12). The death law below uses the HALVED intercept
`Q = 3(d+1)(b+d+4)`.

Consequences:

* **Immortality** iff `b+3d <= 6` — exactly 2 wedge pairs
  `(2,1),(3,1)`. Universal one-line algebra: the slope
  `2(6-b-3d) >= 0` and the intercept `6(d+1)(b+d+4) > 0` (every
  monomial of `bd+b+d^2+5d+4` is positive on `b,d >= 1`), so
  `20m > inc` for every `m >= 1` (per-pair oracles are ALSO run,
  each universal in m).
* **Death law** for `b+3d >= 7`: visible iff `m <= Q/D`, i.e.
  `death_m = floor(Q/D) + 1` with `Q = 3(d+1)(b+d+4)` and
  `D = b+3d-6` (the K2330 R5 death law, proved for this template;
  exact death points verified for all 1,223 windowed wedge pairs
  with `m0 <= 110`, of which 1,218 have an EMPTY window
  `m* < m0` — finite sweep of the proved identity, disclosed).
* **Window classification** (universal integer algebra, D3b): with
  `G(b,d) = Q - m0*D = -b^2-3bd-6d^2+6d+66`, the window is
  `[m0, m0+floor(G/D)]`, nonempty iff `G >= 0`, and a SINGLETON
  iff `0 <= G < D`. `G` is strictly decreasing in `b`
  (increment `-2b-3d-1 < 0`) and in `d` (increment `-3b-12d < 0`);
  `G(7,d) = -6d^2-15d+17 < 0` kills all `b >= 7`; the wedge
  corner `G(d+1,d) = -10d^2+d+65 < 0` kills all `d >= 3`; the
  exact tables for `d in {1,2}`, `b in [2,6]` give:
  * nonempty windowed pairs: exactly 5 — `(4,1)` len 39,
    `(5,1)` len 14, `(6,1)` len 5, `(3,2)` len 10, `(4,2)` len 4
    (all with `m0 <= 110`);
  * one-point windows: NONE — the closest is `(4,2)` with
    `G = 14 = 3.5*D`.

So the template's ON-LATTICE census footprint at `m <= 110` is
exactly its **7 published rays (2 immortal + 5 windowed), 0
singletons, 0 off-lattice groups** — a perfect match with the
published census, the same grade as K2339 (contrast K2338's 4
off-lattice singletons).

## The lattice relation c = d = f and the structural wedge

The census hull coordinates of this template are `(b,c,d,f)` (the
`(1,2)`-loop count c and the two `(2,3)`-loop counts d, f); the
family is DEFINED by `c = d = f` (K2331 step 2: all 7 census RAYS
have `c = d = f`; K2335/K2338/K2339 precedent where the census
lattice relation is the family definition), with the common value
d. The wedge `b >= d+1` is STRUCTURAL (W2, universal): off-wedge
(`d >= b`) the block0/block1 gap `b+1-d <= 1 < 2` of G is
m-free, so G is not a valid block state for ANY m — the census
wedge is a theorem, as in K2336 (B4T18) and K2338 (B4T12).
Off-lattice grammars `(b,c,d,f)` with
`NOT(c = d = f and b >= d+1)` are probed finitely (R4,
disclosed): 78 grammars in `[1,3]^4` — 12 stalled, 66 completed
to a state OUTSIDE the family regime, 0 reached the family state
G (the `(1,2)` merge fires at `t = b-1` regardless of c; the
`(2,3)` merges need `d = c` and `f = d`). Out of scope, as in
K2338/K2339.

## The loop-relative no-merge link used in TWO loops (new
structure)

The template is the B4T12 grammar (K2338, proved) plus a SECOND
`(2,2),(2,3)^d` loop; the first seven lemmas L1-L7 are the same
states as K2338's (re-proved here, self-contained), and the new
lemmas L8-L10 continue the chain. The `(2,3)` no-merge link
`d_minus_s` (`d >= t+2`, the `DomWD` plan) is the first
loop-relative no-merge link to guard TWO loops of the same
grammar: the first `(2,3)` loop (L6, the wandering singleton
`(1-t,1-t)` would merge into block 1 `(-d,-d)` only at
`t >= d-1`) and the second `(2,3)` loop (L9, the wandering
singleton `(2-t,2-t)` would merge into block 1 `(-d,1-d)` only
at `t >= d-1`). Both final merges (L7, L10) are TIGHT adjacency
identities (`1-d = -d+1`; `2-d = (1-d)+1`). The per-step inc of
both loops is t-independent (`2m-2b-2d-8` and
`2m-2b-4d-12`), unlike K2339's t-dependent `(2,2)^f` loop.

## Edge structure

* `m = m0-1 = b+3d+8` (E1, universal): the grammar completes (no
  skip) but the final `(2,3)` push annihilates block 3 (the
  singleton `(4,4)`; the remainder `[4,3]` is empty); the
  reached state is the 3-block
  `((-1-b,-1-b),(-d,2-d),(5,4m))`, last inc `2d+4`. The schema
  state G is NOT reached at m0-1. The L9 margin at the corner
  `t = d-2` is exactly 0 (TIGHT) — the last no-merge push runs
  at its own domain corner.
* `m = m0-2 = b+3d+7` (E1b, universal): NO stall (as in
  K2336/K2338; contrast K2337/K2339 which stall at m0-2) — the
  grammar EXITS the family regime, and TWO cases converge to the
  same 4-block state
  `Y = ((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m))`:
  `d = 1`: the second `(2,2)` push degenerates (block 2 of F is
  `(3,4)` at `m = b+10`; the push empties it; the singleton
  `(5,5)` merges into block 3 `(6,4m)`); `d >= 2`: L8 (margin
  `d-2 >= 0`, tight at `d=2`) and the L9 pushes `t = 0..d-3`
  (margin `d-t-3 >= 0`, tight at `t = d-3`) stay inside their
  domains, and the push at `t = d-2` degenerates (block 3 of
  `P(d-2)` is the singleton `(4,4)`, the remainder empties).
  The final `(2,3)` push on Y (universal in m, valid for all
  `m >= 2` on the wedge) merges the singleton `(3-d,3-d)` into
  block 1 TIGHTLY (`2-d = (1-d)+1`, an identity) and reaches
  `X = ((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1))`, last inc
  `8m+2d-4` (the same exit shape as K2338's E1b X). The d=1 case
  is exactly the L8 margin -1 (the degeneration point).
* `G` is a valid block state iff `m >= b+3d+9` (E2: block-2
  hi-lo identity `m-b-3d-9`) AND `b >= d+1` (W2), so the census
  edge law `mlo == m0` (K2331 step 5, 7/7 rays) is structural.

## Proof architecture

1. **Single-step lemmas L1-L10** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,d,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution). L1-L7 are the same
   states as K2338's prefix (re-proved self-contained); L8-L10
   are new states (`F -> P(t) -> G`, the 5-block `P(t)`
   family), with the second `(2,3)` loop resolved by the
   `d_minus_s` link (its second use) and the final merge a
   tight identity. `DomW` (wedge) and `DomWD` (wedge +
   d_minus_s) subclass the published `Dom` plan (published blob
   unmodified).
2. **Composition** (README-level, as in K2334-K2339): the worst
   corners are L2 @`t=b-1` (`m >= b+3`), L3 (`m >= b+5`), L4
   @`t=d-1` (`m >= b+d+6`, margin `2d+3`), L5 (`m >= b+d+7`,
   margin `2d+2`), L6 @`t=d-2` (`m >= b+2d+6`, margin `d+3`), L7
   (`m >= b+2d+7`, margin `d+2`), L8 (`m >= b+2d+9`, margin
   `d`), L9 @`t=d-2` (`m >= b+3d+8`, margin 1), L10
   (`m >= b+3d+9 = m0`, margin exactly 0, TIGHT). All lemma
   domains are contained in the global domain `m >= m0` on the
   wedge; the L10 corner is tight (D4).
3. **D1-D4**: inc telescope (Faulhaber `sum_shift`) and the norm
   identity independently verify the closed form; the cap
   algebra (with the fully-factored intercept), the window
   classification (D3b, including the `G(7,d) < 0` kill, the
   wedge-corner `d >= 3` kill, and the exact `d in {1,2}`
   tables) and the composition margins are exact
   polynomial/integer identities.
4. **Finite tie-ins (disclosed as computation):** R1 replay grid
   2,244 points (`b in [2,12]`, `d in [1,min(b-1,11)]`,
   `m in [m0,m0+30] u {200,500,1000}`) with the published
   `sym_apply` (completion, state, per-step incs, total, norm
   telescope; 0 mismatches); R1b 66 edge points (m0-1 completes
   to the 3-block state, last inc `2d+4`) and 66 exit points
   (m0-2 completes to the regime-exit state X, last inc
   `8m+2d-4`, NO stall); R2 census biconditional 41,025 points
   over every wedge `(b,d)` with `m0 <= 110`, `m in [m0,110]`
   (membership ⟺ `inc <= 20m`; BFS inc == closed form; 265
   visible states over exactly 7 visible pairs, matching D3b;
   the `<=` direction uses the bfs budget-completeness
   semantics — every prefix of the canon path has cumulative
   inc <= the total, so a sub-cap state is reached by bfs); R3
   tie-in with the published `b4-log.json` (7 canon groups, all
   on-lattice rays with `c = d = f`; mlo == m0 7/7; inc ==
   closed form; mhi == predicted (immortal 110 / windowed
   death-1); rays contiguous; visible set == R2's pairs; 0
   off-lattice groups); R4 off-lattice probe (78 grammars,
   disclosed above).

## Reproduction

```
cd scripts && python3 l3_b4t7.py   # < 1 s, prints B4T7PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the published
1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L10/W1/W2/E1/E1b/E2 lemmas, D1-D4 identities,
  D3b window classification, the 2 per-pair immortality oracles,
  and the one-line slope/intercept immortality algebra; the
  composition argument is the human-readable step described
  above (each stage machine-checked, the composition itself not
  formalized in a proof assistant — same disclosure grade as
  K2334-K2339).
* Finite (disclosed): the death sweep over all windowed pairs
  with `m0 <= 110`, R1/R1b/R2/R3, and the R4 off-lattice probe.
* The `c = d = f` wedge family only (the census lattice).
  Off-lattice grammars degenerate (R4 finite probe, disclosed,
  out of scope).
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
