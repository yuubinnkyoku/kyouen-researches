# Round40 anchored-C4 residual exact-cover CNF + incremental CDCL ALLSAT — task-191

## 0. Status (honest, bounded)

**INCOMPLETE / bounded partial enumeration. No UNSAT, no exhaustive count, no outside-orbit witness.**

- The pure residual exact-cover CNF was independently rebuilt and verified: **372 variables,
  20,712 clauses**, SHA-256 `CF599B0D4D9824C351582226E3B59B95E61DA04B58AEA8595F0A1FEB0EDCF0DD`,
  exactly matching the residual CNF SHA quoted in tracked round39 REPORT.
- Plain "solve -> block one model -> repeat" incremental CDCL is **not sustainable** here: the
  first model (Y0) is instant with Y0 phase hints, but the second raw model was not reached in
  25 s by any tested configuration.
- **Orbit-blocking incremental ALLSAT works initially and is sound**: using the tracked order-144
  anchor stabilizer `H`, one SAT model blocks its whole H-orbit (up to 144 raw models). With the
  87 baseline H-orbits preblocked (12,132 raw models), CaDiCaL195 found **3 new H-orbits**, all
  size 144, in 5.06 s, 8.70 s and 13.16 s of solve time. The 4th new orbit then resisted
  >25 min of solver time and the run was stopped at the 06:35 JST deadline.
- Exact partial accounting: **90 distinct H-orbits = 12,132 (87 preblocked baseline orbits) +
  432 (3 new orbits) = 12,564 raw anchored-C4 completions**.
  This is **12,564 / 37,296 = 33.687%** of the expected known-six total. Raw count is below
  37,296; no excess, no outside-orbit model.
- All 3 new orbit representatives were **positively classified** by the tracked symplectic
  random-walk classifier as known orbit **O6** (hit steps 9,802; 22,692; 18,436; 0 misses).
- Separate cross-worker item: the lead later supplied one representative hex from
  `c4-canon-round40` (its only new orbit relative to baseline87). Running the same tracked
  classifier on it gave **O1, hit step 3,306, 0 miss**; it is distinct from all 3 of our reps
  and (O1 vs O6) in a disjoint PSp/H-orbit. Combining workers: **87 baseline + 3 ours + 1
  c4-canon = 91 distinct H-orbits = 12,132 + 432 + 144 = 12,708 raw models** within known six.
  This is still below 37,296; the combined count is bookkeeping across workers, not a
  completeness result from this run.
- No commits, no tracked edits. Everything is new under ignored `scratch/c4-sat-enum-round40/`
  (49 files, ~0.6 MB, far below 600 MB).

`summary_final.json` is the machine-readable consolidation. `run_cad195_y0_pre_result.json` is the
last per-orbit checkpoint written by the running process after orbit 2; its `status:"RUNNING"` is
raw evidence only (the process was killed during the next `solve()`), so `summary_final.json`
overrides it with `BOUNDED_PARTIAL_STOPPED_AT_DEADLINE`.

## 1. Input and pure residual CNF

Inputs: tracked `research/experiments/w37-c4-anchor-round37-20261227/anchor_stats.json`
(`lines` = 400 W(3,7) lines of 8 points; `cand` = 372 residual candidate line indices; `d` =
point demands; `C4` = anchor lines `[0,7,329,16]`; `Y0` = 100-line mask). The 118 baseline
completions are tracked round38 `base_out.tsv`; the order-144 H action on candidates is tracked
round39 `Hcand_144x372.u16`.

`build_cnf.py` independently derives incidence from `anchor_stats.json` (no C4-free clauses, no
symmetry breaking, no auxiliary variables):

- Point-demand histogram `d`: 4 points demand 0 (saturated anchor-intersection points, on no
  candidate line), 24 demand 1 (each incident with 7 candidates), 372 demand 2 (216 with 8, 144
  with 7, 12 with 6 candidate lines). Every candidate line covers 8 positive-demand points.
- Demand 1: pairwise at-most-1 = 24*C(7,2)=504 clauses; at-least-1 = 24 clauses.
- Demand 2: AMO3 triples = 216*C(8,3)+144*C(7,3)+12*C(6,3)=17,376 clauses; at-least-2
  omission clauses (`OR_{j != i} x_j` for each incident i, length k-1) = 216*8+144*7+12*6=2,808.
