# Q9.1 as a SAT instance: CDCL with native cardinality constraints

## What this is

An m-ovoid of W(3,q) is a point set meeting **every** line in exactly m points.
That is a conjunction of pure cardinality constraints over the 0/1 indicator of S:

    x_p in {0,1}  for the (q^2+1)(q+1) points,
    sum_{p in L} x_p = m   for each of the (q^2+1)(q+1) lines.

Nothing is relaxed and nothing is projected. For (q,m) = (7,3) this is the question
Q9.1 (does W(3,7) have a 3-ovoid?).

The earlier attacks in this repository used (a) linear/LP/spectral relaxations, and
(b) hand-written DPLL with unit propagation. This experiment uses a **real CDCL
solver with the cardinality constraint as a first-class object**, which neither of
the earlier routes had:

    uv venv /tmp/satvenv
    uv pip install --python /tmp/satvenv/Scripts/python.exe python-sat
    /tmp/satvenv/Scripts/python.exe sat_polar.py --q 7 --m 3

`python-sat` 1.9.dev25 bundles Minicard (cardinality-native), CaDiCaL 1.9.5,
Glucose and Maple*. "exactly m" is encoded as two at-most constraints,
`at_most(lits, m)` and `at_most(negated lits, q+1-m)`.

## Geometry

`geom_path.py` imports `../w37-spread-resolution-csp-20261204/geom.py`, which builds
W(3,q) from the definition and self-tests. The geometry is *not* re-implemented here.
`polar.py` adds what was missing: the polarity on lines.

For a **non-isotropic** line L, B restricted to L is non-degenerate, so
L^perp is again a line and L cap L^perp = empty. `polar.polar_pairs` asserts, at run
time, that L^perp is a non-isotropic line, that it is skew to L, and that the map is
an involution. At q = 7 it returns 1225 pairs = 2450 non-isotropic lines, and
2450 + 400 isotropic = 2850 = |PG(3,7) lines|, so the enumeration is complete by
count, not by assumption.

## The two levers

**L1 — native cardinality.** Encoding "exactly m of q+1" as CNF and handing it to
CaDiCaL proves (7,1) UNSAT in 0.86 s (21,601 clauses, 10,000 variables), but
**(7,2) does not finish in 120 s** — even though 2-ovoids of W(3,7) provably exist.
Minicard with the constraint native gets (7,1) in 0.83 s and (7,2) in 27.6 s. So the
CNF encoding, not the mathematics, was the obstruction.

**L2 — redundant implied geometry.** The polar-pair theorem (K1579) states

    |S cap L| + |S cap L^perp| = 2m    for every non-isotropic line L.

This is *implied* by the line conditions, so adding it cannot change satisfiability,
only effort. It is verified against a real witness before use: on the 2-ovoid found
here, all 1225 pairs give exactly 4 = 2m, zero violations.

Effect at (7,2), three repetitions each:

| instance | conflicts (3 runs) | wall (3 runs) |
|---|---|---|
| lines only | 3,275,682 / 486,912 / 3,957,976 | 83.1 / 12.4 / 105.8 s |
| + polar pairs | 754 / 754 / 754 | 2.54 / 2.76 / 2.36 s |

So the lever does two things: it cuts conflicts by 3-4 orders of magnitude, and it
turns a wildly unstable search into a stable one. The wall time in the second row is
dominated by `polar.build` (brute-force enumeration of the 2450 non-isotropic lines
in Python), not by the solver.

I could not identify the cause of the instability in the first row. The clause list
is bit-identical across runs (md5 of the line list is the same under three different
`PYTHONHASHSEED` values), so the variability is inside Minicard's search, not in my
encoding. Recorded as an observation, not explained.

## Calibration sweep (`sweep.py`, `output/sweep.json`)

Every instance has an answer known independently of this code.

| q | m | expected | lines only | + polar pairs | S size | loads |
|---|---|---|---|---|---|---|
| 3 | 1 | UNSAT (Thas) | UNSAT, 9 conf | UNSAT, 6 | – | – |
| 3 | 2 | SAT (hemisystem) | SAT, 2 conf | SAT, 0 | 20 | all 2 |
| 3 | 3 | UNSAT (complement of an ovoid) | UNSAT, 19 | UNSAT, 18 | – | – |
| 5 | 1 | UNSAT (Thas) | UNSAT, 239 | UNSAT, 68 | – | – |
| 5 | 2 | SAT | SAT, 205 | SAT, 8 | 52 | all 2 |
| 5 | 3 | SAT (m = (q+1)/2) | SAT, 106 | SAT, 1 | 78 | all 3 |
| 7 | 1 | UNSAT (Thas) | UNSAT, 57,603 | UNSAT, 267 | – | – |
| 7 | 2 | SAT | SAT, 80,978 | SAT, 754 | 100 | all 2 |

"loads" is the histogram of |S cap L| over all lines, recomputed from the solver's
model against the geometry. Every SAT row re-verifies as a genuine m-ovoid; no row
was accepted on the solver's word.

(3,3) is worth its own line: the complement of a 3-ovoid of W(3,q) is a (q+1-3)-ovoid,
so at q = 3 the complement would be a 1-ovoid, which Thas excludes. The computation
independently returns UNSAT, which pairs a two-line theory argument with a run.

## Files

| file | role |
|---|---|
| `geom_path.py` | imports the self-tested geometry, single source of truth |
| `polar.py` | non-isotropic lines, L -> L^perp, the 1225 pairs; asserts involution |
| `sat_q91.py` | CNF encoding via `pysat.card` (totalizer / sequential / …) |
| `sat_minicard.py` | cardinality-native encoding, solver only |
| `sat_polar.py` | adds polar pairs (and optionally plane bounds) |
| `sweep.py` | the calibration table, each row with and without the polar lever |
| `enum2ovoid.py` | enumerates 2-ovoids by blocking clauses; looks for the 4-partition |
| `output/` | one JSON per run: status, wall seconds, conflicts, decisions, witness |

## Scope and limits

* The encoding is exact; a SAT answer is a proof of existence (and is re-verified);
  an UNSAT answer is a proof of nonexistence *provided the solver is trusted*.
  Minicard does not emit a checkable proof, so an UNSAT at (7,3) would need
  independent confirmation before being treated as settling Q9.1.
* Symmetry breaking is limited to x_0 = 1, which is sound because Sp(4,q) is
  transitive on points. No line-level or spread-level breaking is assumed.
* `polar.build` is deliberately naive (a scan over all 400 x 400 point pairs) so
  that the 2850-line count is a check rather than an input.
