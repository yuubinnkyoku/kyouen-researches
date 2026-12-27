# c4free-sat-round38 — bounded direct SAT for C4-free 2-covers of W(3,7) (task-183)

## Outcome (honest)

**BOUNDED UNKNOWN.** No SAT model was found; no solver returned UNSAT; no DRAT proof was produced. Therefore this run does **not** decide whether a C4-free 2-cover (potential seventh PSp orbit) exists and does **not** prove that every 2-cover contains a C4. No candidate/outside-six object was found. All material is new, contained in `scratch/c4free-sat-round38/` (~69.2 MB), no commits and no tracked edits.

## 1. Exact geometry and C4 clause generation

- Clean-room W(3,7) from PG(3,7) symplectic form `B(x,y)=x0*y2-x2*y0+x1*y3-x3*y1` (`geom.py`). 400 points, 400 isotropic lines of size 8, 8 lines through each point.
- Adjacency: 400-line collinearity graph; degree 56, edges 11,200, triangles 22,400, nonconcurrent triangles 0. Adjacency file sha256 `e911e6008c43ee903f41273db32b9ffbda81dda71aed30884039a34656b5e00a`; geometry sha256 `41b2bac835417f764bb2efa44f8193d15df1f05603f6c19d73deb86c4d36a442`; bitwise equal to tracked round37 `adj_400x7.u64`.
- Induced C4 enumeration (`c4_gen.cpp`, clean-room algorithm over nonadjacent opposite pairs): **960,400** unique induced C4 tuples, 1,920,800 pair events (2 per C4), 68,600 nonedges; emitted twice-per-cycle logic and uniqueness checked. `c4_tuples.u16` = 7,683,200 bytes.
- Independent Python verification (`verify_c4.py`): same count 960,400 by a separate pair-counting loop, exact set equality with C++ tuples, all unique, sampled tuples induced degree [2,2,2,2], triangle count 22,400 all concurrent. Matches K3571's exact 960,400 count.
- Exactness of prohibition clauses: at-most-2 per point makes the selected graph triangle-free (all 22,400 full triangles are concurrent pencils); hence any selected 4-cycle is chordless, and forbidding all 4-subsets that are induced C4s of the full graph forbids exactly induced selected C4s.

## 2. Exact CNFs (`build_cnf.py`, `cnf_build.json`)

| variant | vars | clauses | composition | bytes | sha256 |
|---|---:|---:|---|---:|---|
| `cnf_exact2.cnf` | 400 | 986,000 | 22,400 at-most-2 ternary (all C(8,3) per point) + 3,200 at-least-2 length-7 (for each omitted line) + 960,400 C4 clauses (all 4-negative) | 20,544,193 | `4caa1f7801e02710003154e97350b4b287340fc7ae6b5638bf978bbed0ef6ae1` |
| `cnf_exact2_x0.cnf` | 400 | 986,001 | same + unit `x_0=1` (line 0 selected; symmetry-reduced) | 20,544,197 | `8bcca37099ce469b4bb207cb7cd130dc81f2fe1e81316a98932ca39d6b19450c` |
| `cnf_card100.cnf` | 7,376 | 1,149,378 | 22,400 at-most-2 ternary + 166,578 PySAT totalizer clauses for exact cardinality `sum x_l = 100` (6,976 aux vars) + 960,400 C4 clauses | 23,483,524 | `10dd8b7190b4590a625de85872190dae654b9b1f79dd4d51ffd5a4e21da05b96` |

In `exact2`, cardinality `|S|=100` is implied by the exact load 2 constraints (800 incidences / 8 points per line = 100); `card100` carries the explicit totalizer weight-100 cardinality instead of at-least-2 clauses. `exact2_x0` is sound for existence because PSp(4,7) is transitive on the 400 lines; a global UNSAT claim would additionally require checking this symmetry argument (not needed here since no UNSAT was obtained). No cardinality/graph-automorphism symmetry beyond `x_0=1` was applied.

## 3. Bounded PySAT portfolio (no SAT, no UNSAT)

All workers used PySAT 1.9.dev27 solvers loaded from the same CNF files. `portfolio.py` launches separate processes, monitors result files, kills at per-worker timeout, rolls up statuses. `run_one.py` writes per-tag result JSON; full rollups in `portfolio_summary.json` / `portfolio_wave1.log` / `portfolio_wave2.log`.

### Wave 1 (`plan_wave1.json`, 14 launched together, per-worker timeout 420 s)

