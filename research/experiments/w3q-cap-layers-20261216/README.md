# Round 123 — the layers of the cap complex, split by the span of a cap

A cap is a set of points with every off-diagonal Gram entry non-zero, i.e. an
independent set of the collinearity graph. Every board below is rebuilt from an
explicit form and checked against the `GQ(s,t)` point-graph parameters before any
counting happens. Nothing in this directory enumerates lines except `dual_board`,
which recovers them from collinear pairs and then checks the dual parameters.

## Boards

| board | points | `(s,t)` |
|:--|--:|:--|
| `W(3,2)` | 15 | `(2,2)` |
| `Q(4,3)` | 40 | `(3,3)` |
| `W(3,3)` | 40 | `(3,3)` |
| `H(3,4)` | 45 | `(4,2)` |
| `W(3,4)` | 85 | `(4,4)` |
| `W(3,5)` | 156 | `(5,5)` |
| `W(3,7)` | 400 | `(7,7)` |
| `W(3,8)` | 585 | `(8,8)` |
| `H(3,9)` | 280 | `(9,3)` |
| `W(3,9)` | 820 | `(9,9)` |
| `W(3,11)` | 1464 | `(11,11)` |

## Cap spectra, recomputed

Each row is the number of caps of size `1, 2, 3, ...`. The published column is a
gate: the list has to come out of the forms, not out of the item.

| board | spectrum | gate |
|:--|:--|:--|
| `H(3,4)` | 45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200 | reproduces the published list |
| `Q(4,3)` | 40, 540, 3240, 9450, 13824, 10800, 5400, 1755, 360, 36 | reproduces the published list |
| `W(3,2)` | 15, 60, 80, 30, 6 | reproduces the published list |
| `W(3,3)` | 40, 540, 3240, 9450, 13824, 10080, 2880 | reproduces the published list |
| `W(3,4)` | 85, 2720, 43520, 388960, 2052512 | layers 3,4,5 match K1890; layers 1,2 are new |
| `dual(H(3,4))` | 27, 216, 720, 1080, 648, 72 | reproduces the published list |

`Q(4,3)` reproduces all ten published layers, and `GQ(2,4)` is the line side of
`H(3,4)` recovered here from collinear pairs, so the five complete spectra used for the
positivity test below are computed rather than transcribed.

## The closed form for `k = 2` and `k = 3`

For `W(3,q)`, with `P = (q^2+1)(q^2+q+1) - (q+1)(q^2+1)` non-degenerate planes and
`n = (q+1)(q^2+1)` points,

    N_k = P * C(q+1,k) + n * C(q+1,k) * (q^k - q^2)          k = 2, 3

`span` here is the dimension of a vector space, so span 4 is the whole space; the
`3` in `W(3,q)` is the projective dimension. The first term counts the caps whose
span is a non-degenerate plane, the second
those whose span is a 3-space with 1-dimensional radical: choose `k` of the `q+1`
fibres of `U / rad` and one point in each, then remove the `q^2 C(q+1,k)` picks
that fall inside one of the `q^2` non-degenerate planes of `U`.

| `q` | `k` | enumerated | formula | plane block | 3-space block |
|--:|--:|--:|--:|--:|--:|
| 2 | 2 | 60 | 60 | 60 | 0 |
| 2 | 3 | 80 | 80 | 20 | 60 |
| 3 | 2 | 540 | 540 | 540 | 0 |
| 3 | 3 | 3240 | 3240 | 360 | 2880 |
| 4 | 2 | 2720 | 2720 | 2720 | 0 |
| 4 | 3 | 43520 | 43520 | 2720 | 40800 |
| 5 | 2 | 9750 | 9750 | 9750 | 0 |
| 5 | 3 | 325000 | 325000 | 13000 | 312000 |
| 7 | 2 | 68600 | 68600 | 68600 | 0 |
| 7 | 3 | 6722800 | 6722800 | 137200 | 6585600 |

## What the parameters force, and what they do not

The *sum* is not a polar-space fact. For any graph with these srg parameters,
`N_2 = q^3(q+1)(q^2+1)/2` and `N_3 = N_2 (v - 2k + mu - 2)/3` with `v - 2k + mu - 2 = q^3 - q^2`,
so the two-block sum collapses to `q^5(q^4-1)/6 = N_3`. Both identities are gated.
The geometric content is only the *split*: that a cap of size at most 3 has span 2 or 3,
and what each block's count is. A reader should read the table above that way.

The formula is exact for `k <= 3` and fails for every `k >= 4`, not at `k = q+1`: at
`q = 2` we have `k = 3 = q+1` and the formula still holds (80 = 20 + 60).

## Where the third block enters

