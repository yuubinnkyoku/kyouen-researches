# Round19 / task-90 report — escaping the fixed-Y0 E16 basin

**Bottom line: NO E=0 witness and NO state with E<16 was observed (bounded
heuristic, not a non-existence proof).** The overall minimum remains **E=16**.
All round19 E16 masks are exact copies of the four distinct E16 masks already
present in the tracked round18 TSVs; no new E16 defect support was found.

The new positive observation is an **E24 plateau with new defect supports far
from the round18 D = L103 ∪ H117 locus**. Guided local search (GLS) with
dynamic point penalties generated **2,008 distinct E24 masks** (1,981 not among
round18's 27 best E24 masks; 1,253 of those have all 24 defect points outside
D). Including masks later seen by kicked / warm-tabu runs, **2,937 distinct
E24 masks** were visited and independently validated: 2,910 are new relative
to round18, all have load histogram `{1:12, 2:376, 3:12}`, they realize 1,662
distinct ordered defect supports, and in 1,835 masks all defects lie outside
D. This proves the low-energy landscape is not limited to the L103/H117 defect
pattern, although every one of these states is still at E24 > E16.

No tracked file was edited and no commit was made. Everything new is in
`scratch/y0-escape-round19/` (~7 MB total at finalize).

## 1. Engine and correctness (`escape.c`)

`escape.c` is a new engine derived from tracked round18 `ls.c` (copied as
`ls_round18_ref.c` for reference only). It keeps round18's exact incremental
true-energy swap machinery and adds:

* warm starts from validated round18 / round19 masks (`seeds_*.tsv`);
* a **weighted objective** `WE = sum_p wt[p] (load_p-2)^2` with exact O(1)
  incremental single-swap delta
  `DWE = 5*W[a] - 2*wdeg[a] + 2*wdeg[b] - 3*W[b] - 2*wt[ip]*adj(a,b)`,
  where `wdeg[x]=sum_{p in x} wt[p]*load[p]`, `W[x]=sum_{p in x} wt[p]`;
* an exact closed-form **two-swap delta**
  `32 - 2(deg[a1]+deg[a2]) + 2 adj(a1,a2) + 2(deg[b1]+deg[b2])
   - 2 sum_{i,j} adj(ai,bj) + 2 adj(b1,b2)`;
* modes: `selftest`, `kick` (iterated tabu with random kicks), `gls` (guided
  local search), `wtabu` (tabu on fixed weighted objective), `kopt2`
  (exhaustive best two-swap scout).

Weights and weight-sums are `_Thread_local` per worker; each task is wholly
run by one thread. `selftest` uses varied positive integer point weights and
checks the incremental true E, weighted WE, loads, `deg`, `wdeg`, and the
two-swap formula against full recomputation on every move (and every 256th
move for 2-swap), 160,000 moves: `SELFTEST_OK`.

Inputs: `prepare.py` (copied from round18, paths unchanged) rebuilt the
residual ground set from tracked `frame_data.txt` / `dual_q7_m2.json`, output
`AUDIT OK`: 400 points, 400 lines, Y0=100 lines 2-covering every point, 300
free lines, each point on 6 free lines. `free_to_orig.txt` equals the tracked
frame free list. Every output mask is a 100-bit subset of these 300 free line
ids, hence disjoint from Y0 by construction.

**Independent audit (`analyze.py`)**: geometry rebuilt from tracked
`frame_data.txt`; all 536 TASK best masks in the audited result files (and the
547 repeat kopt2 rows, whose seeds are validated smoke VISIT masks) were
re-expanded to original line ids; each has exactly 100 distinct lines, no Y0
bit, and recomputed E exactly equal to the reported value. All 3,409 distinct
VISIT masks (3,424 distinct masks including high-energy task bests) were
re-verified the same way. **0 HIT rows, 0 E0 masks, min E=16, no state below
16 anywhere in any TASK, VISIT or HIT output.**

