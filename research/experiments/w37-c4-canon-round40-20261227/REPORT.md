# Round40 task-192 — H=order144 orbit ALLSAT / canonical augmentation (bounded, incomplete)

Status: **BOUNDED / INCOMPLETE. No exact total obtained. No outside-six-orbit witness found.
No completeness claim.** All new files are under `scratch/c4-canon-round40/`; no commits or
tracked edits were made.

## 1. Inputs and independent validation

Tracked round39 contains the explicit H tables (`H_144x400.u16`, `Hpoint_144x400.u16`,
`Hcand_144x372.u16`, `Hcand.npy`) but not the baseline residual inputs. The 118-solution
baseline and residual model were recovered verbatim from tracked
`research/experiments/w37-c4-enum-round38-20261227/`
(`enum_input.txt`, `anchor_stats.json`, `base_out.tsv`, `y0_cand_indices.txt`) and copied
into scratch. `model.py` parses the residual input and validates it:

- 372 candidate lines, 4 anchor lines `[0,7,329,16]`, residual demands `{0:4, 1:24, 2:372}`,
  sum demands 768 = 96*8.
- `H` consistency independently rechecked: all 144 rows are permutations; all 144×144
  products and all inverses remain in the listed set; `Hline[h](cand[j]) = cand[Hcand[h][j]]`;
  incidence preserved on every candidate/point; demands preserved on all 400 points.
- **118/118** baseline records: 100 distinct lines, contain all four anchor lines, every one
  of 400 points has load exactly 2 (reconstructed from `anchor_stats.json["lines"]`), zero
  invalid, zero duplicates.

## 2. H-orbit structure of the 118 baseline solutions (reproduced)

Canonicalizing each residual solution under the full H action reproduces round39's
`base_H_orbits.txt` exactly:

- per-emitted-solution orbit sizes **144:113, 72:4, 36:1** (stabilizer orders 1:113, 2:4, 4:1);
- **87 distinct H-orbits**; multiplicities **1:63, 17:2, 7:3**;
- distinct-orbit size distribution **144:82, 72:4, 36:1**;
- exact union of these 87 H-orbits = **12,132 raw completions**
  (82·144 + 4·72 + 1·36 = 12,132).
- Action is nonfree; `37296/144=259` is not the orbit count.

This also caught and corrected a scratch canonical-key implementation bug (comparing the
stacked 144×372 transform matrix instead of the minimum single row); the fixed key gives
87 orbits, confirming the tracked result. `model.py` contains the fixed version.

## 3. Exact H-orbit ALLSAT algorithm implemented

`orbit_sat.py` (PySAT, CaDiCaL195 incremental):

- Base CNF is the exact residual model: 372 variables, **20,712 clauses** (for each demand-1
  point one at-least-1 clause plus pairwise at-most-1; for each demand-2 point ternary
  at-most-2 clauses plus length-7 at-least-2 clauses).
- Set initial phases to a known valid solution (baseline last record); solver returns its
  orbit representative immediately.
- Every model `x` is validated exactly (`pmask @ x == d`). Its complete H-orbit is enumerated
  as the distinct rows `x[Hcand[h]]`, h=0..143; orbit size/stabilizer checked by
  `orbit_size * stab == 144`. Every distinct orbit member `y` is blocked by the clause
  `∨_{j:y_j=0} x_j ∨ ∨_{j:y_j=1} ¬x_j` (length 372).
- **Soundness/completeness:** each blocking clause excludes exactly the single full
  assignment `y`; the conjunction over the distinct orbit members excludes exactly the
  H-orbit of `x` and nothing else. Every true solution still remaining satisfies the base
  CNF and is found in some later iteration; UNSAT is reached iff no H-orbit remains. The sum
  over found orbits of (144/|Stab_H(x)|) would then be the exact raw completion count.

A failed first variant preloaded all 87 baseline orbits as blocks and used the last baseline
mask as phases; it emitted zero models in ~10 s because the phase seed was itself blocked.
The run reported here did not preload blocks and discovered orbits naturally.

## 4. Measured run

`python scratch/c4-canon-round40/orbit_sat.py --solver cadical195 --phases base_out.tsv
--out orbit_solutions.jsonl --log orbit_sat.log`, 1 core, against heavy machine contention:

| emitted orbit | orbit size | stab | solve time | cumulative raw weight | in baseline 87 orbits? | overlap Y0 |
|---|---:|---:|---:|---:|---|---:|
| 0 (baseline row117, tail) | 144 | 1 | 0.000 s | 144 | yes (row117) | 41 |
| 1 (new H-orbit) | 144 | 1 | 97.245 s | 288 | **no** | 39 |
| 2 (baseline row82) | 144 | 1 | 975.073 s | 432 | yes (row82) | 41 |

Total emitted **3 distinct H-orbits, raw weight 432**, all three independently validated as
full 100-line 2-covers. The fourth model did not arrive in >15 min; the job was killed at
the lead's finalize instruction (~06:35). Therefore:

- after the run, 88 H-orbits are explicitly known (87 baseline + 1 new H-orbit, emitted idx1);
- the new H-orbit is outside the 87 baseline H-orbits, but **not** claimed outside the six
  known PSp orbits (PSp classification of the new masks was not completed);
- **no exact total was reached; 37296 remains a conditional known-six-orbit target, neither
  confirmed nor exceeded.**
- Plain phase-seeded orbit-blocking CDCL exhibits a catastrophic slowdown after each orbit
  block (0 s → 97 s → 975 s); it is not a decisive enumeration engine at this scale.

`raw_allsat.py` (blocking single raw models instead of whole orbits) was prepared but not
run to any meaningful result before finalization; no counts from it are claimed.

## 5. Honest conclusion / what would be needed

- The group tables and baseline classification are sound and reusable; the orbit-blocking
  ALLSAT reduction is rigorously sound/complete, and its output records are valid.
- It was **not** fast enough: a decisive exact count still needs either (a) much stronger
  symmetry-breaking/canonical DFS with component memoization or a #DPLL/#SAT counter, or
  (b) a solver with robust restart/phase diversification and parallel orbit blocking where
  unknown orbits are found quickly, tightly integrated with known-orbit classification.
- No discrepancy with baseline/round39 was found. No exact total ≠37296 and no outside
  witness was observed; none is asserted.

## 6. Files (all new in scratch/c4-canon-round40)

- `model.py`: clean parser/validator, H consistency, fixed orbit canonicalization.
- `orbit_sat.py`: exact H-orbit ALLSAT implementation (described above); logs
  `orbit_sat.log`, `orbit_solutions.jsonl` (3 records).
- `finalize.py`, `summary.json`: independent validation/consolidation of emitted records,
  baseline stats, H checks.
- `raw_allsat.py`: unrun raw-model ALLSAT prototype.
- copies of tracked inputs: `enum_input.txt`, `anchor_stats.json`, `base_out.tsv`,
  `y0_cand_indices.txt`, `H_144x400.u16`, `Hcand_144x372.u16`, `Hpoint_144x400.u16`,
  `Hcand.npy`, `targets10080_labeled.txt`, `classify_walk.c`, `solver.cpp`, `enum_c4.cpp`,
  `derive_H.cpp`, `analyze_base_H.py`.
- minor scratch diagnostics: `debug_orbit.py`, `debug_orbit2.py`, `bench_cpsat.py`.
