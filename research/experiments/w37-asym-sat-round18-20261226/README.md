# asym-sat-round18 — task-83 scratch (untracked; no commits/tracked edits)

**Result:** randomized PySAT portfolio produced **11 distinct valid 100-line 2-covers**
of W(3,7), all outside literal pools old1428 / known1621 / known10080. Profiles
**H_A 8, H_B 1, Y0_type 2**; exact C line-graph and coloured bipartite Aut
(complete, cap4096): **order4 ×8, order16 ×3**; 11/11 random Sp-transvection walks
hit `known1428` (steps 4,855–150,162). **Zero trivial-Aut/asymmetric models; no new
orbit, no new profile, no Y0-disjoint cover.** CP-SAT: 0 models (48/48 single-worker
40s attempts UNKNOWN). XOR/hash workers: 0 solving runs (startup backend-map bug,
`Glucose41`). Bounded campaign, not exhaustive/non-existence. Scratch ~3.6 MB.

## Reproduce (finalization)

```powershell
cd scratch/asym-sat-round18
python -u src/classify.py > out/classify_final.log   # validate/profile/membership/walk/exact C Aut
python -u src/make_report.py                         # REPORT.md + results_summary.json + launch registry
```

Search workers were launched 20:31–20:44 JST and force-stopped at 20:52:06 JST;
configs/PIDs/outcomes are in REPORT.md §3, `out/launch_registry.json`,
`out/pids_sat.json`, `out/stopped.json`, `logs/`. Baseline launcher:
`pwsh -NoProfile -File src/launch_sat.ps1 -MaxTime 1050`; extra PySAT/CP-SAT/XOR
commands are the per-tag invocations documented in REPORT §3 (XOR script is as-run
and fails until its eager backend map is fixed).

## Layout

* `REPORT.md` — full tables, witnesses, worker outcomes, limits.
* `results.jsonl` — 11 full records (lines, profile, memberships, walk, exact Aut).
* `summary.json` / `results_summary.json` — compact final tallies + worker table.
* `models/*.models.jsonl` — raw worker records (11 rows; worker `valid:true`, verified).
* `logs/` — per-worker logs/stderr; `out/` — Aut raw, walk cache, geometry, stop state.
* `src/` — `common.py`, `sat_worker.py`, `cpsat_worker.py`, `xor_worker.py`,
  `launch_sat.ps1`, `classify.py`, `make_report.py`, `pilot_solvers.py`, copies of
  tracked round14 `ir_aut_m2.c` and `spwalk.c`.
* `bin/` — compiled `ir_aut_m2.exe`, `spwalk.exe`.
* `data/` — deterministic inputs copied read-only from tracked artifacts/teammate
  scratch; hashes/provenance in `data/README_data.txt`.

No tracked file edited; no commit/push. All artifacts new under `scratch/asym-sat-round18/`.