## 2. Runs

16 threads; `secs` is per-task wall budget. Total accepted moves excluding
kopt2 scan rounds: **10,832,124**; sum of per-task wall times 1,835 s; sum of
run walls ~140 s.

| file | mode / configuration | tasks | hits | min E | task best-E histogram | wall s |
|---|---|---:|---:|---:|---|---:|
| `kopt2_seeds.tsv` | exhaustive 2-swap scout, round18 36 low seeds | 36 | 0 | 16 | 16:6, 24:27, 26:3 | 1.1 |
| `kopt2_gls24.tsv` | 2-swap scout, 512 distinct GLS-visited low seeds (547 repeat rows) | 512 | 0 | 16 | 16:2, 24:510 | 19.0 |
| `smoke_kick.tsv` | kick ILS pilot, kick 5-15, seg 2000, warm seeds | 4 | 0 | 16 | 16:1, 24:3 | 2.0 |
| `smoke_gls.tsv` | GLS pilot λ=1, penalty all defects | 16 | 0 | 16 | 16:2, 24:13, 26:1 | 2.0 |
| `smoke_wtabu_rand.tsv` | fixed random point weights 1..5, warm tabu | 16 | 0 | 16 | 16:2, 24:13, 26:1 | 2.0 |
| `gls_main.tsv` | GLS λ=1, penalty all defects, warm low seeds | 64 | 0 | 16 | 16:10, 24:49, 26:5 | 42.0 |
| `kick_plateau.tsv` | kick 6-18, seg 1500, tenure 8-14, from E24 plateau | 96 | 0 | 16 | 16:2, 24:94 | 31.4 |
| `kick_plateau_strong.tsv` | kick 20-50, seg 2000, tenure 8-14, from E24 plateau | 64 | 0 | 24 | 24:64 | 16.5 |
| `wtabu_children.tsv` | warm tabu tenure 8-12 from 240 recombined children | 240 | 0 | 16 | 16:95, 24:130, 26+:15 | 24.4 |

All policies were also required to print a HIT row immediately on any true
E=0 state after exact full-state check; none occurred, and `stop_on_hit=0` so
tasks ran their budgets.

## 3. Findings

### 3.1 E16 basin: unchanged, four distinct masks, no new support

Round18's six E16 TASK rows correspond to **only four distinct masks** (two
masks each occur in two runs), all with `{1:8, 2:384, 3:8}` and defects on
D = L103 ∪ H117: three distinct masks with low=L103/high=H117, one with the
reverse orientation. Round19 observed only these four E16 masks:

* `kick_plateau.tsv`: 2 tasks descended from E24 to E16, both old masks
  (VISIT rows 33, distinct E16 masks 2).
* `gls_main.tsv`: bestE=16 in 10 tasks, all starting from E16 warm seeds; the
  weighted search did not find any lower state.
* `wtabu_children.tsv`: 95 tasks ended at bestE=16, using only the same four
  distinct masks (83 children with high E descended to E16).
* All VISIT rows at E16 across every run: 4 distinct masks, all in round18.

`kopt2` confirms every E16 seed is a strict 2-opt local minimum: best two-swap
delta is **+16** for all six E16 rows (four distinct masks); zero improving
1-swap or 2-swap moves. Leaving E16 therefore needs at least 3-line change or
a barrier-crossing sequence.

### 3.2 New E24 plateau: many defect supports outside D = L103 ∪ H117

GLS on the weighted objective (λ=1, at each weighted local minimum add +1 to
the weight of every point with load ≠2, recompute wdeg/WE, descend again)
turned out to be an effective plateau explorer: the weighted moves prefer
states that move defects away from already-penalized points even when the
true energy remains 24. In `gls_main.tsv` alone there were 1,407,869 accepted
weighted-descent swaps and 2,391,695 penalty iterations in 42 s wall; 17,812
VISIT rows were at true E24.

