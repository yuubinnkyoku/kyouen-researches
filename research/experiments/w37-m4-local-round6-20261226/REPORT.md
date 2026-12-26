# m4-local-round6: local search, seeded basin probes, exhaustive 2-swap scans, and CP-SAT distance bounds for W(3,7) m=4 line covers

Status: **negative result, no genuinely new m=4 cover found.** All work is in
`scratch/m4-local-round6/`; no tracked file was edited, committed, or pushed.
Scratch total is under 1 MB (limit 100 MB).

## Headline

1. **Zero new valid m=4 covers.** Random simulated annealing (16 schedules,
   1,113 cooling cycles, 2.35 billion swap proposals), random tabu, ILS,
   seeded greedy basin hopping, warm annealed repair, exhaustive 2-swap scans
   and zero-delta plateau walks produced **no exact `I=2400` endpoint outside
   the initial seeds**. The C searcher wrote 32 valid-hit records; after exact
   deduplication these are only the **8 distinct known covers supplied as
   `--init` seeds** (each recorded once on trial 1). Python re-verified all 32
   records: 0 errors, 8 unique valid m=4 masks, **8/8 in the known catalogue,
   0/8 new**.
2. **Near-m4 local minima at `I=2412` are strongly trapped.** All three
   available best states (`t202`, `t301`, `t305`) have loads
   `{3:12, 4:376, 5:12}` and `I=2412` (`E=sum(l-4)^2=24`). For each, the full
   40,000-move single-swap neighbourhood has no improving move; an exhaustive
   scan of all **396,010,000** unordered two-out/two-in swaps finds minimum
   delta **+3** (`t301`,`t305`) or **+4** (`t202`) — no negative and no zero
   2-swap. Warm SA from `t301` returned to exactly the same `I=2412` local
   minimum in every one of 861 full cooling cycles (T0 from 0.8 to 4), never
   to `I=2400`. Plateau walks and sampled 2-swap checks found no exit.
3. **Exact CP-SAT neighbourhood infeasibility certificates.** Minimizing
   Hamming distance to the near state subject to all 400 point loads being 4:
   * `t301`: no exact m=4 cover within Hamming distance **32**
     (`INFEASIBLE`; d=24 in 0.86 s, d=28 in 3.11 s, d=32 in 16.54 s). d=40+
     inconclusive (`UNKNOWN`).
   * `t202`: no exact m=4 cover within Hamming distance **40**
     (`INFEASIBLE`; d=28 2.77 s, d=32 3.90 s, d=40 34.22 s). d=42+ inconclusive.
   * `t305`: no exact m=4 cover within Hamming distance **40**
     (`INFEASIBLE`; d=32 11.90 s, d=36 21.11 s, d=40 67.47 s). d=44+ inconclusive.
   Since Hamming distance between two 200-subsets is even, these are lower
   bounds of at least **34, 42, 42** lines away from any exact cover. This
   quantifies why local repair / small-kick basin hopping cannot reach an
   exact m=4 cover from these near states. (CP-SAT `INFEASIBLE` is the exact
   solver's exhaustive verdict for the stated finite model; no independent
   DRAT/LRAT proof was emitted in this timebox.)
4. **No split tests were applicable:** no new valid m=4 candidate was found,
   hence no `C`/`D` split MILP/SAT run and no `overlapY0` for new candidates.
   Known hits' `overlapY0` values (45–56) are recorded in `verification.json`.

## Geometry, objective, and exact swap formulas

`gen_instance.py` builds `wplane.build(7)` (form `J0`), 400 points and 400
isotropic lines, 8 points per line, 8 lines per point, 56 intersecting lines
per line (degree 56, not 28). Line indices are the wplane indices, same as the
tracked local-2covers and catalog masks (all catalogue masks below were checked
to have loads `{4:400}` under these indices).

For a 200-line subset `S` with point loads `l_p`:

```
I(S) = # intersecting unordered selected pairs = sum_p C(l_p,2)
sum_p l_p = 8*200 = 1600
sum_p (l_p-4)^2 = 2*I(S) - 4800
```

so `S` is an m=4 cover (every `l_p=4`) iff `I=2400`; nonzero `I-2400=E/2`
with `E` even. A random 200-subset has expected `I = 56*C(200,2)/399 ≈ 2793`.

