# Every linear, integral and modular relaxation of the m-ovoid system is blind

The m-ovoid condition in `W(3,q)` is `A x = m·1` with `x ∈ {0,1}^n`, where `A`
is the point-line incidence matrix of the `n = (q+1)(q²+1)` totally isotropic
lines. This directory shows that dropping only `x ∈ {0,1}` makes the system
solvable **for every `m`**, over the reals, over `F_p` for every prime `p`, and
over the integers. So nothing that reads the linear span, the lattice, or any
residue can decide Q9.1.

## The two facts that do the work

1. **Each point lies on `q+1` lines, so `A·1 = (q+1)·1`.** If `p ∤ (q+1)` then
   `x = m(q+1)⁻¹·1` is a solution over `F_p` — for every `m`. This is a proof,
   not a search, and it is checked at runtime (`constant_vector_certificate`).
2. **`{m : m·1 ∈ colspan(A)}` is an additive subgroup of `F_p`**, since
   `colspan(A)` is a subspace. So it is `{0}` or all of `F_p`: testing `m = 1`
   settles a prime `p` completely.

Hence only the primes dividing `q+1` can be asked at all. For `q` odd, `2`
always divides `q+1`; at `q = 7`, `q+1 = 8`, so `p = 2` is the **only**
exception, and it is computed solvable. All primes are therefore covered at
`q = 7`, which forces an integer solution.

## Results actually read from the runs

- `output/modular.json`: `F_p` rank is **prime-independent** — 25 at `q=3`,
  91 at `q=5`, 225 at `q=7`, matching the closed form `(q²+1)(q+2)/2`. `m=1`
  is solvable for every `(q,p)` tested, including the `p | q+1` exceptions
  (`q=3 p=2`; `q=5 p=2,3`; `q=7 p=2`). `parity.py` reproduces the `q=7`
  GF(2) rank 225 independently with bit operations.
- `output/integer.json`: HiGHS finds integer solutions of `A x = m·1` for
  `q=7, m=1..4`, `q=5, m=3`, `q=3, m=2`, and each is **re-verified on all
  lines**. `Σx = m(q²+1)` comes out automatically (`150` at `q=7, m=3`).

## Why the rank has that closed form

`(AᵀA)_{pq}` counts the lines through both `p` and `q`, so
`AᵀA = (q+1)I + Adj`. The collinearity graph is
`srg((q+1)(q²+1), q(q+1), q−1, q+1)`, whose least eigenvalue `−(q+1)` has
multiplicity `q(q²+1)/2`; any vector `v` in that eigenspace satisfies
`vᵀAᵀAv = ‖Av‖² = 0`, so it lies in `ker A`. Hence
`rank A ≤ (q²+1)(q+2)/2`, and the mod-`p` computation gives equality at
`q = 3, 5, 7`.

## Files

- `geom.py` — `W(3,q)`; lines built as the `q+1` points of `p^⊥/<p>`
- `parity.py` — bit-parallel GF(2) solve and rank
- `modular.py` — general GF(p) solve, rank, constant-vector certificate
- `integer.py` — MILP over the integers with hand-verification of the witness

## Limit

This is a statement about relaxations. It says nothing about `x ∈ {0,1}`, and
Q9.1 remains open.