Tabulated distinct validated VISIT masks by true energy:

| E | 16 | 24 | 26 | 28 | 30 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| distinct masks | 4 | **2,937** | 64 | 75 | 212 | 117 |
| VISIT rows | 280 | 24,392 | 79 | 77 | 4,708 | 4,615 |

E24 facts (all recomputed from tracked geometry):

* 2,937 distinct masks; all have the same histogram `{1:12, 2:376, 3:12}`
  (12 low points, 12 high points, disjoint; sum of deviations 0).
* All 27 round18 E24 best masks are included, plus **2,910 new distinct masks**.
* GLS-only (`smoke_gls` ∪ `gls_main`): **2,008 distinct E24 masks**, 1,981 new
  vs round18, of which **1,253 have all defect points outside D**.
* Across all runs: **1,662 distinct ordered (low-set, high-set) supports**;
  **1,835 masks have all 24 defect points outside D**. Low points in D:
  `{0:2854, 1:32, 2:4, 12:47}`; high points in D: `{0:1918, 2:900, 4:119}`.
  Thus most new plateau states are not merely perturbations of D defects;
  they live on entirely different point sets (although some still touch D).
* Example of a genuinely new GLS-generated E24 state (`gls_main.tsv`, task 0,
  iteration 1, not in round18):

  `8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250`

  low points `[2,57,65,73,89,105,351,353,354,355,356,357]`, high points
  `[47,78,79,80,82,83,84,129,168,249,281,320]`; both sets are disjoint from D.
* Other runs add 929 E24 masks not in the GLS union (`kick_plateau` 550,
  `kick_plateau_strong` 292, `wtabu_children` 313, pilots the rest;
  overlaps between these sets exist).

These are **observed low-energy patterns**, not a claim that every E24 state
is reachable from every other or that this is the complete E24 set.

### 3.3 Kicked iterated tabu from E24 plateau

Seeds: shuffled union of 2,008 GLS-visited E24 masks. Each task starts from
one E24 mask; each iteration applies a random kick (k swaps of random selected
lines for random unselected lines), then tabu on true E, accepts only
segments ≤ current E, and records VISIT states with E≤24.

* **Mild kick (6-18 swaps, seg 1500, tenure 8-14, 96 tasks × 5 s)**:
  4,797,336 accepted swaps in 3,247 segments. `minSegE` was E24 in 94 tasks
  and E16 in only 2; **never below16**. 1,599 distinct E24 masks visited;
  3,247 VISIT rows (3,214 at E24, 33 at E16, only 2 distinct E16 masks,
  both old). Kicks returned to the plateau rather than finding new low states.
* **Strong kick (20-50 swaps, seg 2000, 64 tasks × 4 s)**:
  2,480,928 accepted swaps in ~1,276 segments. Every task's minimum over all
  segments was **E24**; all final states E24; 883 distinct E24 masks visited
  (292 not in GLS union); zero E16/E<24 segments. Under this budget the
  plateau is a strong attractor even against large kicks.

### 3.4 GLS never improved below starting energy

In both GLS runs every task's best true E equalled its starting seed energy:
the E16 warm tasks never found E<16 and E24 warm tasks never found E<24.
Final states drifted to E42-E80 while weights accumulated (true objective
ignored); best-E histogram over 80 tasks was E16:12, E24:62, E26:6. GLS is
therefore good for mapping the E24 plateau / new defect supports, but in these
schedules did not reach E<24.

### 3.5 Random fixed point weights (defect-targeting pilot)

`wtabu` mode with independent fixed random weights 1..5 per point, warm from
the 16-task smoke subset, 2 s/task: 144,256 accepted weighted steps, 0 hits;
all 16 best true energies equalled the initial seeds (E16:2, E24:13, E26:1);
no lower true-energy state was found. Designed D-targeted fixed penalties
were not run as a separate long run; GLS dynamic penalties above implement
the "penalize defects on D / avoid the L103-H117 pattern" idea and were the
productive route.

