# L3 B4T9: universal symbolic proof for the 9-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214`
Verifier: `scripts/l3_b4t9.py` — prints `B4T9PROOF_OK checks=2603`;
two runs byte-identical on stdout and stderr; runtime ~25 s.

## Theorem B4T9

For every pair `b >= 1, f >= 1` and every
`m >= m0(b,f) = 4b+2f+11`, the grammar

```
T(b,f) = (0,0), (0,1)^b, (1,1), (1,2)^b, (1,1), (1,2)^b,
         (1,1), (1,2)^b, (1,1), (2,2)^f
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
F(b,f,m) = ((-1-b,2-b), (3,f+3), (f+5,m-4b-6-f),
            (m-4b-4-f,4m)).
```

Total inc (exact closed form):

```
inc = (10+8b+2f)m - 12b^2 - 8bf - 44b - 2f^2 - 18f - 40
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the first `(1,1)` push
`2m-2b-4`; every loop-1 `(1,2)` push (b of them, including the merge)
`2m-2b-4`; the second `(1,1)` push `2m-4b-8`; every loop-2 `(1,2)`
push `2m-4b-8`; the third `(1,1)` push `2m-6b-12`; every loop-3
`(1,2)` push `2m-6b-12`; the fourth `(1,1)` push `2m-8b-16`; the t-th
`(2,2)` push `2m-8b-4t-20` — the first template series member whose
per-step inc DEPENDS on the loop variable; every step inc >= 4).

Cap algebra — the second FULLY-IRREDUCIBLE form after K2337:

```
20m - inc = 2[(5-4b-f)m + Q],  Q = 6b^2+4bf+f^2+22b+9f+20
```

`Q` is irreducible over Q: as a quadratic in `f` over Q(b) its
discriminant is `-8b^2-16b+1 < 0` on `b >= 1` (not a square in Q(b));
as a quadratic in `b` over Q(f) its discriminant is
`-8f^2-40f+4 < 0` on `f >= 1`; and the slope factor `4b+f-5` does
not divide `Q` — at `f = 5-4b` the intercept is `6b^2-34b+90`,
nonzero (62 at `b=1`). So the bracket admits no
product-of-linear-forms factorization. (K2334/K2335/K2336 fully
factored; K2338 semi-factored; K2337 and here fully irreducible.)

Consequences:

* **Immortality** iff `4b+f <= 5` — exactly ONE pair `(1,1)`: the
  FIRST single-immortal template of the series. Universal
  one-line algebra: the slope `2(5-4b-f) >= 0` and the intercept
  `2Q > 0` (every monomial of `6b^2+4bf+f^2+22b+9f+20` is positive
  on `b,f >= 1`), so `20m > inc` for every `m >= 1` (a per-pair
  oracle is ALSO run, universal in m).
* **Death law** for `4b+f >= 6`: visible iff
  `m <= Q/(4b+f-5)`, i.e. `death_m = floor(Q/D) + 1` with
  `D = 4b+f-5` (the K2330 R5 death law, proved for this
  template; exact death points verified for all 575 windowed
  pairs with `m0 <= 110`, of which 567 have an EMPTY window
  `m* < m0` — finite sweep of the proved identity, disclosed).
* **Window classification** (universal integer algebra, D3b): with
  `G(b,f) = Q - m0*D = -10b^2-8bf-f^2-2b+8f+75`, the window is
  `[m0, m0+floor(G/D)]`, nonempty iff `G >= 0`, and a SINGLETON
  iff `0 <= G < D`. `G` is strictly decreasing in `b`
  (increment `-20b-8f-12 < 0`); `G(3,f) = -f^2-16f-21 < 0` kills
  all `b >= 3`; the exact `b in {1,2}` tables give:
  * nonempty windowed pairs: exactly 8 — `b=1`: `f in [2,7]`
    lengths 60/28/16/10/6/3; `b=2`: `f in {1,2}` lengths 6/3
    (all with `m0 <= 110`);
  * one-point windows: NONE — the closest are `(1,7)` with
    `G = 14` vs `D = 6` and `(2,2)` with `G = 11` vs `D = 5`.

So the template's ON-LATTICE census footprint at `m <= 110` is
exactly its **9 published rays (1 immortal + 8 windowed), 0
singletons** — the census lattice relation `c1 = c2 = c3 = b` (all
three `(1,2)`-loop counts equal the `(0,1)` count) is taken as the
family DEFINITION (K2335/K2337 precedent), and R3 verifies the 9
published canon groups are exactly these rays.

## The deg2-loo anomaly resolves

K2331 step 3 flagged this template as the cascade-resistant
deg2-loo anomaly: its 9 members needed leave-one-out fitting, with
member `(1,1)` (counts all 1) dropped as a "merge-degenerate
anomaly". The universal proof DERIVES the schema, so the anomaly
status resolves: the true `F(b,f,m)` formula covers ALL 9 members
INCLUDING `(1,1)`. The "merge-degenerate" character of `(1,1)` is
simply the `b = 1` corner where every `(1,2)^b` loop is a PURE
MERGE (the non-merge segment `t = 0..b-2` is empty; the merge
lemmas L4b/L6b/L8b fire at `t = 0`), handled uniformly by the same
lemmas; the loo rank-deficiency was a FITTING ARTIFACT of the
members' hull coordinates (7 of the 9 points collinear on `b=1`),
not a state-schema anomaly. The published b4fam3 endpoint
certificate rows match the universal formula exactly; the
published inc intercept certificate is one of the non-unique
certificates valid on the kept members — the universal inc
intercept adds the `-12b^2` term the fit could not see.

## The triple r_minus_s link and the t-dependent f-loop

The three `(1,2)^b` conditional-merge loops are each resolved by
the same outer-relative `r_minus_s` link `b >= t+2` (L4a/L6a/L8a,
no-merge for `t <= b-2`; the merges L4b/L6b/L8b at `t = b-1`) —
the THIRD use of the identical link in one template, after
K2337's double use. The `(2,2)^f` loop is new in kind: BOTH of
its merges are adjacency identities (the singleton `t+4` into
block 1 `(3,3+t)`; the singleton `m-4b-5-t` into block 3), so no
link is needed, but its per-step inc DEPENDS on `t`
(`2m-8b-4t-20`) — the first t-dependent per-step inc in the
template series, and the worst corner `t = f-1` gives exactly
`m >= 4b+2f+11 = m0` (TIGHT).

## Edge structure

* `m = m0-1 = 4b+2f+10` (E1, universal): the grammar completes (no
  skip) but the final `(2,2)` push annihilates block 2 (which is
  `(f+4,f+5)`: `x+1 = f+5 > y-1 = f+4`); the reached state is the
  3-block `((-1-b,2-b),(3,f+3),(f+6,4m))`, last inc `4`. The
  schema state F is NOT reached at m0-1.
* `m = m0-2 = 4b+2f+9` (E1b, universal): every push EXCEPT the
  final `(2,2)` completes (the L10 margin at `t = f-2` is exactly
  0, tight; the L9 margin `2f-2` is tight at `f = 1`); the final
  push STALLS with `x == y == f+4` (block 2 of `Q(f-1)` is the
  singleton `(f+4,f+4)`, an identity at `m = m0-2`) — the
  K2335/K2337 stall pattern, here structural.
* `F` is a valid block state iff `m >= 4b+2f+11` (E2: block-2
  hi-lo identity `m-4b-2f-11`), so the census edge law
  `mlo == m0` (K2331 step 5, 9/9 rays) is structural.

## Proof architecture

1. **Single-step lemmas L1-L10** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,f,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution, published `Dom` plan used
   as-is — no wedge or subclass needed). State chain:
   `W -> B(t) -> E(t) -> M1 -> N1(t) -> M2 -> N2(t) -> M3 ->
   Q(t) -> F`, with the three merge states
   `M1 = ((-1-b,-b),(2,m-2b-3),(m-2b-1,4m))`,
   `M2 = ((-1-b,1-b),(3,m-3b-4),(m-3b-2,4m))`,
   `M3 = ((-1-b,2-b),(4,m-4b-5),(m-4b-3,4m))`.
2. **Composition** (README-level, as in K2334-K2338): the worst
   corners are L2 @`t=b-1` (`m >= b+3`), L3 (`m >= b+5`),
   L4a/L6a/L8a @`t=b-2`, the three merges L4b/L6b/L8b
   (`m >= 2b+5 / 3b+7 / 4b+9`), L5/L7/L9
   (`m >= 2b+7 / 3b+9 / 4b+11`), L10 @`t=f-1`
   (`m >= 4b+2f+11 = m0`, margin exactly 0, TIGHT). All lemma
   domains are contained in the global domain `m >= m0` on
   `b,f >= 1` (D4); the L10 corner is tight.
3. **D1-D4**: inc telescope (Faulhaber `sum_shift`) and the norm
   identity independently verify the closed form; the cap algebra
   (with the full irreducibility certificate: both discriminants
   negative on the domain, slope factor non-divisor), the window
   classification (D3b, including the `G(3,f) < 0` kill and the
   exact `b in {1,2}` tables) and the composition margins are
   exact polynomial/integer identities.
4. **Finite tie-ins (disclosed as computation):** R1 replay grid
   1,666 points (`b,f in [1,7]^2`, `m in [m0,m0+30] u
   {200,500,1000}`) with the published `sym_apply` (completion,
   state, per-step incs, total, norm telescope; 0 mismatches);
   R1b 49 edge points (m0-1 completes to the 3-block state, last
   inc 4) and 49 stall points (m0-2 stalls at the FINAL `(2,2)`
   push with `x == y == f+4`, all earlier pushes complete,
   completed steps `4b+f+4` = full grammar minus the stalled
   push); R2 census biconditional 19,000 points over every
   `(b,f)` with `m0 <= 110`, `m in [m0,110]` (membership iff
   `inc <= 20m`; BFS inc == closed form; 226 visible states over
   exactly 9 visible pairs, matching D3b; the `<=` direction uses
   the bfs budget-completeness semantics — every prefix of the
   canon path has cumulative inc <= the total, so a sub-cap
   state is reached by bfs); R3 tie-in with the published
   `b4-log.json` (9 canon groups, all kinds `ray` — 0
   singletons; `c1=c2=c3=b` 9/9; mlo == m0 9/9; inc == closed
   form; mhi == predicted (immortal 110 / windowed death-1);
   rays contiguous; visible set == R2's pairs; the anomaly member
   `(1,1)` covered by the same formula); R4 off-lattice probe
   (234 grammars `(b,c1,c2,c3,f)` in `[1,3]^5` with
   `NOT(c1=c2=c3=b)`: 213 stalled, 21 completed to a state
   OUTSIDE the family regime, 0 reached the family state F —
   a count `c > b` fires the merge mid-loop, `c < b` stops the
   loop before its merge; out of scope, as in K2335/K2337).

## Reproduction

```
cd scripts && python3 l3_b4t9.py   # ~25 s, prints B4T9PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the published
1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L10/E1/E1b/E2 lemmas, D1-D4 identities, D3b
  window classification, the single-pair immortality oracle and
  the one-line slope/intercept immortality algebra; the
  composition argument is the human-readable step described above
  (each stage machine-checked, the composition itself not
  formalized in a proof assistant — same disclosure grade as
  K2334-K2338).
* Finite (disclosed): the death sweep over all windowed pairs
  with `m0 <= 110`, R1/R1b/R2/R3, and the R4 off-lattice probe.
* The `c1 = c2 = c3 = b` family only (the census lattice
  relation as the family definition). Off-lattice grammars
  degenerate (R4 finite probe, disclosed, out of scope).
* Census visibility is relative to the K2310 protocol (cap 20m).
