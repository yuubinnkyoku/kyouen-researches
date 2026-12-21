# L3 B4T kit (1240z, 2026-12-14): universal symbolic proof for the 67-ray template family T(b,d) = (0,0),(0,1)^b,(1,1),(2,2)^d

## Theorem (proved, universal)

For all integers `b >= 1`, `d >= 1` and all `m >= m0(b,d) = b+2d+5`,
on `W(m) = ((0, m-1), (m+1, 4m))` (relative coordinates A=0, published
census protocol, cap 20m, skip x==y or x==y+2):

1. **Completion + state.** The grammar
   `T(b,d) = (0,0), (0,1)^b, (1,1), (2,2)^d` completes (no push
   skipped) and reaches exactly
   `F(b,d,m) = ((-1-b,-1-b), (0,d), (d+2, m-3-b-d), (m-1-b-d, 4m))`.
2. **inc.** Total inc is
   `(4+2b+2d)m + (-4-2b-6d-2bd-2d^2)`;
   per-step incs: seed `2m`, each `(0,1)` push `2m` (independent of
   t), the `(1,1)` push `2m-2b-4`, the `(2,2)` push `#(t+1)`
   `2m-8-2b-4t`; every step inc >= 4.
3. **Visibility (census window).** inc is the state function
   `norm(F)-norm(W)` (D2), so `F` lies in `census(20m)` iff
   `inc <= 20m`, and with `20m - inc = 2[(8-b-d)m + 2+b+3d+bd+d^2]`:
   - `b+d <= 8` (28 parameter pairs): visible for ALL `m >= m0`
     (**immortal**; 28 of the 83 immortal rays of the K2331/K2333
     census decomposition, now proved immortal);
   - `b+d >= 9`: visible iff
     `m <= (2+b+3d+bd+d^2)/(b+d-8)`, i.e. dies at
     `death_m = floor((2+b+3d+bd+d^2)/(b+d-8)) + 1`
     (the K2330 R5 death law, now proved for this template).
4. **Edge sharpness.** `F(b,d,m)` is a valid block state iff
   `m >= b+2d+5` (block-2 length identity `m-b-2d-5`); at
   `m = m0-1` the grammar still completes but the last `(2,2)`
   push annihilates block 2 (3-block state
   `((-1-b,-1-b),(0,d),(d+3,4m))`). The census edge law
   `mlo == m0(counts)` (K2331 step 5, observed 204/204) is
   therefore structural for this template.

**New census fact (R3).** The template's census footprint at
`m <= 110` is **69 canon groups, not 67**: besides the 67 published
rays there are exactly 2 singletons, `(b,d) = (4,10)` (m=29) and
`(1,15)` (m=36), both windowed rays with `death_m = m0+1` (visible
at exactly one m). The published b4fam template table (45 templates
over the 229 ray/quasi groups) excluded the 26 singletons; this
theorem accounts for 2 of them and predicts the complete footprint
`{(b,d) : m0 <= 110 and (b+d <= 8 or death_m - 1 >= m0)}`.

## Proof architecture

Single-step lemmas on the 4-variable polynomial ring
(m, r, d, s) = (m, b, d, t) with exact Fraction coefficients, the
corner-substitution sign oracle, and `sym_apply_poly` (the published
`sym_apply` mirrored verbatim on polynomial endpoints) — the same
machine as K2318/K2332 (pinned 0930z blobs, relative import):

- **L1** seed `W ->(0,0)-> B(0)` on `m >= 4`, inc `2m`, where
  `B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))`.
- **L2** b-loop `B(t) ->(0,1)-> B(t+1)` on `m >= t+4, t >= 0`,
  inc `2m` (each push burns one bottom of block 0 and one top of
  block 1; the created singleton merges into block 2).
- **L3** mid `B(b) ->(1,1)-> D(0)` on `m >= b+5, b >= 1`, inc
  `2m-2b-4`, where
  `D(t) = ((-1-b,-1-b),(0,t),(t+2,m-3-b-t),(m-1-b-t,4m))`.
- **L4** d-loop `D(t) ->(2,2)-> D(t+1)` on
  `m >= b+2t+7, b >= 1, t >= 0`, inc `2m-8-2b-4t` (each push burns
  both ends of block 2; the created singletons merge into blocks 1
  and 3).
- **E1** edge `m = b+2d+4`: the last push completes (no skip) but
  block 2 annihilates; the reached state is the 3-block
  `((-1-b,-1-b),(0,d),(d+3,4m))`.
- **E2** `F` valid iff `m >= m0` (block-2 length identity).
- **D1** inc telescope (Faulhaber `sum_shift`) == closed form.
- **D2** norm identity `norm(F) - norm(W) == closed form`
  (independent of D1; inc is a state function).