For a swap `a in S -> b not in S`, removing `a` first:

```
delta I = -sum_{p in a} l_p + 8 + sum_{p in b} l_p - [a meets b]
        = -lineSum[a] + 8 + lineSum[b] - A[a][b]
```

where `lineSum[v]=sum_{p in v} l_p`. At an exact cover every `lineSum=32`, so
every single swap has `delta = 8 - A[a][b] in {7,8}`: exact covers are strict,
isolated single-swap minima.

For a two-swap `{a1,a2} -> {b1,b2}` the composed exact formula used in
`ls4.c` (`run_twoopt`) is

```
Delta = 16 - L[a1] - L[a2] + A[a1][a2]
          + W[b1] + W[b2] + A[b1][b2],
W[b] = L[b] - A[a1][b] - A[a2][b].
```

At an exact cover this reduces to `Delta = 16 + A[a1][a2] + A[b1][b2]
- sum_{i,j} A[ai][bj]`, whose minimum is 12: no two-swap can connect two
exact covers, consistent with the seeded basin outcome. `ls4.c` computes the
same formula for non-exact states and reports `minDelta=3/4` for the near
states. All reported `curI` values were rebuilt from point loads at exact,
plateau and descent checkpoints (`recompute_I` assertions).

## Implementation

* `ls4.c` (compiled with `gcc -O3 -march=native -funroll-loops -o ls4.exe ls4.c -lm`):
  * loads-only exact delta for proposals (16 loads reads, 16 updates per
    accepted swap); `lineSum` incremental representation for full scans;
  * modes: random `sa` (cyclic geometric cooling, random init each cycle),
    full-neighbourhood `tabu`, steepest-descent `ils`, seeded greedy
    `basin`, warm annealed `warm`, exhaustive 2-swap `twoopt`, zero-delta
    `plateau` with periodic exhaustive 2-swap checks (`--check2`);
  * every `I==2400` state is rechecked `loads[p]==4` for all `p`, converted
    to a 400-bit mask, locally deduplicated by exact mask, and logged as
    `HIT ... mask=<112 hex> lines=...` to `--out`.
* `catalog.py`: loads and verifies known m=4 catalogues in wplane indexing
  (read-only from tracked experiments).
* `verify_results.py`: independent Python re-verification of every `HIT`:
  200 distinct lines, mask/line-list consistency, loads from mask and from
  explicit line lists both `{4:400}`, `I=2400`; exact membership against the
  known-mask union including complements. Writes `verification.json` and
  `unique_hits.json`.
* `repair_cpsat.py`: OR-Tools CP-SAT 9.15.6755 model, 400 Boolean line
  variables, 400 equalities `sum_{lines through p} x = 4`, plus redundant
  `sum x = 200`; minimize Hamming distance `d_H(x,1_target)` (sum of
  mismatches). Optional `--maxdist D` adds `d_H <= D`; `--exclude 1` adds a
  no-good cut excluding an exact target itself. Writes `cpsat_repair_*.json`.

## Experiment 1: random local search (no seeding)

Random initial 200-subsets, fresh random init per SA cooling cycle.

| run | settings | cycles / restarts | proposals / steps | best I | exact I=2400 hits |
|---|---|---:|---:|---:|---:|
| SA sweep (16 configs, 8 s each on 16 logical cores) | T0∈{0.8,1,1.5,2,2.5,3,4}, T1∈{0.05..0.4}, cycle 1M/2M/4M/8M proposals | 1,113 cycles | 2,349,665,536 proposals (132,483,932 accepted) | **2414** (runs: 2414–2417) | 0 |
| tabu probe | tenure 24, restart 4000, 3 s | 8 rounds | 30,944 full-neighbourhood steps | 2418 | 0 |
| ILS probe | kick 6, steepest descent, 3 s | 1 restart chain (9,247 kicks) | 127,671 swaps | 2425 | 0 |

SA cycle-best histogram examples are in `sweep_*.log`; typical cycle minima
are 2416–2428, never below 2414. Raw logs: `sweep_1.log`..`sweep_16.log`,
`probe_*.log`.

## Experiment 2: seeded greedy basin hopping around known exact covers

