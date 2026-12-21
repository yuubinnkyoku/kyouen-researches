# w3q-transfer-gauge-20261216

Round 106.  In the orbit bases the transfer between the coinvariant and the invariant
complex is **diagonal**, with entries the orbit sizes, and the two differentials differ
by exactly that diagonal gauge:

```
|O| * A[W][O] == |W| * dH[W][O]          for every live W in degree k-1, O in degree k
```

This is stronger than `K2420` (which localises at primes outside `|H|`) and it turns the
`Z/9` versus `Z/6` difference from round 104/105 into an exact, checkable statement.

## Theorem 1 (the transfer is the orbit-size divisor)

Let a finite group `H` act on a chain complex of `ZH`-lattices, `C_H = C (x)_{ZH} Z`,
`C^H` the fixed chains, `t: C_H -> C^H` the norm map `[m] -> sum_g g.m`.  For an orbit
`O` in degree `k` let `r_O` be its representative and `Stab_O` its stabiliser; the
stabiliser acts by `g.r_O = sigma_O(g) r_O` with `sigma_O` a character, and `O` is live
exactly when `sigma_O` is trivial.  Then in the bases `{[r_O] : O live}` of the free part
of `C_{H,k}` and `{x_O : O live}` of `C^H_k`,

```
t_k = diag( |Stab_O| )  on the live orbits,   t_k = 0  on the dead ones,
s_k = diag( |O| )       on the live orbits,
```

where `s: C^H -> C_H` is the section.  Then `s t = t s = |H| * identity` in every degree:
on the free part the two diagonals multiply to `|H|`, and on the modulus part `s t = 0`
while `|H| = 0` as well, because a dead orbit forces a sign-reversing element of order two
in its stabiliser and hence `2 | |H|`.

*Proof.* `t` is induced by the norm, hence `t([r_O]) = N r_O = sum_g g.r_O`.  Expand in
the cell basis: the coefficient of `c = h r_O` is `sum_{g: g r_O = c} sigma(g, r_O)`,
and for `g = h x` with `x in Stab_O` that is `sigma(h,r_O)` times `sum_x sigma(x,r_O)`.
The inner sum is `|Stab_O|` for a trivial character and `0` otherwise, so
`t([r_O]) = |Stab_O| * sum_{h} sigma(h,r_O) (h r_O) = |Stab_O| * x_O` for live `O` and
`0` for dead.  For `s`, `s(x_O) = sum_{c in O} x_O(c) [c]`, and the coinvariant relation
`g.[c] = sigma(g,c) [g c]` gives `[c] = sigma(h,r_O) [r_O]`; with `x_O(c) = sigma(h,r_O)`
the product is `1` and `s(x_O) = |O| [r_O]`.  `|Stab_O| * |O| = |H|`.  QED

This sharpens `K2114`/`K2420` ("kernel and cokernel are annihilated by `|H|`") to the
exact statement: `ker t_k` is the modulus part `(Z/2)^{#dead}` and
`coker t_k = (+)_{O live} Z/(|H|/|O|)`, degreewise.

## Corollary 2 (the exact sequence, and where round 104's D and L sit)

`t` is a chain map, so `D := ker t` is a subcomplex, `im t` is a subcomplex, and

```
0 -> D --inclusion--> C_H --t--> C^H --pi--> Q -> 0
```

