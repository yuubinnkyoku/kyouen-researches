# Round 94 — what the cone sequence cannot see, and the one question it can decide

Round 93 ended with a prescription: replace the Smith form with a mod-4 or Bockstein
computation, so that the least supported number in its artifact — the predicted order `2^17`
in degree 4 of `H(3,4)/delta/Sylow2` — would acquire a second, independent route. This round
tried to carry that out and found it impossible, for a reason that also retires round 92's
plan and explains round 90's retraction. It then found, in the same place, a question that
*can* be decided cheaply, and decided it on fourteen of the sixteen rows.

## The obstruction, in one line

`C_H` is not a complex of free abelian groups: every chain module is
`Z^(live) (+) (Z/2)^(dead)`, and `dead` is nonzero exactly on the sixteen rows with dead
orbits. A complex whose chains carry 2-torsion has `Tor_1(C_k, F_2) = C_k[2] != 0`, and that
is precisely the hypothesis every coefficient technique needs.

| technique | what it needs | why it fails here |
| --- | --- | --- |
| universal coefficients | `0 -> C_k (+) A -> C_k (+) B -> C_k (+) F_2 -> 0` exact | not exact at the left when `C_k[2] != 0` |
| Bockstein at 2 | the same sequence for `0 -> Z -> Z -> F_2 -> 0` | `·2` on `Z/2` is zero, so `0 -> C_k --2--> C_k` is not injective |
| mod 4, mod `2^r` | the same with `Z -> Z -> Z/2^r` | same module, same failure |
| Tor formula | `H_k(C;F_2) = H_k(C)(+)F_2 + Tor(H_(k-1)(C), F_2)` | the two sides are genuinely unequal, measured below |
| hyperhomology | degreewise projectivity | round 90's retraction, same obstruction |

So the failure is not arithmetic and not a shortage of compute. It is the shape of the
object.

## Theorem A, and its measurement

The smallest witness is a two-term complex, and it is worth stating because it is what the
whole census measures: for `C = [Z/2 --0--> Z/2]` the homology is `Z/2` in degrees 1 and 0,
so the formula predicts `0 + 1 + 1 = 2` in degree 1, while `H_1(C; F_2)` computed from the
mod-2 complex is `F_2` of dimension 1.

Over the sixteen rows and the ninety degrees where round 89 has an integral answer:

| quantity | value |
| --- | --- |
| degrees where the formula fails | 28 of 90 |
| largest positive deviation | +8 |
| largest negative deviation | -11 |
| degrees failing upward | 4 |
| degrees failing downward | 24 |

The two signs are the point. A formula that failed one way could be repaired by a correction
term of a known shape; this one fails both ways, and four of the fourteen rows that
contribute a census entry contain deviations of both signs. Two
candidate repairs were tested and both were refuted rather than assumed:

- `dev = -dim H_(k-1)(D;F_2)`, which is what splitting as a complex would give, holds on 82
  of 90 degrees — a coincidence, not an identity;
- "the formula holds exactly on the degrees where `H_k(C_H) = H_k(L) (+) H_k(D)`" holds on 58
  of 90.

Neither is reported as a result. They are recorded because they are the natural guesses and
they are wrong.

## Theorem B: what survives, and a correction to round 93

The snake sequence

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

has the **2-primary parts of both ends elementary**: the cokernel is a quotient of the
elementary group `H_k(D)`, and the 2-part of the kernel is a subgroup of that of `H_k(L)`.
The kernel as a whole is *not* elementary — `delta_k` maps into a 2-group, so the free part
and the odd torsion of `H_k(L)` survive in it — but `Ext^1(Z, F_2) = 0` and `Ext^1(Z/n, F_2) = 0`
for odd `n`, so the extension class lives in `Ext^1((Z/2)^b, (Z/2)^c)` and those summands
contribute nothing. When `H_k(L)`'s 2-primary part is itself elementary — no element of order
4 — the middle term is elementary exactly when the sequence splits: an elementary middle term
is an `F_2`-vector space, and conversely a middle term with no element of order 4 is
elementary because both ends are finite 2-groups.

That makes the following an equivalence, not a bound:

> if `H_k(L)`'s 2-primary part is elementary, then `H_k(C_H)` has an element of order 4
> exactly when the sequence does not split.

Round 93's P6 is the special case where `H_k(L)` has no 2-torsion at all. The equivalence
covers the case `H_k(L) = (Z/2)^3`, which is where the order 4 actually occurs.

Two consequences.

**All order 4 in the census is created by the extension.** Over the ninety degrees there is
not one where `H_k(L)` already has a `Z/4`; every element of order 4 in `H_*(C_H)` sits in a
degree whose `H_k(L)` is elementary. Concretely, exactly two degrees in ninety:

| row | degree | `Tor H_k(C_H)` | `Tor H_k(L)` | verdict |
| --- | --- | --- | --- | --- |
| `W(3,3)/M/Sylow2` | 3 | `[2,4,4]` | `[2,2,2]` | created by the extension |
| `W(3,3)/delta/Sylow2` | 3 | `[2,4,4]` | `[2,2,2]` | created by the extension |

