# Round36 task-170 — exact Boolean elementary-symmetric lift of W(3,7) 2-covers

Scratch-only (`scratch/boolean-lift-round36`, ~0.30 MB). No commits, no tracked edits.
Inputs read only from tracked geometry/known-cover files. Scripts are in `scripts/`,
machine-readable evidence in `results/`, arm logs/models in `results/runs/`.

## 1. Exact characterization (proved and exhaustively checked)

Let `x_l in {0,1}` for the 400 isotropic lines and `d_p = sum_{l ni p} x_l` be the
degree at point `p`.  The **256** local assignments of the eight incident bits were
enumerated explicitly; `e_k` was computed both as the elementary symmetric Boolean
polynomial and as `binom(d,k) mod 2`.  They agree at every assignment:

| d | e1 | e2 | e4 | assignments | (e1,e2,e4)=(0,1,0)? |
|---:|---:|---:|---:|---:|:---:|
| 0 | 0 | 0 | 0 | 1 | no |
| 1 | 1 | 0 | 0 | 8 | no |
| 2 | 0 | 1 | 0 | 28 | **yes** |
| 3 | 1 | 1 | 0 | 56 | no |
| 4 | 0 | 0 | 1 | 70 | no |
| 5 | 1 | 0 | 1 | 56 | no |
| 6 | 0 | 1 | 1 | 28 | no |
| 7 | 1 | 1 | 1 | 8 | no |
| 8 | 0 | 0 | 0 | 1 | no |

The tuple-to-degree map is
`(0,0,0)->{0,8}`, `(0,0,1)->{4}`, `(0,1,0)->{2}`, `(0,1,1)->{6}`,
`(1,0,0)->{1}`, `(1,0,1)->{5}`, `(1,1,0)->{3}`, `(1,1,1)->{7}`.
Hence **`d_p=2` iff `e1_p=0, e2_p=1, e4_p=0` over F2**. This is pointwise, so it
also gives the exact 2-cover characterization without any cardinality constraint.
The AI correction is real: `e2=1` alone also admits `d=3,6,7`; in particular `d=6`
has `(e1,e2,e4)=(0,1,1)`, so `e4=0` is what excludes it once `e1=0` is imposed.

### Weight 100 and redundancy (checked by degree-count DP)

For every line selection, `sum_p d_p = 8|x|` because each line has eight points.
Thus `|x|=100` is equivalent to `sum_p d_p=800`. Large-scale consequences:

* Full `e1=0 & e2=1 & e4=0` (no weight) is exact: only `d=2` is allowed, so it
  itself implies `|x|=100`; the weight equation is logically implied.
* **`|x|=100` plus `e2=1` alone is already exact.** `e2=1` allows only
  `d in {2,3,6,7}`, all `>=2`; with 400 points and total degree 800, equality
  `400*2=800` forces every `d_p=2`. Hence with weight 100, `e1=0` and `e4=0`
  are logically redundant (and similarly `e2=1 & e4=0` with weight is exact,
  because `d in {2,3}` and mean 2 forces all 2).
* Without weight, `e1=0 & e2=1` is not exact: allowed degrees `{2,6}`.  The
  complement of any known 2-cover has degree 6 at every point, weight 300,
  `e1=0,e2=1,e4=1`; it is an explicit non-cover passing `e2=1` and
  `e1=0&e2=1`. (Tracked `known1428[0]` complement checked in
  `results/structure.json`.)
* `e1=0 & e4=0` with or without weight is not exact (allowed `{0,2,8}` or
  `{0,2,8}` on the weight slice; count patterns with non-2 degrees exist).
  `e1=0` alone or `e4=0` alone is far from exact.

`results/characterization.json` records the truth table, local exhaustive counts,
the DP redundancy table, and all known-cover fingerprints.  Direct fingerprint checks:
**1428/1428** literal `known1428`, **10080/10080** literal `known10080`, and Y0 all
have size 100, loads all 2, and `(e1,e2,e4)=(0,1,0)` at all 400 points (zero
violations).

## 2. Structural/algebraic analysis