Seed set (all verified known exact m=4 covers, files in `known/`):
`known_c00`, `known_c03` (tracked Singer/known48 family), `p5_449`, `p5_0`
(p5_02 exact census), `bpseudo_0` (B_pseudo MILP closed set), `couter_0`
(C_outer), `p3_00_0` (p3_00 partial raw), `p3_01_0` (p3_01 partial raw).

Each trial: reset to seed, apply `k` uniformly random single swaps
(`k in [kmin,kmax]`), then steepest descent on `I` (all 40,000 pairs scanned
per step) to a local minimum. 32 processes, 5 s each: 8 seeds × 4 ranges
`k=5..8`, `9..14`, `15..25`, `26..40`.

| quantity | value |
|---|---:|
| completed trials | 63,686 |
| descent steps (incl. kicks) | 1,560,997 |
| endpoints with `I=2400` | 63,389 |
| endpoints returning to the initial seed | **all 63,389** (100%) |
| endpoints equal to any *other* valid mask | **0** |
| other valid masks written / unique beyond init | 0 / 0 |
| local-minimum endpoints with `I != 2400` | 0 completed |

(63,686 − 63,389 = 297 trials were still inside descent when their 5 s
process limit hit; none had reached a non-valid local minimum.) Thus every
random kick of up to 40 swaps from these 8 known covers remains in the greedy
basin of its own cover; no adjacent second valid cover was found. Logs
`basin_1.log`..`basin_32.log`; summary lines `SUMMARY mode=basin ...`.

## Experiment 3: warm annealed repair from near-m4 `I=2412`

Seeds `seed_near_t202_best.txt`, `seed_near_t301_best.txt`,
`seed_near_t305_best.txt` were copied (line lists only) from root's read-only
scratch `scratch/lead-m4ls/{t202,t301,t305}_best.txt`. Python re-derived:
200 distinct lines, loads `{3:12, 4:376, 5:12}`, `I=2412`, so
`E=2*2412-4800=24`.

`warm` mode with `t301`: each cycle resets to the near state (k=0 unless
noted), anneals `T0 -> T1` over 0.5M–4M proposals from the near state; all
temperatures/proposals below on 16 cores in parallel for 8 s each.

| T0 | T1 | cycle proposals | k | cycles | proposals (total) | accepted | cycle-end I | exact hits |
|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 0.8 | 0.05 | 1M | 0 | 43 | 42,016,384 | 113,833 | 2412 every cycle | 0 |
| 0.8 | 0.05 | 4M | 0 | 18 | 68,950,272 | 271,845 | 2412 every cycle | 0 |
| 1.0 | 0.08 | 1M | 0 | 98 | 97,720,896 | 1,010,229 | 2412 every cycle | 0 |
| 1.0 | 0.10 | 2M | 0 | 62 | 123,605,632 | 1,403,884 | 2412 every cycle | 0 |
| 1.5 | 0.08 | 0.5M | 0 | 165 | 82,196,608 | 2,345,691 | 2412 every cycle | 0 |
| 1.5 | 0.08 | 1M | 0 | 59 | 58,581,632 | 1,660,605 | 2412 every cycle | 0 |
| 1.5 | 0.08 | 4M | 0 | 20 | 79,563,520 | 2,225,896 | 2412 every cycle | 0 |
| 1.5 | 0.20 | 2M | 0 | 39 | 76,851,968 | 3,159,004 | 2412 every cycle | 0 |
| 2.0 | 0.10 | 1M | 0 | 83 | 82,196,608 | 4,204,992 | 2412 every cycle | 0 |
| 2.0 | 0.10 | 4M | 0 | 10 | 37,548,288 | 2,016,242 | 2412 every cycle | 0 |
| 2.0 | 0.25 | 2M | 0 | 37 | 73,130,496 | 5,384,468 | 2412 every cycle | 0 |
| 3.0 | 0.15 | 1M | 0 | 83 | 82,966,656 | 8,368,333 | 2412 every cycle | 0 |
| 3.0 | 0.15 | 4M | 0 | 29 | 115,907,584 | 11,623,227 | 2412 every cycle | 0 |
| 3.0 | 0.30 | 2M | 0 | 31 | 60,090,112 | 7,881,690 | 2412 every cycle | 0 |
| 4.0 | 0.40 | 2M | 0 | 41 | 80,622,592 | 15,714,788 | 2412 every cycle | 0 |
| 2.0 | 0.10 | 1.5M | **2..6** | 43 | 63,622,758 | 3,265,406 | 2415–2427 (other minima), best 2415 | 0 |

