# Round 92: the connecting map, and the defect that stopped it

## What was attempted

Round 91 read `C_H` as `Cone(B)` for a degree-`(-1)` chain map `B: L -> D[-1]`, so that

    0 -> D[-1] -> C_H -> L -> 0

is a short exact sequence of complexes. The snake lemma then gives, for every degree,

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0,

with `delta_k: H_k(L) -> H_(k-1)(D)` the connecting map. This round set out to compute
`delta` exactly and to test the four consequences:

| consequence | statement |
| --- | --- |
| rank | `rank H_k(C_H) = rank H_k(L)` |
| order | `abs(Tor H_k(C_H)) = 2^dim coker(delta_(k+1)) * abs(Tor ker(delta_k))` |
| odd part | the odd part of `Tor H_k(C_H)` equals that of `H_k(L)` |
| bound | `exponent_2(H_k(C_H)) <= 1 + exponent_2(H_k(L))` |

The odd-part identity and the bound are the reason this is worth doing: `D` is a complex of
elementary abelian 2-groups, so `delta` lands in an `F_2`-vector space, `coker(delta)` is
elementary abelian, and **no odd prime and no 2-exponent above one more than `L`'s can be
created by the extension**. That is a mechanism for where torsion can sit, as opposed to
round 90's unmechanised count of 39 of 58 degrees.

## What happened

The computation ran and reported good agreement: `H_*(L)` reproduced round 89's stored
`live_homology` on 76 of 76 degrees, rank on 76 of 76, odd part on 76 of 76, torsion order
on 75 of 76. One row disagreed: `GQ(2,4)/delta/Sylow2` at degree 3, predicted `Z/2`, actual
none.

Chasing that single mismatch found an arithmetic impossibility inside the *engine*: for that
row `dead_counts = [0, 5, 17, 22, 20, 4]`, and the computed ranks of the dead differentials
were `rank E_3 = 12`, `rank E_4 = 12`. Since `E_3 E_4 = 0` (checked directly, and mod 2), and
`E_4` has rank 12 inside a 22-dimensional space, necessarily `rank E_3 <= 10`. The mod-2 rank
of `E_3`, computed with round 91's independent bit-based elimination, is exactly 10. The
correct dimension formula then reads `22 - 10 - 12 = 0`, so `H_3(D) = 0`, `coker(delta_4) = 0`,
and the prediction becomes 1 — the actual value. **The theorem was never in question; the
transform-tracked Smith form written this round is wrong.**

## Status of the numbers

Withdrawn. The 76-degree agreement was produced by the same defective Smith form, so it is
not independent evidence for anything. `output/connecting.json` is kept as the record of what
the run printed, and nothing in it should be quoted.

`smith_full` in `bridge.py` reports the rank of a `17 x 22` 0/1 matrix as 12 instead of 10.
The random gates in `test_bridge.py` used matrices of at most `5 x 5` and 40 trials, which was
too weak. The failing matrix is saved as `output/snf_rank_fixture.json` and enters the suite as
an `expectedFailure`, so repairing the algorithm turns it into an unexpected success and forces
this note to be updated.

## What survives

- The two consequences are proofs, not computations: `delta` lands in an elementary abelian
  2-group, hence odd torsion of `H_k(C_H)` is that of `ker(delta_k)`, and its 2-exponent is at
  most one above `L`'s. `K2130`'s sequence is unaffected.
- The detection method: `rank d_k + rank d_(k+1) <= dim C_k` is a cheap, exact invariant of any
  claimed chain complex, and it is what exposed the defect. It belongs in the gate set of every
  round that computes homology.
- The regression fixture.

## Next step

Replace `smith_full` with an algorithm whose rank is gated by mod-`p` ranks at several primes
on matrices up to the sizes used here, then re-run this driver unchanged. The prediction code
needs no change.
