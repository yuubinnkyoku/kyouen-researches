# Round 88 — the block structure of the coinvariant complex

Round 87 built `C_H = C ⊗_{ZH} Z` and could not make its differential square to zero.
It blamed the *dead* orbits and left `H_*(C_H)` unclaimed. This round finds the actual
mechanism, and it is not a bug to be patched but a decomposition to be stated.

Run `uv run --locked python run.py` (about 170 s), then
`uv run --locked python verify.py --check` for the artifact-level checks, and
`uv run --locked python -m unittest test_blocks` for the 33 controls.

## What was wrong in round 87

Round 87 read each column of `d_H` as the sum over the *whole* source orbit. That
replaces `d([s])` by `|orbit| · d([s])`, which is harmless for `d² = 0` only if the rows
are rescaled by the same factors — a change of basis in every degree. Round 87 scaled
the columns alone, so the product picked up the intermediate orbit sizes and `d²` came
out at 36,564 on `H(3,4)/Δ` under Sylow 5. Reading each column at the orbit's
representative removes the factor, and then the differential squares to zero.

## The decomposition

Write `C_H,k = L_k ⊕ D_k`, with `L` the live summands (`Z` each) and `D` the dead ones
(`Z/2` each). Order rows as `L_(k-1)`, `D_(k-1)` and columns as `L_k`, `D_k`:

    d_k = [[ A_k , C_k ]]
           [[ B_k , E_k ]]

with `A_k: L_k → L_(k-1)`, `B_k: L_k → D_(k-1)`, `C_k: D_k → L_(k-1)`,
`E_k: D_k → D_(k-1)`. The *dead → live* block `C` vanishes identically, because a
homomorphism `Z/2 → Z` is zero. So:

- `d(D_k) ⊆ D_(k-1)`: the dead summands form a **subcomplex** `D` of 2-torsion;
- `L = C_H / D` is the **free quotient** complex, with differential `A`;
- `0 → D → C_H → L → 0` is exact, giving a long exact sequence in homology;
- `D ⊗ Q = 0` and `D ⊗ Z[1/2] = 0`, so `rank H_k(C_H) = rank H_k(L)` and the odd-primary
  parts of `H_*(C_H)` and `H_*(L)` agree exactly.

`d² = 0` reads

    A_(k-1) A_k = 0,    E_(k-1) E_k = 0,    E_(k-1) B_k + B_(k-1) A_k = 0,

the first over `Z` and the other two over `F_2`, the last saying `B: L → D[-1]` is a
chain map. Note that with the blocks printed as `[[A, B], [C, E]]` — the transposition
this round made once — block multiplication yields the *wrong* third identity.

## Results

32 rows (4 boards × 2 sides × `{G, Sylow2, Sylow3, Sylow5}`), 664 dead orbits:

| check | result |
|---|---|
| dead → live block is zero | 32 / 32 rows |
| `rank H_*(L) = rank H_*(C^H)` | 32 / 32 rows, recomputed by `verify.py` from stored vectors |
| odd-order rows with a dead orbit | 0 / 16 |
| dead orbits re-decided by scanning the whole group | 26 rows, 0 disagreements |
| universal coefficients on `L` and on `C^H` | 32 / 32 rows each |
| mod-2 Betti vectors of the two halves agree | 17 / 32, including all 16 dead-free rows |
| two-route homology agreement | 28 / 32 rows (4 above the naive Smith limit) |

`rank H_*(C_H) = rank H_*(L)` and `rank H_*(L) = rank H_*(C^H)` are two different
statements: the first is a theorem from `D ⊗ Q = 0`, and only the second is measured.

How much of the block structure is actually populated matters, because a vacuous zero
is not a check: `E` is nonzero on 12 of the 32 rows and `B` on 10, so `E² = 0` carries
content on 12 rows and `E B + B A = 0` on at most 10.

## The torsion of the two halves differs — and not because of dead orbits

