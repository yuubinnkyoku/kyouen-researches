# L3 B4T15: universal symbolic proof for the 15-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214`
Verifier: `scripts/l3_b4t15.py` — prints `B4T15PROOF_OK checks=3617`;
two runs byte-identical on stdout and stderr; runtime ~25 s.

## Theorem B4T15

For every `b >= 1`, `e >= 1` and every `m >= m0(b,e) = 3b+2e+9`,
the grammar

```
T(b,e) = (0,0), (0,1)^b, (1,1), (1,2)^b, (1,1), (1,2)^b, (1,1), (2,2)^e
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
F(b,e,m) = ((-1-b,1-b), (2,2+e), (4+e,m-5-3b-e), (m-3-3b-e,4m)).
```

Total inc (exact closed form):

```
inc = (8+6b+2e)m - 6b^2 - 6be - 2e^2 - 24b - 14e - 24
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the first `(1,1)`
push `2m-2b-4`; each first-loop `(1,2)` push `2m-2b-4`; the second
`(1,1)` push `2m-4b-8`; each second-loop `(1,2)` push `2m-4b-8`; the
third `(1,1)` push `2m-6b-12`; the t-th `(2,2)` push
`2m-6b-4t-16`; every step inc >= 4).

Cap algebra — the UNFACTORED form, new to this template:

```
20m - inc = 2[(6-3b-e)m + (3b^2+3be+e^2+12b+7e+12)]
```

The intercept `Q(b,e) = 3b^2+3be+e^2+12b+7e+12` is IRREDUCIBLE
over Q (no linear-form factorization), so the whole bracket — being
linear in m — admits no product-of-linear-forms factorization
either. Certificates: the homogeneous quadratic part
`3b^2+3be+e^2` has discriminant `9-12 = -3`, not a rational
square; equivalently, as a quadratic in e over Q(b) the
discriminant is `-3b^2-6b+1 < 0` for `b >= 1` (not a square in
Q(b): leading coefficient -3), and as a quadratic in b over Q(e)
it is `-3e(e+4) < 0` for `e >= 1`. Contrast: K2334/K2335/K2336
all had `20m - inc = 2[(linear in m)(linear in b,d)]` FACTORED
forms; this template is the first whose cap gap does not factor,
so the immortality/death analysis runs on the unfactored
linear-in-m bracket directly.

Consequences:

* **Immortality** iff `3b+e <= 6` — exactly 3 pairs `(1,1),(1,2),(1,3)`.
  Universal one-line algebra: the slope `2(6-3b-e) >= 0` and the
  intercept `2Q > 0` with `Q = 3b^2+3be+e^2+12b+7e+12`, so
  `20m > inc` for every `m >= 1` (per-pair oracles are ALSO run,
  each universal in m).
* **Death law** for `3b+e >= 7`: visible iff
  `m <= Q/(3b+e-6)`, i.e. `death_m = floor(Q/D) + 1` with
  `D = 3b+e-6` (the K2330 R5 death law, proved for this template).
* **Window classification** (universal integer algebra, D3b): with
  `G(b,e) = Q - m0*D = -6b^2-6be-e^2+3b+10e+66`, the window is
  `[m0, m0+floor(G/D)]`, nonempty iff `G >= 0`, and a SINGLETON
  iff `0 <= G < D`. `G` is strictly decreasing in b at fixed e and
  `G(4,e) = -e^2-14e-18 < 0` kills all `b >= 4`; the exact
  `b in {1,2,3}` quadratics give:
  * nonempty windowed pairs: exactly 15 — `b=1: e in [4,10]`,
    `b=2: e in [1,6]`, `b=3: e in [1,2]`, all with `m0 <= 110`;
  * one-point windows: exactly THREE — `(1,10)@m0=32` (G=3,
    inc 634 vs cap 640), `(2,6)@m0=27` (G=0, inc 540 == cap 540),
    `(3,2)@m0=22` (G=1, inc 438 vs cap 440). The singleton cap gap
    is exactly `2G` (6 / 0 / 2).

So the template's census footprint at `m <= 110` is exactly its
**15 published rays (3 immortal + 12 windowed) PLUS the 3 singleton
groups** — 18 canon groups; the published b4-log singletons at
`(1,10)@m=32`, `(2,6)@m=27`, `(3,2)@m=22` are STRUCTURAL
consequences of the cap algebra (R3 tie-in), and this is the first
template family with THREE singletons — a third singleton pattern
after K2334 (2, death=m0+1 type) and K2336 (2, G=0 type); here all
three types coexist: two `G>0` (inc(m0) = cap - 2G < cap) and one
`G=0` (inc(m0) == cap exactly).

## The lattice relation c = d = b

The census hull coordinates of this template are `(b,c,d,e)` (the
two `(1,2)`-loop counts c, d and the `(2,2)` count e); the family is
DEFINED by `c = d = b` (K2335 precedent, where `c == b` was the
relation). Off-lattice grammars `(b,c,d,e)` with `(c,d) != (b,b)`
are probed finitely (R4, disclosed): 72 grammars in `[1,3]^4` —
63 stalled, 9 completed to a state OUTSIDE the family regime, 0
reached the family state F; the loop-1 merge fires at `t = b-1`
regardless of c. Out of scope, as in K2334/K2335.

## Two conditional-merge loops (new structure)

The grammar contains TWO `(1,2)^b` loops, each resolved as
"non-merge loop + final merge" by the same `Dom r_minus_s = 2`
link (K2335's L4a/L4b pattern, used twice):

* Loop 1: `L4a` runs `E(t) -> E(t+1)` for `t = 0..b-2` (no merge,
  link `b >= t+2`), then `L4b` fires the merge at `t = b-1`:
  the wandering singleton `-b` merges with `m-2b` into a 3-block
  state `M(b)`.
* Loop 2: `L7a` runs `N2(t) -> N2(t+1)` for `t = 0..b-2` (the
  second wandering singleton, shifted by one), then `L7b` fires at
  `t = b-1`: the singletons `1-b` and `m-2-3b` merge into the
  3-block state `P2`.
* `L8` (`P2 -> Q(0)`, step `(1,1)`) and `L9` (`Q(t) -> Q(t+1)`,
  step `(2,2)`, run e times) close the grammar.

## Edge structure

* `m = m0-1 = 3b+2e+8` (E1, universal): the grammar completes (no
  skip) but the final `(2,2)` push annihilates block 2; the reached
  state is the 3-block `((-1-b,1-b),(2,e+2),(e+5,4m))`, last inc 4.
  The schema state F is NOT reached at m0-1.
* `m = m0-2 = 3b+2e+7` (E1b, universal): STALL — block 2 of
  `Q(e-1)` is the single point `(e+3,e+3)`, and the final `(2,2)`
  push hits the `x == y` collision (the K2335 stall pattern, here
  structural: the L8 margin `2e-2 >= 0` and the L9 margin at
  `t = e-2` is exactly 0, tight). All earlier pushes stay inside
  their lemma domains.
* `F` is a valid block state iff `m >= 3b+2e+9` (E2: block-2 length
  identity `m-3b-2e-9`), so the census edge law `mlo == m0`
  (K2331 step 5, 15/15 rays + 3/3 singletons) is structural.

## Proof architecture

1. **Single-step lemmas L1-L9** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,e,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution). L1-L4b are the same states
   as K2335's (the prefix `(0,0),(0,1)^b,(1,1)` and the first
   conditional-merge `(1,2)` loop); L5-L9 are new states
   (`M(b) -> N2(t) -> P2 -> Q(t)`), with the second loop L7a/L7b
   resolved by the same `r_minus_s` link as L4a/L4b.
2. **Composition** (README-level, as in K2334/K2335/K2336): the
   worst corners are L2 @`t=b-1` (`m >= b+3`), L4a @`t=b-2`
   (`m >= 2b+4`), L4b (`m >= 2b+5`), L5 (`m >= 2b+7`), L7a
   @`t=b-2` (`m >= 3b+6`), L7b (`m >= 3b+7`), L8 (`m >= 3b+9`),
   L9 @`t=e-1` (`m >= 3b+2e+9 = m0`, margin exactly 0, TIGHT).
   All lemma domains are contained in the global domain `m >= m0`;
   the L9 corner is tight.
3. **D1-D4**: inc telescope (Faulhaber `sum_shift`) and the norm
   identity independently verify the closed form; the cap algebra
   and the window classification are exact polynomial/integer
   identities (D3b, including the `G(4,e) < 0` kill and the exact
   `b in {1,2,3}` tables).
4. **Finite tie-ins (disclosed as computation):** R1 replay grid
   4,760 points (`b in [1,10]`, `e in [1,14]`,
   `m in [m0,m0+30] u {200,500,1000}`) with the published
   `sym_apply` (completion, state, per-step incs, total, norm
   telescope; 0 mismatches); R1b 140 edge points (m0-1 completes
   to the 3-block state, last inc 4) and 140 stall points (m0-2
   stalls, `x == y`); R2 census biconditional 27,353 points over
   every `(b,e)` with `m0 <= 110`, `m in [m0,110]` (membership
   ⟺ `inc <= 20m`; BFS inc == closed form; 515 visible states
   over exactly 18 visible pairs, matching D3b; the `<=` direction
   uses the bfs budget-completeness semantics — every prefix of
   the canon path has cumulative inc <= the total, so a sub-cap
   state is reached by bfs); R3 tie-in with the published
   `b4-log.json` (18 groups = 15 ray + 3 singleton; mlo == m0
   18/18 INCLUDING the singletons, which sit AT m0; c = d = b;
   inc == closed form; singleton cap gap == 2G exactly
   (6/0/2); mhi == predicted; contiguity); R4 off-lattice probe
   (72 grammars, disclosed above).

## Reproduction

```
cd scripts && python3 l3_b4t15.py   # ~25 s, prints B4T15PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`) and the
published 1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L9/E1/E1b/E2 lemmas, D1-D4 identities, D3b window
  classification, the 3 per-pair immortality oracles, and the
  one-line slope/intercept immortality algebra; the composition
  argument is the human-readable step described above (each stage
  machine-checked, the composition itself not formalized in a
  proof assistant — same disclosure grade as K2334/K2335/K2336).
* Finite (disclosed): the death sweep over all windowed pairs with
  `m0 <= 110`, R1/R1b/R2/R3, and the R4 off-lattice probe.
* The `c = d = b` family only (the census lattice). Off-lattice
  grammars degenerate (R4 finite probe, disclosed, out of scope).
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
