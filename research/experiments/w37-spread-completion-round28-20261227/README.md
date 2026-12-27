# scratch/spread-completion-round28

Round28 / task-130: exact spread-completion census of the two explicit
partial-spread a=24 incidence trades tracked in
`research/experiments/w37-trades25-20261226/output/`.
Scratch-only; no commits and no tracked edits. Approx. 0.3 MB total.

## Headline

**There are exactly ZERO spread completions for every side (four in total):
first trade A and R, second trade A and R.** The negatives are complete
finite exhaustion, not timeouts:

| trade side | lines skew to all 24 side lines (candidates) | remaining 208 points covered by candidates | remaining points on no candidate | exact-cover completions (DLX = bitmask = CP-SAT) |
|---|---:|---:|---:|---:|
| first_A | 16 | 112 | 96 | **0** |
| first_R | 16 | 112 | 96 | **0** |
| second_A | 2 | 16 | 192 | **0** |
| second_R | 2 | 16 | 192 | **0** |

A full spread containing one side needs 26 further distinct pairwise-skew
lines. For the first trade only 16 candidate lines exist (and 96 remaining
points are on none of them); even the largest pairwise-skew candidate subset
has only 14 lines and covers at most 112 points. For the second trade only 2
candidate lines exist (`257,263`), covering 16 points; 192 remaining points
are on none. Candidate sets coincide for A and R of each trade because both
sides cover the same 192-point support and a candidate is just a line disjoint
from that support.

Therefore R-completions and A-completions are both empty for both trades:
there are **no completion pairs**, no `c=|S_R∩S_A|` values, no trade volumes
`50-c`, **no new trades of volume 25..49**, and **no c=0 union 2-cover**.
The original a=24 trades pass the independent signed-incidence check
(`sum_p |inc_A-inc_R| = 0`).

Both enumerators (Knuth DLX and bitmask exact cover) and an independent C++
DLX/bitmask implementation return 0 solutions and complete tree at the root
(node count 1); OR-Tools CP-SAT reports INFEASIBLE via a degree-zero point.

## Positive controls

The same pipeline on four 24-line subsets of explicit tracked full spreads
(round6 `spread-pack` catalogue, host spread indices 231, 816, 327, 1089)
with 26, 28, 30 and 32 candidates finds exactly 1 completion each, recovers
the seeded host spread, and DLX / bitmask / C++ agree solution-for-solution
(nodes 27). These controls also show that an unqualified "`7 | a` for every
extendable partial spread" claim is false: they are extendable partial spreads
of size 24; see REPORT §5 for the concrete counterexample to the Muse round28
headline. Our exact negative does not rely on that claimed modular condition.

## Files

| path | role |
|---|---|
| `REPORT.md` | full evidence, input validation, candidate lists, proof of obstruction, conditional volume bound, controls, limits, hashes, reproduction |
| `README.md` | this index |
| `source/census.py` | primary Python: geometry/input verifier, DLX, bitmask enumerator, CP-SAT check, candidate graph, skew-subset brute force, positive controls |
| `source/dump_jobs.py` | exports integer geometry/job file for C++ from tracked sources |
| `source/verify.cpp` / `source/verify.exe` | independent C++17 DLX/bitmask/skew-subset checker and compiled binary |
| `source/crosscheck.py` | compares Python and C++ JSON results field-by-field |
| `source/probe.py` | initial diagnostic probe |
| `results/census_results.json` | complete detailed results (all side/input/control fields) |
| `results/summary.json` | compact summary |
| `results/cpp_results.json`, `results/cpp_run.log` | independent C++ output and log |
| `results/crosscheck_results.json` | `crosscheck_passed=true` record |
| `results/census_run.log`, `results/compile.log` | captured Python run / C++ compile output |
| `results/geometry_lines.txt`, `results/jobs_input.txt` | derived C++ inputs (geometry dump and job lines) |

## Reproduce

From the repository root in PowerShell:

```powershell
python scratch/spread-completion-round28/source/census.py
python scratch/spread-completion-round28/source/dump_jobs.py
g++ -O2 -std=c++17 -Wall -Wextra scratch/spread-completion-round28/source/verify.cpp -o scratch/spread-completion-round28/source/verify.exe
.\scratch\spread-completion-round28\source\verify.exe scratch\spread-completion-round28\results\geometry_lines.txt scratch\spread-completion-round28\results\jobs_input.txt scratch\spread-completion-round28\results\cpp_results.json scratch\spread-completion-round28\results\cpp_run.log
python scratch/spread-completion-round28/source/crosscheck.py
```

## Limits

Exact for the four explicit sides of the two tracked trades (and, by
symplectic/similarity group action preserving skew spreads and completion
counts, for all their collineation images). Other a=24 trades/supports not
equivalent to these two, general existence of a>=25 trades elsewhere, and
Y0/asymmetric-2-cover questions are outside this task and not claimed.