- Total **504+24+17,376+2,808 = 20,712**. Y0 was checked to satisfy every clause; its 96
  residual variables equal `cand` lines selected by the Y0 100-bit mask and equal round37 `X0`
  residual line indices.
- CNF: `residual.cnf` (381,906 bytes), metadata `cnf_meta.json`.

## 2. Algorithms and soundness

### 2.1 Plain incremental blocking (`enum_solver.py`)

Loop: `solve()` -> take positive model literals (must be exactly 96 residual variables) ->
independently validate the full geometry -> add blocking clause `OR_{v in selected} -z_v` ->
repeat until UNSAT. Because the pure exact-cover constraints force every valid model to select
exactly 96 residual lines (sum of point demands 768 = 96*8), blocking all 96 selected variables
excludes exactly that model and no other. Every emitted model was validated as: 96 distinct
residual candidates, total 100 distinct W(3,7) lines including anchor `[0,7,329,16]`, and every
one of the 400 points at load exactly 2.

### 2.2 H-orbit-blocking (`orbit_all_sat.py`)

Hcand is the explicit tracked stabilizer `H = Stab_PSp(4,7)(anchor C4)` of order 144 acting as
permutations on the 372 candidates. We re-verified all 144 rows are permutations of 0..371,
row 0 is identity, the rows are closed under composition, and the H-orbits on candidate
variables have sizes `[72,72,72,72,36,36,12]`, matching tracked round39.

If x is a valid completion (selected set of 96 candidates) and h in H, then h(x) is again a
valid completion: H fixes the anchor C4 setwise and preserves incidence/demands. All distinct
h(x) were additionally geometry-validated for every accounted orbit (12,132 baseline members
and 3*144 new members). For each distinct orbit member y we add the blocking clause
`OR_{l in y} -z_l`. Since every model has exactly 96 true candidate variables and
|y| = 96, this clause forbids all models whose selected set is a superset of y, i.e. exactly
models equal to y. Adding it for all distinct members excludes precisely the H-orbit of x.
Thus one SAT call blocks up to 144 raw models; after UNSAT, the exact raw count is
`sum_x |orbit(x)| = sum_x 144/|Stab_H(x)|` by orbit-stabilizer, which equals
`sum_x |{h(x):h in H}|` computed explicitly.

For preblocked baseline orbits, the same clauses are added before the first solve and their
exact orbit sizes are included in the raw total. Any re-found preblocked model would raise an
assertion; none occurred.

## 3. Baseline H-orbit evidence

