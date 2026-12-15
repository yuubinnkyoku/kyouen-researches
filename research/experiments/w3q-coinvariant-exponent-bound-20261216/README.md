# w3q-coinvariant-exponent-bound-20261216

Round 103.  Round 102 left one conjecture open: for `P` of prime order and `H_*(C)`
torsion-free, the coinvariant torsion looked elementary (`(Z/p)^t`, never `Z/p^2`), on
the strength of 1770 filtered cases and no mechanism.

This round does **not** prove that bound.  It proves a reduction that isolates exactly
what is missing, shows the bound is attained, and refutes the first proof attempt.

## What is proved

**Reduction.**  Let `H` be a finite group and `C` a bounded-below complex of
*projective* ZH-modules, finitely generated in each degree, with `H_k(C)` torsion-free
for every `k`.  Then

```
exp(tor H_k(C_H))   divides   |H| * exp(tor (H_k(C))_H) .
```

Proof.  `C` is degreewise projective, so `C_H = C (x)_{ZH} Z` computes the
hyperhomology of `H` with coefficients in the complex `C`, and there is a spectral
sequence `E^2_{p,q} = H_p(H; H_q(C)) => H_{p+q}(C_H)`.  Every row `p >= 1` is
`|H|`-torsion, because `|H|` annihilates `H_p(H; M)` for `p >= 1` and any module `M`
(the transfer).  The `p = 0` row is `H_0(H; H_q(C)) = (H_q(C))_H`.  The abutment's
torsion is assembled from the graded pieces of that filtration, so its exponent divides
the product.  QED

**Why the hypothesis is available.**  The corpus's chain groups are permutation
lattices `Z[X_k]`, and a transitive permutation lattice `Z[H/H_sigma]` is a direct
summand of `ZH`, hence projective.  So the spectral sequence applies to every published
row, and the entire geometric complexity of the cap complexes drops out:

> the exponent question for a complex is a question about one lattice, `H_k(C)`.

**Sharpness.**  The norm complex `C = (ZH --N--> ZH)` with `N = sum_g g` has free
homology (`H_0 = ZH/N ZH` of rank `|H| - 1`, `H_1 = ker N`), trivial action on `H_0`,
and `C_H = (Z --|H|--> Z)`, so `H_0(C_H) = Z/|H|`.  The bound is attained *inside the
hypothesis*, on 10 of 10 catalogue groups, for `Q8` (order 8, exponent 4) as well as
for cyclic groups -- so the bound is not the group exponent and cannot be lowered.

## What is not proved

For a ZH-lattice `M` (f.g. torsion-free), is `exp(tor M_H)` dividing `|H|`?  That single
statement, plugged into the reduction, would give the bound for every complex.  It is
open here.  `bound.py` gate B measures it on free lattices; gate D measures it on the
64 published rows.  Both are conjecture-supporting, not proof.

## The refuted proof, kept

The first attempt argued `|H| H_k(C_H) <= im(H_k(C) -> H_k(C_H))` and then called that
image torsion-free "because it is a quotient of a free abelian group".  A quotient of
`Z` can be `Z/2`; the norm complex over `C_3` shows the image is `Z/3`.  The containment

```
|H| * H_k(C_H)  <=  im( H_k(C) -> H_k(C_H) )
```

is true (`N - |H|` lies in the augmentation ideal and `N I = 0`), but it bounds nothing.
The lesson is the same shape as round 102's: a containment into an object that *looks*
free is not a bound, because the map is not injective.

## Gates

| gate | what | result |
|---|---|---|
| A | census rows with torsion-free `H_*(C)`: every coinvariant factor divides `|H|` | see `run.log` |
| B | every row: every factor divides `|H| * exp(tor H_k(C))`; rows breaking the plain bound | fires (hypothesis is load-bearing) |
| C | norm complex of each of the 10 groups: free homology, coinvariant exponent `|H|` | 10/10 |
| D | 32 published invariant rows and 32 coinvariant rows: every factor divides `|H|` | 0 violations |
| E | round-102 control `[[N,0],[1,N]]` over `C_3`: `Z/9` against `|H| = 3` | fires |

Gate D also reports the rows that *attain* `|H|`: 6 invariant and 2 coinvariant rows,
all of them `Sylow5` with `|H| = 5`.  The published `Z/9` sits on `|Sylow3| = 81`, so it
is inside the bound by a factor of 9.

## Audit of round 102

`w3q-prime-order-coinvariants-20261216/exponent.py` never checked `d^2 = 0`.  For its
three-term shapes most draws were not complexes, so its "4328 trials, 1770 torsion-free"
overstates the number of genuine complexes.  The null result survives (a superset
containing non-complexes still produced no `p^2`), but the counts do not, and `census()`
here filters.

## Files

| file | role |
|---|---|
| `groups.py` | finite groups from permutation generators, regular representation, free and coinvariant complexes, `d^2 = 0` check |
| `bound.py` | `type_of`, gates A-E, `output/bound.json`, digest |
| `test_bound.py` | 17 controls, including the `Q8` exponent, the Smith-vs-diagonal regression, and the control sharing the driver's witness |
| `run.log` | driver output |

## Reproduce

```sh
cd research/experiments/w3q-coinvariant-exponent-bound-20261216
python -m unittest test_bound
python bound.py
```

## Open

1. the lattice lemma `exp(tor M_H) | |H|`, which would close the bound for every complex;
2. whether the bound can be lowered for a specific group (the norm complex says no in
   general, but a board might never realise the extremal lattice);
3. the `Z/9` rows of `Sylow3` (`|H| = 81`): inside the bound, but no mechanism yet.
