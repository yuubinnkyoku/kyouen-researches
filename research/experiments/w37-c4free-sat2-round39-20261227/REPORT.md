# c4free-sat2-round39 — hardened anchored-C5 SAT (task-188)

## Outcome

**UNSAT on the anchored induced-C5 problem, by an independently rebuilt reduced/strengthened encoding.** All **12/12** launched PySAT workers returned `UNSAT` (no `SAT`, no `TIMEOUT_OR_UNKNOWN`): CaDiCaL 1.9.5, CaDiCaL 3.0.0, Glucose 4.2.1, MergeSat 3.0 and MapleChrono. Wall-clock solver times were **72.223 s – 215.061 s**. No SAT model exists for these CNFs, so there is no seventh-orbit candidate from this worker. No DRAT proof was saved by this worker (proof optional; lead/c5-sieve has separate full-CNF UNSAT runs).

Together with c5-sieve's UNSAT on the full (unsimplified) anchored-C5 CNF, this gives independent confirmation across a different encoding. Under the tracked round37 facts used below, anchored UNSAT closes existence of any C4-free 2-cover.

## 1. Geometry and anchor

Clean-room geometry rebuilt from tracked round38 `geom.py` and `c4_gen.cpp` into this scratch only: 400 points / 400 isotropic lines of size 8 / degree56 collinearity graph; `c4_tuples.u16` has 960,400 unique induced C4 tuples. (`geom.py` reproduces the tracked geometry/adjacency hashes.)

Anchor cyclic C5: **(0, 7, 301, 58, 8)**, sorted `(0,7,8,58,301)`.
- Consecutive pairs all adjacent: `[1,1,1,1,1]`; all nonconsecutive pairs nonadjacent: five checks all 0. Hence induced C5.
- Intersection points of consecutive anchor edges: `[0, 103, 260, 8, 1]` (five distinct).
- Anchor point loads: five points load2 (saturated) and 30 points load1; remaining365 points load0.

## 2. Root unit propagation under the anchor

`anchor.py` applies only logical consequences of the original constraints plus the five positive anchor units: at-most-2/exact-2 per point and the 960,400 negative C4 clauses. Fixpoint after 2 rounds:

- forced true: exactly the five anchors; **forced false: 55 lines**; **unknown: 340 lines**, kept as compact variables `1..340`.
- Forced-false lines include the 30 other lines through the five saturated points and 25 lines blocked by C4/triangle resolution with anchors; no extra unit-positive lines were derived.
- Unknown lines by number/identity of adjacent anchors: 31 exclusive to each of the five anchors (`E_0..E_4`, 155 total) and 185 adjacent to no anchor. Every `E_i` line already has one selected anchor neighbour; every neutral line has zero.
- Residual point demands: 5 saturated points done; 25 points demand1 with 5 available, 5 demand1 with6 available; 70 demand2 with6, 215 demand2 with7, 80 demand2 with8 available. Total unknown incidences2720 = 340*8.
- C4 clauses after substituting fixed values: 509,445 four-unknown, 12,570 three-unknown, 695 two-unknown; 437,040 already satisfied by a forced-false literal; 650 fixed/satisfied rows. No all-true or unit C4 conflict.

## 3. CNF variants (`build_hardened.py`, `cnf_hardened_meta.json`)

All variants use compact variables1..340 for the unknown lines and PySAT `ITotalizer` auxiliaries (whose `rhs[k-1]` = "sum >= k" semantics was probed on small instances). Hashes are SHA-256 of the emitted DIMACS files.

| variant | nv | clauses | bytes | sha256 | added constraints |
|---|---:|---:|---:|---|---|
| `v0` | 340 | 539,035 | 11,042,415 | `96779953880db1d57a5327d69ecb037ea30fcea5bfe391376c9fdd4fce688caf` | residual exact2 point constraints + residual C4 clauses only |
| `v1_anchor6` | 890 | 540,540 | 11,062,911 | `f7b719923e48a5d3504189c2973745d7b457cb9c2f8a851fdfde3e59a8bbcad3` | five anchor-degree constraints `sum_{l in E_i} x_l = 6` (each anchor has degree8, two anchor neighbours, hence six outside neighbours) |
| `v2_deg` | 63,635 | 727,950 | 14,507,303 | `1d4820d2dfedcfa0a5a32ca544e7e197d98ad3f72d6272a7155e71f944ffb2ff` | per-vertex conditional exact degree: `x_l -> sum_{u in N_U(l)} x_u = 7` for `l in E_i`, `= 8` for neutral `l`; each via a totalizer over its 45–51 unknown neighbours |
| `v3_anchor6_deg` | 64,185 | 729,455 | 14,535,616 | `ff655caa5babfc0beb63f4e1985855b3b3fa5db647d278a9a54decf3322fb928` | `v1` + `v2` |
| `v4_anchor6_global95_deg` | 66,649 | 759,905 | 15,114,955 | `24e58171e34c8f98b458b80ae465db22c8aedbecb5b9e4deae92c35da5dd0832` | `v3` + global `sum_{l in U} x_l = 95` (760 remaining incidences / 8) |

`v0` clause count = 539,035: point constraints16,325 (r=1: 25 points5-avail +5 points6-avail; r=2: 70/215/80 points6/7/8-avail with at-most-2 triples and at-least-2 omitted clauses) + residual C4 clauses522,710. `v1` etc. are equisatisfiable strengthenings of `v0`; totalizers are deterministic extension encodings.

