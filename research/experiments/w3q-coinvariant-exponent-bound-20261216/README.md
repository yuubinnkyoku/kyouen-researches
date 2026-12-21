# w3q-coinvariant-exponent-bound-20261216

Round 103.  Round 102 left one conjecture open: for `P` of prime order and `H_*(C)`
torsion-free, the coinvariant torsion looked elementary (`(Z/p)^t`, never `Z/p^2`), on
the strength of 1770 filtered cases and no mechanism.

This round does **not** prove that bound.  It proves the *lattice* case in three lines,
retracts a reduction it first published (permutation lattices are not projective), and
measures the complex case on 2435 complexes and 64 published rows.

## What is proved

**Theorem A (lattice).**  Let `M` be a finitely generated torsion-free ZH-lattice.
With `I = ker(aug)` and `M_H = M/IM`,

```
exp(tor M_H)   divides   |H| .
```

Proof.  `N = sum_g g` kills `IM`, because `N(gm) = (Ng)m = Nm`; so `[m] |-> Nm` is a
well defined map `M_H -> M^H`.  If `x = [m]` has finite order `n`, then `nm in IM`, so
`n Nm = 0`, and `M^H <= M` is torsion-free, so `Nm = 0`.  Then

```
|H| m = Nm + sum_g (m - gm) = 0 + (an element of IM),
```

so `|H|x = 0`.  QED -- three lines, no spectral sequence.

Sharp: `M = I` gives `M_H = I/I^2 = H_1(H;Z) = H^ab`, which is `Z/n` for `H = C_n`.

**Conditional complex theorem.**  If `H_*(C)` *and* `H_*(C^H)` are both torsion-free,
then `exp(tor H_k(C_H))` divides `|H|`.  Proof: `N` kills `IC` degreewise, so
`[c] |-> Nc` is a chain map `C_H -> C^H`; a torsion class of order `n` maps to `0`
(torsion-freeness of the target), so `Nc = d(y)` with `y` fixed, and
`|H|c = d(y) + sum_g(c - gc)` is a boundary mod `IC`.

## What is retracted, and why

The first version of this round claimed a *reduction*: that permutation lattices are
projective, so `C_H` computes hyperhomology and

```
exp(tor H_k(C_H)) | |H| * exp(tor (H_k(C))_H).
```

Both steps are wrong.

1. **Permutation lattices are not projective.**  A projective ZH-lattice has `Q`-rank a
   multiple of `|H|`; a transitive permutation lattice `Z[H/K]` has `Q`-rank `[H:K]`.
   For `H = C2` the trivial module `Z` is not a summand of `ZH`: a section would need
   `x` with `(t+1)x = 0` and `aug(x) = 1`, and `(t+1)(a+bt) = (a+b)(1+t)` forces `a = -b`,
   giving `aug = 2a`.
2. **The spectral sequence therefore does not converge to `H_*(C_H)`.**  Counterexample:
   `H = C2`, `C` = `Z` in degree 0 with trivial action.  Every chain group is a
   permutation lattice, `H_*(C) = Z`, `C_H = Z`; but `H_1(C2;Z) = Z/2 != H_1(C_H) = 0`.
   Even with projectivity, `C` free would give `C = ZH (x) C_H` and the abutment is
   `H_*(C_H)` itself -- the argument is circular.

So the corpus's exponent bound is **not proved**.  The corpus's chain groups are
permutation lattices (`K2126`), not free ones, and the conditional theorem needs
`H_*(C^H)` torsion-free, which `K2115` denies for all eight Sylow-2 fixed complexes
(degree-0 torsion).  `K2461`'s exponent conjecture stays a conjecture; its status and
numbers are unchanged.

The norm complex also does not witness sharpness of any `|H| * E` bound: its `H_0`
carries a nontrivial action with `(H_0 C)_H = Z/|H|`, so `E = |H|` there and the bound
reads `|H|^2` against an attained `|H|`.  Sharpness of Theorem A is shown by `I/I^2`.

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

1. the complex statement `exp(tor H_k(C_H)) | |H|` when only `H_*(C)` is torsion-free.
   Theorem A is about a lattice, the conditional theorem needs the invariant side too,
   and the corpus satisfies neither;
2. whether the bound can be lowered for a specific group (the norm complex says no in
   general, but a board might never realise the extremal lattice);
3. the `Z/9` rows of `Sylow3` (`|H| = 81`): inside the bound, but no mechanism yet.