### 3.6 Population recombination then warm tabu

`recombine.py` made 240 children from round18 E16 masks (6 rows / 4 distinct),
round18 E24 masks (27) and the 2,008-mask E24 plateau pool. Child = all common
parent lines + a uniformly random split of the two symmetric differences
(always exactly 100 lines), with 0 mutations w.p. 0.7 else 1-2 random swaps;
kinds: E16×E16 64, E16×E24 64, E24×E24 112.

Raw children had minimum E16 (12 children), 18 at E24, one at E26, and 209
mostly high energies (30..320); **none below16**. `wtabu` (uniform true
energy, tenure 8-12) refined every child for 1.5 s: 1,786,752 accepted swaps.
All 210 children with E>24 improved below their start. Final best energies:
E16 95 tasks (4 distinct masks, all old), E24 130 tasks (127 distinct masks),
and 15 remained at E32..E58. **No E<16, no E0.** Recombination funnels into
the same two attractors: old D-supported E16 or the broad E24 plateau.

### 3.7 Exhaustive 2-swap scout (`kopt2`)

Best two-swap delta (all pairs of selected lines removed, all pairs of
unselected lines added; 4950×19900 combinations per state):

| seeds | rows | E16 bestD | E24 bestD | E26 bestD | improving 2-swaps |
|---|---:|---:|---:|---:|---:|
| round18 36 low seeds | 36 | +16 (6 rows) | 0 (27 rows) | +6 (3 rows) | 0 |
| smoke GLS 512 distinct seeds | 547 | +16 (2 distinct) | 0 (510 distinct) | - | 0 |

All E24 seeds are 2-opt local minima with zero-delta two-swap plateau moves;
E16 seeds are strict. `twoSteps_total=0` and `oneSteps_total=0` for all scans.
37 of 549 smoke-GLS low masks were not in the 512-seed scan; the remaining
2,400+ plateau masks were not exhaustively 2-swap-scanned.

## 4. Interpretation and honest limits

* **Minimum energy did not move below 16.** The E16 floor with defects on
  L103/H117 was reproduced only in its four known masks. This round did not
  find any witness E<16 or E=0.
* **New low-energy family found at E24.** GLS revealed an unexpectedly large
  set of E24 states with 12 low and 12 high points, 1,662 ordered defect
  supports, and 1,835 masks with support entirely outside D. This answers the
  basin question: low-energy states are not restricted to the L103/H117
  pattern, even though E24 remains above E16 and no path from this plateau to
  E16/E0 was found under the tested moves.
* Observed E16 are strict 1-swap and 2-swap minima; observed E24 (sampled)
  are zero-delta 2-swap plateau minima. Kicks 6-18 mostly returned to E24;
  kicks 20-50 all returned to E24 within 4 s; only mild kicks occasionally
  fell to old E16. Warm tabu from recombined children always ended at old
  E16 or E24, never lower.
* This is **bounded stochastic heuristic**, not proof of non-existence. No
  SAT / CP-SAT / exact-cover / DRAT proof was attempted. No claim is made
  that all E24 states or all basins were enumerated; E16/E24 counts are
  observations on validated output masks/VISIT rows.

## 5. Reproduce

