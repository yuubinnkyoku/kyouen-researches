# The torsion *type*, degree by degree

Round 97.  Round 96 made the 2-primary **order** of `H_*(C_H)` computable on the small
complex `L`.  This round does the **type**: every invariant factor, odd parts included, in
every degree of every row -- including the two widest rows that round 89 skipped on a cell
budget and whose type was never computed.  (Round 98 audit: round 89's own output marks
exactly two rows ``skipped too large``, both ``H(3,4)`` Sylow-2; the two ``W(3,3)`` Sylow-2
rows were computed there and are part of the 90/90 gate, not new.)

## The two ideas

**Locality.**  `H_k = ker d_k / im d_(k+1)`, and `ker d_k` is `d_k^-1(M_(k-1)) / M_k` with
`M` the modulus lattice `0^live (+) 2 Z^dead`.  So the type in degree `k` is a function of
`d_k`, `d_(k+1)` and the block split in degrees `k-1`, `k` -- never of the whole complex.
Round 89 diagonalised whole complexes and hit a cell budget on the two widest rows.  A
three-degree window costs one Smith form of the widest single differential: 2.8 s for the
`188 x 333` matrix at `H(3,4)/delta/Sylow2` degree 4, whose order is `2^17`.

**The split formula is false.**  Round 96's short exact sequence
`0 -> coker delta_(k+1) -> H_k(C_H) -> ker delta_k -> 0` invites
`tor_2 H_k = tor_2 ker delta_k (+) (Z/2)^(c_k)`, which is always elementary.  The witness is
`W(3,3)/M/Sylow2` degree 3: `H_3(L) = (Z/2)^3`, `delta_3` kills its 2-torsion
(`hit = 0`), `c_3 = 2`, so the formula gives `(Z/2)^5`, and the exact group is
`Z/2 (+) Z/4 (+) Z/4`.  Same order, different number of factors.  The extension does not
split, and no argument that only sees `- (x) F_2` can tell: `(Z/8) (+) Z/2` and `(Z/4)^2`
have the same number of factors *and* the same order.

## Files

| file | what |
| --- | --- |
| `pairwise.py` | the window, the per-degree Smith computation, the type helpers |
| `test_pairwise.py` | 21 controls, all hand-known; `test_dead_alone` fails on the wrong model |
| `run.py` | driver over the 16 board/side/subgroup rows; two gates |
| `output/types.json` | the result |
| `run.log` | the transcript |

The engine is round 89's `integral.homology_from`, restricted to one degree at a time.
Reusing the tested modulus engine matters: a first version of this round *lifted* the `Z/2`
summands to free ones, and `C_0 = Z/2` alone refutes that, since `Z` has a free class and
`Z/2` does not.  That control is in the suite.

One edge case in the archived engine is worked around rather than patched: when a cycle
lattice has no generators, `solve` is asked to reproduce nonzero rows from an empty product
and raises `reconstruction mismatch`.  The cycle lattice is then zero, so `H_k = 0`.  The
case never arose on round 89's fourteen rows.

## Gates

- **type**: reproduce round 89's stored `actual_torsion` and `actual_rank` wherever they
  exist (fourteen rows).
- **order**: `v_2` of the 2-part must equal round 96's `Omega_k - r_k + c_k`, which comes
  from the small complex `L` and mod-2 ranks -- a different object by a different route.

## Reproduce

```sh
python -m unittest test_pairwise
python run.py            # ~15 min, dominated by the four H(3,4) Sylow-2 rows
python run.py doily      # one board
```
