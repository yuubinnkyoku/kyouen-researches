# L3 B4T30: universal proof for the 30-ray template family (1303z)

## Theorem (B4T30)

For all integers `b >= 1`, `d >= 1`, `m >= m0(b,d) = 2b+2d+7`,
the grammar

```
T(b,d) = (0,0), (0,1)^b, (1,1), (1,2)^b, (1,1), (2,2)^d
```

completes on `W(m) = ((0, m-1), (m+1, 4m))` with no skipped push
and reaches exactly

```
F(b,d,m) = ((-1-b,-b), (1, d+1), (d+3, m-2b-d-4),
            (m-2b-d-2, 4m)).
```

The `(1,2)`-run count equals the `(0,1)`-run count. This is the
census lattice relation of the template (K2331 step 3: varying
positions [1,3,5], hull_dim 2, all 30 census members have
`c == b`), taken here as the DEFINITION of the family; the
`c != b` grammars degenerate (block annihilation or a different
regime; out of scope, disclosed).

Total inc on completion:

```
inc(b,d,m) = (6+4b+2d)m - 2b^2 - 4bd - 2d^2 - 10b - 10d - 12
```

Per-step incs: seed `2m`; each `(0,1)` push `2m`; the first
`(1,1)` push `2m-2b-4`; each `(1,2)` push `2m-4-2b`
(independent of t); the second `(1,1)` push `2m-4b-8`; the
`(2,2)` push `#(t+1)`: `2m-12-4b-4t`. Every step inc >= 4.

### Consequences

* **Immortality.** `inc` is the state function `norm(F)-norm(W)`
  (D2), so census membership (cap `20m`) reduces to
  `inc <= 20m`, and

  ```
  20m - inc = 2[(7-2b-d)m + (b+d+2)(b+d+3)]   (D3)
  ```

  The 9 pairs `2b+d <= 7` are visible for ALL `m >= m0`
  (immortal; 9 of the 83 immortal rays of K2333 upgraded
  observation -> proof). For `2b+d >= 8` the window closes at

  ```
  death_m = floor((b+d+2)(b+d+3)/(2b+d-7)) + 1
  ```

  (the K2330 R5 death law, now proved for this template; the
  numerator factors as `(b+d+2)(b+d+3)`).

* **No singletons (contrast with K2334).** Unlike the 67-ray
  template (whose footprint includes 2 one-point windowed
  singletons), NO parameter pair has a one-point window: with
  `s = b+d` and `W = 3b^2+4bd+d^2-5b-12d`, a nonempty window
  needs `W <= 55` and length >= 2 needs `W <= 62-(s+b)`; the
  conjunction `62-(s+b) < W <= 55` is empty for all `b,d >= 1`
  (D3b: corner `W(5,1)-55 = 4 > 0` with positive integer
  increments in b and d kills `b >= 5`; `W >= d^2-8d-2 > 55`
  kills `d >= 13`; the remainder `b in [1,4], d in [1,12]` is
  checked exactly). Every windowed pair is invisible
  (`m* < m0`) or has window length >= 2. The template's census
  footprint at `m <= 110` is exactly its 30 published rays
  (9 immortal + 21 windowed), 0 singletons.

* **Structural domain and edge law.** `F` is a valid block state
  iff `m >= 2b+2d+7` (E2: block-2 length identity
  `m-2b-2d-7`), so the K2331 step-5 census edge law
  `mlo == m0` is structural for this template. At
  `m = m0-1` the grammar still completes but the last `(2,2)`
  push annihilates block 2 (E1): the reached state is the
  3-block `((-1-b,-b),(1,d+1),(d+4,4m))`. At `m = m0-2` the
  grammar stalls: the last `(2,2)` push collides `x == y`
  (finite check R1b).

## Proof architecture

* **Stage lemmas (MP ring, corner oracle).** Each single push is
  proved as an exact identity on the 4-variable MP ring
  `(m, r, d, s) = (m, b, d, t)` with exact `Fraction`
  coefficients, following the K2318/K2332/K2334 template:
  validity of the source state, no collision (`x != y`,
  `x != y+2`), step inc `= 2(y-x)+2 >= 4`, the `sym_apply_poly`
  image, validity of the target, and the closed-form match:

  | lemma | step | map | domain |
  |---|---|---|---|
  | L1 | (0,0) | W -> B(0) | m >= 4 |
  | L2 | (0,1) | B(t) -> B(t+1) | m >= t+4, t >= 0 |
  | L3 | (1,1) | B(b) -> E(0) | m >= b+5, b >= 1 |
  | L4a | (1,2) | E(t) -> E(t+1) | m >= b+t+6, 0 <= t <= b-2 |
  | L4b | (1,2) | E(b-1) -> M(b) | m >= 2b+5, b >= 1 |
  | L5 | (1,1) | M(b) -> N(0) | m >= 2b+7, b >= 1 |
  | L6 | (2,2) | N(t) -> N(t+1) | m >= 2b+2t+9, t >= 0 |

  with

  ```
  B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))
  E(t) = ((-1-b,-1-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m))
  M(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m))
  N(t) = ((-1-b,-b),(1,1+t),(3+t,m-4-2b-t),(m-2-2b-t,4m))
  ```

