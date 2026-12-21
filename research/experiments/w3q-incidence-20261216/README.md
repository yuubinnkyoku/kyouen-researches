# Round 117 — the point–line incidence matrix

Rounds 61–116 built simplicial complexes on the point side of a generalized quadrangle.
This round takes the one object that carries both sides at once: the `v x b` point–line
incidence matrix `A`, with `A[p][L] = 1` iff the point `p` lies on the line `L`. Everything
here follows from two identities and exact Smith normal forms.

```
A A^T = (t+1) I + Adj(Gamma_p)        A^T A = (s+1) I + Adj(Gamma_l)
```

so a single matrix has the point graph of the quadrangle as one Gram matrix and the point
graph of the **dual** quadrangle as the other. `A` is not invertible: its nullity is
`g = s^2(st+1)/(s+t)`, the multiplicity of `-(t+1)` in the point graph.

## The theorem

`A A^T` has exactly three eigenvalues: `alpha = (s+1)(t+1)` once, `beta = s+t` with
multiplicity `v-1-g`, and `0` with multiplicity `g`. So the minimal polynomial of `A A^T`
divides `x(x-alpha)(x-beta)`. If a prime divides none of `alpha`, `beta`, `alpha-beta`, the
three roots stay distinct mod `p`, the matrix is diagonalisable over `F_p` with the same
multiplicities, and `rank_p(A A^T) = 1 + (v-1-g) = rank_Q(A)`. Since `im(A A^T)` sits inside
`im(A)`, `rank_p(A)` is squeezed to that value, so no invariant factor of `A` is divisible
by `p`. Therefore:

> **Only primes dividing `alpha beta (alpha - beta) = (s+1)(t+1)(s+t)(st+1)` can divide an
> invariant factor of the incidence matrix.**

That is at most five primes for every board below, which is what turns the census into a
proof rather than a sample. On all six quadrangles measured those primes are `{2,3,5}` except
`W(3,7)` where they are `{2,5,7}`, and at every one of them `rank_p(A)` equals the integral
rank — so `coker(A)` is **free**, with no torsion at all.

| board | s | t | v | b | rank | nullity | invariants |
|---|---|---|---|---|---|---|---|
| doily | 2 | 2 | 15 | 15 | 10 | 5 | 10 |
| GQ(2,4) | 2 | 4 | 27 | 45 | 21 | 6 | 21 |
| W(3,3) | 3 | 3 | 40 | 40 | 25 | 15 | 25 |
| H(3,4) | 4 | 2 | 45 | 27 | 21 | 24 | 21 |

| board | alpha | beta | alpha-beta | critical product | primes | certificate |
|---|---|---|---|---|---|---|
| doily | 9 | 4 | 5 | 180 | 2, 3, 5 | exact |
| GQ(2,4) | 15 | 6 | 9 | 810 | 2, 3, 5 | exact |
| W(3,3) | 16 | 6 | 10 | 960 | 2, 3, 5 | exact |
| H(3,4) | 15 | 6 | 9 | 810 | 2, 3, 5 | exact |
| W(3,5) | 36 | 10 | 26 | 9360 | 2, 3, 5, 13 | theory |
| W(3,7) | 64 | 14 | 50 | 44800 | 2, 5, 7 | theory |

The `certificate` column is an exact integer check of `(A A^T)(A A^T - alpha I)(A A^T - beta I) = 0`.
It is run on boards up to `v = 60`; on `W(3,5)` and `W(3,7)` it is "theory", i.e. the
identity follows from the two SRG trace equations rather than from a dense integer product.

## The family

| board | v | b | rank | p-ranks over 18 primes |
|---|---|---|---|---|
| W(3,2) | 15 | 15 | 10 (SNF) | 10 |
| W(3,3) | 40 | 40 | 25 (SNF) | 25 |
| W(3,5) | 156 | 156 | 91 (SNF) | 91 |
| W(3,7) | 400 | 400 | 225 (formula) | 225 |