The ranks agree everywhere; the *torsion* agrees nowhere in particular. `doily/M` under
Sylow 3 has **no dead orbit at all**, so `D = 0` and `C_H = L` exactly, and yet
`H_*(C_H)` is torsion-free while `H_*(C^H)` carries a `Z/3`. `W(3,3)/M` under Sylow 3 is
likewise dead-free, and there both halves carry `Z/9 ⊕ 7 × Z/3` — in degrees 2, 4, 5 on
the coinvariant side against 0, 1, 2, 3 on the invariant side. This paragraph originally
claimed the invariant side had an extra `Z/9`; round 89 recomputed `H_*(C_H)` integrally
and found the two multisets equal, so that row differs only in placement and is the one
row of the grid where that happens. Use the doily row above for the point being made.

So the invariant and coinvariant complexes have genuinely different integral torsion and
the dead orbits are **not** the explanation. What the dead orbits do explain is the
`Z/2` summands, the mod-2 discrepancy, and the failure of universal coefficients below.
Round 89 later computed `H_*(C_H)` integrally and found the sharpest case: `doily/Δ` under
the full group has `H_*(C_H) = Z (+) Z/2` in degree 2 while both `H_*(L)` and `H_*(C^H)`
are torsion-free, and on 11 of 30 rows the coinvariant complex has a homology type
different from both.

| board / side / `H` | dead? | `H_*(L)` torsion | `H_*(C^H)` torsion |
|---|---|---|---|
| `doily/M/Sylow3` | no | none | `Z/3` |
| `W(3,3)/M/Sylow3` | no | `Z/9 ⊕ 7 × Z/3` | `Z/9 ⊕ 7 × Z/3` |
| `W(3,3)/Δ/G` | yes | `Z/12` | `Z/3` |
| `H(3,4)/Δ/G` | yes | `Z/18` | `Z/30` |

Round 85's headline `Z/3` in the fixed complex of `W(3,3)/Δ` is accompanied by `Z/12` on
the mirror side. Nothing forces the two torsion subgroups to agree: they are different
complexes, and only their ranks, and their localisations at primes not dividing `|H|`,
are the same. That last point is the averaging argument, and it is untested here — every
group order in the grid is divisible by 2, 3 and 5.

## Where the free-complex machinery stops

The universal coefficient formula `dim_F2 H_k(C;F_2) = rank H_k(C) + t_k + t_(k-1)` holds
on `L` and on `C^H`, both free, on every row. It **cannot** hold on `C_H`, which is not
degreewise free: on `doily/Δ/G` it forces `t_3 = -1`. `verify.py` reports the recurrence
on `C_H` and never gates on it, and it goes negative on 12 of the 32 rows (minimum −36).

## Files

- `blocks.py` — orbit partition, liveness by coefficient propagation, coefficients, the
  four blocks, the three relations, the invariant half, and the mod-2 complexes.
- `run.py` — the driver and its gates.
- `verify.py` — artifact-level checks: the vanishing of `C`, rank symmetry recomputed from
  the stored vectors, universal coefficients on the two free complexes, and disclosure
  counts for the blocks.
- `test_blocks.py` — 33 controls on hand-checkable complexes, including a regression test
  for the column-ordering bug found while building this round and a fixture where the
  `B → A` term fires on its own.
- `output/blocks.json` — the grid, digest
  `d0d81181b944b74529b72528127d8dbccbf65b3d28a893fc324cc45ce92362ed`, timing-free.

## Honest limits

- Liveness is decided by coefficient propagation, which is exact, but the whole-group
  witness was only affordable for `|H| ≤ 4096` (26 of 32 rows).
- `H_*(C_H)` itself was never computed integrally. Ranks come from `L` by theorem, and
  the mod-2 Betti numbers from `C_H ⊗ F_2` directly; the integral torsion of `C_H` is
  not claimed.
- Four rows are single-route for the free-complex homology (above the naive Smith limit).
- Boards `W(3,4)`, `H(3,9)` and `q ≥ 8` are untouched, as before.