- **D3** cap algebra `20m - inc == 2[(8-b-d)m + 2+b+3d+bd+d^2]`;
  per-pair oracle proofs of immortality for all 28 pairs
  `b+d <= 8` (each universal in m on `m >= m0`); exact death
  points for every windowed pair with `m0 <= 110` (finite sweep of
  the proved identity, disclosed).

Each lemma checks: source validity (blocks nonempty, ordered,
gap >= 2), collision avoidance (`x != y`, `x != y+2`), per-step
`inc >= 4`, apply-image exactness (the merged/sorted block tuple
equals the target form as a polynomial identity), and domain
implications via corner substitution. A lemma failure raises
`ProofFail`; nothing is sampled inside the proof.

**Composition argument (the only meta-level step, mirroring the
K2332 README).** On the global domain `m >= m0 = b+2d+5`:
L1 needs `m >= 4` (m0 >= 8); L2 at `t <= b-1` needs
`m >= t+4 <= b+3 < b+2d+5`; L3 needs `m >= b+5 < b+2d+5`; L4 at
`t <= d-1` needs `m >= b+2t+7 <= b+2d+5 = m0` (tight at the last
push). So by induction on the push index the grammar completes and
the running state is the lemma post-state; the final state is
`D(d) = F(b,d,m)`. Every step inc >= 4 (machine-checked per lemma),
so cumulative inc is strictly increasing and the total is the D1
telescope.

**Visibility biconditional.** (=>) the published BFS keeps only
states with cumulative inc <= cap, and cumulative inc along ANY
path equals `norm(state) - norm(W)` (D2), so a state with
`inc > 20m` is never kept. (<=) budget completeness of the BFS: the
grammar path's every prefix has cumulative inc <= total <= cap, so
the BFS (which enqueues every push result within budget) reaches
`F`. The (<=) direction is the same semantic argument as K2332 S2,
disclosed here as such; R2 verifies the biconditional as a finite
check.

## Machine verification (l3_b4t.py, B4TPROOF_OK, checks = 11,489)

Run twice, byte-identical (stdout and output JSON).

- L1-L4, E1: single-step lemmas (oracle-complete, no sampling).
- D1-D3: exact polynomial identities (Fractions).
- Immortality: 28 per-pair oracle proofs (universal in m).
- Death sweep: all 2,676 windowed pairs with `m0 <= 110` (finite).
- **R1**: concrete replay with the PUBLISHED `q20_extract.sym_apply`:
  8,704 grid points (`(b,d) in [1,16]^2`, `m in [m0, m0+30] u
  {200,500,1000}`) + 256 edge points (`m0-1`): completion, final
  state, per-step incs, total, norm telescope, 0 mismatches.
- **R2**: census biconditional with the PUBLISHED `q20_extract.bfs`
  on 95,082 points (EVERY `(b,d)` with `m0 <= 110`, `m in
  [m0,110]`): membership <=> `inc <= 20m`, BFS inc == closed form,
  3,403 visible states over 69 visible rays, 0 mismatches.
- **R3**: tie-in with the published b4-log.json (1145z kit,
  sha256-pinned): the 69 template canon groups (67 ray + 2
  singleton) are exactly the 69 visible `(b,d)` rays; every
  group's `mlo == b+2d+5`, inc == closed form, `mhi == predicted`
  (immortal cut at 110 / windowed death-1), rays contiguous.

## Reproduction

```sh
cd scripts
python3 l3_b4t.py        # writes ../output/b4t_output.json,
                         # prints notes, final line B4TPROOF_OK
```

Dependencies (pinned in MANIFEST-sha256, relative sibling paths):
the 0930z kit scripts (`q20_extract.py`, `pair_push_family.py`,
`family_visibility.py`, `anchor_ladders.py`) and the 1145z kit
`output/b4-log.json` (R3 input).

## Epistemic status

- Universal: L1-L4/E1/E2 lemmas, D1-D3 identities, 28 immortal
  oracle proofs, composition argument (meta-level, above).
- Finite (disclosed): death sweep, R1 replay, R2 census
  biconditional (with the bfs budget-completeness semantic
  argument), R3 census tie-in.
- Scope: this ONE template (the largest, 67 of the 226 clean
  rays + 2 singletons). The remaining immortal rays of the 83
  (55 rays) belong to other templates and are NOT covered; the
  immortality conjecture stays open for them. The 3 quasi rays
  and the 26 singletons minus the 2 above are not covered.
- 11x11 empty board: UNKNOWN. Verdicts not consumed.
  check.py/build.py not run (no repo checkout, fast-lane
  convention, disclosed).
