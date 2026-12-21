# w3q-localisation-rank-20261216

Round 101.  The localisation splitting theorem, and the first exact types for the
`Sylow3` / `Sylow5` coinvariant rows.

## The theorem

For a finite group `H` acting on a chain complex `C`, `m = |H|`, `N = Σ_g g`, and any prime
`q` not dividing `m`, the averaging element `e = N/m` is an idempotent chain map of
`C (x) Z[1/q]`:

```
C (x) Z[1/q] = C^H (x) Z[1/q] (+) ker N (x) Z[1/q],
C^H (x) Z[1/q] ≅ C_H (x) Z[1/q].
```

Consequences: `rank H_k(C^H) = rank H_k(C_H)` for every finite `H`; the `q`-primary torsion
of both agrees for `q ∤ |H|`; and when `H_*(C)` is torsion-free all their torsion is
supported on the primes of `|H|`.

That makes two earlier measurements into corollaries: round 99's `rank` agreement 108/108
(`K2420`) and round 86's `p`-primary Sylow rows (`K2115`).

## What is false

`rank H_k(C) = rank H_k(C^H) + rank H_k(C_H)` is **not** true.  The idempotent splits `C`
into the fixed points and `ker N` — the trace-zero part — not into the fixed points and the
coinvariants.  The doily under its full group is the counterexample at degree 0: `1 + 1`
against `rank H_0(C) = 1`.  The correct companion is
`rank H_k(C^H) + rank H_k(ker N) = rank H_k(C)`.

`test_localise.test_falsified_additivity` keeps the counterexample fixed.

## What is new

The sixteen `Sylow3`/`Sylow5` rows exist in the roster of rounds 93 and 97 and were never
filled: both rounds looked the row up among round 89's stored answers and skipped a row
with none.  An odd-order group has no dead orbit (`K2114`), so those rows are complexes of
free groups.

Twelve of the sixteen rows, 76 degrees, are exact here.  The four missing rows are the
`Sylow5` rows of `W(3,3)` and `H(3,4)` on both sides: a `Sylow5` orbit has five cells, so
`H(3,4)/M/Sylow5` has 20429 live generators (widest 6844) against 813 for the same board's
`Sylow2`, and the window Smith form does not reach them.  They carry the cheap gates only.

## Gates

| gate | what | result |
|---|---|---|
| calibration | re-run rounds 93/97 and reproduce the exact type | type 108/108, rank 108/108 |
| rank | `rank H_k(C_H)` against round 86's invariant rows | 184/184 |
| support | torsion primes inside the primes of the group order | 184/184 |
| localisation | `dim H_*(C_H;F_q)` against universal coefficients of round 86's integral type, outside the group order | 756/756 |
| residual | live block of `d^2` is zero mod `q` | 0 (20 rows over budget) |
| chain-rank | `rank d_k + rank d_{k+1} <= dim C_k` on free rows | 12/12, 0 violations |
| control | a prime dividing the group order forces nothing (power of the test) | 117 of 324 disagree |

`q = 101` divides no group order in the roster, so it carries the rank half of the
localisation test on the four rows whose exact type is out of budget.

The chain-rank gate runs only on rows with no dead orbit: a dead row of `chain_matrices`
stores the *parity* of its coefficients, so a rank read off that matrix is not a rank.
Round 93 owns the modulus rows through its own `chain_rank_gate`.

## Files

| file | role |
|---|---|
| `localise.py` | the theorem as a docstring, prime support, universal coefficients, sparse `F_q` rank, `d^2` residual, chain rank |
| `run.py` | 32-row driver, five gates, `output/localisation.json` |
| `test_localise.py` | 14 controls, including the falsified-additivity fixture |
| `output/localisation.json` | every row, degree, type, prediction and residual; digest `f996382e` |
| `run.log` | gate table, 240.4 s, 0 failures |

## Reproduce

```sh
cd research/experiments/w3q-localisation-rank-20261216
python -m unittest test_localise
python run.py
```

The driver rebuilds every record from the boards; it reads round 86's and round 97's
artifacts but recomputes every number it reports about the coinvariant side.

## Open

1. the exact types of the four `Sylow5` rows over budget;
2. `H_*(ker N)`, the other half of `C (x) Z[1/q]`;
3. the mechanism of the `Z/9` (3-adic exponent two) in the `Sylow3` rows.