`orbit_all_sat.baseline_orbits()` parsed all 118 tracked round38 masks, validated every raw model,
computed each H-orbit, and found **87 distinct H-orbits** with size histogram
**144:82, 72:4, 36:1**, union **82*144 + 4*72 + 1*36 = 12,132 raw models**. This reproduces tracked
round39 `base_H_orbits.txt` exactly. All 12,132 orbit members passed full geometry validation.
(For example Y0's H-orbit has size 144, stabilizer order 1.)

## 4. Main run: CaDiCaL195, Y0 phase hints, 87 baseline orbits preblocked

Command (outputs `run_cad195_y0_pre_*`):

```
python orbit_all_sat.py --solver cadical195 --tag run_cad195_y0_pre --phases y0 \
  --preblock-baseline 1 --time 1500
```

Process PID 11076 started 2026-12-28 06:09:03 JST; killed at the deadline ~06:35:15 JST
(~1,572 s wall; process CPU time was 1,227.56 s at 06:34:37). Setup (construct solver + add
12,132 preblock clauses + validate baseline orbit members) took 6.199 s. Checkpoint after orbit 2
was at elapsed 33.318 s.

| new orbit idx | orbit size | stab order | solve_s | cumulative elapsed_s | raw cumulative | overlap with Y0 | spwalk label (hit step) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 144 | 1 | 5.0583 | 11.318 | 12,276 | 66 | O6 (9,802) |
| 1 | 144 | 1 | 8.6993 | 20.099 | 12,420 | 54 | O6 (22,692) |
| 2 | 144 | 1 | 13.1567 | 33.318 | 12,564 | 54 | O6 (18,436) |

Full masks and selected variables are in `run_cad195_y0_pre_orbits.tsv`; repeats:

- orbit0 `301882412861240642424300f0240430198220c6203180292422808a291180a4821111231094108154184410104210011081`
- orbit1 `148031490450940262124128b00128185282250222a0a0483440488c1580a411015130243052006524056011004204012081`
- orbit2 `0a860182829106484208a3085085211053014c0601454018c443008c07418424820885308944808451052480204024011081`

**Stall:** after orbit2 completed at 06:09:38, the next `solve()` (attempted new orbit3) never
returned; it occupied the remaining ~1,511 s wall (~1,200 s CPU) until the kill. The solver
exposes no conflict count mid-call; at the observed ~5.4-6.2k conflicts/s of the first three
solves this is on the order of several million conflicts (extrapolation only, not a measurement).
Consequently the long-run end rate is near zero: no 4th new orbit, no UNSAT.

## 5. Exact rates

All times wall-clock on a shared 16-logical-CPU machine with other workers active.

| interval | new orbits | new raw | accounted raw (incl. baseline) | orbit rate | new raw rate | accounted raw rate |
|---|---:|---:|---:|---:|---:|---:|
| checkpoint 0-33.318 s (incl. 6.2 s setup) | 3 | 432 | 12,564 | 0.0900/s | 12.96/s | 377.06/s |
| new-orbit solve time only (26.914 s sum) | 3 | 432 | - | 0.1115/s | 16.05/s | - |
| full ~1,572 s wall to kill | 3 | 432 | 12,564 | 0.00191/s | 0.275/s | 7.99/s |

Individual solve latencies: 5.06 s, 8.70 s, 13.16 s, then >1,511 s with no result. Preblock
clause construction/validation adds ~6 s startup. Raw accounting per new orbit is 144x the
orbit solve count, but this multiplier does not rescue the heavy tail in solve latency.

## 6. Negative/bounded probes (all honest timeouts, not SAT/UNSAT claims)

1. **Plain model blocking, 25 s hard timeout** (`enum_solver.py` via `bench_one.py`):
   Cadical195 phases none = 0 models; Cadical195 phases y0 = Y0 only (0.002 s) then timeout;
   Glucose42 phases none = 0 models; Glucose42 phases y0 = Y0 only (0.003 s) then timeout.
   Thus no second raw model in 25 s.
2. **Orbit-blocking without baseline preblock** (`ob_nopre_y0`, CaDiCaL195 y0): orbit0 Y0 size
   144 at 0.112 s; orbit1 size 144 solve 28.059 s, elapsed 28.246 s; killed at 35 s before a
   third orbit. raw total 288, 0 misses/outside.
3. **Other solvers with identical baseline preblock + y0 hints**, 90 s hard timeout each:
   `cadical300`, `glucose42`, `maplechrono`, `mergesat3` all produced **0 new models** (only the
   6 s PREBLOCK line). Logs `probe_*.bench.log`.
4. **CaDiCaL195 conflict-budget limited solves** (`test_limited.py`): after baseline preblock,
   20 calls with 10,000-conflict budgets (~200,009 cumulative conflicts; each budget hit took
   ~1.5-2.7 s; random phases reset after every budget) found **0 models in 35 s**. Short budget
   restarts did not help the hard tail.
5. Earlier 20 s/25 s smoke attempts with plain blocking are included above; none yielded a
   second model. No native cadical/kissat executable was on PATH; PySAT compiled solvers and
   tracked C classifier were used.

## 7. Classification of new representatives

Compiled tracked `classify_walk.c` with `g++ -O3 -march=native -fopenmp -std=c++17`; used tracked
`transvections.bin` (w37-cegar-asym-round19 `out/`, 2,400 transvections on 400 lines) and
tracked round37 `targets10080_labeled.txt` (10,080 known covers labeled O1..O6).

```
classify_walk.exe transvections.bin targets10080_labeled.txt new_reps_so_far.hex 3000000 20261228 8 classify_new_so_far.tsv
```

Loaded targets n=10080, covers n=3; wall 0.576 s. Hits: all 3 within max_steps 3,000,000 at
steps 9,802 / 22,692 / 18,436, labels **O6 / O6 / O6**; **0 misses, 0 outside known six**.
Each hit is a positive PSp membership certificate for the representative, hence for its entire
H-orbit (same PSp orbit). Tracked round38 already positively classified all 118 baseline raw
models (O1=15, O2=13, O3=10, O4=41, O5=5, O6=34; 0 misses); the recomputed 87 baseline H-orbits
are unions of those same PSp orbits. Together the 90 accounted H-orbits / 12,564 raw models are
all within known six orbits.

### 7.1 Lead-supplied c4-canon-round40 representative (classified on request)

Hex `308855008842b0441a4042224192c090409280cc24068241429090a8101889248184a0134095050180a41240404081010481`
was written to `canon_rep.hex` and classified with the same tracked binary/parameters
(`max_steps=3,000,000`, seed `20261228`, 8 threads; output `classify_canon_rep.tsv`):
**label O1, hit step 3,306, 0 miss** (wall 0.003 s). It has popcount 100, overlap with Y0 = 39,
and is a different mask from our 3 O6 reps; positive labels O1 vs O6 imply a disjoint H-orbit.
Lead reports this is c4-canon-round40's only new orbit beyond baseline87 (its other two being
baseline orbits 117 and 82). Combined accounting: 87 + 3 + 1 = **91 distinct H-orbits**,
**12,708 raw models** within known six (34.073% of 37,296; 24,588 raw remaining), still no
UNSAT/completeness claim. `canon_rep.hex` and `classify_canon_rep.tsv` are saved here.

