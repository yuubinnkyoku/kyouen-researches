# w3q-prime-order-coinvariants-20261216

Round 102.  A two-term long exact sequence that looked right, the counterexample that
killed it, and the four `Sylow5` rows that round 101 left out of budget.

## What is false

`H_*(C)` torsion-free does **not** imply `H_*(C_P)` torsion-free.  The argument that
suggests it is the long exact sequence of

```
0 -> C^P -> C --(t-1)--> C -> C_P -> 0
```

which for cyclic `P = <t>` of order `p` puts `H_k(C_P)` in

```
0 -> coker(beta_k) -> H_k(C_P) -> ker(alpha_(k-1)) -> 0,   beta = (t-1)_* on H_k(C)
```

and both ends *look* like subquotients of a free abelian group.  That decomposition is
wrong -- the next section refutes it -- but the intuition it was built to express does
hold: nothing forces the torsion to vanish, because a **quotient** of a free abelian
group need not be free.  Only subgroups are.  `coker(Z --p--> Z) = Z/p`.

Two witnesses:

| witness | `H_*(C)` | `H_*(C_P)` |
|---|---|---|
| `C = (ZP --N--> ZP)`, `N = sum t^i` | `Z^(p-1)` in degrees 1 and 0, free | `Z/p` in degree 0 |
| doily `delta`, `P = Sylow5` | `(Z, 0, Z^10, 0, 0)`, free | `Z/5` in degrees 1 and 3 |

The first is a unit test; the second is round 101's `doily/delta/Sylow5` row, checked
here against an independent probe (`probe.py`).

## What is *not* true either

The decomposition written above is **false**.  An independent review caught it, and
the counterexample is in the witness table: in degree 1 of `C = (ZP --N--> ZP)`,
`coker(beta_1) = Z/p` and `ker(alpha_0) = H_0(C^P) = Z/p`, so the formula predicts
`|tor H_1(C_P)| = p*p`, while `H_1(C_P) = 0`.  Degree 0 happens to come out right
(`p * 1 = p`), which is exactly why the fixture test passed.

`0 -> C^P -> C --(t-1)--> C -> C_P -> 0` *is* exact in every degree, but a four-term
degreewise exact sequence of complexes does not give a long exact sequence that is
exact at the third group.  The correct object is the periodic resolution of `Z` over
`ZP`, whose differentials alternate between `t-1` and `N`; truncating at two terms is
the mistake.  The geometric witness breaks the same way: `doily/delta/Sylow5` has
`Z/5` in degree 3 while both `coker(beta_3)` and `ker(alpha_2)` vanish.

## What is true

The `Sylow5` torsion is real data and not an artifact -- verified by two engines -- and
its prime support is `{p}` (the corollary of `K2421`).  What the census needs is not a
resolution at all: `C_P` is a complex of *free* abelian groups, so universal
coefficients applies directly, over any field `F_q`,

```
dim H_k(C_P ; F_q) = rank_k + t_k + t_(k-1),
```

where `t_k` counts the invariant factors of `H_k(C_P)` divisible by `q`.  Since
`q = 101` divides no group order, `dim H_*(C_P ; F_101)` *is* the free rank, and the
counts come out of data round 101 already stored: no Smith form of the 6844-wide matrix
is needed.

## The four rows

| board | side | ranks | torsion |
|---|---|---|---|
| `H(3,4)` | `M` | `[1,0,0,360,0,0,0,0,0]` | `Z/5` in degree 1 |
| `H(3,4)` | `delta` | `[1,0,0,0,79,4,1,0,0]` | `Z/5` in degrees 1, 3 |
| `W(3,3)` | `M` | `[1,0,1,0,1,0,1]` | `Z/5` in degree 1, `(Z/5)^2` in degree 3 |
| `W(3,3)` | `delta` | `[1,0,0,17,1,0,1]` | `Z/5` in degree 1, `(Z/5)^2` in degree 3 |

The *counts* are exact.  The exponents rest on one conjecture: that a cyclic group of
prime order produces only `Z/p` and never `Z/p^2`.  See `exponent.py`.

## Gates

| gate | what | result |
|---|---|---|
| inside | for `q` dividing `|H|`, the recovered counts equal the exact type's | 76/76, of which 28 expectations are nonzero |
| uct | `dim H_*(;F_q)` recomputed from the exact type | 76/76 |
| outside | for `q` not dividing `|H|` every count is zero | 304/304 |
| rank101 | `dim H_*(;F_101)` equals round 86's rank | 216/216 |
| negatives | no recovered count is negative (a wrong rank shows up here) | 0 |
| control | shifting every rank by one breaks 42 of 76 degrees | 42/76 |
| scope | the census is only valid on free rows | 16 free rows, 0 failures; 16 non-free rows disagree on 55 of 540 |

The last line is not a defect but a boundary: a dead orbit gives `C_H,k` a `Z/2`
summand, and universal coefficients needs degreewise **free** groups.

`exponent.py`: 4328 equivariant complexes over `Z[x]/(x^p-1)`, 1770 of them with
torsion-free integral homology, **0** with `p^2` torsion in the coinvariant type.  The
detector is live: it fires 3 times overall, and on a constructed witness
`[[N,0],[1,N]]` whose coinvariant cokernel is `Z/9` -- a case that only exists because
that witness *does* carry integral torsion (`Z/3`), which is exactly what the filter
excludes.

## Files

| file | role |
|---|---|
| `census.py` | the recursion, the type counts, the skips |
| `run.py` | the five gates and the four completions; `output/census.json`, digest `bacbed60` |
| `exponent.py` | the `p^2` search and its control; `output/exponent.json` |
| `test_census.py` | 13 controls, including the two witnesses |
| `probe.py` | the independent probe of the doily rows that started the round |
| `run.log`, `exponent.log` | driver output |

## Reproduce

```sh
cd research/experiments/w3q-prime-order-coinvariants-20261216
python -m unittest test_census
python run.py
python exponent.py
```

## Open

1. the exponent conjecture for the four completed rows (a `mod 25` homology dim would
   settle it, at the cost of an elimination over `Z/25` instead of `F_5`);
2. `H_*(ker N)`, the other half of `C (x) Z[1/q]`, still untouched from round 101;
3. the `Z/9` mechanism in the `Sylow3` rows, which is *not* prime order (`|Sylow3| = 81`)
   and is therefore outside the prime-order case.
