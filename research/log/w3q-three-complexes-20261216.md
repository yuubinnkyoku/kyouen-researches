# round 104 — three complexes, not two

`2026-12-16T03:22+09:00` start. Round 103 ended with a retraction, so this round took the
opposite stance: no new theorem until an existing one is audited.

## Where it started

The pending list said "`Z/9` in three `Sylow3` rows, no mechanism". Reading
`K2142` (round 97) gave the actual open sentence: the non-elementary torsion has no
identified mechanism, and the candidate is `Ext^1(coker delta, ker delta)`. Round 98
had computed a `kappa` class for exactly that, and `K2142` says it was never compared.

Reading `blocks.json` instead found something cheaper and worse. Every one of the 32
rows stores two homology tables, `invariant_homology` and `live_homology`, and
`run.py` line 194 compares only their **ranks**:

```python
symmetric = live_betas == invariant_betas
```

Their torsions differ, and they differ on the row round 99 quarrelled about.
`H(3,4)/M/G` degree 4 is `Z/9` on one side and `Z/6` on the other.

## The mistake I nearly made

I first argued that for odd-order subgroups `dead_counts` is always zero, hence
`C_H = C^H` identically, hence the two tables must agree, hence a defect. The premise
is right -- an odd-order permutation is even, so no orbit is ever dead -- but the
conclusion is wrong. For a free orbit, `C_H`'s differential is `[rc] |-> [d(rc)]`
while `C^H`'s is the orbit sum, i.e. the norm applied to it. They differ by a factor
of the orbit size. That is exactly round 101's localisation, and 3 divides
`|Sylow3| = 81`, so the 3-parts are *allowed* to differ. No defect. The withdrawal in
round 99 was correct after all.

## What survived

`C = 0` (K2138) makes the coinvariant differential block upper triangular, so
`0 -> D -> C_H -> L -> 0` is a genuine short exact sequence -- not the degreewise trap
of round 102, an honest two-term filtration. `D` is a complex of `Z/2`, so localising
at an odd prime kills it and `H_*(C_H) (x) Z_(p) = H_*(L) (x) Z_(p)`. Two lines, and it
is the type-level form of what `K2118` could only state for ranks.

Also: `rank H_k(C_H) = rank H_k(L)` is *automatic* from the exact sequence, because a
map into or out of a torsion group cannot move a rank. So round 88's "rank symmetry"
gate -- the thing that made `L` look like the invariant complex -- was testing nothing.

## The witness

`H(3,4)/M/G` has `live_counts [1,0,0,0,2,2,0,0,0]`: one nonzero differential, `d_5`, a
`2 x 2` matrix, so its determinant is the order of `H_4`. Three complexes, three
determinants, all with `d^2 = 0`:

```
A_5  = [[-3,-1],[0,3]]             det -9          SNF [1,9]
Aq_5 = [[-1,-1],[0,1]]             det -1
Ah_5 = [[-8640,-8640],[0,25920]]   det -223948800  SNF [8640,25920]
```

`Z/9` against `Z/6` is therefore not a labelling slip that can be read either way:
both sides are empty in every other degree.

The `Z/9` lands in `H_4(C_H)` **and** `H_4(L)`, and `L`'s chain groups are free -- no
modulus. So it is not a `2 Z` artefact, and the stored invariant table has only `Z/3`
at 3, so it is not inherited from `C^H`. It is invisible to invariant theory. That is
the concrete answer to "no mechanism": the search space is the map `C_H -> L`, not
characters, Molien series or fixed-point counts.

## Self-report

`Ah` is very likely wrong. It gives `Z/8640 (+) Z/25920` where the stored table gives
`Z/6`, and the discriminator I found -- round 89's independent
`betti_f2_invariant[4] = 1` -- fits `Z/6` (`t_4 = 1`) and contradicts my type
(`t_4 = 2`). `Ah^2 = 0` and `Ah` equals the plain boundary exactly for the trivial
subgroup on both boards and both sides, so it is a legitimate complex, but a legitimate
complex is not automatically `C^H`. The likely error is coefficient extraction when the
target orbit has a nontrivial stabiliser. Recorded as open; nothing in `K2464` depends
on `Ah` being right, only on `Ah` differing from `A`, plus the stored `Z/9` against
`Z/6`.

Two smaller self-inflicted costs: the first gate I wrote compared the `q`-coprime part
instead of the `q`-primary part, and a trivial-subgroup control timed out on Smith
forms over the whole complex before I cut it down to a matrix-equality check.

## Left for round 105

- Fix `Ah` and settle the `2 x 2`.
- `K2115`'s 32 invariant rows have never been gated against an independent invariant
  computation at even-order subgroups.
- The `kappa`-rank prediction (`#(Z/4) = rank kappa`) is still uncomputed, and it is
  now the natural way to get the `Z/4`/`Z/9` type from cheap data.
