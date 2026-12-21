# L3 B4T4: universal symbolic proof for the 4-ray template family, with the FIRST off-lattice singleton theorem of the series

Kit: `parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214`
Verifier: `scripts/l3_b4t4.py` -- prints `B4T4PROOF_OK checks=228`;
two runs byte-identical on stdout and stderr; runtime < 1 s.

## Theorem B4T4

For every wedge pair `b >= e+1 >= 2` and every
`m >= m0(b,e) = 2b+2e+9`, the grammar

```
T(b,e) = (0,0), (0,1)^b, (1,1), (1,2)^b, (1,1), (1,2)^e,
         (2,2), (2,3)^e
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and
reaches exactly

```
G'(b,e,m) = ((-1-b,-b), (1-e,2-e),
             (4, m-5-2b-2e), (m-3-2b-2e, 4m)).
```

Total inc (exact closed form):

```
INC' = (4b+4e+8)m - (2b^2+8be+2e^2+14b+22e+24)
```

The prefix `(0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e` is the
K2341 6-ray prefix, re-proved self-contained (L1-L7); the tail
`(2,2),(2,3)^e` is new: L8 (the `(2,2)` push, inc
`2m-12-4b-2e`), L9 (the `(2,3)` pushes `t = 0..e-2`, inc
`2m-12-4b-2e`, t-INDEPENDENT) guarded by the NEW link type
`e_minus_t`, and L10 (the final `(2,3)` at `t = e-1`, the
merge, TIGHT on `m >= m0`). Every step inc >= 4.

Cap algebra -- the THIRD non-factored cap difference of the
series, with a SLICE-DEPENDENT factorization:

```
20m - INC' = 2[(6-2b-2e)m + Q],
Q = b^2+4be+e^2+7b+11e+12
```

`Q` is non-factored over `Q[b]` (discriminant `12e^2+12e+1`,
not a square) -- the third case after K2337 and K2339 -- but
its `e = 1` slice factors as `(b+3)(b+8)`, upgrading
K2342's computed slice to a universal identity. This is the
first template of the series whose cap intercept is
non-factored in general yet factored on the census-relevant
slice.

Consequences:

* **Immortality** iff `2b+2e <= 6` -- exactly 1 wedge pair
  `(2,1)`, with CONSTANT gap 100 (slope exactly 0; universal
  one-line algebra + per-pair oracle). This is the quasi
  group of the census, and the K2342 quasi #3 (groups[55]).
* **Death law** for `2b+2e >= 7`: visible iff
  `m <= Q/(2b+2e-6)`, i.e.
  `death_m = floor(Q/(2b+2e-6)) + 1` (the K2330 R5 death
  law, proved for this template; exact death points
  verified for all windowed wedge pairs with `m0 <= 110`).
* **Window classification** (universal integer algebra,
  D3b): with `Gfun(b,e) = Q - m0*(2b+2e-6) =
  -3b^2-4be-3e^2+b+5e+66`, the window is
  `[m0, m0+floor(Gfun/(2b+2e-6))]`, nonempty iff
  `Gfun >= 0`. `Gfun` is strictly decreasing in `b`
  (increment `-6b-4e+2 < 0`) and in `e` on the wedge
  (increment `-4b-6e+4 < 0`); `Gfun(5,1) = -22 < 0` kills
  all `b >= 5`; the exact tables for `b in {2,3,4}` give:
  * immortal pairs: exactly 1 -- `(2,1)`;
  * windowed pairs: exactly 3 -- `(3,1)` len 17, `(3,2)`
    len 5, `(4,1)` len 3;
  * one-point windows: NONE -- the closest is `(4,1)` with
    `Gfun = 2D` (a length-3 window).

So the template's ON-LATTICE census footprint at `m <= 110`
is exactly its **6 published groups (3 clean rays + 1 quasi
ray + 2 off-lattice singletons)** -- and both the quasi group
and the two singletons are now theorems (next sections).

## HEADLINE 1: the third quasi ray of the K2331 decomposition is fully explained, and K2342's F3 slice is upgraded to universal

The quasi group `(2,1)` (kind quasi, `n = 97`, `mlo = 13`,
`mhi = 110`, `holes = [14]`, `inc = [20,-100]`, `n_ray = 96`)
is the `(2,1,1)` member of the 4-ray template -- K2342's
quasi #3 (groups[55]). All three parts are machine-checked
structure:

* **The anomalous prefix is the E1b regime-exit state.** At
  `m = m0-2 = 13` the grammar does NOT stall: two
  degenerate cases (`e = 1`: the L8 push empties block 2;
  `e >= 2`: the `t = e-2` push empties block 3; both
  degenerate incs EQUAL the regime value `2e+2` by
  identity) converge to `S`, and the final push exits the
  regime to `P(2,1,13) = ((-3,-2),(0,1),(3,51),(53,53))`
  with inc `8m+2e-4` -- byte-equal to the published
  `anomalous_prefix` record, replay-verified. The P-state
  total inc is `INC' + 6m+4b+4e+8` (the E1c2 identity); at
  `(2,1)` this predicts exactly the published prefix inc
  **258**.
* **The prefix is UNIQUELY (2,1), universally.** D3b(vii):
  the anomalous-prefix visibility function
  `f(b,e) = cap(m0-2) - P-inc =
  -6b^2-8be-6e^2-6b+2e+58` is strictly decreasing in `b`
  (increment `-12b-8e-6 < 0`) and in `e` (increment
  `-8b-12e+2 < 0`); `f(2,1) = 2 >= 0` and
  `f(3,1) = -42 < 0`, so the P prefix state is
  census-visible ONLY at `(2,1)` (R2b confirms: 1 of 66
  grid pairs).
* **The hole is the E1 edge, and it is inc-on-law.** At
  `m = m0-1 = 14` the grammar completes but the final
  `(2,3)` push annihilates the 4-block singleton `[4,4]`:
  the reached state is the 3-block
  `((-1-b,-b),(1-e,2-e),(5,4m))` -- OUTSIDE the 4-block
  universe, hence the census hole. The last inc is
  `2e+4`, and `2e+4 == 2m-12-4b-2e` at `m = m0-1` is an
  IDENTITY (E1c), so the total inc at m0-1 equals the
  ray-law closed form (at `(2,1)`: `180 = 20*14-100`): the
  hole state is inc-on-law (R2b confirms it is IN the
  census for 4 of 66 pairs -- exactly the 4 ray-visible
  pairs -- with BFS inc == the closed form).
* **The ray body starts exactly at m0.** `n_ray = 96 =
  110-m0+1`, i.e. the ray is `[m0,110]` with the single
  hole at `m0-1` -- the census edge law `mlo(ray) == m0`
  holds for the quasi group's ray body too (structural
  via E2/W2).

