# w3q-three-complexes-20261216

Round 104.  Round 99 raised a defect against two published torsion tables, then withdrew
it on the ground that one table is invariants and the other coinvariants.  The
withdrawal was right, but the reason given was not the reason.  There are **three**
complexes in play, not two, and the file that stores them puts two of them in
adjacent fields with almost the same name and gates only their ranks.

| object | meaning | differential at degree `k` |
| --- | --- | --- |
| `C^H` | invariants, `(Z^cells)^H` | boundary of the invariant chain (orbit sum) |
| `C_H` | coinvariants, modulus model `Z^live (+) (Z/2)^dead` | blocks `A`, `B`, `E` |
| `L` | the quotient `C_H / D` | boundary of the **representative** cell |

`blocks.json` calls the second `invariant_homology` and the third `live_homology`, and
`run.py` compares `live_betas == invariant_betas` -- ranks only.

## What is proved

**Theorem.**  Let `C = 0`, so the coinvariant differential is block upper triangular,

```
d_k = [[A_k, 0], [B_k, E_k]].
```

Then `D = (Z^live, E)` is a subcomplex, `L = (Z^live, A)` is the quotient complex, and

```
0 -> D -> C_H -> L -> 0
```

is a short exact sequence of complexes.  Every `D_k` is a sum of `Z/2`, so
`D (x) Z_(p) = 0` for every odd prime `p`.  Hence for odd `p`

```
H_k(C_H) (x) Z_(p)  ~=  H_k(L) (x) Z_(p).
```

Two lines: localise the short exact sequence at an odd prime and `D` dies.  Combined
with round 101 (`C_H (x) Z[1/q] ~= C^H (x) Z[1/q]` for `q` not dividing `|H|`, K2420),
the odd-primary parts of `H_*(C_H)`, `H_*(L)` and `H_*(C^H)` all agree away from the
primes of `|H|`.

This is the type-level form of K2118, which recorded rank equality and the statement
that the torsion difference is 2-primary.  `K2118` could not decide round 99's
question because rank equality does not see a torsion type; the exact sequence does.

## `L` is not `C^H`

The two have the same `Z`-rank in every degree -- that is exactly round 88's rank
symmetry, and it is automatic from the exact sequence, since a map into or out of a
torsion group cannot change a rank.  It does not make them the same complex, and the
stored tables say so:

| row | degree | `H_k(C_H)` | `H_k(L)` | stored `C^H` |
| --- | --- | --- | --- | --- |
| `H(3,4)/M/G` | 4 | `Z/9` | `Z/9` | `Z/6` |
| `H(3,4)/delta/G` | 4 | `Z/2 (+) Z/18` | `Z/18` | `Z/30` |

`Z/9` and `Z/6` cannot both be the homology of one complex, so the third column is a
different object.  The degrees below are empty on both sides, so no other reading is
available: on both rows the only nonzero differential is `d_5`.

The same is visible on the matrices.  `H(3,4)/M/G` has
`live_counts [1,0,0,0,2,2,0,0,0]`, so `d_5` is `2 x 2` and its determinant *is* the
order of `H_4`.  Three legitimate complexes, three determinants, all with `d^2 = 0`:

```
A_5  = [[-3, -1], [0, 3]]              det -9          SNF [1, 9]
Aq_5 = [[-1, -1], [0, 1]]              det -1
Ah_5 = [[-8640, -8640], [0, 25920]]    det -223948800  SNF [8640, 25920]
```

`Aq` is the naive coinvariant quotient `[gc] = [c]` with no sign, which the signed
action forbids; it is here only as a control.  `Ah` is the orbit-summed invariant
differential.  `A` is what round 89 stores as `live_homology`.

## The `Z/9`

`H_4(C_H)` and `H_4(L)` both contain `Z/9`, and `L`'s chain groups are **free** -- no
modulus, no `Z/2`.  So the `Z/9` is not an artefact of the `2 Z` modulus model, and it
is not inherited from `C^H`: the stored invariant table has only `Z/3` at the prime 3 on
both `H(3,4)` rows (`Z/6`, `Z/30`).  The `Z/9` is therefore created by the coinvariant
quotient and is invisible to invariant theory, which is why rounds 85, 97 and 101 could
compute it but not explain it: a character, a Molien series or a fixed-point count
cannot see it.

The three tables differ only at primes of `|H|` (`|G| = 51840 = 2^7 * 3^4 * 5`), and 3
and 5 are both in `|G|`, so the difference is legal.  Nothing here is a contradiction.

## Measurements

`H(3,4)`, subgroup `G`, recomputed with the modulus engine:

| side | `H_0` | `H_1` | `H_2` | `H_3` | `H_4` | `H_5` | `H_6` | `H_7`,`H_8` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `M` `C_H` | `Z` | 0 | `Z/2` | 0 | `Z/9` | 0 | `Z/2` | 0 |
| `M` `L` | `Z` | 0 | 0 | 0 | `Z/9` | 0 | 0 | 0 |
| `delta` `C_H` | `Z` | 0 | `Z/2` | 0 | `Z/2 (+) Z/18` | 0 | `(Z/2)^2` | 0 |
| `delta` `L` | `Z` | 0 | 0 | 0 | `Z/18` | 0 | 0 | 0 |

Every difference is 2-primary, and the odd parts agree in degree, order and type --
which is the theorem, on the one board where both a modulus engine and a free engine are
affordable.  `H_4(C_H)` on `delta` reproduces round 93/97's `[2, 18]` (K2142) and
`H_4(C_H)` on `M` reproduces `[9]`; the stored `live` values `Z/9` and `Z/18` are the
odd parts of those, as the theorem requires.

## What is not established

`Ah` disagrees with the stored invariant table, and the disagreement is not settled
here.  On `H(3,4)/M/G` degree 4 the stored value is `Z/6`, my orbit-summed matrix gives
`Z/8640 (+) Z/25920`.  `Ah^2 = 0` and `Ah` equals the plain boundary exactly for the
trivial subgroup on both boards and both sides, so it is a legitimate complex -- but a
legitimate complex is not automatically `C^H`.

The available discriminator favours the stored value and I record it against myself:
`dim H_4(C^H ; F_2)` is `1` in round 89's independent mod-2 run
(`betti_f2_invariant[4] = 1`), which matches `Z/6` (`t_4 = 1`) and contradicts
`Z/8640 (+) Z/25920` (`t_4 = 2`).  So `Ah` is very likely **not** the invariant
differential -- probably a coefficient-extraction error when the target orbit has
nontrivial stabiliser -- and the third column of the table above is *not* claimed
correct.  What is claimed is only that it differs from `Z/9`, which the stored tables
show on their own.

## Open

- Get the invariant differential right -- `Ah` is not it -- and settle `Z/6` against
  `Z/8640 (+) Z/25920` on one `2 x 2` matrix.
- The corpus's invariant torsion at even-order subgroups (`K2115`, 32 rows) rests on
  this cell and has never been gated against an independent invariant computation.
- The `Z/9` mechanism: now known to be a coinvariant phenomenon with a free chain
  complex, so the search space is the map `C_H -> L`, not invariant theory.

## Files

- `probe.py` -- builds the row, the three differentials, the determinants.
- `test_three.py` -- 7 controls, all passing (92 s; the `H(3,4)` build dominates).
- `output/three.json` -- digest `731103de39b0`, the matrices and both stored tables.