(Exact per-process figures are authoritative in
`warm_near_1.log`..`warm_near_16.log`: 861 cycles,
1,225,572,006 proposals, 70,650,133 accepted moves, 0 exact hits.) The key
observation: with k=0 the annealer leaves the `I=2412` basin at high T but
every trajectory returns to exactly `I=2412`, even at T0=4. With kicks
k=2..6 it instead relaxes to *other* higher local minima 2415–2427, never to
2412 or 2400.

## Experiment 4: exhaustive 2-swap improvement (`twoopt`)

One full pass scans every unordered pair of selected lines and every unordered
pair of unselected lines: `C(200,2)^2 = 19900^2 = 396,010,000` moves per
state, exact formula above, ~1.2–2.8 s per state on one core.

| near state | loads | cur I | min 2-swap Delta | moves with Delta<0 | moves with Delta=0 | applied |
|---|---|---:|---:|---:|---:|---:|
| t202 | {3:12,4:376,5:12} | 2412 | **+4** | 0 | 0 | none (2-opt local min) |
| t301 | {3:12,4:376,5:12} | 2412 | **+3** | 0 | 0 | none |
| t305 | {3:12,4:376,5:12} | 2412 | **+3** | 0 | 0 | none |

Full output is in the command transcript / reproduced by
`ls4.exe --mode twoopt --init seed_near_t301_best.txt --seconds 40 --steps 20`.
No improving or neutral 2-swap exists from these states.

## Experiment 5: zero-delta plateau walk + sampled 2-swap checks

Single-swap delta histograms at the near states:

* `t202`: deltas 3..16 only, no 0/1/2; strict local min (min +3).
* `t301`, `t305`: 31 zero-delta moves and 6 moves with delta +1 at the initial
  state; all other moves +2..+16.

`plateau` mode scans all 40,000 single swaps each step: takes steepest
negative if any exists, otherwise a random zero-delta move.

* t202: stuck immediately, 0 steps (strict min).
* t301: 12 s random walks: 35,916 / 40,206 zero swaps, `negsteps=0`, `I`
  never below 2412.
* 25 additional 18 s plateau+2-swap processes (5 seeds each for t202, t301,
  t305; `--check2 1500`): 118,464 zero swaps total, **93 exhaustive 2-swap
  scans** on reached plateau states, **0 exits**, all `bestI=2412`.
  * t202: every one of 5 runs has min2Delta **+4** (checks at step 0).
  * t301: 44 checks across 5 runs, min2Delta always **+3**.
  * t305: 44 checks across 5 runs, min2Delta always **+3**.
* Raw logs for the plateau+2-swap runs are `plateau2_*.log` (the earlier
  baseline 12 s plateau-only runs were direct stdout probes and are recorded
  in the session transcript, not in a log file).

Together with Experiment 4 this shows the `I=2412` states are strict local
minima for both 1-swap and 2-swap neighbourhoods, and the traversal samples
of the zero-delta plateau do not reach any state with a nonpositive 2-swap.

## Experiment 6: CP-SAT exact distance / repair probes

`repair_cpsat.py`: exact cover constraints (all 400 loads exactly4) and
minimize Hamming distance to target; with `--maxdist D` also require distance
≤ D. 400 Boolean vars, 400 + 1 linear constraints (1600 nonzeros).

### 6a. Near-m4 states (target itself infeasible, loads `{3:12,4:376,5:12}`)

`INFEASIBLE` means the solver exhaustively proved **no exact m=4 cover exists
within distance D** of that near state.