## 4. Portfolio (`run_on.py`, `launch.py`, `plan_wave1.json`, `results/*.json`)

Every worker loaded the named DIMACS file with PySAT, configured its seed, optionally set random original-variable phases over the 340 compact variables, and called `solve_limited(expect_interrupt=True)` under a 1200 s timer. All completed normally with UNSAT well below the limit. `get_stats()` is not exposed on the PySAT `Solver` build here (`stats_err` in each JSON); statuses/times are recorded, no conflict counts are claimed.

| tag | solver | CNF | seed/phase | result | solver time s |
|---|---|---|---|---|---:|
| `w1_v0_cad195` | CaDiCaL 1.9.5 | v0 | 1/default | UNSAT | 87.077 |
| `w1_v1_cad195` | CaDiCaL 1.9.5 | v1 | 2/default | UNSAT | 72.223 |
| `w1_v2_cad300` | CaDiCaL 3.0.0 | v2 | 3/default | UNSAT | 118.321 |
| `w1_v3_cad195` | CaDiCaL 1.9.5 | v3 | 4/default | UNSAT | 130.503 |
| `w1_v3_cad195_rand` | CaDiCaL 1.9.5 | v3 | 14/rand1 | UNSAT | 128.668 |
| `w1_v3_cad300` | CaDiCaL 3.0.0 | v3 | 6/default | UNSAT | 169.745 |
| `w1_v3_glucose_rand` | Glucose 4.2.1 | v3 | 10/rand3 | UNSAT | 119.307 |
| `w1_v3_merge_rand` | MergeSat 3.0 | v3 | 8/rand2 | UNSAT | 215.061 |
| `w1_v4_cad195` | CaDiCaL 1.9.5 | v4 | 5/default | UNSAT | 145.417 |
| `w1_v4_cad300` | CaDiCaL 3.0.0 | v4 | 7/default | UNSAT | 141.377 |
| `w1_v4_maplechrono` | MapleChrono | v4 | 11/default | UNSAT | 183.591 |
| `w1_v4_merge` | MergeSat 3.0 | v4 | 9/default | UNSAT | 177.425 |

The wave launcher and every worker exited rc0; `launch.py` printed `WAVE_DONE`. No `CANDIDATE_*.json` exists. The result files carry `status=UNSAT`, solver/CNF/seed/config and elapsed time; `summary.json` has the consolidated machine-readable roll-up.

## 5. Soundness audit and limitations

- The anchor is a verified induced C5. All reduction steps in `anchor.py` are propagation of the original exact-2 point constraints and original C4 prohibition clauses; no heuristic/guess is made. A fixed true/false assignment of a literal satisfies a clause or simplifies it; only clauses whose fixed literals do not satisfy them are emitted. Variables forced false are excluded everywhere.
- Reduced point encodings are exact: demand1 = one positive OR + pairwise negative clauses; demand2 = all negative triples + omitted-literal OR clauses. Residual C4 rows are emitted only when no forced-false literal already satisfies them.
- Strengthenings are logically implied: anchor degree6 (each anchor has8 selected neighbours total, two are its C5 neighbours), conditional selected-vertex degree7/8 in the unknown graph, and global unknown count95.
- This worker did not obtain a DRAT/LRAT certificate from PySAT. Its UNSAT is a conclusive solver return, not a timeout, and is replicated across five solver families and five encoding variants. It is not an exhaustive model count.
- No known C4-free model exists to use as a positive control on `v0`; Y0 is a valid 2-cover containing the anchor but is not C4-free (412 selected C4s), so it is not a model of the C4-prohibiting CNF. ITotalizer output semantics was separately tested on small instances.
- c5-sieve independently reports UNSAT on the full unsimplified anchored-C5 CNF from 13 solvers (lead message); that checks the simplification step above and is not the source of this worker's 12 results.

## 6. Global consequence (with tracked round37 inputs)

A C4-free 2-cover has selected graph 8-regular and triangle-free on100 vertices. Girth≥6 would require at least `2(1+7+49)=114>100` vertices, so it contains an induced C5. Tracked round37 exhaustively established all triangles concurrent (triangle-free for any 2-cover) and all induced C5s form one PSp(4,7) orbit; PSp preserves 2-covers and C4-freeness. Hence any C4-free 2-cover has a PSp image containing the chosen anchor and would satisfy the anchored CNFs, contradicting UNSAT. Therefore **no C4-free 2-cover (and no seventh orbit) exists**, subject to those tracked facts. This worker's direct newly machine-checked fact is the anchored UNSAT across the hardened encodings.

## 7. Files (all new, under `scratch/c4free-sat2-round39/` only; no commits/tracked edits)

`geom.py`, `c4_gen.cpp/.exe`, `c4_tuples.u16`, `geom_result.json`, `c4_gen_result.json`, `adj_400x7.u64`, `lines400.npy`; `anchor.py`, `anchor_stats.json`, `val_anchor.npy`; `build_hardened.py`, `cnf_hardened_meta.json`, `out/cnf_*.cnf`; `validate.py`, `run_on.py`, `launch.py`, `plan_wave1.json`, `results/*.json`, `logs/*`; `summarize.py`, `summary.json`, this `REPORT.md`.
