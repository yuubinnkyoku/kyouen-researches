# final2-round46 (task-221) — CP-SAT seeds14-17 canonical extension and symmetry/search-branching variants on the last two open pair-subset orbits

Status: **16 jobs run; 0 FEASIBLE/OPTIMAL, 0 INFEASIBLE, 16 UNKNOWN; idx3 and idx15 both remain UNKNOWN (not closed).**

Scope: only the NEW scratch directory `scratch/final2-round46/`; no commits, no edits to tracked or existing untracked files. Final scratch size is about 0.26 MB (well under the 700 MB budget).

## Targets and model
- Targets (tracked round44 `root_pair_orbits.tsv` / round42 pairline census): **idx3** k=2, mask=5, pairs={0,2}, orbit size 12; **idx15** k=3, mask=69, pairs={0,2,6}, orbit size 72. Both have known=0 and known-count=0 in the 37,296 known anchored-completion catalogue.
- Residual model reconstructed exactly as in tracked round44-45 from tracked `w37-c4-sat-enum-round40-20261227/cnf_meta.json`: 372 candidate-line Boolean variables, 400 point demand equalities (residual demand histogram `{0:4, 1:24, 2:372}`; the four D0 points have no candidate incidences), plus the 12 pair variables fixed to the orbit mask bits. A selected residual assignment (96 of 372) plus the 4 tracked anchor lines gives the full 100-line, 400-point load-2 cover.
- Solver: OR-Tools CP-SAT 9.15.6755, Python 3.12.13, `num_search_workers=1` for every job, `linearization_level` as listed per row (1 unless stated), `cp_model_presolve` as listed, `symmetry_level` as listed, `max_time_in_seconds=eff_tlim`. Single-worker CP-SAT is deterministic for a fixed seed/config; different seeds are independent deterministic searches.
- `run_cfg.py` and `validate_solution.py` were copied from tracked `w37-final2-round45-20261227` into scratch. The validator copy is byte-identical (SHA-256 `7cbf44e4…`). The worker copy differs from tracked round45 only by adding a scratch-side conversion of enum-valued `search_branching` names (for wave2 variants) to `cp_model` enums; canonical wave1 behavior is unchanged. A 0.5 s smoke run of the `PSEUDO_COST_SEARCH` path succeeded before launch.
- Portfolio: 8 concurrent single-worker processes maximum. Manager started 2026-12-28 11:50:48 JST with hard wall deadline 12:37:40 JST. **Wave1** launched immediately: canonical `lin1/presolve1/sym2`, seeds 14,15,16,17 on both idx (8 jobs, eff_tlim 2200 s; finished ~12:27:31). **Wave2** auto-launched at 12:27:31 into the same 8 slots: seeds 18-21 variants `sym0`, `sym1`, `PSEUDO_COST_SEARCH`, `PORTFOLIO_SEARCH` on both idx (8 jobs, requested 2200 s but clipped to eff_tlim 602.529 s by the deadline; finished ~12:37:44).
- Queue had 24 entries; only the first 16 were reached. Not launched: `RANDOMIZED_SEARCH` (seed22), `LP_SEARCH` (seed23), `lin2/presolve1/sym2` (seed24), `lin1/sym2/presolve0` (seed25), each on both idx. They are recorded in `summary.json` under `not_launched`.

## Results (all 16 completed jobs)