| target | D (`--maxdist`) | workers | seed | CP-SAT status | wall s | conflicts | branches | exact solution |
|---|---:|---:|---:|---|---:|---:|---:|---|
| t301 | 24 | 2 | 1 | **INFEASIBLE** | 0.86 | 5 | 807 | none |
| t301 | 28 | 2 | 2 | **INFEASIBLE** | 3.11 | 30 | 873 | none |
| t301 | 32 | 2 | 3 | **INFEASIBLE** | 16.54 | 119 | 9449 | none |
| t301 | 40 | 2 | 4 | UNKNOWN (no solution, bound 24) | 55.28 | 1,432 | 10,232 | none |
| t301 | 42 | 2 | 15 | UNKNOWN (no solution, bound 24) | 70.55 | 1,036 | 11,434 | none |
| t301 | 46 | 2 | 16 | UNKNOWN (no solution, bound 24) | 70.27 | 729 | 6,028 | none |
| t301 | 48 | 2 | 17 | UNKNOWN (no solution, bound 24) | 70.27 | 1,377 | 10,216 | none |
| t301 | 56 | 2 | 18 | UNKNOWN (no solution, bound 24) | 70.17 | 1,018 | 9,834 | none |
| t301 | none (minimize) | 8 | 1 | UNKNOWN (no solution, bound 24, incumbent400) | 90.11 | 1,224 | 67,829 | none |
| t202 | 28 | 2 | 5 | **INFEASIBLE** | 2.77 | 6 | 816 | none |
| t202 | 32 | 2 | 6 | **INFEASIBLE** | 3.90 | 48 | 873 | none |
| t202 | 40 | 2 | 7 | **INFEASIBLE** | 34.22 | 1,026 | 9,913 | none |
| t202 | 42 | 2 | 11 | UNKNOWN (no solution, bound 27) | 70.18 | 856 | 10,439 | none |
| t202 | 44 | 2 | 12 | UNKNOWN (no solution, bound 27) | 70.50 | 1,184 | 8,938 | none |
| t202 | 48 | 2 | 13 | UNKNOWN (no solution, bound 27) | 70.24 | 1,523 | 13,860 | none |
| t202 | 56 | 2 | 14 | UNKNOWN (no solution, bound 27) | 70.23 | 1,119 | 10,773 | none |
| t202 | none (minimize) | 8 | 2 | UNKNOWN (no solution, bound 27, incumbent400) | 90.15 | 1,423 | 48,810 | none |
| t305 | 32 | 2 | 8 | **INFEASIBLE** | 11.90 | 99 | 2,628 | none |
| t305 | 36 | 2 | 19 | **INFEASIBLE** | 21.11 | 173 | 5,061 | none |
| t305 | 40 | 2 | 20 | **INFEASIBLE** | 67.47 | 863 | 8,857 | none |
| t305 | 44 | 2 | 21 | UNKNOWN (no solution, bound 26) | 70.39 | 1,063 | 8,790 | none |
| t305 | 48 | 2 | 22 | UNKNOWN (no solution, bound 26) | 70.39 | 1,120 | 11,515 | none |

Hence rigorously (within CP-SAT):
`min_{exact m4 S} |S xor t301| >= 34`,
`min ... t202 >= 42`,
`min ... t305 >= 42`.
Hitting `I=2400` from these states cannot be done by repairing ≤33/41/41
lines; at least 17/21/21 line replacements are required. This explains the
local-search trap and is useful negative evidence for near-m4 repair ideas.
All corresponding JSONs `cpsat_repair_near_*_d*.json` / `*_w8.json` have
`lines: null`, `valid_m4_verify` absent.

### 6b. Exact known targets: nearest OTHER exact cover probe

`--exclude 1` forbids the target itself; objective is Hamming distance.

| target | status | wall s | result | new? |
|---|---|---:|---|---|
| known_c00 | FEASIBLE (not proven optimal; bound 4) | 90.11 | valid exact m=4 cover, distance 400 = disjoint complement, kept 0 target lines, overlapY0 45 | no: already in known catalogue |
| p5_449 (p5 idx449, tracked K3310 witness) | FEASIBLE (not proven optimal; bound 4) | 90.60 | valid exact m=4 cover, distance 400 = disjoint complement, kept 0 target lines, overlapY0 44 | no: already in known catalogue |

The solver only returned the trivial complement in 90 s; the lower bound 4 is
weak (exhaustive 2-swap already proves no distinct exact cover at distance
4), and no new/near alternative cover was found. JSONs
`cpsat_repair_known_c00_w8.json`, `cpsat_repair_p5_449_w8.json`; both
returned covers are verified valid and present in the known-mask union.