## 8. What is and is not proved

- Proved/verified here: residual CNF content and Y0 satisfaction; orbit-blocking soundness;
  H table permutation/closure/action; all accounted orbit members valid; 3 new reps positively
  in O6; exact partial raw count 12,564 below target 37,296; no excess/outside model seen.
- **Not proved:** that 37,296 is the exact total. Reaching it would require finding all
  remaining H-orbits (at least 172 more if all size 144: 24,732 raw remaining) and a final
  UNSAT proof. No UNSAT was reached; `completed=false`, `unsat_proven=false`.
- Timing is bounded to this shared machine and deadline. The heavy tail after three orbits is
  the main obstacle; orbit-blocking alone gives a ~0.09 orbit/s initial burst but not a
  completion rate. Potential continuation: resume from the saved 90 orbit keys with a stronger
  /restarted portfolio or a different search engine, or combine orbit blocking with canonical
  augmentation/component caching; none of that was completed here.

## 9. Reproduction / files (all under `scratch/c4-sat-enum-round40/`)

- `build_cnf.py` -> `residual.cnf`, `cnf_meta.json`; `inspect_input.py` (incidence diagnostics).
- `enum_solver.py` plain blocking; `bench_one.py`; `orbit_all_sat.py` orbit blocking;
  `bench_orbit.py`; `test_limited.py`; `finalize_summary.py`.
- `Hcand_144x372.u16` is read read-only from tracked round39; `base_out.tsv` and
  `targets10080_labeled.txt` read from tracked round38/37; `transvections.bin` read from tracked
  round19. No copies/modifications of tracked files.
- Results: `summary_final.json`, `run_cad195_y0_pre_progress.log`,
  `run_cad195_y0_pre_orbits.tsv`, `run_cad195_y0_pre_result.json` (raw checkpoint, status
  RUNNING at kill), `classify_new_so_far.tsv`, `new_reps_so_far.hex`, `probe_*.bench.log`,
  `ob_nopre_y0_*`, `run_cad195_y0_pre.stdout.log`, compiled `classify_walk.exe`.
- SHA-256: CNF `CF599B0D…0EDCF0DD`; Hcand `7007E12D…12FB02`; `base_out.tsv`
  `FB87E936…56E277`; `run_cad195_y0_pre_orbits.tsv` `BCBE0952…F6D464`;
  `classify_new_so_far.tsv` `9862F602…2F1B57`.
