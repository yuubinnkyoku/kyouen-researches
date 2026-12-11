# Round 89 — the integral homology of the coinvariant complex, at last

Round 88 split `C_H = C (x)_{ZH} Z` into live summands (`Z` each) and dead summands
(`Z/2` each), proved the dead summands form a subcomplex `D` and that `L = C_H / D` is a
free quotient, and deduced from `D (x) Z[1/2] = 0` that

    rank H_k(C_H) = rank H_k(L)      and      odd part of H_*(C_H) = odd part of H_*(L).

It then computed `H_*(L)` and `H_*(C_H (x) F_2)`, and left `H_*(C_H)` itself unclaimed:
`C_H` is not degreewise free, so the universal coefficient recurrence does not apply to
it and the deduction could not be tested. This round computes `H_*(C_H)` integrally.
The deduction is correct, and it is now a measurement on 30 of the 32 rows rather than an
implication.

Run `uv run --locked python run.py` (about 140 s), then
`uv run --locked python verify.py --check` for the artifact-level checks and
`uv run --locked python -m unittest test_integral` for the 27 controls and
`uv run --locked python -m unittest test_property` for the sweeps.

## The modulus is the whole problem

`C_H,k = Z^(l_k) (+) (Z/2)^(d_k)`. The model that works keeps the free module on *all*
the orbits and puts the relations on the dead ones only:

    C_H,k = Z^(n_k) / K_k,     K_k = 0^(l_k) (+) 2 Z^(d_k),     n_k = l_k + d_k.

Two models look equivalent and are not.

- `diag(1,...,1,2,...,2)` quotients out the live summands as well and leaves `(Z/2)^(d_k)`;
  every differential then fails to be well defined. It is `0` in the live slots, not `1`.
- With the right modulus a cycle is an `f` with `d_k f` in `K_(k-1)`, which says **both**
  that the live coordinates of `d_k f` vanish **and** that its dead coordinates are even.
  Keeping only the evenness was this round's own bug: it turns `Z --3--> Z` into a complex
  with a spurious `H_2 = Z`, and `test_chain_map_gate_fires` is the regression fixture.

Then `H_k = A / (K_k + im d_(k+1))` with

    A = { f : the live block of d_k kills f, and the dead block sends f to an even vector },

and that is a kernel *and* a congruence, in that order. `A` has rank `n_k - rank(live
block)`. Inside the kernel of the live block the congruence is the preimage of `2Z^D` under
`B_k`, and a basis falls out of the Smith form `U B_k V = S` for free: the condition is
`S (V^-1 f)` even, so the `i`-th basis vector is `V e_i` when `S_ii` is even and `2 V e_i`
when it is odd. That removes the need for a hyperhomology resolution, which is where this
round started.

## Results

32 rows (4 boards × 2 sides × `{G, Sylow2, Sylow3, Sylow5}`), 664 dead orbits.

| check | result |
|---|---|
| block relations and `C = 0` | 32 / 32 rows |
| free ranks equal `H_*(L)` | 20 / 20 computed rows |
| odd-primary parts equal `H_*(L)` | 20 / 20 computed rows, 14 of them with a dead orbit |
| mod-2 Betti numbers equal round 88's independent build | 32 / 32 rows |
| trivial subgroup reproduces round 84 on the full doily complex | 2 / 2 sides |
| basis-order invariance (reverse inside each block) | 18 / 18 rows within budget |

20 rows are computed exactly, 10 by the dead-free identity `C_H = L`, and 2 are above the
cell budget (`H(3,4)/Δ/Sylow2` with 1033 cells and `H(3,4)/M/Sylow2` with 725). The
identity is exact, not an approximation, and `verify.py` refuses it on any row that has a
dead orbit.

The two comparisons in the table are counted over the *computed* rows only, and that
matters. On an identity row the vector being tested is round 88's own `H_*(L)`, so
comparing it with `H_*(L)` is a tautology; the driver marks those rows
`gates_meaningful: false` and the artifact reports `odd_parts_agree_computed = 20` next to
`odd_parts_agree_by_identity = 10` rather than a single `30 / 30` that hides the split.

## Three complexes, three different groups

`H_*(C_H)` is the third member of a family whose other two rounds 85 and 88 already had.
The free ranks never differ. The odd part never differs from `L`. Nothing else is stable:

| board / side / `H` | `H_*(L)` | `H_*(C_H)` | `H_*(C^H)` |
|---|---|---|---|
| `doily/Δ/G` | `Z` | `Z (+) Z/2` in degree 2 | `Z` |
| `doily/Δ/Sylow2` | `Z` | `Z (+) (Z/2)^4` in degree 2 | `Z (+) Z/2 (+) Z/4` in degree 0 |
| `W(3,3)/Δ/G` | `Z (+) Z/12` | `Z (+) Z/6` | `Z (+) Z/3` |
| `H(3,4)/Δ/G` | `Z (+) Z/18` | `Z (+) (Z/2)^4 (+) Z/18`, degrees 2/4/6 | `Z (+) Z/30` |
| `H(3,4)/M/G` | `Z (+) Z/9` | `Z (+) Z/9 (+) (Z/2)^2` | `Z (+) Z/6` |
| `GQ(2,4)/M/Sylow2` | `Z (+) Z/2 (+) Z/2` | `Z (+) (Z/2)^5` over degrees 2, 3, 5 | `Z (+) Z/2 (+) Z/8` in degree 0 |

