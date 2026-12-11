# Round 95 — the connecting map is a block, and the `2^17` was never a lattice question

Round 93 ended by prescribing a second computation of one number: the predicted order `2^17`
in degree 4 of `H(3,4)/delta/Sylow2`. Round 94 tried it, proved that no coefficient technique
can recover the integral *type* of `H_*(C_H)`, and recorded the `2^17` as still single-source
because the lattice coordinate change did not finish. Both rounds were looking at the type.
The order is a different question, and it is free.

## Theorem: the connecting map is the off-diagonal block

`C_H` has `C_H,k = Z^(live) (+) (Z/2)^(dead)` and, in the live-then-dead basis,

    d_k = [[A_k, 0], [B_k, E_k]].

The `(dead -> live)` block must vanish: a generator `e` with `2e = 0` maps to `d(e)` with
`2 d(e) = 0`, so `d(e)` is 2-torsion, and `C_(k-1)[2] = 0 (+) (Z/2)^(dead)` has no live
coordinate. So `D_k = 0 (+) (Z/2)^(dead_k)` is a subcomplex, `L_k = C_H,k / D_k` is free, and

    0 -> D -> C_H -> L -> 0

is exact. A class of `H_k(L)` is a live cycle `x` with `A_k x = 0`; its lift is `(x, 0)`, and

    d_k (x, 0) = (A_k x, B_k x) = (0, B_k x)   already lies in D_(k-1),

so the snake's connecting map is

    delta_k = H_k(B_k).

One line, because the lift needs no correction: the `(dead -> live)` block is zero. Rounds 92
and 93 built this map from quotient bases of `ker(delta)` and `coker(delta)`; one of those
constructions came out transposed and had to be rebuilt. It is a block of the differential.

## Corollary: the order is not an extension question

A short exact sequence multiplies orders, so for every `k`

    |tor H_k(C_H)| = |coker(delta_(k+1))| * |tor ker(delta_k)|,

and in terms of mod-2 dimensions

    v_2 |tor H_k(C_H)| = (t_k - rank(delta_k)) + c_k,
    c_k = dim H_k(D; F_2) - rank(delta_(k+1)),

where `t_k` is the number of even invariant factors of `H_k(L)`. `t_k` comes from the
coefficient sequence of the *free* complex `L`,

    dim H_k(L; F_2) = beta_k + t_k + t_(k-1),   t_(-1) = 0,

so it needs only mod-2 ranks and rational ranks of `A_*`. Nothing here touches the quotient
lattice that stopped round 94. Every input is a block of `d`, and the only integer work is a
kernel basis of `A_k`, an `l`-by-`l` matrix with entries in `{0, 1}`.

## The `2^17`, second computation

`H(3,4)/delta/Sylow2`, degree 4:

| quantity | value |
| --- | --- |
| `beta_4` | 1 |
| `t_4` | 4 |
| `rank(delta_4)` | 0 |
| `dim H_4(D; F_2)` | 16 |
| `rank(delta_5)` | 3 |
| `c_4` | 13 |
| `v_2 |tor H_4|` | `4 - 0 + 13 = 17` |

It is exact and not a bound: `rank(delta_4) = 0`, so `delta` does not touch the free summand
and `t_4 - rank(delta_4)` is the whole 2-torsion of `ker(delta_4)`. Round 93 predicted
`2^17` from its own connecting map and its own exponent bound; this is a different
construction of the same number, from a block matrix and mod-2 ranks. Two independent
computations now agree, which is what round 93 asked for.

Round 94 recorded these two rows as out of budget: more than twenty minutes in `solve` at
degree 3, no answer. Here they cost 26 s and 1.4 s of analysis after a 3.8 s and 3.1 s build,
and that includes the kernel bases, which are the only expensive step.

## What the same data says about the type, and what it does not

The type is the other half and it stays open. `H_k(C_H)` contains `coker(delta_(k+1))`, so
`2^(c_k)` divides the 2-part — that is the honest direction of the inequality and it is what
the gate tests. Full equality `v_2 = (t_k - rank delta_k) + c_k` holds on **78 of 90** stored
degrees. It fails on exactly the twelve degrees where `rank(delta_k) > t_k`, which is
impossible for the 2-torsion alone: there `delta` hits the free summand of `H_k(L)`, and the
split between the free and torsion contributions to `rank(delta_k)` needs the very lattice
coordinate change this round avoided. On those degrees `t_k - rank(delta_k)` undercounts, so
the formula is a lower bound. Saying more would need the split.

## The repair that does not exist

The obvious way to resurrect round 92's Bockstein is to replace `C_H` by a free complex: the
mapping cone of `K -> F` with `K_k = 0 (+) 2 Z^(dead_k)`, which has the same homology. It
needs `F` and `K` to be complexes, and they are not. The blocks satisfy `d^2 in 2 Z` and not
`d^2 = 0`: the differential lifts only mod 2, which is the same obstruction as round 93's
"integer kernel of a residue block", seen from the other side. `cone_square` counts the
nonzero entries of `d^2` on the lift and is nonzero on **12 of 16** rows. So the coefficient
machinery cannot be brought back by resolving; the order survives only because it is read off
the snake.

## Gates

| gate | result | what it rules out |
| --- | --- | --- |
| `rank` | `rank(delta_k)` equals round 93's stored `delta_rank` on **108 of 108** degrees | the theorem, against an independently built connecting map |
| `coker` | `2^(c_k)` divides the stored 2-part on **90 of 90** degrees | a lower bound that is not one |
| `contain` | `E_(k-1) B_k = 0` on the mod-2 complex, **16 of 16** rows | `delta` landing outside `H_(k-1)(D)` |
| `block` | `(dead -> live)` entry count **0** on **16 of 16** rows | `D` not being a subcomplex |
| equality | `78 of 90`, failures only where `rank(delta_k) > t_k` | reported, not hidden |

The 108-of-108 rank gate is the strong one: round 93's `delta` was built from quotient bases,
this one is a block of `d`, and the two have to agree in every degree of every stored row. It
is also a check on round 93's number rather than a restatement of it.

## Files

| file | role |
| --- | --- |
| `connecting.py` | the blocks, `dead_to_live`, `cone_square`, mod-2 ranks, `analyse` |
| `run.py` | rebuilds all sixteen rows, applies the gates, writes `output/connecting.json` |
| `gate.py` | the earlier, looser gate run that located the two rounding bugs below |
| `test_connecting.py` | controls, including a hand-worked two-term complex and a floor test |
| *(input)* | round 93's `output/repair.json` for the stored torsion and `delta_rank` |

## Two bugs this round hit, both of the same shape

Both are recorded because they are the kind that survives review:

- a zero-row block lost its column count, so `A_k` with `live_(k-1) = 0` came back as a zero
  matrix instead of the zero map on `l_k` generators, and `rank(delta_k)` read 0 where it
  should read 1. Round 93 recorded the same shape.
- `dim ker(delta_k)` was computed as `beta_k + t_k - rank(delta_k)`, which counts the free
  summand. The free summand is not 2-torsion. The cokernel side has no such defect.

## Reproduction

```sh
python -m unittest test_connecting -v
python run.py
```

`run.py` takes about two and a half minutes, almost all of it the `H(3,4)` records.
