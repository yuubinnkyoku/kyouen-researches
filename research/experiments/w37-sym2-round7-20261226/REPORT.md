# sym2-round7 — involution-invariant line-side 2-cover census (W(3,7))

Scratch-only study (no tracked edits/commits). All evidence here is finite computation/outputs under `scratch/sym2-round7/`.

## Result in one paragraph

**B_pseudo is much larger than the previously logged 1428 covers, and its full census is still incomplete, but every one of the 8894 distinct B_pseudo-invariant 2-covers found has only one of the three known graph profiles.** The 1200 s default run itself gave 4430 covers (time limit; first 1428 = tracked old log exactly, 3002 new masks). A partition into 7 forced cubes `x0,x1,x2` then **exhausted 6 of 7 cubes exactly (7280 covers total)**; only cube `000` timed out at 900 s with 1614 covers. Cubes are assignment-disjoint, so the union has **>= 8894** distinct verified covers; the only possible missing ones lie in cube `000`. The union contains all old 1428; **7466 masks are new beyond the logged 1428**, and the union's profile totals are `H_A=3548, H_B=2680, Y0_type=2666` (new: `H_A=2962, H_B=2252, Y0_type=2252`). **No fourth profile and no new profile was found.** Minimum overlap with Y0 over all 8894 is **5** (one new cube-000 cover); still no overlap <=4. Baseline min was 8 among new masks; old1428 min was 9.

A_inner_diag_a, A_inner_diag_b and D_class4 are **UNKNOWN**: our CP-SAT feasibility probes (210 s, 2 workers) returned UNKNOWN with 0 solutions, and HiGHS MILP time-limited without an incumbent. No nonexistence is claimed.

## Setup / fidelity

- Rebuilt the m=2 line-side quotient systems from tracked `research/experiments/w37-quotient-exact-20261206/quotient.py` and tracked `research/experiments/w37-invariant-m4-census-20261226/reps.py`; see `src/build_m2_systems.py` and `out/systems_m2_summary.json`.
- B_pseudo system: order4, 200 point orbits (all size2), 204 line orbits (196 size2 + 8 fixed), ncons201, terms1804, target |S|=100. The tracked old log's first three solution bitstrings reproduce identically in the rebuilt system, and its first 1428 solutions are exactly the old logged set. So bit order/semantics match.
- Compiled own binary from a copy of tracked `quotient_search.c`: `gcc -O3 -march=native -o bin/quotient_search.exe src/quotient_search.c`.
- Independent Python decoder/verifier `src/common.py`: rebuilds W(3,7) via tracked `quotient.py`; checks 100 distinct lines, all 400 point loads2, direct `lp` invariance; computes graph profiles as common-neighbor histograms **within the selected 100-line induced subgraph** (bitmask adjacency). Old-1428 profile counts `H_A586,H_B428,Y0type414` match the lead's numbers, confirming the profile convention.

## B_pseudo runs

### Default unforced (file/subset heuristic), 1200 s wall

`logs/B_default_1200.log`, `logs/B_default_1200.sol`. Started 14:36:04 JST, ended with `status time_limit`, `timeout 1`:
solutions4430, nodes35,723,413, entries89,257,984, conflicts54,287,896, max_depth28, elapsed1200.0058 s, nodes/s29,769 (CPU contention from other agents reduced rate; `--time-limit` is wall clock).
First 1428 outputs are the old logged1428; 3002 new masks all verified. New profiles `H_A1212,H_B920,Y0_type870`. Min Y0 overlap among new masks8. Every one of the 4430 is contained in the cube union (`out/B_fixed_census_union.json`).

### Exact cube partition

Root line equation0 is `x0+...+x7=2`; forcing `(x0,x1,x2)` partitions all solutions; the assignment `111` is immediately infeasible, leaving 7 feasible cubes. Each cube ran with default options and `--time-limit 900` on its own system (`systems/cubes/B_cube_*.txt`), launched 14:44:27 JST. Counts are exact when status=`exhausted`:

| cube x0x1x2 | status | solutions | old1428 in cube | new beyond old1428 | new profiles (A/B/Y) | nodes | elapsed_s |
|---|---|---:|---:|---:|---|---:|---:|
| 000 | **time_limit (incomplete)** | **1614** | 0 | 1614 | 572/504/538 | 19,582,153 | 900.118 |
| 001 | exhausted | 1808 | 0 | 1808 | 752/512/544 | 15,507,218 | 798.314 |
| 010 | exhausted | 2128 | 0 | 2128 | 872/624/632 | 17,765,117 | 851.210 |
| 011 | exhausted | 512 | 0 | 512 | 200/176/136 | 3,641,400 | 190.733 |
| 100 | exhausted | 2128 | 724 | 1404 | 566/436/402 | 17,882,604 | 827.399 |
| 101 | exhausted | 512 | 512 | 0 | — | 3,694,247 | 203.324 |
| 110 | exhausted | 192 | 192 | 0 | — | 1,051,665 | 20.828 |