`W(3,3)/Δ/G` is the cleanest line in the round: the same odd `Z/3` appears in all three,
and the 2-primary part runs `Z/4`, `Z/2`, `0`. That is the theorem in one row — odd part
invariant, 2-part free to move — and it is also the sharpest warning that a mod-2
computation cannot see the odd class and an integral computation of one half cannot see
the other half's 2-part.

On 11 of the 30 known rows `H_*(C_H)` differs from both other groups. On 19 it equals
`H_*(L)` and on 5 it equals `H_*(C^H)`; the latter five are also in the former, so the
three-way split is `19` / `0` / `11`.

## A correction to round 88

Round 88's README says `W(3,3)/M` under Sylow 3 is dead-free "with `7 × Z/3` on the
coinvariant side against `Z/9 ⊕ 7 × Z/3` on the invariant side". Both sides carry
`Z/9 ⊕ 7 × Z/3`. The coinvariant side has it in degrees 2, 4, 5 and the invariant side in
degrees 0, 1, 2, 3. That row is the *only* one in the grid where the two halves have the
same total torsion but different placement, so the sentence named the least typical
example for the point it was making. Round 88's doily example (`doily/M/Sylow3`: `L`
torsion-free, `C^H` with a `Z/3`) is correct and is the better illustration.

## Where the universal coefficient formula stops, quantified

On the free complexes `L` and `C^H` the formula
`dim H_k(;F_2) = rank + t_k + t_(k-1)` holds on every row (round 88). On `C_H` it fails
on 11 rows, with a defect as large as 11. Round 88 recorded a related failure as a negative
recursively-defined `t_k` (minimum −36); the two statistics are not comparable, but this is
the right formula for the thing round 88 was trying to express. The signed defect
is stored per row as `uct_defect` and never gated.

## What the grid does not test

Every torsion prime of the 94 homology vectors stored in the artifact — the 90 that belong
to the 30 known rows plus the two skipped rows' `L` and `C^H` — divides the order of the
group acting. That is an observation over 32 rows, not a theorem, and it has no mechanism in this
round. It also means the localisation statement `H_*(C_H) (x) Z[1/|H|] ≅ H_*(C^H) (x) Z[1/|H|]`
still has no content here: no Sylow-2 row (6 known) shows odd torsion on either side, and no
Sylow-3 row (8) shows 2- or 5-torsion on either side. Round 88 called the localisation
untestable because every group order in the grid is divisible by 2, 3 and 5; the sharper
statement is that the Sylow rows do make it applicable and the torsion is still monochromatic.

## Files

- `integral.py` — exact integer Smith form with both transforms, kernel bases, integer
  solves, and `H_*(C_H)` from the block data by the modulus above. Every Smith form
  recomputes `U M V`, every solve recomputes `G X`, so a bookkeeping slip raises.
- `run.py` — the driver, its gates and the cell budget.
- `verify.py` — artifact-level checks that recompute the comparisons from the stored
  vectors instead of trusting a boolean the driver wrote.
- `test_property.py` — the three random sweeps with fixed seeds: 300 Smith forms against
  invariant factors computed from gcds of minors, 200 kernel bases checked for annihilation
  and saturation, 200 integer solves recovered from a known solution.
- `test_integral.py` — 27 controls on hand-checkable complexes, including four genuine
  `Z/2` summands, a mixed odd/2-torsion complex, the wrong-modulus regression, and a
  comparison of the sparse and dense mod-2 routes.
- `output/integral.json` — the grid, digest
  `2afa262380c7858a3e497b1b3b6049a405402b8360a22bc5a31cb676024c8c0a`, timing-free.

## Honest limits

- 2 of 32 rows are above the cell budget and are recorded as skipped, not estimated.
- The 2-primary *exponents* rest on the engine alone. Free ranks and mod-2 dimensions do
  not pin them, and no second exact algorithm for them was written this round. The engine
  is supported by 27 fixtures, by the sweeps in `test_property.py`, and by an independent
  reviewer's separate implementation, which agreed on 18 of the 20 computed rows (the two
  `W(3,3)/Sylow2` rows were too large for it) and on 150 random complexes — but that is
  testing, not a proof. The round 84 calibration does not help here: its row is dead-free
  by construction, so `congruence_basis` is never reached on it.
- Basis-order invariance was checked on 18 of the 20 computed rows (those within the
  permutation budget); the two largest were not re-run in a permuted basis.
- Boards `W(3,4)`, `H(3,9)` and `q ≥ 8` remain untouched.