is exact, with `D_k = (Z/2)^{#dead_k}` (round 88/95's modulus part, exactly) and
`Q_k = (+)_{O live} Z/(|H|/|O|)`.  Also `C_H / D ~= im t` is **a subcomplex of `C^H`**,
which is round 104's `L`; round 104 could only say `L` was a quotient of `C_H`.

Because `D = ker t` is a subcomplex, a dead source orbit maps into dead rows: round 88's
dead-to-live block `C` vanishes **identically**, and that is a proof, not a measurement.
The other cross block -- live source into dead target, a residue mod 2 -- does not vanish:
it is nonzero in 28 of the 142 nonempty degrees, so `C_H` is genuinely upper triangular
`[[A, 0], [B, E]]` and `0 -> D -> C_H -> L -> 0` does **not** split.  Round 104's block
form therefore survives with `C = 0` proved and `B != 0` measured, and
`H_n(C_H)` is not `H_n(L) (+) H_n(D)`.

## Corollary 3 (the gauge identity and its determinant form)

`t d_H = d^H t` reads, entrywise, `(|H|/|W|) A[W][O] = dH[W][O] (|H|/|O|)`, which is the
identity at the top of this file.  When the two matrices are square,

```
det dH_k = ( prod_{O in live_k} |O| / prod_{W in live_{k-1}} |W| ) * det A_k .
```

So the invariant and coinvariant torsion may differ **only** by that rational factor, and
its prime content is the prime content of the orbit sizes.

## What the identity is, and is not

It is `t d_H = d^H t` written twice over: `t` is a chain map because the norm is natural,
and the two sides differ only by which normalisation each basis uses (`[r_O]` for
coinvariants, `x_O` fixed by `x_O(r_O) = 1` for invariants).  Change the normalisation and
the same theorem reads `Ah = diag(|W|) d^H`, which is exactly round 104's matrix.  So the
basis-free content is the diagonal form of `t` and the identifications
`ker t = D`, `coker t = (+)|H|/|O|`, `L ~= im t`; the 291,440 entry checks are an
implementation cross-check of that content, not evidence for a conjecture.  Likewise the
determinant gate adds nothing beyond the entrywise identity on the same square degree --
it is a second reading, not a second fact.

## The two rows of the question, exactly

`H(3,4)/M/G`, degree 5 to degree 4 (orbit sizes above `2880, 8640`; below `2880, 12960`):

```
A  = [[-3, -1], [0, 3]]     det -9       live quotient gives H_4 = Z/9
dH = [[-3, -3], [0, 2]]     det -6       invariants   give H_4 = Z/6
prod |O| / prod |W| = (2880*8640)/(2880*12960) = 2/3, and -9 * 2/3 = -6.
```

`H(3,4)/delta/G`, same degrees (above `2880, 8640, 12960`; below `2880, 12960, 5184`):

```
A  = [[-3, -1, 0], [0, 3, -2], [0, 0, 2]]   det -18    live quotient H_4 = Z/18
dH = [[-3, -3, 0], [0, 2, -2], [0, 0, 5]]   det -30    invariants    H_4 = Z/30
prod |O| / prod |W| = 5/3, and -18 * 5/3 = -30.
```

The whole Smith-form change is in the last invariant factor: `(1,9) -> (1,6)` and
`(1,1,18) -> (1,1,30)`.  The 3 in the first row is the orbit size `8640 = 2^6*3^3*5`
entering through the factor `|O|/|W| = 8640/2880 = 3` on the entry `A[0][1] = -1`, which
becomes `-3`.  `Q_4 = Z/18 (+) Z/4` there, whose 3-part is `Z/9`: the cokernel of the
transfer carries the 3-power that `H_4` loses.

## Theorem 4 (the exponent bound is a transfer bound, and it is sharp)

For `x` in `H_n(C_H)` torsion of order `m`, `m` divides `|H| * ord(t_* x)`; hence
`exp(tor H_n(C_H))` divides `|H| * exp(tor H_n(C^H))`.  *Proof.*  `s_* t_* = |H|` on
`H_n(C_H)` because `s t = |H|` on the whole of `C_H`, so `|H| x = s_* t_*(x)`; then
`ord(t_* x) * |H| x = s_*(ord(t_* x) t_* x) = 0`.  QED

Sharp: `C_2` acting trivially on `(Z --8--> Z)` has `H_0 = Z/8` and `t_* = x2` with image
`Z/4`, so `8 = 2 * 4` and the quotient `m / m'` equals `|H|`.

## The naive rule fails, twice

`exp(tor H_n(C_H)) | |H|` is **not** a fact about lattice complexes:

| example | `|H|` | torsion | `exp | |H|`? |
| --- | --- | --- | --- |
| `C_2` trivial on `(Z --4--> Z)` | 2 | `Z/4` | no: `4` does not divide `2` |
| `C_2` on `(Z[C_2] --(2+t)--> Z[C_2])` | 2 | `Z/3` | no: `3` does not divide `2` |

The second example is the sharper one: the module is free and the action has no fixed
points, so every orbit has size `|H|`, `t = diag(|H|/|O|) = id`, and `t_*` is an
isomorphism.  The transfer then says nothing, and no exponent bound can follow from it.
On the boards the largest invariant factor is 30 against `|H| = 51840 = 2^7*3^4*5`, so an
`|H|` bound is loose there by `1728`; the one tight row is `doily/Sylow5`, where `|H| = 5`
and the exponent is exactly 5.

**Answer to round 105's open question.**  Round 103's conditional theorem assumed
`H_*(C^H)` torsion-free, which is what makes `t_*` vanish on torsion.  That hypothesis
cannot be replaced by "`C` is a complex of `ZH`-lattices": the two examples above are such
complexes, with `H = C_2`, and in both `t_*` is nonzero on the torsion, so Theorem 4 gives
only `m | |H| m'` and the `|H|` bound fails.  On the boards the same theorem is equally
uninformative -- `m' > 1` on the rows with non-elementary torsion and the bound is loose by
`1728` -- so the observed `|H|` bound is geometry, not lattice theory.

## Sweep and gates

`gauge.py`, 4 boards x 2 sides x all subgroups, 32 rows, 142 nonempty degrees:

| | |
| --- | --- |
| dense entry positions | 152,289,157 |
| positions with either side nonzero (these are checked) | 291,440 |
| of those, `|O| != |W|` | 3,013 |
| gauge failures | **0** |
| transfer / dead-column failures | **0** |
| dead-to-live block `C` failures | **0** |
| live-to-dead block `B` nonzero (reported, not a failure) | 28 degrees |
| `|Stab_O| * |O| = |H|` failures | **0** |
| determinant-ratio failures | **0** |
| degrees with no live orbit on one side (not gated, recorded) | 42 of 184 |
| rows with `H_*(C^H)` and `H_*(L)` computed | 18 |

The sparse shortcut is exact, not an approximation: both sides of the identity vanish
wherever either one does, so the union of the two supports covers every position at which
the identity could fail.  `pairs` in the artifact is the dense count and `entries` the
checked count.  The 152,289,157 dense positions are not walked: outside the union of
the two supports both sides are zero by construction, which is what makes the sparse
check exact.  A dense determinant step on the largest row would have needed a
47-million-entry matrix, which is why the scan is sparse and the determinant is capped at
`DET_LIMIT`; no square degree in this sweep exceeded the cap (`det_skipped_rows` is 0).

`test_gauge.py`, 17 controls: the entrywise identity on two boards, a perturbation that
the gate must reject, a degree where source and target orbit sizes differ (so the identity
is not a tautology), `sparse_invariant` against round 105's dense reader, the `C`-block,
the trivial subgroup (all orbit sizes 1, so the gauge collapses to `A == dH`), the
stabiliser scan over the whole group, the dead triangle edge, Bareiss determinants, the
`Z/9 -> Z/6` and `Z/18 -> Z/30` types, and both counterexamples.  17 tests, 314 s, `OK`.

An independent check of Theorem 1/Corollary 3 by `opencode` with
`deepseek-v4.1-flash-free` reproduced both on three hand-built examples (a non-free
action, differing source/target orbit sizes, and a dead edge with a zero transfer column).
`muse-ember-1.1-free` produced the free-module counterexample above, which is stronger
than the trivial-action one this round started from.  Both transcripts are in
`output/oc-deepseek.txt` and `output/oc-muse.txt`.

## What this settles, and what it does not

Settled: the invariant and coinvariant differentials are related by an explicit diagonal
gauge with entries `|O|/|W|`; consequently the transfer is diagonal, its kernel is exactly
round 104's modulus part, its cokernel is `(+)|H|/|O|`, and the `Z/9` versus `Z/6` gap is
the gauge factor `2/3` whose 3-primary content is the orbit size `8640`.

New reading of round 104's own number: its `Ah` is `diag(|W|) d^H = diag(|O|) A`, i.e. the
coinvariant differential with its columns scaled by the orbit sizes, which is why
`det Ah = 2880*8640*(-9) = -223948800` -- the value round 104 published as evidence for a
contradiction.  Round 105 reached the same matrix from the other side.

Not settled: `Q`'s own differential and connecting maps are not computed here, so the
`Z/9` in `H_4(L)` is explained as to *where* the 3 can come from, not derived.  The gauge
is not an isomorphism over `Z`, so `C^H` and `C_H` remain different complexes and their
torsion types remain different.  `|H|`-torsion inside `H_*(C^H)` at primes dividing `|H|`
is untouched.

## Files

- `gauge.py` -- the sparse invariant differential, the stabiliser scan, the gauge sweep,
  Bareiss determinants, and the abstract counterexamples.
- `test_gauge.py` -- 17 controls.
- `output/gauge.json` -- the sweep: per-row totals, `per_degree` counters, and the list
  of degrees where each block is nonzero.
- `output/oc-deepseek.txt`, `output/oc-muse.txt` -- the two `opencode` transcripts.
- `run.log` -- the run.