* `e1=0` is the linear system `N x = 0 mod 2`.  Independent GF(2) rank:
  `rank_F2(N)=225`, nullity **175** (rows and transpose both checked).
* `e2_p` is quadratic homogeneous Boolean ANF with 28 squarefree pair monomials;
  on `ker e1` (even degrees) it equals `(d_p/2) mod 2`.
* `e4_p` is quartic homogeneous ANF with 70 squarefree 4-monomials per point.
* Exact recurrence used for the lift (no global monomial expansion):
  `e_k(S union {x_i}) = e_k(S) XOR (x_i AND e_{k-1}(S))`, `e_0=1`.
  For the full `e1/e2/e4` lift this uses per point 18 AND gates + 22 XOR gates
  and 40 auxiliary variables.  Gate counts: 7200 AND + 8800 XOR auxiliaries total.
  No Groebner basis or algebraic-geometry lower-degree computation was attempted;
  the rank/redundancy results above are exact elementary computations.

### CNF sizes and selftest

XOR is Tseitin CNF because `pycryptosat`/CryptoMiniSat is unavailable in this
environment (`Solver(name='cryptosat')` fails `NoSuchSolverError`).  AND uses 3
clauses, XOR 4 clauses.  Weight-100 uses PySAT `CardEnc.equals` with `mtotalizer`
encoding (4400 aux vars, 26450 clauses; compact and exact).

| variant | x + gate + card vars | clauses | before cardinality (vars/clauses) |
|---|---:|---:|---|
| `full` (`e1=0,e2=1,e4=0` + weight100) | 20800 | 84450 | 16400 / 58000 |
| `full_no_weight` | 16400 | 58000 | same (no card) |
| `e2_weight` (`e2=1` + weight100, exact reduced system) | 12800 | 56050 | 8400 / 29600 |
| `e2_e4_weight` (`e2=1,e4=0` + weight100) | 20800 | 84050 | 16400 / 57600 |

Selftest (`results/encoding_selftest.json`, script `lift36.py`): with x variables
assumed to a mask, the full 84450-clause CNF is SAT for `known1428[0]` and Y0, and
UNSAT for zero selection, one line, `known1428[0]` minus line0, plus one unselected
line, and a two-line swap of weight100 that yields loads `{1:7,2:386,3:7}`.  All
controls matched the direct degree rules.

## 3. Bounded solver runs and results

Engines: PySAT CaDiCaL195 / Glucose42 / MergeSat3 on CNF; OR-Tools CP-SAT native
`AddBoolXOr` on the same recurrence as an independent XOR-engine check
(`e2_weight`, 2 workers, 80 s).  All runs single-thread except CP-SAT.  Random
permutation of x variables, clause shuffle, random phases/seeds were used for
unhinted arms.  `results/runs/*.meta.json` has exact arguments and statuses;
`results/summary.json` aggregates them.

### Outcomes

* **No new cover, new profile, asymmetric candidate, or Y0-disjoint 2-cover was
  found.**  No model was returned by any random/unhinted arm.
* **Unhinted/random-phase bounded negatives (models=0):**
  `full_g42_s101` 110 s; `e2_g42_s103` 110 s; `e2e4_g42_s105` 100 s;
  `e2_ms3_s106_b1428` 100 s; `full_noweight_ms3_s107` 100 s.
  All ended `interrupted_or_unknown` at their timers (not UNSAT).
* **Incomplete-phase hint arms (x+gate phases, card/other random):** s201–s204
  (45–70 s each) zero models.  CP-SAT `e2_cpsat_s301`: `UNKNOWN`, 0 models,
  80.6 s wall (2 workers).
