# L3 B4T18: universal symbolic proof for the 18-ray template family

Kit: `parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214`
Verifier: `scripts/l3_b4t18.py` — prints `B4T18PROOF_OK checks=11162`;
two runs byte-identical on stdout and stderr; runtime ~20 s.

## Theorem B4T18

For every `b >= 2`, `1 <= d <= b-1` (the WEDGE) and every
`m >= m0(b,d) = b+d+5`, the grammar

```
T(b,d) = (0,0), (0,1)^b, (1,1), (1,2)^d
```

completes on `W(m) = ((0,m-1),(m+1,4m))` (no push skipped) and reaches
exactly

```
F(b,d,m) = ((-1-b,-1-b), (-d,-d), (2, m-3-b-d), (m-1-b-d, 4m)).
```

Total inc (exact closed form):

```
inc = (2b+2d+4)m - 2bd - 4d - 2b - 4
```

(per-step: seed `2m`; each `(0,1)` push `2m`; the `(1,1)` push
`2m-2b-4`; each `(1,2)` push `2m-2b-4`, independent of the loop index;
every step inc >= 4).

Cap algebra — the FACTORIZED form, new to this template:

```
20m - inc = 2[(8-b-d)m + (b+2)(d+1)]
```

Both bracketed terms are products of linear forms. Consequences:

* **Immortality** iff `b+d <= 8` — exactly 12 wedge pairs. Universal
  one-line algebra: the slope `2(8-b-d) >= 0` and the intercept
  `2(b+2)(d+1) > 0`, so `20m > inc` for every `m >= 1` (no per-pair
  oracle needed; per-pair oracles are ALSO run, each universal in m).
* **Death law** for `b+d >= 9`: visible iff
  `m <= (b+2)(d+1)/(b+d-8)`, i.e.
  `death_m = floor((b+2)(d+1)/(b+d-8)) + 1`
  (the K2330 R5 death law, proved for this template).
* **Window classification** (universal integer algebra, D3b): with
  `s = b+d` and `G(b,d) = (b+2)(d+1) - (s-8)(s+5)`, the window is
  nonempty iff `G >= 0`, has length `floor(G/(s-8))+1`, and is a
  SINGLETON iff `0 <= G < s-8`. On the wedge `G` is the concave
  quadratic `-b^2+(s-1)b-s^2+5s+42`, strictly decreasing in `b`
  (increment `s-2-2b <= -3`), so the classification reduces to the
  corner `b = ceil((s+1)/2)`:
  * `s` even `2k`, `k >= 6` (`s >= 12`): corner `-3k^2+9k+40 < 0`,
    decreasing in `k` — ALL windows empty;
  * `s` odd `2k+1`, `k >= 6` (`s >= 13`): corner `-3k^2+6k+45 < 0`,
    decreasing in `k` — ALL windows empty;
  * `s in {9,10,11}` (exact tables): windowed pairs are exactly
    `(5,4),(6,3),(7,2),(8,1)` (lengths 22,19,14,7), `(6,4),(7,3)`
    (lengths 6,4), and the TWO one-point windows `(8,2)@m=15` and
    `(6,5)@m=16`, both with `G = 0` — the single visible point is
    the domain edge `m0` itself and `inc(m0) == 20*m0` EXACTLY
    (300 = cap at (8,2); 320 = cap at (6,5)).

So the template's census footprint at `m <= 110` is exactly its
**18 published rays (12 immortal + 6 windowed) PLUS the 2 singleton
groups** — 20 canon groups; the published b4-log singletons at
`(8,2)@m=15` and `(6,5)@m=16` are STRUCTURAL consequences of the
factorized cap algebra (R3 tie-in).

## The wedge is a THEOREM (new)

The census lattice relation of this template — all 18 members
satisfy `d <= b-1` — is here PROVED structural, not finitely
disclosed:

* **W2 (off-wedge invalidity, universal):** the block0/block1 gap
  of `F` is `b+1-d`; when `d >= b` the gap is `<= 1 < 2`, so `F`
  is not a valid block state for ANY `m`. (Contrast: the 30-ray
  template's `c == b` relation is only finite-disclosed.)
* **Composition tightness:** the `(1,2)`-loop lemma L4 requires the
  no-merge link `b >= t+2`; running `t = 0..d-1` forces exactly the
  wedge `b >= d+1`, and the worst corner `t = d-1` gives exactly the
  global domain `m >= b+d+5 = m0` (tight, as in K2334/K2335).

## Edge structure (new: no stall below m0)

* `m = m0-1 = b+d+4` (E1, universal): the grammar completes but the
  last `(1,2)` push annihilates block 2; the reached state is the
  3-block `((-1-b,-1-b),(-d,-d),(3,4m))`, last inc `2d+4`.
* `m = m0-2 = b+d+3` (E1b, universal): the grammar completes but
  EXITS the family regime — the last push acts on a 3-block state
  and reaches `((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1))` with
  last inc `8m+2d`. No stall (unlike the 30-ray template's `x == y`
  collision at `m0-2`); the schema state simply does not exist below
  `m0` (E2: block-2 length identity `m-b-d-5`).
* `F` is a valid block state iff `m >= b+d+5` (E2), so the census
  edge law `mlo == m0` (K2331 step 5, 18/18 + 2/2 singletons) is
  structural.

## Proof architecture

1. **Single-step lemmas L1-L4** on the 4-variable MP ring
   `(m,r,d,s) = (m,b,d,t)` with exact `Fraction` coefficients
   (published `pair_push_family` machinery: `sym_apply_poly`,
   `Dom`/`Oracle` corner substitution). L1-L4 are the same states
   as K2335's L1-L3/L4a (the prefix `(0,0),(0,1)^b,(1,1)` and the
   non-merge `(1,2)`-loop `E(t) -> E(t+1)` with the `r_minus_s`
   link); the composition here runs the loop only `d` times.
2. **Wedge lemmas W1/W2** via `DomW`, a NEW `Dom` subclass whose
   plan expresses `b >= d+1` (`r := d+1+R'`, then `d := dlo+D'`) —
   the first use of an `r_minus_d` (wedge) link. The published blob
   is subclassed, not modified.
3. **Composition** (README-level, as in K2334/K2335): L1 needs
   `m >= 4`; L2's corner `t = b-1` needs `m >= b+3`; L3 needs
   `m >= b+5`; L4's corner `t = d-1` needs `m >= b+d+5 = m0` and
   the link `b >= d+1` (the wedge). All lemma domains are contained
   in the global domain; the L4 corner is tight.
4. **D1/D2/D3/D3b**: inc telescope (Faulhaber `sum_shift`) and norm
   identity independently verify the closed form; the cap algebra
   and the window classification are exact polynomial/integer
   identities (see above).
5. **Finite tie-ins (disclosed as computation):** R1 replay grid
   2,244 points with the published `sym_apply` (completion, state,
   per-step incs, total, norm telescope; 0 mismatches); R1b 66 edge
   points (m0-1) + 66 exit points (m0-2); R2 census biconditional
   95,082 points over every wedge `(b,d)` with `m0 <= 110`
   (membership ⟺ `inc <= 20m`; BFS inc == closed form; 1,272
   visible states over exactly 20 visible pairs; the `<=`
   direction uses the bfs budget-completeness semantics — every
   prefix of the canon path has cumulative inc <= the total, so a
   sub-cap state is reached by bfs); R3 tie-in with the published
   `b4-log.json` (20 groups = 18 ray + 2 singleton; mlo == m0;
   wedge counts; inc == closed form; mhi == predicted; contiguity;
   singleton inc == cap exactly).

## Reproduction

```
cd scripts && python3 l3_b4t18.py   # ~20 s, prints B4T18PROOF_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
kit scripts (`q20_extract.py`, `pair_push_family.py`) and the
published 1145z `b4-log.json`.

## Scope and epistemic status

* Universal: L1-L4/W1/W2/E1/E1b/E2 lemmas, D1-D3 identities, D3b
  window classification, the 12 per-pair immortality oracles, and
  the one-line slope/intercept immortality algebra; the composition
  argument is the human-readable step described above (each stage
  machine-checked, the composition itself not formalized in a
  proof assistant — same disclosure grade as K2334/K2335).
* Finite (disclosed): the death sweep over all 2,692 windowed wedge
  pairs with `m0 <= 110` (2,684 empty windows), R1/R1b/R2/R3.
* The wedge family only. `d >= b` grammars continue past the merge
  into other templates' regimes (finite disclosure; out of scope).
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
