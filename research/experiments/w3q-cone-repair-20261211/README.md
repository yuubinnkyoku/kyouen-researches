# Round 93 — the cone sequence repaired, and where a `Z/4` can live

Round 92 computed the connecting map of round 91's cone sequence, disagreed with round 89 on
one degree, looked for the reason, blamed its own Smith form, and withdrew every number. The
Smith form was not the problem. This round finds what was, fixes it, and runs the sequence
over every row that has dead orbits.

## What round 92 got wrong about itself

Its saved fixture is decisive, and three computations agree about it:

| statement about the `17 x 22` block it saved | value |
| --- | --- |
| `U A V = S` for its own transforms | holds exactly, entry for entry |
| rank over `Q`, by plain fraction elimination | 12 |
| rank over `F_2` | 10 |

Round 92 saw 12 where it expected 10 and concluded its Smith form miscomputed rank. But 12
*is* the integer rank of the matrix it handed over. The two numbers are allowed to differ, and
the reason they do is the whole point:

> the block record stores the **dead** rows of the differential as residues modulo 2, because
> a dead target coordinate is only defined modulo 2 (round 88's model, restated in round 89's
> `chain_matrices` docstring). A residue block is not an integer matrix, and an integer kernel
> of it is the kernel of nothing.

For that block the integer kernel has dimension 10 and the `F_2` kernel has dimension 12.
Round 92's `dead_homology_basis` called `kernel_basis` — integer arithmetic — on exactly that
block, so the quotient basis of `H_3(D)` came out too small by two and every `delta` built on
it inherited the error. The single mismatch that started the retraction was real; the
diagnosis was not.

## What this round keeps apart

`certify.py` splits the two arithmetics and never lets them meet:

| | used for | verified by |
| --- | --- | --- |
| integer algebra | `A` blocks only — live-to-live, honest entries | `A V = Uinv S` exact, the two inverses, divisibility of `S` |
| `F_2` algebra | every `B`, `C`, `E` entry | bitsets throughout, no conversion to integers anywhere |

Every integer routine raises rather than returning a number when its certificate fails.
`invariant_factors_by_minors` — gcds of minors, which shares no code with the Smith form — is
the oracle for the controls, and it agrees on every trial.

## Two connecting maps, not one

This is the part that cost eight degrees, and it is mathematics rather than bookkeeping.