**Round 93's attribution was the wrong story.** It recorded the two degrees as "sitting where
`H_3(L)` already has three `Z/2`s", which suggests inheritance. `(Z/2)^3` has no element of
order 4, so nothing in that degree can be inherited; the `Z/4` is manufactured by the
extension, and its existence is a proof that the cone does not split in that degree.

## The question that can be decided: does the cone split as a complex?

Splitting as a *complex* is stronger than round 93's degree-wise statement and is a linear
condition. A section is a family of maps `tau_k: L_k -> D_k` with `s_k(x) = (x, tau_k x)`, and
`d s = s d_L` becomes two matrix equations per degree,

    C_k tau_k = 0                          B_k + E_k tau_k = tau_(k-1) A_k

both linear over `F_2` in the entries of `tau`. Solvability is exactly the splitting of
`0 -> D -> C_H -> L -> 0` as a sequence of complexes, and when it holds,

    H_*(C_H) = H_*(L) (+) H_*(D)

with no extension class anywhere. That is an integral answer obtained with no Smith form.

| verdict | rows |
| --- | --- |
| splits | `doily` x4, `GQ(2,4)/G` x2, `H(3,4)/G` x2 — 8 rows, of which 4 are trivial (`L` in degree 0, no bridge, zero unknowns) and 4 are genuine (10, 17, 4 and 4 unknowns) |
| does not split | `GQ(2,4)/Sylow2` x2, `W(3,3)` x4 — 6 rows |
| not attempted | `H(3,4)/Sylow2` x2, at 12,746 and 28,704 unknowns |

The gate that makes this credible: on the eight splitting rows, the predicted direct sum
`H_k(L) (+) (Z/2)^(dim H_k(D))` matches round 89's independent exact computation on **50 of
50** degrees. It is a necessary check and not a sufficient one: only 10 of those 50 degrees
have `dim H_k(D) != 0`, so the other 40 reduce to `H_k(L) = H_k(L)`. It also cannot see a
spurious `not_split`, which is the direction the elimination could fail in. The verifier recomputes the verdicts with a second elimination that pivots on
the lowest free variable instead of the highest.

Two things this buys beyond the answers:

- **The two `W(3,3)` Sylow-2 rows cannot split.** Theorem B says the extension-created order
  4 forbids it, and the independent linear solve agrees. Prediction and computation were
  derived from different data — one from the snake sequence's ends, one from the chain maps —
  so their agreement is a check on both.
- **Splitting as a complex is strictly stronger than splitting degree by degree.** Four rows
  do not split while every one of their degrees has elementary homology
  (`W(3,3)/M/G`, `W(3,3)/delta/G`, and the two `GQ(2,4)` Sylow-2 rows have no order 4 at
  all). So a degree-wise statement can never substitute for the chain-level one.

## What remains, with the frontier measured

The two `H(3,4)` Sylow-2 rows are still open, and the round can say exactly why and how far
away they are.

- The splitting system has 12,746 and 28,704 unknowns. The largest row this round decided had
  2,197, and the elimination is dense in the bitset sense, so it costs `rows * pivots *
  unknowns / 64` word operations -- cubic in the unknowns.
- The exact lattice computation of round 89 gets further and then stops, and the stop is not
  where round 93 assumed. On `H(3,4)/delta/Sylow2` it reproduces degrees 0, 1 and 2 (free rank
  1 in degree 0, `[2,2]` in degree 2) and then spends more than twenty minutes in `solve`, the
  lattice coordinate change, at degree 3 (`188` chains matched against the `333` boundary
columns of degree 4). The Smith form it then calls
  takes 0.2 seconds at the neighbouring degree. So the missing piece is a faster lattice
  solve, not a faster Smith form.

That reverses round 93's note. It recorded the blocker as "a faster exact Smith form"; the
measurement says the Smith form is already fast enough by two orders of magnitude and the
coordinate change is what costs.

## Files

| file | role |
| --- | --- |
| `obstruct.py` | the census, Theorem A and B predicates, and the splitting system |
| `run.py` | rebuilds all sixteen records, gates, then measures; writes `output/obstruction.json` |
| `verify.py` | rebuilds every number from the boards with a second elimination order |
| `test_obstruct.py` | 22 controls, including the two-term witness to Theorem A and a synthetic record that cannot split |
| `probe.py` | the cost measurement on `H(3,4)/delta/Sylow2` that produced the frontier above |
| *(input)* | the integral answers come from `../w3q-cone-repair-20261211/output/repair.json`, not produced here |

## Reproduction

```sh
python -m unittest test_obstruct -v
python run.py
python verify.py
```

`run.py` takes about two minutes (104 s), most of it rebuilding the `H(3,4)` records.
`probe.py "H(3,4)" delta 2` is the unbounded version and does not terminate in this session's
budget.