For `W(3,7)` (400 x 400) the rank comes from the formula, not from an SNF — the width cap is
160 — and the closure there is the criterion's, not a measured Smith form.

## Controls

`PG(2,q)` is a **bad** control and is kept only as a warning. A projective-plane incidence
matrix is square and nonsingular with `|det| = q^{(v-1)/2}(q+1) > 1`, so no 0/1 matrix of that
shape can have all invariants equal to 1: the failure is forced by invertibility, and a
quadrangle's incidence matrix is never invertible. The fair control is `AG(2,q)`, which is
wide (`q^2 x q(q+1)`) and of full row rank, so trivial invariants were not excluded — and it
carries torsion anyway.

| control | shape | rank | nontrivial factors | square |
|---|---|---|---|---|
| PG(2,2) | 7x7 | 7 | 2, 2, 6 | yes |
| PG(2,3) | 13x13 | 13 | 3, 3, 3, 3, 3, 12 | yes |
| PG(2,5) | 31x31 | 31 | 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 30 | yes |
| AG(2,2) | 4x6 | 4 | 2 | no |
| AG(2,3) | 9x12 | 9 | 3, 3, 3 | no |
| AG(2,5) | 25x30 | 25 | 5, 5, 5, 5, 5, 5, 5, 5, 5, 5 | no |

## Parameter-matched scrambles

Partial linear spaces with the same `v, b, k, r` and `lambda <= 1` as a board, reached by
random two-line trades from that board's own lines. The quadrangle axiom is not preserved,
so these are the designs that share every parameter with a quadrangle and none of its
geometry. If freeness were forced by the parameters, all of them would be free.

| source | reached | torsion-free | with torsion |
|---|---|---|---|
| doily | 40 | 8 | 32 |
| GQ(2,4) | 40 | 0 | 40 |

`GQ(2,4)`: none of its 40 parameter-matched neighbours is free, while the quadrangle itself
is. Freeness is geometric, not parametric.

## What this round did not claim

- Not "every generalized quadrangle". Sin's survey (*Sci. China Math.* 56, 2013,
  arXiv:1401.8210) lists the incidence SNF of generalized quadrangles as open, and the
  criterion above narrows the primes without settling them for general `(s,t)`.
- Not that the Smith group is a new invariant of the *geometry*: it is trivial here, so it
  separates nothing. It is transposition-invariant, so it is blind to the point/line
  asymmetry that the cap complex sees — but that is a tautology, not a theorem, and is stated
  as such.
- The three `PG(2,q)` Smith forms are a **reproduction** of Chandler–Sin–Xiang
  (arXiv:math/0312506), not an independent calibration.

## Verification

- `run.py` writes `output/incidence.json` with 89 gates, 0 failed, and reproduces byte for
  byte (`--check`), sha256 `0708ca00955529e4e11f44d66369cdfa33958a9c387b0b9a8069e04c971a33c8`.
- `test_incidence.py`: 38 tests. Hand cases: `GQ(1,1)` (the 2x2 grid, rank 3), the Fano plane
  (`|det| = 24`, invariants `1,1,1,1,2,2,6`), and a negative test that the minimal-polynomial
  certificate *can* fail.
- `mutate.py`: 17 mutants, 17 caught, 0 survived. Two earlier survivors were real gaps: a
  certificate asserted only to be true, and a flag that could never be false (that gate and
  its flag were deleted as a tautology).
- Audit: `brief.md` records the referee's corrections. Three were structural: my axiom was
  the linear-space axiom, the universal quantifier was unsupported, and the `PG(2,q)` control
  was forced to fail.

## Files

- `incidence.py` — boards, incidence matrix, Gram identities, Smith data, the criterion,
  controls, scrambles, gates.
- `run.py`, `test_incidence.py`, `mutate.py`, `mutation.json`, `output/incidence.json`,
  `brief.md`.