`delta_k: H_k(L) -> H_(k-1)(D)` is a map of abelian groups. `H_k(L)` is a lattice with
torsion, and `delta_k` needs an integral cycle. But the mod-2 connecting map `delta-bar_k`
lives on `H_k(L; F_2)`, which is **bigger**: besides the reductions of integral cycles it
contains the `Tor` classes coming from the 2-torsion of `H_(k-1)(L)`. Those are not reductions
of anything integral, so a matrix built on an integral cycle basis computes a strictly smaller
image.

    dim H_k(L; F_2) = rank_k + (# even summands of H_k) + (# even summands of H_(k-1))

The third term is the one round 92 dropped, and it is the same term in both places: it is
missing from the dimension count *and* it is what makes the two connecting maps differ. With
the integral map, the long exact sequence's dimension count disagreed with a direct computation
on exactly eight degrees — the ones where the degree below carries 2-torsion. With the mod-2
map it agrees on all 108.

`cone2.py` therefore carries both matrices. The integral one feeds the torsion-order formula,
which is a statement about abelian groups. The mod-2 one feeds every dimension count. On four
degrees the two ranks differ, and that difference is the phenomenon rather than an error:

| row | degree | rank `delta` (integral) | rank `delta-bar` (mod 2) |
| --- | --- | --- | --- |
| `GQ(2,4)/M/Sylow2` | 4 | 1 | 2 |
| `W(3,3)/M/Sylow2` | 4 | 1 | 3 |
| `W(3,3)/delta/Sylow2` | 4 | 1 | 3 |
| `H(3,4)/delta/Sylow2` | 5 | 3 | 4 |

## What the sequence forces

With `D` a complex of elementary abelian 2-groups — every chain module of it, because a dead
orbit is one whose stabiliser contains an odd permutation — the sequence

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

gives four consequences, tested on every degree where round 89 has an integral answer:

| | statement | result |
| --- | --- | --- |
| P1 rank | `rank H_k(C_H) = rank H_k(L)` | 90 / 90 |
| P2 order | `abs(Tor H_k(C_H)) = 2^dim coker(delta_(k+1)) * abs(Tor ker(delta_k))` | 90 / 90 |
| P3 odd part | the odd part of `Tor H_k(C_H)` is that of `H_k(L)` | 90 / 90 |
| P4 exponent | `exponent_2 H_k(C_H) <= 1 + exponent_2 H_k(L)` | 90 / 90 |

`P2` needs `abs(Tor ker(delta_k))`, and that is not `abs(Tor H_k(L))`: the kernel of a map onto
an elementary abelian group can lose 2-torsion. Since `ker(delta_k)` has index `2^d` in
`H_k(L)`, where `d` is the dimension of the image of the torsion of `H_k(L)`, the loss is
exactly `2^d`.

Two further consequences are new here and sharper than P4.

**P5 — no 4-torsion without 2-torsion in the kernel.** If `H_k(L)` has no 2-torsion then
`H_k(C_H)` has none either.

**P6 — splitting.** If `H_k(L)` has no 2-torsion then
`H_k(C_H) = coker(delta_(k+1)) (+) ker(delta_k)` exactly.

Both are proofs. Under the hypothesis `ker(delta_k)` is free modulo odd torsion, and
`Ext^1(Z, F_2) = Ext^1(Z/n, F_2) = 0` for odd `n`, so the extension splits. P6 turns P4's
"the exponent can rise by one" into "the exponent can rise only where `H_k(L)` already has
2-torsion", which is a statement about which degrees can see a `Z/4` at all — and that is what
round 91 could only observe.

## Results

32 rows (4 boards x 2 sides x `{G, Sylow2, Sylow3, Sylow5}`). Sixteen have no dead orbits, so
`D = 0` and round 91's split theorem settles them without computing anything. The other sixteen
are computed here — all of them, including the two `H(3,4)` Sylow-2 rows that round 89 had to
skip for size and that round 92 missed as well. 108 degrees.

| gate | result |
| --- | --- |
| `H_*(L)` against round 89's stored invariants | 108 / 108 |
| `dim H_*(D; F_2)` against round 91's stored values | 108 / 108 |
| `dim H_*(C_H; F_2)` against round 88's stored values | 108 / 108 |
| the four block relations of `d^2 = 0`, modulo 2 | 0 violations |
| `rank d_k + rank d_(k+1) <= dim C_k` | holds throughout |

The third gate is the one that matters most: it compares a dimension count built from the
sequence against an independent computation of the whole mod-2 complex, and it is what caught
the missing `Tor` term.

### The census: where a `Z/4` can live

Two degrees out of 108 carry an element of order 4:

| row | degree | `Tor H_k(C_H)` | `Tor H_k(L)` |
| --- | --- | --- | --- |
| `W(3,3)/M/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` |
| `W(3,3)/delta/Sylow2` | 3 | `[2, 4, 4]` | `[2, 2, 2]` |

Both are `W(3,3)` under a Sylow 2-subgroup, in the middle degree, and both sit exactly where
`H_3(L)` already carries three `Z/2` summands. That is consistent with P6 and with round 91's
observation that these `Z/4`s are "created by the extension": the extension of an elementary
abelian 2-group by an elementary abelian 2-group *can* be `Z/4`, and P6 says it cannot happen
anywhere else. On the other eighty degrees `H_k(L)` is 2-torsion-free, P6 forbids 4-torsion, and
none appears.

### New numbers

The two `H(3,4)` Sylow-2 rows had no integral computation before this round: round 89 skipped
them ("too large"), and their full coinvariant lattice is out of reach of an exact Smith form in
this environment. The cone sequence does not need it. It needs `H_*(L)` — the live lattice,
whose widest degree is 282 and 192 — together with the mod-2 bridge, so the prediction is
available where the direct computation is not. Those 18 degrees are the first integral answer
for those rows; they are predictions from the sequence, gated by the mod-2 and dead-block
checks, not independent computations.

| degree | `H(3,4)/M/Sylow2` rank, order, `Tor H_k(L)` | `H(3,4)/delta/Sylow2` rank, order, `Tor H_k(L)` |
| --- | --- | --- |
| 0 | 1, 1, — | 1, 1, — |
| 1 | 0, 1, — | 0, 1, — |
| 2 | 0, 4, — | 0, 4, — |
| 3 | 11, 16, `[2]*8` | 0, 2, `[2]*7 + [4]` |
| 4 | 0, 1, — | 1, 131072, `[2]*4` |
| 5 | 0, 1, `[2]*3` | 1, 1, `[2]*3` |
| 6 | 0, 16, — | 0, 1024, — |
| 7 | 0, 1, — | 0, 1, — |
| 8 | 0, 1, — | 0, 1, — |

The orders follow `2^dim coker(delta_(k+1)) * abs(Tor ker(delta_k))`; degree 4 of the `delta`
side is the extreme case, where `H_4(D)` is fifty-one dimensional and the map out of it has
small rank, so the cokernel contributes seventeen powers of two. That number is the least
supported in this artifact: it is a prediction with no second computation behind it.

## Limits

- The gate on the two new rows is one-sided: `H_*(L)`, `H_*(D)` and `dim H_*(C_H; F_2)` are
  checked against other engines, but the integral answer itself has no second computation.
- P6 is proved for the hypotheses stated; where `H_k(L)` does have 2-torsion it says nothing
  about whether the extension happens to split, and `W(3,3)/Sylow2` shows it does not.
- `H(3,4)`'s Sylow-5 rows are dead-free, so nothing is owed there, and they are not computed.
- The verifier recomputes everything it checks, but the model it recomputes on — round 88's
  block record — is taken as given. If the blocks misrepresented the differential, all rounds
  from 88 on would share the error; what can be checked is that the four block relations hold,
  that the mod-2 Betti numbers agree with round 88's from-scratch computation, and that the
  integral answers agree with round 89's independent modulus model.

## Reproducing

    uv run --locked python -m unittest test_cone2 test_certify      # 32 controls
    uv run --locked python run.py                                   # 144 s, writes output/repair.json
    uv run --locked python verify.py                                # recomputes everything

Digest of the artifact, over everything but the digest and the elapsed time:
`63aa50e09b6202129d6e2d974875bdff997c1b226916421a8695c91bdf84e489`.

## Files

    certify.py      exact integer algebra with certificates, F_2 algebra as bitsets
    cone2.py        the repaired cone sequence: L honestly, D over F_2, both connecting maps
    run.py          the driver: 16 dead-orbit rows, gates first, then the consequences
    verify.py       recomputes every published number, the identity, and the digest
    test_certify.py 15 controls: minors oracle, Leibniz determinant, the residue fixture
    test_cone2.py   17 controls: hand-computed cones, the transposition probe, the Tor class
