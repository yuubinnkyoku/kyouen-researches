# Round 88 — the block structure of the coinvariant complex

Round 87 built `C_H = C ⊗_{ZH} Z` and could not make its differential square to zero.
It blamed the *dead* orbits and left `H_*(C_H)` unclaimed. This round finds the actual
mechanism, and it is not a bug to be patched but a decomposition to be stated.

Run `uv run --locked python run.py` (about 180 s), then
`uv run --locked python verify.py --check` for the artifact-level checks, and
`uv run --locked python -m unittest test_blocks` for the 32 controls.

## What was wrong in round 87

Round 87 read each column of `d_H` as the sum over the *whole* source orbit. That
replaces `d([s])` by `|orbit| · d([s])`, which is harmless for `d² = 0` only if the rows
are rescaled by the same factors — a change of basis in every degree. Round 87 scaled
the columns alone, so the product picked up the intermediate orbit sizes and `d²` came
out at 36,564 on `H(3,4)/Δ` under Sylow 5. Reading each column at the orbit's
representative removes the factor, and then the differential squares to zero.

## The decomposition

Write `C_H,k = L_k ⊕ D_k`, with `L` the live summands (`Z` each) and `D` the dead ones
(`Z/2` each). Then `d_k` has four blocks and the *dead → live* block `C` vanishes
identically, because a homomorphism `Z/2 → Z` is zero. So:

- `d(D_k) ⊆ D_{k-1}`: the dead summands form a **subcomplex** `D` of 2-torsion;
- `L = C_H / D` is the **free quotient** complex, with differential `A`;
- `0 → D → C_H → L → 0` is exact, giving a long exact sequence in homology;
- over `Q` the complex `D` dies, so `rank H_k(C_H) = rank H_k(L)` and any torsion
  `C_H` has that `L` lacks is 2-primary.

That makes round 87's rank-symmetry prediction a statement about an honest *free*
complex, which is what `run.py` tests. `E` is the dead → dead block and `B` the
live → dead one; `d² = 0` reads

    A_(k-1) A_k = 0,    E_(k-1) E_k = 0,    E_(k-1) B_k + B_(k-1) A_k = 0,

the first over `Z` and the other two over `F_2`, the last saying `B: L → D[-1]` is a
chain map. Together `L`, `D` and `B` determine `C_H`.

## Results

32 rows (4 boards × 2 sides × `{G, Sylow2, Sylow3, Sylow5}`), 664 dead orbits:

| check | result |
|---|---|
| dead → live block is zero | 32 / 32 rows |
| rank symmetry `rank H_*(C_H) = rank H_*(C^H)` | 32 / 32 rows |
| the three block identities | 32 / 32 rows |
| odd-order rows with a dead orbit | 0 / 16 |
| dead orbits re-decided by scanning the whole group | 26 rows, 0 disagreements |
| universal coefficients on `L` and on `C^H` | 32 / 32 rows each |
| mod-2 Betti vectors of the two halves agree | 17 / 32, including all 16 dead-free rows |

The 16 dead-free rows are exactly the 16 odd-order rows, and on all of them the two
halves agree over `F_2` — the averaging map divides by `|H|`, which is odd there. On the
other 15 rows they disagree, sometimes violently: `W(3,3)/M` under Sylow 2 has
`dim_F2 H_*(L) = [1,0,1,0,1,0,1]` against `dim_F2 H_*(C^H) = [2,1,2,8,8,0,1]`.

The ranks agree but the *torsion* does not, and that is the sharpest new fact here:

| board / side / `H` | `H_*(L)` torsion | round 85/86 `H_*(C^H)` torsion |
|---|---|---|
| `W(3,3)/Δ/G` | `Z/12` | `Z/3` |
| `H(3,4)/Δ/G` | `Z/18` | `Z/30` |
| `H(3,4)/M/G` | `Z/9` | `Z/6` |

So round 85's headline `Z/3` in the fixed complex of `W(3,3)/Δ` is accompanied by
`Z/4` on the mirror side, invisible to any character of the fixed complex. Nothing
forces the two torsion subgroups to agree: they are different complexes, and only their
ranks and — at primes not dividing `|H|` — their localisations are the same.

## Where the free-complex machinery stops

The universal coefficient formula
`dim_F2 H_k(C;F_2) = rank H_k(C) + t_k + t_{k-1}` holds on `L` and on `C^H`, both free,
on every row. It **cannot** hold on `C_H`, which is not degreewise free: on
`doily/Δ/G` it forces `t_3 = -1`. `verify.py` reports the recurrence on `C_H` and never
gates on it, and goes negative on 12 of the 32 rows (minimum −36). This is the price of
the `Z/2` summands, and it is why `L` rather than `C_H` is the object to compute with.

## Files

- `blocks.py` — orbit partition, liveness by coefficient propagation, coefficients, the
  four blocks, the three relations, the invariant half, and the mod-2 complexes.
- `run.py` — the driver and its gates.
- `verify.py` — artifact-level checks: the vanishing of `C`, rank symmetry, and universal
  coefficients on the two free complexes.
- `test_blocks.py` — 32 controls on hand-checkable complexes, including a regression test
  for the column-ordering bug found while building this round.
- `output/blocks.json` — the grid, digest
  `d5e264563bc04eb5af660421fce0fd4cb25dcd88a635bf81285cd5575ea49ba3`, timing-free.

## Honest limits

- Liveness is decided by coefficient propagation, which is exact, but the whole-group
  witness was only affordable for `|H| ≤ 4096` (26 of 32 rows).
- `H_*(C_H)` itself was never computed integrally. Ranks come from `L` by theorem, and
  the mod-2 Betti numbers from `C_H ⊗ F_2` directly; the integral torsion of `C_H` is
  not claimed.
- Boards `W(3,4)`, `H(3,9)` and `q ≥ 8` are untouched, as before.
- The `Z/12`, `Z/18`, `Z/9` torsion above is an observation on one grid, not a rule
  predicting which board produces which torsion prime.
