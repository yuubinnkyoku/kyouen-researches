# Theorem DS: d-direction stabilization of the residual game (uniform tight bound s+z-2)

Session: 2026-12-28 fast lane (1630z). Companion verifier: `dscheck.py`
(output in `output/output_dscheck.txt`). Engine pin: `engine.py` (git-blob 447f639d),
the verified kernel of K3641/K3643.

## Setting

Same residual-game framework as PROOF-AO.md / PROOF-ST.md. `H(R, X, z)` is the
mex-value of the state with remaining budget `R`, token multiset `X` (positive
integers), and banked C-moves `z`. Moves:

- **A** (decrement): pick `x >= 2` in `X`, replace by `x-1`. Child `(R-1, X[x->x-1], z)`.
- **B** (remove a 1): pick `1` in `X`, delete it. Child `(R-1, X\{1}, z+1)`.
- **C** (spend, if `z >= 1`): option value `1 XOR H(R-1, X, z-1)`.

Write `s(X) = sum(X)` and **residual** `d = R - s(X)`. A/B children preserve the
residual; a C-child has residual `d-1`. The option set of `(R, X, z)` is `O(R, X, z)`.

## Theorem DS

For every finite multiset `X` of positive integers, every `z >= 0`, and every
integer `d >= max(1, s(X)+z-2)`:

```
H(s(X)+d, X, z) = s(X) mod 2.
```

## Proof

Well-founded induction on `(s, z)` in lexicographic order. For a state `(X, z)`
define `D(X, z) = max(1, s(X)+z-2)` and the claim

```
P(X, z):  for all d >= D(X, z):  H(s(X)+d, X, z) = s(X) mod 2.
```

**Base `s = 0` (X empty).** `H(d, (), z) = 0` for all `d >= 0, z >= 0`:
`H(0, (), z) = 0` by the engine base; for `d >= 1`, induction on `z`: at `z = 0`
the option set is empty so the value is 0; at `z >= 1` the only option is
`1 XOR H(d-1, (), z-1) = 1 XOR 0 = 1`, so the value is `mex{1} = 0`. Hence
`P((), z)` holds for every `z` (with room to spare).

**Inductive step, X nonempty.** Fix `d >= D(X, z)` and consider the options.

*(i) A-children* (some `x >= 2`): child `(Y, z)` with `s(Y) = s-1`, at residual `d`.
Since `(s-1, z) < (s, z)`, claim `P(Y, z)` applies once `d >= D(Y, z) =
max(1, s+z-3)`, which holds because `d >= max(1, s+z-2) >= max(1, s+z-3)`.
The option value is `(s-1) mod 2 = 1 XOR (s mod 2)`.

*(ii) B-child* (some `1` in `X`): child `(X\{1}, z+1)` with `s-1`, at residual `d`.
Claim `P(X\{1}, z+1)` needs `d >= D(X\{1}, z+1) = max(1, (s-1)+(z+1)-2) =
max(1, s+z-2) = D(X, z)` — satisfied exactly. Option value `1 XOR (s mod 2)`.

*(iii) C-option* (`z >= 1`): value `1 XOR H(s+(d-1), X, z-1)`, a state with the
same `X` at residual `d-1`. Claim `P(X, z-1)` needs `d-1 >= D(X, z-1) =
max(1, s+z-3)`.

- If `d >= 2`: `d-1 >= 1` and `d-1 >= s+z-3` both hold, so the C-option value is
  `1 XOR (s mod 2)`.
- If `d = 1`: then `D(X, z) = 1` forces `s+z <= 3`. With `X` nonempty and `z >= 1`
  the only cases are `(s, z) in {(1,2), (2,1)}` (the case `z = 0` has no C-option;
  `(s,z) = (3,0)` likewise).
  - `(s, z) = (2, 1)`, `X in {(2), (1,1)}`: the C-option is `1 XOR H(2, X, 0)`,
    and `H(2, X, 0) = 0` in both cases (direct: at `(2),(2),0` the A-option is
    `H(1,(1),0) = 1` giving `mex{1} = 0`; at `(2),(1,1),0` the B-option is
    `H(1,(1),1) = 2` giving `mex{2} = 0`). So the C-option is `1 = 1 XOR (s mod 2)`.
  - `(s, z) = (1, 2)`, `X = (1)`: the C-option is `1 XOR H(1,(1),1) = 1 XOR 2 = 3`
    and the B-option is `H(1,(),3) = 0`, so `O = {0, 3}` and the value is
    `mex{0,3} = 1 = s mod 2`. (This is the single option-set exception below;
    the value claim still holds.)

**Conclusion of the step.** In every case each option value equals
`1 XOR (s mod 2)`, except the single cell `(X, z, d) = ((1), 2, 1)` where
`O = {0, 3}` and the value is nevertheless `1 = s mod 2` by direct computation.
Since `X` is nonempty (an A- or B-child exists) or `z >= 1` (the C-option
exists), the option set is nonempty, so generically
`O = {1 XOR (s mod 2)}`:

- `s` even: `O = {1}`, value `mex{1} = 0 = s mod 2`.
- `s` odd: `O = {0}`, value `mex{0} = 1 = s mod 2`.

This establishes `P(X, z)` with threshold `D(X, z)`.

**Well-foundedness.** Every appeal is to a strictly smaller pair in the
lexicographic order on `(s, z)`: A-child `(s-1, z)`, B-child `(s-1, z+1)`
(smaller first coordinate), C-child `(s, z-1)`. In any descending chain `s` is
non-increasing and strictly decreases whenever `z` increases; between two strict
decreases of `s` the second coordinate strictly decreases finitely often. So
the induction is well-founded. ∎

## Corollary DS-OPT (option sets in the stable region)

For `d >= max(1, s+z-2)` the option set is exactly the singleton
`{1 XOR (s mod 2)}`, with exactly two exceptional cells:

| cell | O | value |
|---|---|---|
| `(X, z) = ((), 0)`, any `d` | `∅` | `0 = s mod 2` |
| `(X, z, d) = ((1), 2, 1)` | `{0, 3}` | `1 = s mod 2` |

Both exceptions still satisfy the value claim. (V2: 30,466 cells, 45 documented
exception cells = 44 of the first kind in range + 1 of the second, 0 others.)

## Corollary DS-Z (z-independence of the limit)

For every fixed `(X, z)` the sequence `d -> H(s(X)+d, X, z)` is eventually
constant, and the constant is `s(X) mod 2` **independently of z**. Both closed
forms of this session are special cases: K3641 (all-ones) and K3643
(single-token) have tails `k mod 2` resp. `m mod 2` with all `d`-dependent spikes
confined to `d <= k-3` resp. `d <= z-1`.

## Corollary DS-NO2 (value 2 is transient)

For `d >= max(1, s+z-2)`: `2 not in O(s+d, X, z)` — no option of a stabilized
state has value 2, for **every** z. Hence "all children equal 2" (the NO-ALL2
strong form of K3642) is impossible in the stable region unconditionally, and
the entire value-2 content of the game lies in the finite window
`1 <= d < s(X)+z-2`. This reduces the open part of the {2}-structure question to
a finite check per `(X, z)`.

## Corollary DS-TIGHT (the bound is best possible for z <= 2)

For `z in {0,1,2}` the bound `max(1, s+z-2)` cannot be improved: for the all-ones
family `X = (1^k)` with `k >= z+2`, Theorem AO (K3641) gives a spike at
`d = k+z-3` whose value differs from `k mod 2` (V3 verifies 22 such witness
cells directly), so the true stabilization index is exactly
`Dtrue = k+z-2 = s+z-2`. For `z >= 3` the optimal uniform bound is open: the
all-ones family only attains `Dtrue = k-3` at `z = 3` (slack 4), and the census
maximum at `z = 3` over `s <= 10` is `Dtrue = 8` (`X = (2,2,2,1,1,1,1)`,
`s+z-2 = 10`).

## Verification (dscheck.py, ALL CHECKS PASS)

- **V1** theorem values: all 431 multisets `s <= 10` (incl. empty), `z <= 5`,
  all `d` in `[max(1,s+z-2), 44]`: 30,466 cells, 0 failures.
- **V2** option-set singleton: same range; exceptions exactly the two
  documented kinds (45 cells), 0 other failures.
- **V3** tightness witnesses: all-ones `k >= z+2`, `z in {0,1,2}`, value at
  `d = k+z-3` differs from `k mod 2`: 22/22.
- **V4** true stabilization census: `Dtrue(X, z) <= max(1, s+z-2)` for all 556
  `(X, z)` pairs (`s <= 10, z <= 3`); maxima 8/9/10/8 at `z = 0/1/2/3`.
- **V5** independent engine: iterative layer DP (no recursion, reachability-
  bounded z-domain) agrees with the recursive engine on 2,000 random cells.
- **V6** tamper: (a) removing the C-move negation is detected; (b) the shifted
  bound `s+z-3` admits counterexamples in all of `z in {0,1,2}` (all-ones
  spikes), i.e. the checker would catch an off-by-one in the bound.
- **V7** the proof's finite edge-case table (`H(d,(),z) = 0`; `H(2,(2),0) =
  H(2,(1,1),0) = 0`; `H(1,(1),1) = 2`; `O(2,(1),2) = {0,3}` with value 1;
  `O((),0) = ∅`): 0 failures.

## Notes

- check.py / build.py were NOT run (PC unreachable in this session; same caveat
  as the previous fast-lane publications of today).
- The theorem is a full universal statement (all X, all z, all large d) with a
  complete proof; the machine checks are a safety net against transcription
  errors, not the proof itself.
- Open: the optimal uniform bound for `z >= 3`; a description of the finite
  "spike window" `d < s+z-2` for general X (the two closed forms describe it
  for their families).