| board | k | blocks |
|:--|--:|:--|
| `W(3,2)` | 1 | `1x0`: 15 |
| `W(3,2)` | 2 | `2x2`: 60 |
| `W(3,2)` | 3 | `2x2`: 20, `3x2`: 60 |
| `W(3,2)` | 4 | `4x4`: 30 |
| `W(3,2)` | 5 | `4x4`: 6 |
| `W(3,3)` | 1 | `1x0`: 40 |
| `W(3,3)` | 2 | `2x2`: 540 |
| `W(3,3)` | 3 | `2x2`: 360, `3x2`: 2880 |
| `W(3,3)` | 4 | `2x2`: 90, `3x2`: 2880, `4x4`: 6480 |
| `W(3,3)` | 5 | `4x4`: 13824 |
| `W(3,3)` | 6 | `4x4`: 10080 |
| `W(3,3)` | 7 | `4x4`: 2880 |
| `H(3,4)` | 1 | `1x0`: 45 |
| `H(3,4)` | 2 | `2x2`: 720 |
| `H(3,4)` | 3 | `2x2`: 240, `3x2`: 2160, `3x3`: 2880 |
| `H(3,4)` | 4 | `3x3`: 5040, `4x4`: 14040 |
| `H(3,4)` | 5 | `3x3`: 5040, `4x4`: 29160 |
| `H(3,4)` | 6 | `3x3`: 3360, `4x4`: 25920 |
| `H(3,4)` | 7 | `3x3`: 1440, `4x4`: 10080 |
| `H(3,4)` | 8 | `3x3`: 360, `4x4`: 1440 |
| `H(3,4)` | 9 | `3x3`: 40, `4x4`: 160 |

On a symplectic board only `2x2` and `3x2` occur at `k = 3`; `4x4` cannot occur
there because three points span at most three dimensions. On `H(3,4)` a third
block `3x3` is present already at `k = 3`, because a 3-dimensional subspace can be
non-degenerate for a Hermitian form and never for an alternating one. So the closed
form cannot hold on a Hermitian board, and the missing term is exactly this block.

## Layer counts not previously recorded

| board | layers |
|:--|:--|
| `H(3,9)` | 280, 34020, 2381400 |
| `W(3,11)` | 974292, 392964440 |
| `W(3,5)` | 156, 9750, 325000, 6483750 |
| `W(3,7)` | 400, 68600, 6722800 |
| `W(3,8)` | 149760, 22364160 |
| `W(3,9)` | 298890, 64560240 |

`W(3,5)` and `W(3,7)` are predictions first and enumerations second: the closed form
was evaluated before the counters ran, and the `k = 3` entry of `W(3,7)` needs 6,722,800
triples, which is why the pair counter rather than the recursion was used there.

## Positivity of the cap polynomial

`Z(x) = sum_k N_k x^k`. Log-concavity is `N_k^2 > N_{k-1} N_{k+1}`; the real-root
count is a Sturm sign-change count in exact rationals.

| board | degree | log-concave | min ratio | real roots | real-rooted |
|:--|--:|:--|--:|--:|:--|
| `H(3,4)` | 9 | yes | 45/32 | 5 | no |
| `Q(4,3)` | 10 | yes | 20/13 | 6 | no |
| `W(3,2)` | 5 | yes | 15/8 | 3 | no |
| `W(3,3)` | 7 | yes | 6125/3072 | 5 | no |
| `dual(H(3,4))` | 6 | yes | 20/9 | 6 | yes |

The point graphs here are not claw-free (three points on three different lines
through one point form a claw), so the Chudnovsky–Seymour theorem does not apply and
log-concavity is not explained by it. Real-rootedness fails on every board except
the line side of `H(3,4)`, so the two properties separate here.

## The spectra already carry the Euler characteristic

Since `chi(Delta) = 1 - Z(-1)`, each spectrum reproduces the published Euler
characteristic. This is a gate, and it ties the counting to `K2111`.

| board | `Z(-1)` | `chi` | published |
|:--|--:|--:|--:|
| `H(3,4)` | -364 | 365 | 365 |
| `Q(4,3)` | -282 | 283 | 283 |
| `W(3,2)` | -10 | 11 | 11 |
| `W(3,3)` | 87 | -86 | -86 |
| `dual(H(3,4))` | -26 | 27 | 27 |

## Verification

| check | value |
|:--|--:|
| gates | 126 |
| gates failed | 0 |
| artifact digest | `42be033714466e64931b6c4f3bc33a740c144dfbcc67ddac7be7394565dc0fca` |

```sh
python run.py            # writes output/layers.json (~50 s)
python -m unittest test_layers -v
python mutate.py         # 8 mutants, 2 of them provably equivalent
python make_readme.py    # rewrites this file from the artifact
```

The digest covers everything except `elapsed_seconds`, so two runs must agree
exactly. `H(3,9)`'s stratum census takes about 74 s and is kept out of `run.py`; its
recorded output is `output/h39_strata.json`.