* **Complete model-phase hints (phases only; formula unchanged):**
  the phase assignment was obtained by combining recurrence gate values with a
  separate cardinality-auxiliary SAT solve for a known hint cover.  Phases are
  heuristic only; the main solver still had to find a full satisfying model and
  every returned model was revalidated clause-by-clause.
  * `full_g42_fullhint_k0_s205`: returned **literal known1428 membership**,
    hex `020d84849406402825450421824882c10980c2061260160e00320c05c0909045050491858041451809058302040808024005`,
    profile **H_A**, `overlap_Y0=24`, literal in `known1428` and `known10080`;
    first model in **0.016 s** (`solve_elapsed`), total 1.39 s.
  * `e2_g42_fullhint_Y0_b1428_s206`, `full_g42_fullhint_Y0_s207`,
    `full_g42_fullhint_Y0_blk10080_s208`: returned **Y0**, hex
    `308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`,
    profile **Y0_type**, `overlap_Y0=100`, equals tracked Y0 mask, weight100,
    loads all 2.  Solve elapsed 0.055–0.056 s (total 1.3–1.4 s); the blocked-10080
    arm took 0.036 s with 20800 vars/94530 clauses.  Y0 is not in the literal
    `known1428`, literal `known10080`, or sampled `orbit39000` sets, so this is a
    **new explicit SAT model outside those samples**, but tracked `spwalk`
    (cap 5,000,000, seed180302, 8 threads) hits literal `known1428` at
    **step 115394** (`results/spwalk_y0.stdout`), proving it is an existing
    known Sp-orbit transport, not a new orbit.
  * After blocking the first returned model, incremental Glucose42 found no
    second model in the remaining 33.7–64.2 s of each arm.
  * Arms hinting a blocked literal cover with `block=1428` (s210) or
    `block=10080` (s209) returned zero models in 55 s.
* **Total:** 16 logged arms plus 3 manually overrun CaDiCaL arms; 4 model
  occurrences, **2 distinct models**, both known covers.  Every occurrence was
  independently rechecked: size100 distinct lines, loads `{2:400}`, direct
  `e1=0,e2=1,e4=0`, profile, overlap, membership, blocking constraints, and every
  clause of the rebuilt CNF satisfied (`results/verification.log`, script
  `06_verify_summary.py`).

### CaDiCaL overrun (honest limitation)

Three non-incremental CaDiCaL195 arms (`full_c195_s102_b1428`,
`full_c195_s108`, `e2_c195_s104_b1428`) were launched with a 110 s timer, but
PySAT 1.9.dev27's `solve_limited(expect_interrupt=True)` did not honour the
timer for this solver; their logs stopped after setup and they kept running.
They were killed at 02:28:40 JST (about 304 s wall; ~172–173 CPU seconds each)
and had logged no model.  They are recorded as `killed_overrun` in
`results/summary.json` and are **not** used as bounded negative evidence.
All Glucose42/MergeSat3 arms stopped at their timers.

## 4. Interpretation / limits

* The lift is exact and implemented; the reduced `e2=1 + weight100` system is an
  exact algebraic simplification (not an approximation), and both full and reduced
  encodings produced genuine validated SAT models under complete phase hints.
* No UNSAT result was obtained for either full or reduced system.  Timeouts only
  show these particular short runs/seeds/hints did not find a model; they do not
  establish non-existence of covers outside the known orbit.
* The only models returned are known: one literal known1428 H_A cover and Y0
  (known orbit by positive spwalk).  There is no evidence that this lift escaped
  the known orbit in the allotted time.
* Total scratch is ~0.30 MB, well under 200 MB.  No tracked file was edited and
  no commit was made.

## Reproduce

```powershell
cd scratch/boolean-lift-round36
python scripts/01_characterization.py > results/characterization.log
python scripts/lift36.py > results/encoding_selftest.log
python scripts/03_run_arm.py --tag full_g42_fullhint_k0_s205 --variant full --solver glucose42 --seed 205 --maxtime 35 --perm 1 --shuffle 1 --rndphase 1 --block none --hint known1428:0
python scripts/03_run_arm.py --tag e2_g42_fullhint_Y0_s207 --variant e2_weight --solver glucose42 --seed 207 --maxtime 65 --perm 1 --shuffle 1 --rndphase 1 --block none --hint Y0
python scripts/04_cpsat_xor.py --tag e2_cpsat_s301 --variant e2_weight --seed 301 --maxtime 80 --workers 2
python scripts/05_structure.py
python scripts/06_verify_summary.py
```