Additionally the `m0-3` LAYER is universally classified
(E3a-E3e, new in this kit): `e = 1` STALLS at m0-3 (the
identity `m0(b,1)-3 = 2b+8 = K2341's m0(b,1)` -- the e=1
sub-family's m0-3 IS the 6-ray family's m0, so the stall is
K2341's E2 threshold); `e >= 2` completes through TWO exit
pushes (each inc `8m+2e-6`) to a 4-block state whose cap
difference `6b^2+8be+6e^2+18b+10e-12` is strictly increasing
in `b` (increment `12b+8e+24`) and `e` (increment
`8b+12e+16`) with corner `(3,2) = 188 > 0`: the m0-3 layer
is UNIVERSALLY census-invisible (E3e; R2b: 0 of 55 pairs).

With F1 (K2343) and F2 (K2341), this is the THIRD and last
quasi ray of the K2331 decomposition to be reduced to
universal single-step lemmas -- and the K2342 uniformity
thesis (prefix@m0-2 + hole@m0-1 + ray@m0, quasi/clean
dichotomy = prefix visibility) is now proved in all three
families.

## HEADLINE 2: the first OFF-LATTICE SINGLETON theorem of the series (OL1-OL3)

K2338 disclosed 4 off-lattice singletons as out-of-scope.
Here the two off-lattice singletons of the census are
PROMOTED TO A THEOREM. For every wedge `(b,e)` with
`e >= 2` and every `1 <= f <= e-1`, the off-lattice grammar

```
(0,1)^b, (1,2)^b, (1,2)^e, (2,2), (2,3)^f
```

completes at the CORNER `m = 2b+e+f+8` (all pushes fire;
the final push `t = f-1` annihilates the 4-block singleton
`[4,4]`, inc `2f+4` == the regime value, OL1c) to the
4-block corner state

```
((-1-b,-b), (1-e,1-e), (2-f,2-f), (5,4m)),
```

with total (OL2, symbolic)

```
6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40.
```

The visibility function (OL3)

```
V(b,e,f) = -6b^2-4be-4bf-2e^2-2ef-2f^2
           +6b+6e+8f+120
```

is strictly decreasing in `b`, `e` AND `f`;
`V(5,2,1) = -54` kills `b >= 5`, `V(4,3,1) = -16` kills
`b = 4` with `e >= 3`; the only visible corners are
EXACTLY `(3,2,1)` (V = 54, corner m = 17, inc 286) and
`(4,2,1)` (V = 6, corner m = 19, inc 374) -- the two
published off-lattice singletons, byte-equal in state and
inc (R2c: 220 corner states byte-equal in the box; R3:
published records byte-equal, replay-verified). The
no-merge link of the corner chain is `d_minus_s` (the
created singleton `(2-f,2-f)` merges into block 1 exactly
at `f = e`, which is the on-lattice L10): the off-lattice
corner theorem and the on-lattice theorem share one merge
identity, split by the lattice relation `f = e` vs
`f <= e-1`.

## The lattice relation f = e and the QUADRUPLY structural wedge

The census hull coordinates of this template are
`(b,c,e,g)` (the first `(1,2)`-loop count c, the second
`(1,2)`-loop count e, and the `(2,3)`-loop count g); the
on-lattice family is DEFINED by `c = b` and `g = e`
(K2335 precedent: the census lattice relation as the
family definition), with the wedge `b >= e+1`. The wedge is
QUADRUPLY structural (W2 + D4b):

* (1) the G' block0/1 gap `b+1-e >= 2` is m-free (W2);
* (2) the L7 prefix no-merge fires exactly at `e = b`;
* (3) the L9 loop range `t <= e-2` sits inside the
  `r_minus_s` link `b >= t+2` with margin `b-e+2 >= 3`;
* (4) the L10 block-0 no-merge fires exactly at `b = e-1`.

Off-lattice grammars `(c != b)` are probed finitely (R4,
disclosed): 348 grammars with `c != b` or `g > e` at large
m -- 264 stalls, 84 non-family finals, 0 reached the family
state G'. Out of scope, as in K2338/K2339/K2340/K2341.

## The NEW e_minus_t link (dual of K2338's d_minus_s)

The `(2,3)^e` tail loop L9 is guarded by the loop-relative
no-merge link `e_minus_t`: the wandering singleton
`(1-t,1-t)` would merge into block 1's hi `1-e` exactly at
`t = e-1`, where the L10 merge fires. This is the exact
dual of K2338's `d_minus_s` (there the singleton merged
into a block LO; here into a block HI), the fourth link
type of the series (`r_minus_s`, `d_minus_s`, `e_minus_t`,
plus K2343's merge-every-step with NO link). The L10 merge
is a TIGHT adjacency identity (`2-e = (1-e)+1`), and the
L10 domain `m >= 2b+2e+9 = m0` is TIGHT (margin 0, D4).

## Edge structure

* `m = m0-1 = 2b+2e+8` (E1, universal): completes; the
  final push annihilates the 4-block singleton `[4,4]`;
  3-block state `((-1-b,-b),(1-e,2-e),(5,4m))`, last inc
  `2e+4`; E1c identity puts the total ON the ray law.
* `m = m0-2 = 2b+2e+7` (E1b, universal): NO stall -- two
  degenerate cases converge to S and the final push exits
  the regime to P with inc `8m+2e-4`; X-total
  `= INC' + 6m+4b+4e+8` (E1c2; at `(2,1)`: 258, the
  published anomalous-prefix inc).
* `m = m0-3` (E3a-E3e, universal): `e = 1` stalls
  (`m0(b,1)-3 = 2b+8` is exactly K2341's `m0(b,1)`); `e >= 2`
  completes through two exit pushes to a universally
  INVISIBLE state (E3e).
* `G'` is a valid block state iff `m >= 2b+2e+9` (E2:
  block-2 length identity `m-2b-2e-9`) AND `b >= e+1`
  (W2), so the census edge law `mlo == m0` (K2331 step 5)
  is structural -- and it extends to the QUASI group's ray
  body (`n_ray = 110-m0+1`).

## Proof architecture

1. **Single-step lemmas L1-L10** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,e,t)` with exact `Fraction`
   coefficients (published `pair_push_family` machinery:
   `sym_apply_poly`, `Dom`/`Oracle` corner substitution).
   The state chain `W -> B(t) -> E(t) -> M1 -> N(t) ->
   [prefix] -> H(t) -> G'`; the prefix loops use the
   published `r_minus_s` link (L1-L7, re-proved
   self-contained from K2341), the tail loop uses the NEW
   `e_minus_t` link (L9) and the L10 merge is TIGHT.
   `DomW` (wedge) subclasses the published `Dom` plan
   (published blob unmodified); `DomOL` adds the
   off-lattice corner domain `e >= f+1 >= 2` with the
   `f := 1+S'` substitution.
2. **Composition** (README-level, as in K2334-K2343): the
   worst corners are L2 @`t=b-1` (`m >= b+3`), L3
   (`m >= b+5`), L4a @`t=b-2` (`m >= 2b+4`), L4b
   (`m >= 2b+5`), L5 (`m >= 2b+7`), L6 @`t=e-2`
   (`m >= 2b+e+6`, margin 1), L7 (`m >= 2b+e+7`, margin
   `e+2`), L8 (`m >= 2b+e+9`, margin `e`, tight at `e=1`),
   L9 @`t=e-2` (`m >= 2b+2e+8`, margin 1), L10
   (`m >= 2b+2e+9 = m0`, margin exactly 0, TIGHT). All
   lemma domains are contained in the global domain
   `m >= m0` on the wedge; the L10 corner is tight (D4);
   the wedge is QUADRUPLY structural (D4b).
3. **D1-D4b**: inc telescope (Faulhaber `sum_shift`) and
   the norm identity independently verify the closed form;
   the cap algebra (non-factored Q with the factored e=1
   slice), the window classification (D3b, including the
   `Gfun(5,1)` kill, the exact `b in {2,3,4}` tables, the
   non-existence of one-point windows, and the (vii)
   anomalous-prefix visibility function with its strict
   decrease and the `f(2,1)/f(3,1)` cut), the composition
   margins (D4) and the loop-range links (D4b) are exact
   polynomial/integer identities.
4. **OL1-OL3**: the off-lattice corner theorem (completion
   at the corner, the OL2 total, the OL3 visibility
   function with its strict decrease and the two kills) --
   all symbolic, universal over the wedge with
   `e >= f+1 >= 2`.
5. **Finite tie-ins (disclosed as computation):** R1 replay
   grid 2,244 points (`b in [2,12]`, `e in
   [1,min(b-1,11)]`, `m in [m0,m0+30] u {200,500,1000}`)
   with the published `sym_apply` (completion, state,
   per-step incs, total, norm telescope; 0 mismatches);
   R1b 66 edge points (m0-1: the E1 3-block state, total ON
   the law), 66 exit points (m0-2: the P state, total
   `INC'+6m+4b+4e+8`), 55 m0-3 points (e>=2: the E3 final
   state) and 11 stalls (e=1: the K2341-threshold identity);
   R2 census biconditional 20,200 points over every wedge
   `(b,e)` with `m0 <= 110`, `m in [m0,110]` (membership
   ⟺ `inc <= 20m`; BFS inc == closed form; 121 visible
   states over exactly 4 visible pairs, matching D3b;
   biconditional validity: every push has `i <= j`, hence
   `y > x` and inc >= 4, so all grammar paths are monotone
   and `r(X) = inc(X)`); R2b edge census biconditional on
   the grid (the P state at m0-2 is in the census for
   exactly 1 of 66 pairs -- ONLY `(2,1)`, matching D3b(vii);
   the E1 3-block hole state at m0-1 is in the census for
   exactly the 4 ray-visible pairs, inc-on-law; the E3
   final state at m0-3 is in the census for 0 of 55 pairs,
   matching E3e); R2c off-lattice finite sweep (2,690
   completed replays, 210 stalls, 0 biconditional
   mismatches; 220 corner states byte-equal to OL1/OL2;
   the only VISIBLE 4-block completions in the box are
   exactly `(3,2,1)@17` and `(4,2,1)@19`; observation
   disclosed: the `(3,2,1)` grammar's 5-block states at
   `m in [18,25]` are census-visible (8 points) but carry
   other canons in the published extraction, outside the
   4-block universe); R3 tie-in with the published
   `b4-log.json` (6 canon groups: 3 clean rays with
   `mlo == m0` 3/3, inc == closed form, mhi == predicted,
   contiguous, no holes; PLUS the quasi group `(2,1)` with
   `mlo == m0-2`, `holes == [m0-1]`, `n_ray == 96 ==
   110-m0+1`, and `anomalous_prefix` EXACTLY the E1b exit
   state P(2,1,13) with inc 258 -- state and inc byte-equal
   to the published record, replay-verified; PLUS the 2
   off-lattice singletons `(3,2,1)@17` inc 286 and
   `(4,2,1)@19` inc 374, byte-equal to OL1/OL2/OL3,
   replay-verified; visible set == R2's pairs; 0
   first-relation violations); R4 off-lattice probe (348
   grammars, disclosed above).

## Reproduction

```
cd scripts && python3 l3_b4t4.py   # < 1 s, prints B4T4PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published
0930z kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the
published 1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L10/W1/W2/E1/E1c/E1b/E1c2/E2 lemmas, the
  E3a-E3e m0-3 layer, the OL1/OL1c/OL2/OL3 off-lattice
  corner theorem, D1-D4b identities, D3b window
  classification INCLUDING the anomalous-prefix visibility
  function (vii), the per-pair immortality oracle, and the
  one-line slope/intercept immortality algebra; the
  composition argument is the human-readable step
  described above (each stage machine-checked, the
  composition itself not formalized in a proof assistant --
  same disclosure grade as K2334-K2343).
* Finite (disclosed): the death sweep over windowed pairs
  with `m0 <= 110`, R1/R1b/R2/R2b/R2c/R3, and the R4
  off-lattice probe.
* The `c = b, g = e` lattice family with the structural
  wedge only. Off-lattice grammars with `c != b` are out
  of scope (R4 finite probe, disclosed); off-lattice
  grammars with `c = b, g = f <= e-1` ARE in scope via the
  OL corner theorem (the corner point only; non-corner
  off-lattice completions are covered by the R2c
  biconditional sweep in the box, disclosed as finite).
* All 3 quasi rays of the K2331 decomposition are now
  theorems (F1 = K2343, F2 = K2341, F3 = this kit).
* Census visibility is relative to the K2310 protocol
  (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed;
  check.py / build.py not run (no repo checkout, fast-lane
  convention; the execution environment cannot reach the
  user's computer).
