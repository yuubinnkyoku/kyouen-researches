# w3q-invariant-complex-20261216

Round 105.  Round 104 published a claim that the two tables stored side by side in
`blocks.json` could not both be homology of one complex, and that the published
invariant value `Z/6` on `H(3,4)/M/G` "matched none" of its three candidate
differentials.  That claim is wrong.  The error is a row scaling in round 104's own
probe, the published table is reproduced exactly, and round 104's own determinants are
reproduced to the digit from the corrected matrix.

## The error, exactly

`probe.py:86-105` computes

```
Ah[i][j] = sum_{c in orbit j} coeff_j(c) * sum_{f in bd(c), f in orbit i}
           face_sign(f) * coeff_i(f)
```

The inner sum runs over the whole **target** orbit.  But `d(x_O)` is invariant, so on a
target orbit `W` it is a multiple of the invariant chain `x_W`, and that multiple is the
coefficient at **one** cell of `W` -- stated in words in `blocks.py:312-315` and
`invariant.py:227-236`.  Every invariant-chain coefficient is `+-1`, so the weighted sum
over the orbit multiplies the entry by `|W|`:

```
Ah_wrong = diag(|orbit i|) . Ah_right
```

`test_inv.py` checks this entry by entry, every degree, on `doily`/`Sylow2`.  Because it
is a row scaling by nonzero integers, it preserves kernels, hence Betti numbers -- which
is why round 88's rank-only gate could never see it.

## Round 104's own numbers, reproduced

| quantity | round 104 artifact | correct value |
| --- | --- | --- |
| `H(3,4)/M`, `det Ah` | `-223948800` | `2880 * 12960 * (-6)`, `det d^H = -6` |
| `H(3,4)/M`, `snf_ah5` | `[8640, 25920]` | Smith form of the scaled matrix |
| `H(3,4)/delta`, `det Ah` | `-5804752896000` | `2880 * 12960 * 5184 * (-30)` |

The target-orbit sizes in degree 4 are `[2880, 12960]` (`M`) and
`[2880, 12960, 5184]` (`delta`).  The corrected differentials are

```
M     d^H_5 = [[-3, -3], [0, 2]]                 det -6   -> H_4 = Z/6
delta d^H_5 = [[-3, -3, 0], [0, 2, -2], [0, 0, 5]] det -30 -> H_4 = Z/30
```

`Z/6` and `Z/30` are the published invariant values, in
`w3q-transfer-lattice-20261211/output/transfer.json`.

## The invariant complex

`C^H_k` has one basis vector `x_O` per **live** orbit, and `d_k[i][j]` is the
coefficient of `d x_O_j` at the reference cell of `W_i`.

A dead orbit contributes nothing, and the reason is a direct sum: the action preserves
the summand `Z.O`, so `C_k^H = (+)_O (Z.O)^H`; a dead orbit has a stabiliser element
acting with odd sign, forcing `x_c = -x_c`, so `(Z.O)^H = 0` and no sum over several
orbits can help.  Deadness is not a size effect -- `test_inv.py` builds a `C_2` action on
the triangle whose edge `(0,1)` is fixed setwise, one cell long, and dead, and checks by
brute force that `dim C^H_1 = 1` equals the number of live orbits while
`dim C^H_2 = 0`.

## What the agreement is and is not

The published table was produced by this same reading (`invariant.py:303`), so
agreement is **not** independent evidence for the reading.  The reading is justified by
the algebra above and by the brute-force fixed-lattice dimensions; agreement shows that
this implementation reproduces the published numbers, and the exact reproduction of
round 104's determinants is what pins the diagnosis.

## Sweep

`RANK_LIMIT=64`, four boards, all subgroups:

| | rows |
| --- | --- |
| attempted | 32 |
| computed and matching the stored table | 18 |
| skipped, max rank above the limit | 14 |
| mismatches | 0 |
| `d^2 != 0` failures | 0 |
| rows where `d^2 = 0` has content | 12 |

Per-row `d2_nonvacuous_degrees` records the degrees whose neighbours are all nonempty.
`d^2 = 0` is vacuous on `H(3,4)` -- no such degree exists there -- and has content on
`W(3,3)/M/G` at `[3,4,5]` and on every `GQ(2,4)` row at `[1,2,3,4]`.  `express_modes`
records whether the `im <= ker` check ran with a real kernel basis (`lattice`),
against an identity basis, or not at all.

The 14 skipped rows are recorded with their sizes rather than dropped: Smith forms over
192 to 6844 orbits are outside this round's budget.

## What this settles, and what it does not

Settled: `H(3,4)/M/G` degree 4 is `Z/6` on the invariants and `Z/9` on the coinvariants,
and both published tables are right.  They differ at `p = 3`, which divides
`|G| = 51840`, and that is exactly the range where `K2420`'s localisation theorem
(`C^H (x) Z[1/q] ~= C_H (x) Z[1/q]` for `q` not dividing `|H|`) says nothing.  Round 99's
withdrawal of its defect report was right, and now has a reason with content instead of a
name.

Not settled: the odd-primary relation at primes dividing `|H|`.  The rows here satisfy
`exp(tor H_k(C_H)) | |H|` (`9 | 51840`, `18 | 51840`, `30 | 51840`) while failing the
hypothesis of round 103's conditional theorem, since `H_*(C^H)` has torsion.  That the
conclusion holds anyway is an observation on 18 rows, not a theorem.

Also corrected here: round 104's `det/Aq = -1` is meaningless, but not because that
reading fails `d^2 = 0` -- it does fail in two rows, and on `H(3,4)/M` it passes.  `Aq`
is meaningless because it is not the coinvariant differential at all; the coinvariant
complex is the `A/B/C/E` block model, with `Z/2` summands on dead orbits.

## Files

- `inv.py` -- the corrected invariant differential, the reading controls, and the sweep.
- `test_inv.py` -- 16 controls: the exact row-scaling identities, the trivial-subgroup
  reproduction of the plain boundary, the triangle witness, the doily published rows
  (which carry `Z/2 (+) Z/4`, `Z/3`, `Z/5`, so the gate has content), and the degenerate
  shapes in `express`.
- `output/invariant.json` -- the sweep.
- `run.log` -- the run.