- Six exact cubes: 1808+2128+512+2128+512+192 = **7280**.
- Cube000 partial lower bound: **>=1614**, status `time_limit`, timeout1, entries49,059,840, max_depth29, elapsed900.118 s.
- Union lower bound: **>=8894** distinct covers (cubes assignment-disjoint; no bit overlap; exact sum 7280+1614=8894). Only cube000 can contain further covers. Old1428 partition: 724 in cube100 +512 in cube101 +192 in cube110 =1428.
- All 8894: `H_A3548, H_B2680, Y0_type2666`; no other histogram. All new7466 verified directly; old1428 verified previously. No duplicate mask across cubes.
- Min Y0 overlap overall **5** (cube000; new). New-mask minima by cube: 000:5, 001:8, 010:8, 011:11, 100:8; old-only cubes n/a. No overlap<=4.
- Side note: C's `dp_calls` is Windows 32-bit `long` and overflowed cosmetically on long runs (e.g. cube000 prints negative); solution/node/entry/conflict/elapsed stats and all outputs are unaffected. `nodes_per_s` in exhausted cube logs is printed from final nodes/elapsed.

Artifacts: per-cube `logs/B_cube_*.log/.sol/.err`, per-cube analysis `out/analyze_B_cube_*.json`, baseline `out/analyze_B_default_1200.json`, old1428 `out/B_old1428_profiles.json`, aggregate `out/B_fixed_census_union.json`, log `logs/summarize_census.log`. Raw solution logs retained (~small, well under100MB).

## A_inner_diag_a, A_inner_diag_b, D_class4

Rebuilt quotient systems: A_a/A_b nvars232,ncons209,terms1896 (64 fixed lines/orbits size1,168 size2); D nvars225,ncons201,terms1825 (50 fixed line orbits,175 size2); C_outer nvars205 (not rerun; prior tracked unforced exhaustive0). All have trivial_fail=False, unconstrained=0. Line-side model has no forced variables.

Attempts (all returned **UNKNOWN / no solution**, none proves infeasibility):
- OR-Tools CP-SAT feasibility, 210 s limit, 2 workers, seed7, pure satisfaction: A_a UNKNOWN, 0 sol, elapsed215.657 s; A_b UNKNOWN, 0 sol, elapsed213.822 s; D UNKNOWN, 0 sol, elapsed215.814 s. (`logs/cpsat210_*.log`, `out/cpsat_r210_*.json`, launch around14:54:41 JST.)
- Earlier 10 s probe, 2 workers seed1: all UNKNOWN 0 sol (elapsed20.116/14.810/13.855 s including startup).
- SciPy/HiGHS MILP feasibility, zero objective, integrality all binary, 10 s time limit: all status1 "Time limit reached", primal none/no incumbent, elapsed26.765/25.635/26.290 s (includes Python startup); see `out/highs_probe_*.json`.
- HiGHS 70 s limit runs launched 15:00:16 JST finished: all status1 "Time limit reached", primal none/no incumbent, elapsed74.274 s (A_a), 74.153 s (A_b), 74.413 s (D); `logs/highs70_*.log`, `out/highs_milp70_*.json`.
- Earlier C 120 s 0-solution runs quoted in task context are not ours; here they remain not exhausted. **Verdict for A,D: UNKNOWN, no invariant m2 cover found, no proof of absence.** Together with prior odd-prime exhaustive and C_outer exhaustive, no new symmetric profile/candidate was obtained in this round.

## Reproduction

From repo root (PowerShell), `python -m` scripts are plain Python3 with numpy/scipy/ortools:
1. `gcc -O3 -march=native -o scratch/sym2-round7/bin/quotient_search.exe scratch/sym2-round7/src/quotient_search.c`
2. `python scratch/sym2-round7/src/build_m2_systems.py`
3. `python scratch/sym2-round7/src/generate_cubes.py`
4. Run binary e.g. `scratch/sym2-round7/bin/quotient_search.exe scratch/sym2-round7/systems/cubes/B_cube_000.txt --time-limit 900 --sol-out scratch/sym2-round7/logs/B_cube_000.sol > scratch/sym2-round7/logs/B_cube_000.log 2> ...err` for each cube; baseline omit forced.
5. `python scratch/sym2-round7/src/analyze_known.py`; for any `.sol`: `python scratch/sym2-round7/src/analyze_new.py <sol> --tag <tag>`.
6. `python scratch/sym2-round7/src/summarize_census.py`.
7. A/D probes: `python scratch/sym2-round7/src/solve_cpsat.py <cell> --time-limit 210 --workers 2 --seed 7 --tag <tag>`; `python scratch/sym2-round7/src/solve_highs.py <cell> --time-limit 70 --tag <tag>`.
