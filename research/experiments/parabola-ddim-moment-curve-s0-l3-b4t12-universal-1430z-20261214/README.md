# L3 B4T12: universal symbolic proof for the 12-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214`
Verifier: `scripts/l3_b4t12.py` — prints `B4T12PROOF_OK checks=7175`;
two runs byte-identical on stdout and stderr; runtime ~20 s.

## Theorem B4T12

For every wedge pair `b >= d+1 >= 2` (so `d >= 1`) and every
`m >= m0(b,d) = b+2d+7`, the grammar

```
T(b,d) = (0,0), (0,1)^b, (1,1), (1,2)^d, (2,2), (2,3)^d
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
F(b,d,m) = ((-1-b,-1-b), (-d,1-d), (3,m-b-2d-4), (m-b-2d-2,4m)).
```

Total inc (exact closed form):

```
inc = (6+2b+4d)m - (d+1)(4b+2d+12)
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the `(1,1)` push
`2m-2b-4`; each `(1,2)` push `2m-2b-4` (independent of `t`); the
`(2,2)` push and every `(2,3)` push `2m-2b-2d-8` (d of them,
independent of `t`); every step inc >= 4).

Cap algebra — the SEMI-FACTORED form, new to this template:

```
20m - inc = 2[(7-b-2d)m + (d+1)(2b+d+6)]
```

The intercept `Q(b,d) = (d+1)(2b+d+6)` factors into linear forms,
but the whole bracket does NOT: `7-b-2d` does not divide the
intercept — at `b = 7-2d` the intercept is `(d+1)(20-3d)`, nonzero
(34 at `d=1`), so the divisibility fails. This is the THIRD cap
pattern of the template series: K2334/K2335/K2336 had fully
factored brackets `2[(linear in m)(linear in b,d)]`, K2337
(B4T15) had a fully irreducible intercept over Q; here the
intercept factors but the bracket does not — between the two.

Consequences:

* **Immortality** iff `b+2d <= 7` — exactly 5 wedge pairs
  `(2,1),(3,1),(3,2),(4,1),(5,1)`. Universal one-line algebra:
  the slope `2(7-b-2d) >= 0` and the intercept
  `2(d+1)(2b+d+6) > 0` (every monomial of `2bd+d^2+2b+7d+6` is
  positive on `b,d >= 1`), so `20m > inc` for every `m >= 1`
  (per-pair oracles are ALSO run, each universal in m).
* **Death law** for `b+2d >= 8`: visible iff
  `m <= Q/(b+2d-7)`, i.e. `death_m = floor(Q/D) + 1` with
  `D = b+2d-7` (the K2330 R5 death law, proved for this
  template; exact death points verified for all 1,712 windowed
  wedge pairs with `m0 <= 110`, of which 1,705 have an EMPTY
  window `m* < m0` — finite sweep of the proved identity,
  disclosed).
* **Window classification** (universal integer algebra, D3b): with
  `G(b,d) = Q - m0*D = -b^2-2bd+2b-3d^2+7d+55`, the window is
  `[m0, m0+floor(G/D)]`, nonempty iff `G >= 0`, and a SINGLETON
  iff `0 <= G < D`. `G` is strictly decreasing in `b`
  (increment `-2b-2d+1 < 0`) and in `d` on the wedge
  (increment `-6d+4-2b < 0` on `d >= 1, b >= 2`);
  `G(8,d) = -3d^2-9d+7 < 0` kills all `b >= 8`; the exact
  `b in {2..7}` wedge tables give:
  * nonempty windowed pairs: exactly 7 — `(4,2)` len 34,
    `(4,3)` len 6, `(5,2)` len 12, `(5,3)` len 2, `(6,1)` len 24,
    `(6,2)` len 4, `(7,1)` len 6 (all with `m0 <= 110`);
  * one-point windows: NONE — the closest is `(5,3)` with
    `G = 4 = D`, window length exactly 2.

So the template's ON-LATTICE census footprint at `m <= 110` is
exactly its **12 published rays (5 immortal + 7 windowed), 0
on-lattice singletons**; the template's 4 other published census
groups are OFF-LATTICE singletons — `(b,c,f)` with `c != f`
(`(4,3,2)@m0=15`, `(5,3,2)@16`, `(6,3,2)@17`, `(5,4,2)@17`, all
with `f = 2 < c`) — outside the c = f family (R3 tie-in records
them; R4 probes the regime finitely). Contrast K2337 (B4T15),
where all 3 published singletons were structural ON-lattice
consequences of the cap algebra: this is the first template
family whose published singleton groups are off-lattice.

## The lattice relation c = f and the structural wedge

The census hull coordinates of this template are `(b,c,d,f)` (the
`(1,2)`-loop count c and the `(2,3)`-loop count f); the family is
DEFINED by `c = f` (K2331 step 3: varying positions [1,3,5],
hull_dim 2, all 12 census RAYS have `c = f`; K2335 precedent where
`c == b` was the relation), with the common value d. The wedge
`b >= d+1` is STRUCTURAL (W2, universal): off-wedge (`d >= b`) the
block0/block1 gap `b+1-d <= 1 < 2` of F is m-free, so F is not a
valid block state for ANY m — the census wedge is a theorem, as in
K2336 (B4T18). Off-lattice grammars `(b,c,f)` with
`NOT(c = f and b >= c+1)` are probed finitely (R4, disclosed):
58 grammars in `[1,4]^3` — 0 stalled, 58 completed to a state
OUTSIDE the family regime, 0 reached the family state F (the
`(1,2)` merge fires at `t = b-1` regardless of c; the `(2,3)`
merge needs `f = c`). Out of scope, as in K2334/K2335/K2337.

## The loop-relative no-merge link (new structure)

The `(2,3)` loop is the first loop whose no-merge link is
relative to the loop's OWN count: the wandering singleton
`(1-t,1-t)` would merge into block 1 `(-d,-d)` only at
`t >= d-1`, and the loop runs `t = 0..d-1` — excluded by the NEW
`d_minus_s` link `d >= t+2` (the `DomWD` plan: wedge
`b >= d+1` composed with `d >= s+2`), with the final merge at
`t = d-1` a TIGHT adjacency identity `1-d <= -d+1` (L7). All
previous conditional merges (K2335/K2336/K2337) linked the loop
variable to an OUTER parameter (`b >= t+2`); here the loop
carries its own merge condition. The `(1,2)` loop keeps the
outer-relative `r_minus_s` link (`b >= t+2`, L4), and the wedge
`d <= b-1` puts its worst corner `t = d-1` inside the link.

## Edge structure

* `m = m0-1 = b+2d+6` (E1, universal): the grammar completes (no
  skip) but the final `(2,3)` push annihilates block 3 (the
  singleton `(3,3)`); the reached state is the 3-block
  `((-1-b,-1-b),(-d,1-d),(4,4m))`, last inc `2d+4`. The schema
  state F is NOT reached at m0-1.
* `m = m0-2 = b+2d+5` (E1b, universal): NO stall (contrast
  K2337/B4T15, which stalls at m0-2; K2336/B4T18 exits without a
  two-case convergence) — the grammar EXITS the family regime,
  and TWO cases converge to the same 4-block state
  `Y = ((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m))`:
  `d = 1`: the `(2,2)` push degenerates (block 2 of `E(1)` is
  `(2,3)` at `m = b+7`, an identity; the singleton `(4,4)` merges
  into block 3 `(5,4m)`); `d >= 2`: L5 (margin `d-2 >= 0`, tight
  at `d=2`) and the L6 pushes `t = 0..d-3` (margin `d-t-3 >= 0`,
  tight at `t = d-3`) stay inside their domains, and the push at
  `t = d-2` degenerates (block 3 of `Q(d-2)` is the singleton
  `(3,3)`, an identity at `m = m0-2`). The final `(2,3)` push on Y
  (universal in m, valid for all `m >= 2` on the wedge) merges
  the singleton `(1-d,1-d)` into block 1 TIGHTLY and reaches
  `X = ((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1))`, last inc
  `8m+2d-2`. The L4 margin at the corner `t = d-1` is exactly 0
  (tight) in both cases.
* `F` is a valid block state iff `m >= b+2d+7` (E2: block-2
  hi-lo identity `m-b-2d-7`) AND `b >= d+1` (W2), so the census
  edge law `mlo == m0` (K2331 step 5, 12/12 rays) is structural.

## Proof architecture

1. **Single-step lemmas L1-L7** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,d,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution). L1-L4 are the same states
   as K2336/K2337's prefix (`(0,0),(0,1)^b,(1,1)` plus the
   `r_minus_s` `(1,2)` loop); L5-L7 are new states
   (`E(d) -> Q(t) -> F`, the 5-block `Q(t)` family), with the
   `(2,3)` loop resolved by the NEW `d_minus_s` link and the
   final merge a tight identity. `DomW` (wedge) and `DomWD`
   (wedge + d_minus_s) subclass the published `Dom` plan
   (published blob unmodified).
2. **Composition** (README-level, as in K2334-K2337): the worst
   corners are L2 @`t=b-1` (`m >= b+3`), L3 (`m >= b+5`), L4
   @`t=d-1` (`m >= b+d+6`, margin `d+1`), L5 (`m >= b+d+7`,
   margin `d`), L6 @`t=d-2` (`m >= b+2d+6`, margin 1), L7
   (`m >= b+2d+7 = m0`, margin exactly 0, TIGHT). All lemma
   domains are contained in the global domain `m >= m0` on the
   wedge; the L7 corner is tight (D4).
3. **D1-D4**: inc telescope (Faulhaber `sum_shift`) and the norm
   identity independently verify the closed form; the cap algebra
   (with the semi-factored non-divisibility certificate), the
   window classification (D3b, including the `G(8,d) < 0` kill
   and the exact `b in {2..7}` tables) and the composition
   margins are exact polynomial/integer identities.
4. **Finite tie-ins (disclosed as computation):** R1 replay grid
   2,244 points (`b in [2,12]`, `d in [1,min(b-1,11)]`,
   `m in [m0,m0+30] u {200,500,1000}`) with the published
   `sym_apply` (completion, state, per-step incs, total, norm
   telescope; 0 mismatches); R1b 66 edge points (m0-1 completes
   to the 3-block state, last inc `2d+4`) and 66 exit points
   (m0-2 completes to the regime-exit state X, last inc
   `8m+2d-2`, NO stall); R2 census biconditional 58,939 points
   over every wedge `(b,d)` with `m0 <= 110`, `m in [m0,110]`
   (membership ⟺ `inc <= 20m`; BFS inc == closed form; 579
   visible states over exactly 12 visible pairs, matching D3b;
   the `<=` direction uses the bfs budget-completeness
   semantics — every prefix of the canon path has cumulative
   inc <= the total, so a sub-cap state is reached by bfs); R3
   tie-in with the published `b4-log.json` (16 groups = 12
   on-lattice rays + 4 off-lattice singletons; mlo == m0 12/12;
   inc == closed form; mhi == predicted (immortal 110 / windowed
   death-1); rays contiguous; visible set == R2's pairs; the 4
   singletons recorded as off-lattice, out of scope); R4
   off-lattice probe (58 grammars, disclosed above).

## Reproduction

```
cd scripts && python3 l3_b4t12.py   # ~20 s, prints B4T12PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the published
1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L7/W1/W2/E1/E1b/E2 lemmas, D1-D4 identities, D3b
  window classification, the 5 per-pair immortality oracles, and
  the one-line slope/intercept immortality algebra; the
  composition argument is the human-readable step described above
  (each stage machine-checked, the composition itself not
  formalized in a proof assistant — same disclosure grade as
  K2334-K2337).
* Finite (disclosed): the death sweep over all windowed pairs
  with `m0 <= 110`, R1/R1b/R2/R3, and the R4 off-lattice probe.
* The `c = f` wedge family only (the census lattice). Off-lattice
  grammars degenerate (R4 finite probe, disclosed, out of scope).
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
