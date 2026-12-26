# cegar-asym-round19 — task-89 scratch (untracked; no commits/tracked edits)

**Result (bounded negative):** round19 found **2 distinct valid 100-line 2-covers of W(3,7)** — one by CEGAR stabilizer avoidance, one by fixed XOR-hash SAT. Both verify exactly (100 distinct lines, every point load2). Both are **H_A**, have **complete exact Aut order 4 on line and coloured bipartite graphs**, and have **positive literal transvection walks into known1428** with recovered explicit stabilizers `h=g B_pseudo g^-1` (8 fixed lines/196 pairs, `h(D)=D`, `h^2=±I`). **Zero trivial-Aut/asymmetric models, zero new orbit/profile, zero Y0-disjoint or Y0-containing m4.** No Aut1 → no HUGE alert.

**CEGAR core is implemented and worked end-to-end for one completed iteration:** all 11 tracked round18 SAT models got explicit transported stabilizer `h` recovered (walk path product + matrices; all 11 verified), and these 11 NAE invariance-avoidance constraints were preloaded (`nvars=2556`, `clauses=44326`). Glucose42 returned CEGAR model CEGAR-0 at `solve_elapsed=235.89 s`; its walk hit known1428 at step80324, `h` verified, the model violates the new NAE clause, and worker incrementally added exact no-good + 785 NAE clauses (+196 aux vars; `nvars=2752`, `clauses=45112`) then resumed solving. Only this one round19 CEGAR model/iteration survived; other arms and the idx=1 continuation were censored by the session interruption, not solver-reported UNSAT/timeouts.

**XOR-hash SAT:** round18 `Glucose41` startup bug fixed. 8 arms launched (1–3 random parity equations on 96–200 lines, Tseitin CNF, random targets). Three Glucose42 arms reached own maxtime and logged DONE: `g42 h1 sz200 poolnone` returned the one XOR model at 242.33 s then idx1 interrupted after535.81 s (total780.06 s); two zero-model g42 cells were interrupted after778.88 s and808.86 s. Five Cadical/C300 arms persisted only startup lines (censored, zero models, not UNSAT). XOR model's logged parity equation independently rechecked odd (target1). It is a known-orbit H_A transport.

## Reproduce / inspect

* `REPORT.md` — full encoding counts, transport derivation, exact model table/witnesses, worker statuses/timestamps, limits.
* `results.jsonl` — 2 full validated records incl. worker/independent h matrices+permutations and walk hits.
* `results_summary.json` / `summary.json` — compact bottom line, CEGAR clause/iteration accounting, full 16-arm worker table, artifact hashes. `out/finalize.log` — finalizer output.
* `src/quick_check.py` + `bin/ir_aut_m2.exe` + `src/finalize.py` — independent validation, profiles, memberships, fresh walks, exact Aut, final artifacts (`out/quick_check.json`, `out/aut_results.jsonl`).
* `src/cegar_worker.py`, `src/xor_worker.py` — search workers (combined with `src/transport.py`, `src/prep_transvections.py`, `src/extract_round18.py`).
* `models/` — 2 raw worker model rows; `logs/` — all arm logs; `out/` — transvection tables, round18 transports, geometry/Aut inputs.

```powershell
cd scratch/cegar-asym-round19
python -u src/quick_check.py
bin/ir_aut_m2.exe out/geometry.txt out/tasks.bin out/aut_results.jsonl 4 4096
python -u src/finalize.py
```

Scratch-only new directory (~2.6 MB), far below 200 MB; no tracked file edited, no commit/push. Workers ran 21:04–21:20 JST 2026-12-26; session gap occurred before the 21:27/21:30 planned cutoffs, so arms without persisted DONE lines are censored.