* **The conditional merge (new technique).** The `(1,2)` loop
  moves a wandering singleton down one step per push; it merges
  into block 0 exactly when it reaches `-b`, i.e. at `t = b-1`.
  L4a handles the non-merge pushes: the domain link
  `b >= t+2` is expressed with the `Dom` `r_minus_s` plan (the
  first use of that feature), and the oracle then decides the
  merge test `-t-1 <= -b` as FALSE on the domain. L4b is the
  single merge push (substitute `t := b-1`, adjacency
  unconditional). This is the first template proof with a
  loop-internal conditional merge; the 67-ray (K2334) and
  push-chain (K2332) loops merge unconditionally.

* **Composition argument (the only meta-level step).** On the
  global domain `m >= m0 = 2b+2d+7` (with `b,d >= 1`, so
  `m >= 2b+9`): L2's worst corner is `t = b-1` (`m >= b+3`),
  L3 needs `m >= b+5`, L4a's worst corner is `t = b-2`
  (`m >= 2b+4`), L4b needs `m >= 2b+5`, L5 needs `m >= 2b+7`,
  and L6's worst corner `t = d-1` needs `m >= 2b+2d+7 = m0`
  exactly (tight). Every stage's domain contains the global
  domain, and each lemma's target matches the next lemma's
  source, so the grammar completes and reaches
  `F = N(d)` on the whole global domain. Each stage is
  machine-proved; the composition itself is this
  human-readable argument (not formalized in a proof assistant).

* **inc (D1/D2).** The telescope over the six stage families is
  an exact polynomial identity (Faulhaber via `sum_shift`), and
  independently `norm(F)-norm(W)` equals the same closed form,
  so inc is a state function and census membership reduces to
  `inc <= 20m`.

* **Cap algebra (D3).** `20m-inc = 2[(7-2b-d)m +
  (b+d+2)(b+d+3)]` as a polynomial identity. Immortality of each
  of the 9 pairs `2b+d <= 7` is proved universal in `m` by the
  corner oracle (per-pair). Death points for windowed pairs are
  the integer algebra of the identity (finite sweep over all
  pairs with `m0 <= 110` disclosed: 1,266 windowed pairs, of
  which 1,245 have an EMPTY window).

* **No-singleton algebra (D3b).** See above; universal, three
  exact steps.

## Reproduction

```
cd scripts && python3 l3_b4t30.py
# -> output/b4t30_output.json, final line B4T30PROOF_OK
# deterministic: run twice, byte-identical (verified)
```

Dependencies (published, sha256-pinned in MANIFEST-sha256): the
0930z kit scripts (`q20_extract.py` for the published concrete
`sym_apply`/`bfs`/`W_blocks`, `pair_push_family.py` for the MP
ring / corner oracle / `sym_apply_poly` / Faulhaber machinery)
and the 1145z kit `b4-log.json` (the published census machine
log, R3 input).

## Census visibility biconditional (semantics disclosure)

R2 checks `F(b,d,m) in census(20m) <=> inc(b,d,m) <= 20m` with
the published `bfs`. The `=>` direction is the census semantics
itself (states are kept iff cumulative inc <= cap). The `<=`
direction (every state with inc <= cap IS found by the BFS)
relies on the published bfs budget-completeness: the BFS
expands every non-skipped push from every kept state, so every
grammar trajectory with cumulative inc <= cap is explored --
the same semantic argument as K2332 S2 and K2334 R2, disclosed
here unchanged.

## Epistemic status

Universal (machine-checked single-step lemmas + polynomial
identities + per-pair oracle immortality proofs + the D3b
integer algebra; composition is the human-readable argument
above). Finite (disclosed): the windowed death sweep, R1 replay
grid (4,760 points + 140 edge + 140 stall), R2 census
biconditional (44,200 points, m in [1,110]), R3 tie-in with the
published census log (30 groups). Scope: this ONE template (30
of 229 rays; with K2334's 67, now 97/226 clean rays and 37 of
83 immortal rays proved); the remaining 46 immortal rays (43
other templates), 3 quasi rays, and 24 singletons are unproved;
the immortality conjecture is partially resolved only. The
`c != b` grammars are out of scope (degenerate). 11x11 empty
board: UNKNOWN, untouched; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention,
disclosed); user's computer unreachable (scheduled task).
