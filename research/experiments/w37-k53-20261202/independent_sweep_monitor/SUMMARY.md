# Monitor report: `long` k = 53 CDCL sweep, W(3,7)

2026-12-02, monitor window **05:11:17 – 05:31:52 JST** (parent's job started 04:30:06).
Nothing here modified, killed or restarted the parent's job; this directory only reads
`../independent_sat/results_long.jsonl`. No git commands, no PDF/HTML.

## 1. State at the end of the monitor window

| quantity | value |
|---|---|
| records in `results_long.jsonl` | **42 / 86 orbits (48.8 %)** |
| status counts | **SAT 0, UNSAT 0, UNKNOWN 42, ERROR 0, KILLED 0** |
| conflicts charged | **310 480 000** |
| CPU time | 50 901 s = **14.14 CPU-hours** |
| conflicts per orbit | min 6.24 M, **median 7.54 M**, max 8.34 M |
| seconds per orbit | 1203 – 1220 s (median 1213; wall 1200 plus one chunk of overshoot) |
| throughput | **6 100 conflicts/s per worker** (median 6.1 k/s over 42 records) ⇒ ≈ 85 k conflicts/s aggregate at 14 workers |
| conf-cap reached? | **never** — max 8.34 M of the 30 M cap (28 %); the 1200 s wall is binding |
| orbit order | 0 → 41 contiguous: `run_sweep.py` fills a 14-worker rolling pool, so waves of 14 finish together |

Projection for the rest of the parent's run: 42 orbits in 3693 s ⇒ **88.5 s wall/orbit**
⇒ the remaining 44 orbits finish ≈ **06:37**, total burn ≈ 86 × 7.5 M = **645 M conflicts
≈ 29 CPU-hours**.

Per-poll history is in `progress_log.jsonl` (one JSON per ~3 min; `new_orbits` lists the
records that appeared since the previous poll). Nothing but UNKNOWN appeared at any poll.

## 2. Control verification — independent driver, same solver

`verify_pipeline.py` re-runs the two controls and 3 orbits with **my own driver** (own chunk
schedule, own accounting from `Cadical153.accum_stats()`, own model extraction) on top of the
same CNF builder and CaDiCaL 1.5.3. Every record in `verify_runs.jsonl`.

| case | expected | **got** | match | s | conflicts | decisions / props / restarts |
|---|---|---|---|---|---|---|
| 5 extras `{71,78,85,92,99}`, exact, cap-k 6, cover-card | SAT | **SAT** | ✓ | 8.85 | 115 009 | 216 503 / 5.50 M / 2 370 |
| 0 extras, cap-k 1, cover-card | UNSAT | **UNSAT** | ✓ | 21.31 | 225 652 | 250 496 / 14.15 M / 2 714 |
| orbit 0 at 60 s | UNKNOWN | **UNKNOWN** | ✓ | 65.7 | 640 019 | 1 024 959 / 26.9 M / 10 004 |
| orbit 1 at 60 s | UNKNOWN | **UNKNOWN** | ✓ | 62.5 | 740 010 | 1 215 777 / 31.3 M / 12 601 |
| orbit 5 at 60 s | UNKNOWN | **UNKNOWN** | ✓ | 62.7 | 740 002 | 1 213 427 / 31.1 M / 12 576 |
| orbit 0 at **300 s** (18 chunks) | UNKNOWN | **UNKNOWN** | ✓ | 301.4 | 1 640 027 | 2 682 994 / 67.9 M / 27 731 |

These reproduce `independent_sat/README.md` (6.06 s / 140 k SAT; 13.51 s / 240 k UNSAT;
CNF 7659 vars / 38 358 clauses for orbit 0 matches the parent's own record exactly).

The SAT control's model was verified **three independent ways**:

* direct blocking check against all 400 board lines, board parsed by *this* script:
  `blocking: true`, `n_uncovered: 0`, `max_line_hit: 6` (the double-pencil cap bound);
* structure: `size: 55`, `extras_subset: true`, every spread class holds exactly `1 + mult`
  points (`class_counts_ok: true`, min 1, max 6);
* **every clause of the 29 760-clause CNF is satisfied by the extracted assignment**
  (`n_clauses_violated: 0`) — so the var→point extraction and the encoding→model chain are
  sound, not just "the solver said SAT".

Static checks (also in `verify_runs.jsonl`):

* `readme_55set_is_blocking` — **PASS**: the 55-set quoted in the parent README is blocking,
  size 55, max line hit 6.
* `random_transversals_not_blocking` — **PASS**: extras + one random point per spread class
  (sizes 53, 53, 53, 55) are *not* blocking, with **103–117 of the 400 lines uncovered**.
  So the verifier is not vacuous, and a random transversal is nowhere near the required
  ≤ 21 uncovered lines (M = 329–331 of the 350 non-spread lines must be hit).
* geometry re-audited from the raw files: 400 lines × 8 points, 8 lines/point, 11 200
  collinear pairs each on exactly one line ⇒ srg(400,56,6,8); `spread_w37.txt` = 50 lines
  partitioning the 400 points; `reps_m3.txt` = 86 triples, all valid and pairwise distinct.

## 3. Does UNKNOWN mean "budget exhausted" and not a bug?

Yes. Five independent reasons:

1. **Both controls come out right** in my own driver (SAT for the 5-extra 55-set, UNSAT for
   the 0-extra case). A broken encoding/geometry would break at least one of them — the
   random-transversal control shows the blocking predicate is not trivially true, and the
   0-extra UNSAT shows the covering constraints are not trivially satisfiable.
2. **The charged budget is the real conflict count**: `resume_ratio = actual/charged = 1.000`
   in all four orbit runs (0.82 and 0.94 for the controls, where the last chunk resolved
   early). This independently confirms the parent README's claim that repeated
   `conf_budget` + `solve_limited` *resumes* CaDiCaL instead of restarting it, so the
   chunked accounting in `solve_one.py` is sound.
3. **The search is real, not stuck**: decisions ≈ 1.6–1.7 × conflicts, propagations ≈ 42 ×
   conflicts, restarts ≈ 10–28 k, all growing monotonically across chunks; steady-state
   throughput ≈ 8.8–11.8 k conflicts/s.
4. **More budget does not crack it**: orbit 0 goes 60 s → 640 k conflicts → UNKNOWN, and
   300 s → 1.64 M conflicts → still UNKNOWN (no exception, no timeout, clean JSON record).
   The parent's own 42 records reach 6.2–8.3 M each and are also UNKNOWN.
5. **No ERROR / KILLED records at all** in 42 orbits, and every record parses with the
   documented schema (`orbit, tag, extras, nvars, nclauses, seconds, conf_budget_used,
   status`). Records are appended one JSON per orbit and `run_sweep.py` skips orbits already
   present, so the run is resumable as documented.

## 4. The estimate: how many conflicts per orbit?

**No fraction-of-search-space statistic exists, and it could not be used anyway.** The
records carry no progress field, CaDiCaL (via PySAT) exposes only conflict/decision/
propagation/restart counters, and the per-orbit candidate space is astronomically large:
with the exact encoding a candidate set is one non-extra point per spread class, i.e.
Π_c (8 − mult_c) =

| multiplicity pattern | orbits | candidate sets |
|---|---:|---|
| (1,1,1) | 65 | 9.56 × 10⁴⁴ |
| (1,2) | 16 | 9.37 × 10⁴⁴ |
| (3,) | 5 | 8.92 × 10⁴⁴ |

(transversal space 8⁵⁰ = 1.43 × 10⁴⁵). The 7.54 M conflicts therefore correspond to
≈ 8 × 10⁻³⁹ of the naive candidate space, so "fraction of the search space explored" is an
uninformative number and no extrapolation can be based on it.

What *can* be fitted (all in `estimate.json`):

**(a) Conflict-rate decay.** My 300 s orbit-0 probe gives per-chunk rates; after the slow
first ~340 k conflicts the rate is ≈ 10–11.8 k/s and decays roughly as `rate ≈ a·c^(−α)`
with **α ≈ 0.36** (steady-state fit, `rate = 9.06 k/s` at 1 M → `3.99 k/s` at 10 M →
`2.69 k/s` at 30 M). Noisy (two chunks dip to 4–5 k/s while my own monitoring commands ran),
α ≈ 0.3–0.4. This is why the parent's *average* is 6.1 k/s at 7.5 M conflicts per orbit
while a fresh 1.6 M-conflict run sustains 8.8 k/s.

**(b) A censored-survival lower bound on the conflicts needed.** 0 resolutions in 42
orbit-runs of 7.54 M conflicts each. Under the exponential (constant-hazard) model the
"rule of three" gives P(resolve by 7.54 M) ≤ 3/42 = 7.1 % (95 %), hence

* **median conflicts per orbit ≥ 70.5 M** (95 % lower bound),
* mean ≥ 101.7 M,

i.e. **≥ 9× the largest budget actually given to any orbit so far**, and ≈ 28× what a
1200 s window buys. (With the earlier 28-record snapshot the same bound was 45.8 M; the
bound strengthens as more unresolved orbits accumulate.) Caveat: it assumes orbits are
exchangeable; they are not quite (M = 329/330/331 and three multiplicity patterns), so read
it as an order-of-magnitude bound, not a per-orbit prediction.

**(c) Wall-clock cost (14 workers, measured loaded rate, decay-adjusted).**

| conflicts given per orbit | rate at that budget | hours per orbit | full 86-orbit sweep |
|---:|---:|---:|---:|
| 7.5 M (what 1200 s buys today) | 4.4 k/s | 0.35 h | **2.1 h** |
| 10 M | 4.0 k/s | 0.51 h | 3.2 h |
| 30 M (= the configured conf-cap) | 2.7 k/s | 2.28 h | **14 h** |
| 50 M | 2.2 k/s | 4.57 h | 28 h |
| 70.5 M (= survival bound median) | ≈ 2.0 k/s | ≈ 6.5 h | **≈ 40 h** |
| 100 M | 1.75 k/s | 11.7 h | 72 h |

**Bottom line of the estimate.** The configured 30 M conflict cap is unreachable inside
1200 s (it would need ≈ 2.3 h per orbit), so the sweep is wall-limited at ≈ 7.5 M conflicts
per orbit. The observed all-UNKNOWN outcome is consistent with these instances needing
≥ 70 M conflicts each (95 % bound), i.e. roughly 14 h of wall clock at 14 workers *merely to
reach the bound*, and substantially more if 70 M is still not enough. Given the SAT control
needed only 0.115 M and the UNSAT control 0.226 M, the k = 53 orbits are 300–600× harder
than the nearest solved instance; a conflict-budget continuation is not a realistic route to
deciding τ(W(3,7)) — this matches the parent's own conclusion that a theoretical lower bound
is needed.

## 5. If an orbit had returned SAT

None did (42/42 UNKNOWN). Had one, `verify_pipeline.py`'s SAT path is the immediate check:
extract the 400 point vars, then test the 53-set against all 400 lines parsed from
`tau-q7-and-w35-census-20261202/w37_board.txt`, check E ⊆ C and |C ∩ class| = 1 + mult, and
check every clause of the CNF. The known 55-set passes all three checks, so that path is
exercised and working.

## 6. Scope: what this monitor did *not* verify

1. **The cap lemma.** `--cap-k 4` uses |C ∩ L| ≤ K − 49 for K = 53 (and the 55-set control
   attains exactly 6 = 55 − 49, so the formula is tight at K = 55). A wrong cap bound could
   only turn a future **UNSAT** into a false one; it cannot create a false SAT (models are
   verified directly), and today's 42 UNKNOWNs do not depend on it.
2. **Orbit completeness.** That every 53-set's excess triple lies in one of the 86
   `reps_m3.txt` orbits is inherited from `independent_q7_machinery` (`stab_q7.c`,
   `orbits_q7.c`); I re-checked validity and pairwise distinctness of the 86 triples but did
   **not** re-derive the orbit decomposition. This is the one premise whose failure would
   let the sweep miss a witness.
3. **`--cover-card` is a propagation aid, not a cut.** Code reading of `sat_common.build`:
   every one of the M required lines already gets a hard 8-literal clause, and each z_L is
   forced by `v → z_L`; so `Σ z_L ≥ M` is entailed by the base clauses and cannot change
   SAT/UNSAT — it only strengthens propagation (which is consistent with the parent's
   measured speedups). Sound either way, but it should not be described as a logical
   strengthening.
4. **Resume semantics gotcha.** `run_sweep.py` treats *any* existing record for an orbit as
   done, including UNKNOWN. Resuming `--job long` with a larger `--wall`/`--conf-cap` will
   therefore re-run **nothing**; a new `--job` name (new results file) is required to retry
   the 42 orbits already recorded.

## 7. Files

| file | content |
|---|---|
| `progress_log.jsonl` | 10 snapshots, 05:13:51 → 05:31:52, every ~3 min |
| `verify_runs.jsonl` | both controls, orbits 0/1/5 at 60 s, orbit 0 at 300 s, 2 static checks (`set` field holds the full SAT witness) |
| `estimate.json` | state, candidate space, survival bound, decay fit, projections |
| `per_orbit.json` | all 86 orbits: extras, M, waste budget, candidate count, current status |
| `monitor.py`, `verify_pipeline.py`, `analyze.py`, `README.md` | the code behind the above |
