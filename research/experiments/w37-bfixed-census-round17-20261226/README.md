# bfixed-round17 — completed B_pseudo-fixed m=2 line-side 2-cover census

Task-76, scratch-only (no tracked edits, no commits). Everything here is untracked
evidence under `scratch/bfixed-round17/` (~18 MB).

## Headline (COMPLETE, not a lower bound)

* **B_pseudo cube000 is exhausted at exactly 2800 solutions**, not merely extended
  beyond round7's 1614. Eight independent exhaustive configurations (three
  distinct search trees) all print `status exhausted` / `solutions 2800` and
  the identical 2800-element solution set.
* Round7's six exhausted cubes = 7280; therefore the **complete number of
  B_pseudo-invariant line-side m=2 covers of W(3,7) is 7280 + 2800 = 10080**
  distinct verified covers. Relative to the tracked old set: 1428 contained,
  **8652 new beyond old1428**, and **1186 new beyond round7's 1614 cube000
  partial union (8894 -> 10080)**.
* Every one of the 2800 cube000 masks is directly validated (100 distinct lines,
  all 400 point loads == 2, B_pseudo/lp invariant). Profiles are **only the
  known three**: cube000 `H_A=1056, H_B=848, Y0_type=896`; the 1186 beyond
  round7's 1614: `H_A=484, H_B=344, Y0_type=358`. **No NEW profile.**
  Total over all 10080: `H_A=4032, H_B=3024, Y0_type=3024`.
* **All 2800 cube000 covers are in the existing known1428 Sp-orbit family** by
  positive transvection walks: the 1186 beyond-1614 all hit tracked known1428
  within at most **711,892** steps (seed12345), and all 2800 hit within at most
  **767,639** steps (seed777), far inside the 20,000,000 cap. Zero walk
  survivors, zero walk-resistant candidates, no evidence of a new orbit.
* Fidelity: our R1 default node-cap run reproduced round7's 1614 exactly in
  count, conflicts, profile split (572/504/538) and min Y0 overlap 5. R2's
  first 1614 bitstrings equal R1; R2..R9 full sets are identical.

Full evidence, run table, profile/overlap detail, commands and honest limits:
[REPORT.md](REPORT.md). Machine-readable:
[out/results_summary.json](out/results_summary.json).

## Layout

* `src/` — scratch copies of tracked round7 `quotient_search.c`, builders,
  generators, verifiers; patched-capacity `spwalk.c`; `make_transvections.py`;
  our `analyze.py` / `summarize_final.py`.
* `systems/` — rebuilt m2 systems and `cubes/B_cube_*.txt`.
* `bin/` — own `quotient_search.exe`, `spwalk.exe` compiled with gcc.
* `logs/` — raw `R*.log/.err/.sol`, final analysis, novel records/walk TSVs.
* `out/` — `analysis_final.json`, `results_summary.json`, meta/JSON probes.
* `transvections.bin`, `known1428_hex.txt` — walk inputs materialized read-only
  from tracked sources.

No process remains running (all runs ended naturally; `Get-Process
quotient_search` count 0 at 20:06:10 JST).