| tag | solver | CNF | seed/phase | recorded result |
|---|---|---|---|---:|
| cadical195_exact2 | CaDiCaL 1.9.5 | exact2 | seed0 default | TIMEOUT (killed after 420.65 s), no result |
| cadical195_exact2_x0 | CaDiCaL 1.9.5 | exact2_x0 | seed3 default | TIMEOUT (420.70 s) |
| cadical300_exact2 | CaDiCaL 3.0.0 | exact2 | seed1 default | TIMEOUT (420.74 s) |
| kissat404_exact2 | Kissat 4.0.4 | exact2 | default | **CRASH/KILLED_OR_CRASH** after 5.53 s (worker left status RUNNING; process gone; no SAT/UNSAT) |
| kissat404_card100 | Kissat 4.0.4 | card100 | default | **CRASH/KILLED_OR_CRASH** after 3.13 s (worker left status STARTED/RUNNING; no SAT/UNSAT) |
| glucose42_exact2 | Glucose 4.2.1 | exact2 | rnd-seed1 | TIMEOUT (420.74 s) |
| glucose42_exact2_x0 | Glucose 4.2.1 | exact2_x0 | rnd-seed2, random-100 phases | TIMEOUT (420.78 s) |
| mergesat3_exact2 | MergeSat 3.0 | exact2 | default | TIMEOUT (420.78 s) |
| mergesat3_card100 | MergeSat 3.0 | card100 | default | TIMEOUT (420.81 s) |
| maplechrono_exact2 | MapleChrono | exact2 | default | TIMEOUT (420.84 s) |
| maplesat_exact2 | MapleSAT | exact2 | default | TIMEOUT (420.88 s) |
| cadical195_card100 | CaDiCaL 1.9.5 | card100 | seed5 default | TIMEOUT (420.93 s) |
| cadical195_exact2_pos | CaDiCaL 1.9.5 | exact2 | seed7, all-positive phase | TIMEOUT (420.96 s) |
| cadical195_exact2_rand50 | CaDiCaL 1.9.5 | exact2 | seed13, random-50 phases | TIMEOUT (420.99 s) |

### Wave 2 (`plan_wave2.json`, launched into the two cores freed by Kissat crashes, timeout 150 s)

| tag | solver | CNF | seed/phase | recorded result |
|---|---|---|---|---:|
| cadical300_exact2_x0 | CaDiCaL 3.0.0 | exact2_x0 | seed11 default | TIMEOUT (150.41 s) |
| maplecm_exact2 | MapleCM | exact2 | default | TIMEOUT (150.43 s) |

Note: workers are killed externally at timeout; Windows termination prevents collecting final solver statistics from the long runs. No SAT result file, no `CANDIDATE.json`, no UNSAT result and no proof file exist.

### Bounded conflict-budget diagnostic (`diag_stats.py`)

After the portfolio ended, CaDiCaL 1.9.5 on `cnf_exact2.cnf`, seed 42, `conf_budget=50000`, returned UNKNOWN in **44.433 s** (single worker, after portfolio): exact stats `{"restarts":268,"conflicts":50000,"decisions":55832,"propagations":2783380}`. This is a bounded diagnostic only, not a decision; it shows the instance is nontrivial for CDCL at this size/encoding and gives exact progress counters for one 50k-conflict slice.

## 4. Validation path prepared for any SAT model (`verify_model.py`)

Would check 100 distinct lines, every point load exactly 2, selected graph 8-regular triangle-free, induced C4 in selected graph = 0, all 960,400 full-C4 clauses have zero all-selected hits, induced C5 count (Moore bound requires ≥1), and automatic outside-known-six because K3571 gives per-cover induced C4 counts O1/O2=412, O3/O5=292, O4/O6=342. Never invoked for a real model because none was produced.

## 5. Files and limitations

Scratch files: `geom.py`, `geom_result.json`, `lines400.npy`, `adj_400x7.u64`, `c4_gen.cpp/.exe`, `c4_tuples.u16`, `c4_gen_result.json`, `verify_c4.py`, `c4_verify.json`, `build_cnf.py`, `cnf_build.json`, `cnf_*.cnf`, `run_one.py`, `portfolio.py`, `verify_model.py`, `diag_stats.py`, `diag_Cadical195_cnf_exact2.json`, `plan_wave1.json`, `plan_wave2.json`, `results/`, `logs/`, `portfolio_wave1.log`, `portfolio_wave2.log`, `portfolio_summary.json`, `summary.json`.

Limitations: bounded time only; no UNSAT proof; Kissat 4.0.4 through PySAT crashed on both tested CNFs (cause not diagnosed; other solvers ran normally); no symmetry beyond optional `x_0=1`; no exhaustive model count; no claim a C4-free 2-cover exists or is absent. A longer/restarted portfolio or Kissat/CaDiCaL native binary + proof checking would be needed for a decisive answer.