| # | wave | idx | k | mask | pairs | orbit | seed | lin | presolve | sym | branching | worker | eff_tlim (s) | status | dt (s) | branches | conflicts | tag |
|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---:|---:|---|
| 1 | 1 | 3 | 2 | 5 | 0,2 | 12 | 14 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.06 | 1,034,607 | 94,206 | `idx3_s14_w1_lin1_sym2` |
| 2 | 1 | 15 | 3 | 69 | 0,2,6 | 72 | 14 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.06 | 1,322,410 | 98,220 | `idx15_s14_w1_lin1_sym2` |
| 3 | 1 | 3 | 2 | 5 | 0,2 | 12 | 15 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.06 | 954,219 | 93,653 | `idx3_s15_w1_lin1_sym2` |
| 4 | 1 | 15 | 3 | 69 | 0,2,6 | 72 | 15 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.03 | 1,241,182 | 98,488 | `idx15_s15_w1_lin1_sym2` |
| 5 | 1 | 3 | 2 | 5 | 0,2 | 12 | 16 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.01 | 1,314,294 | 98,737 | `idx3_s16_w1_lin1_sym2` |
| 6 | 1 | 15 | 3 | 69 | 0,2,6 | 72 | 16 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.05 | 1,629,238 | 101,069 | `idx15_s16_w1_lin1_sym2` |
| 7 | 1 | 3 | 2 | 5 | 0,2 | 12 | 17 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.08 | 1,232,200 | 97,798 | `idx3_s17_w1_lin1_sym2` |
| 8 | 1 | 15 | 3 | 69 | 0,2,6 | 72 | 17 | 1 | 1 | 2 | AUTOMATIC(default) | 1 | 2200.0 | **UNKNOWN** | 2200.04 | 1,359,786 | 103,329 | `idx15_s17_w1_lin1_sym2` |
| 9 | 2 | 3 | 2 | 5 | 0,2 | 12 | 18 | 1 | 1 | 0 | AUTOMATIC(default) | 1 | 602.5 | **UNKNOWN** | 602.59 | 230,904 | 32,474 | `idx3_s18_w1_lin1_sym0` |
| 10 | 2 | 15 | 3 | 69 | 0,2,6 | 72 | 18 | 1 | 1 | 0 | AUTOMATIC(default) | 1 | 602.5 | **UNKNOWN** | 602.62 | 278,686 | 31,956 | `idx15_s18_w1_lin1_sym0` |
| 11 | 2 | 3 | 2 | 5 | 0,2 | 12 | 19 | 1 | 1 | 1 | AUTOMATIC(default) | 1 | 602.5 | **UNKNOWN** | 602.62 | 280,472 | 29,408 | `idx3_s19_w1_lin1_sym1` |
| 12 | 2 | 15 | 3 | 69 | 0,2,6 | 72 | 19 | 1 | 1 | 1 | AUTOMATIC(default) | 1 | 602.5 | **UNKNOWN** | 602.59 | 316,240 | 30,935 | `idx15_s19_w1_lin1_sym1` |
| 13 | 2 | 3 | 2 | 5 | 0,2 | 12 | 20 | 1 | 1 | 2 | PSEUDO_COST_SEARCH | 1 | 602.5 | **UNKNOWN** | 602.56 | 368,773 | 29,140 | `idx3_s20_w1_lin1_sym2_pseudo` |
| 14 | 2 | 15 | 3 | 69 | 0,2,6 | 72 | 20 | 1 | 1 | 2 | PSEUDO_COST_SEARCH | 1 | 602.5 | **UNKNOWN** | 602.62 | 290,636 | 30,170 | `idx15_s20_w1_lin1_sym2_pseudo` |
| 15 | 2 | 3 | 2 | 5 | 0,2 | 12 | 21 | 1 | 1 | 2 | PORTFOLIO_SEARCH | 1 | 602.5 | **UNKNOWN** | 602.61 | 445,410 | 34,468 | `idx3_s21_w1_lin1_sym2_portfolio` |
| 16 | 2 | 15 | 3 | 69 | 0,2,6 | 72 | 21 | 1 | 1 | 2 | PORTFOLIO_SEARCH | 1 | 602.5 | **UNKNOWN** | 602.59 | 630,179 | 35,678 | `idx15_s21_w1_lin1_sym2_portfolio` |

### Per-orbit and per-wave totals
- **idx3** (k=2, mask=5, pairs=0,2, orbit size 12): 8 jobs, statuses {'UNKNOWN': 8}. Wave1 canonical seeds [14, 15, 16, 17]: branches 954,219-1,314,294, conflicts 93,653-98,737, dt 2200.01-2200.08 s. Wave2 variants seeds [18, 19, 20, 21]: branches 230,904-445,410, conflicts 29,140-34,468, dt 602.56-602.62 s.
- **idx15** (k=3, mask=69, pairs=0,2,6, orbit size 72): 8 jobs, statuses {'UNKNOWN': 8}. Wave1 canonical seeds [14, 15, 16, 17]: branches 1,241,182-1,629,238, conflicts 98,220-103,329, dt 2200.03-2200.06 s. Wave2 variants seeds [18, 19, 20, 21]: branches 278,686-630,179, conflicts 30,170-35,678, dt 602.59-602.62 s.

### Wave2 variant notes (bounded 602.5 s budget; not directly comparable to 2200 s wave1)
- `sym0` and `sym1`: all four jobs UNKNOWN. On idx15 `sym0`/`sym1` reached 278,686/316,240 branches versus wave1 canonical 1.24M-1.63M over a longer budget; on idx3 230,904/280,472. These short runs give no closure and cannot be read as evidence for or against feasibility.
- `PSEUDO_COST_SEARCH` (seed20): both UNKNOWN; branches 368,773 (idx3) and 290,636 (idx15), conflicts 29,140/30,170.
- `PORTFOLIO_SEARCH` (seed21): both UNKNOWN; branches 445,410 (idx3) and 630,179 (idx15), conflicts 34,468/35,678. With one worker the logged subsolver behavior is still a single search; no portfolio speedup is claimed.