```powershell
cd scratch/y0-escape-round19
python prepare.py
gcc -O3 -march=native -funroll-loops -fopenmp -std=gnu11 -o escape.exe escape.c -lm
.\escape.exe selftest 4 0 2026122619 dir=.
python extract_seeds.py                       # validates tracked round18 TSVs -> seeds_all.tsv, seeds_low.tsv
.\escape.exe kopt2 36 0 2026122619 threads=16 warm=1 dir=. > kopt2_seeds.tsv 2> kopt2_seeds.err
.\escape.exe gls 16 2 2026122620 threads=16 warm=1 visitmax=26 dir=. > smoke_gls.tsv 2> smoke_gls.err
.\escape.exe kick 4 2 2026122619 threads=16 warm=1 visitmax=26 dir=. > smoke_kick.tsv 2> smoke_kick.err
.\escape.exe wtabu 16 2 2026122621 threads=16 warm=1 wmode=2 wparam=5 visitmax=26 dir=. > smoke_wtabu_rand.tsv 2> smoke_wtabu_rand.err
.\escape.exe gls 64 10 2026122622 threads=16 warm=1 maxseedE=26 visitmax=32 dir=. > gls_main.tsv 2> gls_main.err
python collect_visits.py seeds_gls24.tsv smoke_gls.tsv
.\escape.exe kopt2 547 0 2026122619 threads=16 warm=1 seedfile=seeds_gls24.tsv maxseedE=24 visitmax=0 dir=. > kopt2_gls24.tsv 2> kopt2_gls24.err
# plateau seeds: rules below match recombine.py's shuffle of union(smoke_gls,gls_main E24 VISIT)
.\escape.exe kick 96 5 2026122631 threads=16 warm=1 seedfile=seeds_plateau24_shuf.tsv maxseedE=24 kickmin=6 kickmax=18 seg=1500 tmin=8 tmax=14 accT=0 reset=0 visitmax=24 dir=. > kick_plateau.tsv 2> kick_plateau.err
.\escape.exe kick 64 4 2026122651 threads=16 warm=1 seedfile=seeds_plateau24_shuf.tsv maxseedE=24 kickmin=20 kickmax=50 seg=2000 tmin=8 tmax=14 accT=0 reset=0 visitmax=24 dir=. > kick_plateau_strong.tsv 2> kick_plateau_strong.err
python recombine.py                           # -> seeds_children.tsv, recombine_stats.json
.\escape.exe wtabu 240 1.5 2026122641 threads=16 warm=1 seedfile=seeds_children.tsv maxseedE=1000 wmode=0 tmin=8 tmax=12 visitmax=24 dir=. > wtabu_children.tsv 2> wtabu_children.err
python analyze.py                             # independent validation -> results.json + stdout
```

`seeds_plateau24_shuf.tsv` was produced by collecting distinct E24 masks from
`smoke_gls.tsv` and `gls_main.tsv`, then `random.Random(19).shuffle` (2,008
lines). `smoke_gls.tsv` is the post-fix 16-task run; `kopt2_seeds.err` etc.
hold wall times and seed counts.

## 6. Files (all new under `scratch/y0-escape-round19/`, ~7.0 MB, clean)

* `escape.c`, `escape.exe`, `ls_round18_ref.c` (tracked round18 source copy).
* `prepare.py`, `problem.txt`, `free_to_orig.txt`, `free_to_orig.json` —
  audited residual input.
* `extract_seeds.py`, `seeds_all.tsv`, `seeds_low.tsv` — round18 mask
  extraction/validation (464 rows: 6 E16 rows = 4 distinct masks, 27 E24, etc.).
* `collect_visits.py`, `seeds_gls24.tsv`, `seeds_gls_main.tsv`,
  `seeds_plateau24_shuf.tsv`, `seeds_children.tsv`.
* `recombine.py`, `recombine_stats.json`, `recombine.log`.
* Raw results and `.err` wall logs: `kopt2_seeds.tsv`, `kopt2_gls24.tsv`,
  `smoke_kick.tsv`, `smoke_gls.tsv`, `smoke_wtabu_rand.tsv`, `gls_main.tsv`,
  `kick_plateau.tsv`, `kick_plateau_strong.tsv`, `wtabu_children.tsv`.
* `analyze.py`, `analyze_out.txt`, `analyze_err.txt`, `results.json`
  (full per-mask/per-run machine-readable analysis), `results_summary.json`
  (aggregate), this `REPORT.md`, `README.md`.
* No E0 line list/hex certificate exists because no E0 state was found.