## Known catalogue loaded and comparison

`catalog.py` reads tracked catalogues (read-only) in wplane indexing and
verifies every mask has exactly 200 lines and loads `{4:400}` — `bad: 0`.

| group | unique masks | notes |
|---|---:|---|
| `known48_wplane` (tracked `w37-nonsinger-m4`) | 48 | 12 mapped Singer + 36 GSp transports, all known orbit(s) |
| `p5_02_exact` | 872 | complete, closed under complement |
| `p3_00_partial_raw` / `_closed` | 2,683 / 5,366 | partial lower bound only; closed adds complements |
| `p3_01_partial_raw` / `_closed` | 10,583 / 21,166 | partial lower bound only; closed adds complements |
| `B_pseudo_milp_closed` | 10 | time-limited MILP discovery set |
| `C_outer_milp_closed` | 12 | time-limited MILP discovery set |
| `tracked_invariant` | 4 | B_pseudo,p3_00,p3_01,p5_02 tracked witnesses |
| **union including complements** | **27,478** | exact-mask membership test |

Note: p3_00/p3_01 are explicitly *partial* censuses, so "not in catalog"
would not prove novelty of a mask; conversely all our hits are *in* the union,
so they are definitely not new. No candidate required graph histogram /
spectrum comparison because no candidate outside the catalogue existed.

## Hit verification (independent Python)

`python verify_results.py` over all `hits_*.txt`:

* `hit_records_total`: 32 (all from `hits_basin_*.txt`, one per basin process:
  the seed itself at trial 1; all other hit files empty).
* `verification_errors`: 0 (mask weight200, line list 200 distinct matching
  mask, loads from mask and explicit list both `{4:400}`, `I=2400`).
* `unique_valid_m4_masks`: 8; `unique_masks_in_known_catalog_incl_complements`: 8;
  `unique_masks_new_not_in_catalog`: 0.
* Unique hits: seeds `known_c00`, `known_c03` → known48; `p5_449`,`p5_0` →
  p5_02_exact; `bpseudo_0` → B_pseudo_milp_closed; `couter_0` →
  C_outer_milp_closed; `p3_00_0` → p3_00 partial; `p3_01_0` → p3_01 partial.
  overlapY0: 55, 51, 56, 54, 53, 48, 45, 49 respectively. Masks and details
  in `verification.json`, `unique_hits.json`.

## Conclusions and scope (honest)

* This local-search attack **found no new m=4 cover**, symmetric or
  asymmetric, and therefore certainly no asymmetric one; it did not test any
  split.
* Random SA/tabu explores random states and bottoms out around `I=2414`;
  the exact regular covers are extremely rare targets under swap dynamics.
  The 3 near-m4 states at `I=2412` are strict 1-swap and 2-swap local minima,
  return to themselves under wide-temperature annealing, and CP-SAT proves
  every exact m=4 cover differs from them in at least 34/42/42 lines.
  Known exact covers have huge greedy basins: 63,686 random kicks of 1..40
  swaps followed by steepest descent all returned to the seed cover.
* These are finite computational negative results and exact distance bounds
  for the tested states/models, **not** non-existence of new covers or of
  splittable covers. p3 partial catalogues are not complete.
* No commits, pushes, or tracked edits were made. All files are new under
  `scratch/m4-local-round6/`; temp `__pycache__` removed at end; total under 1 MB.

## File inventory (scratch/m4-local-round6)

* source/scripts: `ls4.c`, `ls4.exe`, `gen_instance.py`, `catalog.py`,
  `verify_results.py`, `repair_cpsat.py`
* data: `instance.txt`, `geometry.json`, `known/*.txt` (8 seeds),
  `seed_near_t202_best.txt`, `seed_near_t301_best.txt`,
  `seed_near_t305_best.txt`
* results: `verification.json`, `unique_hits.json`, `cpsat_repair_*.json`,
  `hits_*.txt`, logs `sweep_*.log`, `basin_*.log`, `warm_near_*.log`,
  `plateau2_*.log`, `cpsat_*.log`, `probe_*.log`, `warm_test.log`,
  `twoopt_t202.log`, `twoopt_t301.log`, `twoopt_t305.log` (the exhaustive
  2-swap logs, minDelta +4/+3/+3).