## Closure / positive outcome
- FEASIBLE/OPTIMAL count: **0**. INFEASIBLE count: **0**. UNKNOWN count: **16**.
- **No new closure and no positive witness in this run.** Both idx3 and idx15 remain UNKNOWN after these additional runs. CP-SAT UNKNOWN is a bounded negative only, not evidence of feasibility or infeasibility. The CP-SAT-reported excluded-orbit count therefore remains **102/104**, with idx3 and idx15 still open; full 104/104 closure was NOT achieved here.
- Combined canonical `lin1/presolve1/sym2` history (tracked round44-45 reports plus this run): idx3 and idx15 are UNKNOWN for all canonical seeds 2-17 tested across rounds44-46, with this run adding seeds14-17 at 2200 s each. No recorded INFEASIBLE or feasible witness for either target.
- Exploratory variants tested in this run and their outcome: `sym0`, `sym1`, `PSEUDO_COST_SEARCH`, `PORTFOLIO_SEARCH` each on both idx at ~602.5 s, all UNKNOWN. `RANDOMIZED_SEARCH`, `LP_SEARCH`, linearization2, presolve0 were not reached before the deadline.

## Validation / classification
- No job returned FEASIBLE/OPTIMAL, so no `solution.json` exists and `validate_solution.py` was not invoked on a real candidate; no `validation.json` exists. The manager was wired to invoke the scratch validator automatically on any FEASIBLE/OPTIMAL, record validation, log it, and terminate remaining jobs immediately.
- The copied validator reconstructs the full cover from the tracked anchors plus residual selection, checks 100 distinct lines and full 400-point loads exactly 2 (residual loads equal tracked demand), recomputes the 12-bit pair pattern against the orbit mask, and classifies the full 400-bit mask against the tracked 37,296-mask round41 known anchored-completion catalogue (`generated_raw_masks.tsv`). Validator readiness is inherited byte-identically from round45, where it was smoke-tested on synthetic Y0.

## Artifacts (all under `scratch/final2-round46/`)
- `run_cfg.py` (scratch worker, SHA-256 `f87d2205c02559af6ed00687e77dc82019622d0b2c9775f1341377c483b1359e`), `validate_solution.py` (byte-identical round45 copy, `7cbf44e465f73e77d3fdc22c2d974d2eedec7f7925b2640da994a6ccebffdf7c`).
- `manager46.py` (resilient 8-slot manager with atomic status writes/retry), `watcher46.py` (terminal-event watcher), `summarize46.py`, `queue.json` (24 entries), `manager.log`, `manager_status.json`.
- `runs/<tag>/run.log` and `runs/<tag>/result.json` for each of the 16 completed jobs. `summary.json` (full machine-readable rows, per-orbit/wave totals and hashes) and this `REPORT.md`.
- Provenance SHA-256:
  - `run_cfg.py`: `f87d2205c02559af6ed00687e77dc82019622d0b2c9775f1341377c483b1359e`
  - `validate_solution.py`: `7cbf44e465f73e77d3fdc22c2d974d2eedec7f7925b2640da994a6ccebffdf7c`
  - `manager46.py`: `f86f64166921d50d585728524146e111df321c361b28feffa88367d2e5738195`
  - `watcher46.py`: `1ba09b5c628cb82049e7c07110a941989e526519aa5d57c5c9f45e873becd0e6`
  - `summarize46.py`: `46b383afaa8ac10997171d6351ab8bc6d95f47a3ab7aab615a498bd339b41a5f`
  - `queue.json`: `73e5cb6d305e6c9b5c3d68ce527d4aef10dac42eca9e8b1daedd439db5efcad8`
  - input `research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json`: `3e2499aeac16202bb78860585f8efbe5c296378bba128b58349bf0bf6ce56d67`
  - input `research/experiments/w37-pair-hard-round44-20261227/root_pair_orbits.tsv`: `c2b4bf5e50aeb4824561b09256e0c0cc2848b80447a60a8035b600ffcd3ba486`
  - input `research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv`: `a684d41d64c320286308579b42e03ce063b513faf93bfcbdf488a89905742574`
  - input `research/experiments/w37-final2-round45-20261227/run_cfg.py`: `1331844fe77e0120b4aa72bb7918107fa91bd89df3e72079398bb1420c562824`
  - input `research/experiments/w37-final2-round45-20261227/validate_solution.py`: `7cbf44e465f73e77d3fdc22c2d974d2eedec7f7925b2640da994a6ccebffdf7c`

## Honest limits
- This was a bounded wall-clock CP-SAT portfolio (about 47 minutes from manager start to deadline), not a proof of feasibility or infeasibility for either open orbit. UNKNOWN records only the search effort at the configured wall-time limit.
- Wave2 variants received only ~602.5 s each because the deadline was fixed; their branch counts are not comparable to the 2200 s canonical jobs. Only 16 of 24 queued jobs launched. Other workers were using CPU during the window, so achieved branch counts reflect shared-machine conditions; single-worker determinism per seed/config still holds.
- No solver parameter search beyond the listed variants was performed; in particular LP_SEARCH, RANDOMIZED_SEARCH, lin2 and nopresolve remain untested, and their absence is not a negative result.
