#!/usr/bin/env python3
"""Render README.md and REPORT.md from summary.json + stopped.json."""
import json, time
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
E = S["enumeration"]; M = S["models"]; W = S["workers"]
model_rows = "\n".join(
    f"| {m['idx']} | {m['tag']} | {m['solver']} | {m['seed']} | {m['perm']}/{m['rndphase']}/{m['shuffle']} | {m['solve_elapsed_s']:.2f} | {m['total_elapsed_s']:.2f} | {m['profile_label']} | {m['walk_hit_step']} | {m['aut_line_graph']} / {m['aut_colored_bipartite']} | `0x{m['hex'][:16]}...` |"
    for m in M)
full_hex = "\n".join(f"- model {m['idx']} ({m['tag']}): `0x{m['hex']}`" for m in M)
worker_rows = "\n".join(
    f"| {w['tag']} | {w['solver']} | {w['seed']} | {w['perm']}/{w['rndphase']}/{w['shuffle']} | {w['models_found']} | {w['status']} |"
    for w in W)
aut_by_idx = {m["idx"]: m for m in M}
report = f"""# Round14 scratch — SAT enumeration outside explicit1621 (task-61)

**Bottom line.** 14 PySAT worker processes were launched at 2026-12-26 18:27:57 JST;
11 effective workers (3 non-incremental solvers failed at build) ran until they were
stopped at 18:35:50 JST (~7m53s wall). They produced **8 distinct valid 2-covers outside
the explicit 1621-mask pool** (`A` 186 repaired + `B` 1428 fixed + `E` 7 extras incl. Y0).
**Every one is profile H_A, every random transvection walk hit reconstructed known1428
within 15,844–240,064 steps (budget 20,000,000), and every line-graph and coloured
bipartite incidence-graph automorphism group has exact order 4.** Thus all 8 are
existing pseudo-orbit members; **no new orbit, no asymmetric 2-cover, no new profile, no
fixed-Y0 solution**. This is bounded enumeration, not an exhaustive census. No tracked
file was edited and no commit was made; all artifacts are new scratch files only.

## 1. Encoding and blockers

Variables are the 400 isotropic lines of W(3,7) in tracked `wplane.build(7)` order. For
each of 400 points its 8 incident lines have exact sum 2:

* at most 2: all C(8,3)=56 negative triples per point -> 22,400 clauses;
* at least 2: 8 positive clauses of size 7 (omit one variable) per point -> 3,200 clauses;
* explicit blockers: one all-negative 100-literal clause for each of the 1621 masks in
  tracked `pools.json.gz` (`A`+`B`+`E`) -> 1,621 clauses.

Total 27,221 clauses on 400 variables. The encoding and blocker set were verified in every
worker (`base=25600 blocked=1621 total=27221`). After each model the worker adds an
incremental 100-literal negative no-good in its own variable numbering and continues.
Diversification modes: random permutation of the 400 variable names, shuffled clause
order, random initial phase polarities (CaDiCaL `set_phases`, Glucose `set_phases`), solver
random seeds and (for CaDiCaL195 randomized runs) `lucky=0, shuffle=1`.

## 2. Workers

Launched 14 (`pids.json`), all stopped at 18:35:50.906 JST (`stopped.json`).

| tag | solver | seed | perm/rndphase/shuffle | models | status |
|---|---|---|---:|---|---|
{worker_rows}

* `maplechrono`, `maplesat`, `lingeling` failed immediately with PySAT
  `NotImplementedError('Incremental mode is not supported ...')`; they did not solve and
  their absence is a build limitation, not a timeout or UNSAT claim.
* 7 effective workers produced models; 4 effective workers (`c195_p101`, `c195_p102`,
  `c195_p301`, `c300_base402`) had produced no model when stopped. `c153_p501` produced 2
  models; every other producing worker produced 1.
* Wall-clock stop was coordinated with the lead; the workers' own 780 s max-time had not
  yet expired. No claim is made about whether the 4 zero-model workers would later solve.

## 3. Models (all independently validated)

Every record was rechecked from geometry in `classify.py`: exactly 100 distinct lines,
all 400 point loads exactly 2, worker-reported lines consistent, and no literal membership
in A/B/E. `results.jsonl` stores full 100-line lists, full hex, profile, walk evidence,
source/timing and raw source records; `summary.json` adds exact Aut counts and worker status.

| # | worker tag | solver | seed | perm/rnd/shuf | solve s | total s | profile | walk hit step | Aut line / bip | hex |
|---:|---|---|---:|---|---:|---:|---|---:|---|---|
{model_rows}

Full masks (100 hex digits; line l present iff bit l of the integer):

{full_hex}

Walk hits range 15,844–240,064 steps against budget 20,000,000. For every model the
terminal mask emitted by `spwalk.exe` was checked to be a literal member of the
reconstructed 1428 set and an independently valid 2-cover. A hit proves the starting
model is an Sp-image (same orbit family) of a known1428 member; therefore all 8 are
existing-orbit transports, not independent new orbits. Model 7 is the second model from
the same incremental `c153_p501` solver instance after adding the no-good for model 0.

## 4. Automorphism orders

`make_ir_aut_m2.py` derives `ir_aut_m2.c` from tracked round11 `ir_aut.c` by changing only
the selected-side constants (100 lines; load 2; line graph n=100 8-regular edges=800;
coloured bipartite n=500, line degree 8, point degree 2, edges=1600; colour split at 100).
Compiled `gcc -O3 -march=native -fopenmp`. Exact individualization-refinement enumeration
with cap 4096 returned complete counts, not capped lower bounds:

* line graph (100 selected lines, edge iff intersect): order **4** for all 8 models;
* coloured bipartite incidence graph (100 lines colour0 + 400 points colour1): order **4**
  for all 8 models.

Calibration: on round13's tracked root model `sat_model0_aut_nx.json` (H_B), the adapted C
returns line count 16 complete and bip count 16 complete, matching root's independently
computed NetworkX line-graph Aut order 16. `aut_line_bip_final.jsonl` stores per-model
counts, completeness, search nodes and CPU elapsed. Since both groups have order 4 > 1,
none of these 8 models is asymmetric/trivial-stabilizer.

## 5. Honest limits

* Enumeration is bounded by wall-clock/CPU contention and the stop time; it is not a
  proof that no other models exist. 8 models are all outside the explicit1621 masks but
  belong to the already known pseudo orbit by walk evidence.
* A walk hit is decisive evidence of existing orbit; no-hit within 20M would only have
  been bounded evidence for a candidate. No candidate arose.
* Raw `models/*.models.jsonl` emitted before the stop contain a worker-side reporting bug:
  `valid:false` and `loads` keyed by point id (each value 2) because the old worker
  compared a point-keyed Counter to `{{2:400}}`. The underlying lines are valid, as
  independently confirmed in `results.jsonl`/`summary.json`. `worker.py` in this directory
  is fixed to write `valid:true` and `loads_hist:{{"2":400}}` for future runs; raw files are
  retained unmodified as emitted. Active-worker text logs remained empty due to buffering
  at forced stop, so structured `.models.jsonl` is the timing evidence.
* No NetworkX rerun was performed on the 8 new models; exact Aut results are from the
  calibrated C port, with complete counts far below cap.

## 6. Files

`worker.py`, `launch.ps1` (launched workers), `pids.json`, `stopped.json`; `models/` raw
worker outputs; `prepare_inputs.py`, `known1428_hex.txt`, `known1621_hex.txt`,
`transvections.bin` (SHA256 `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1`,
copied read-only from scratch/m2-random-round14 where it was built by tracked
`orbit_search.build_orbit_tools`), `spwalk.c`/`spwalk.exe` (tracked round13 walker),
`classify.py`, `results.jsonl`; `make_ir_aut_m2.py`, `ir_aut_m2.c`/`.exe`,
`prep_aut.py`, `geometry.txt`, `tasks.bin`, `aut_tasks_hex.txt`,
`aut_line_bip_final.jsonl`, `make_calib.py`, `tasks_calib_root13.bin`,
`aut_calib_root13.jsonl`; `summarize.py`, `summary.json`, `make_report.py`,
`README.md`, `REPORT.md`, probe scripts. Total scratch size is well under 200 MB.
"""
(HERE / "REPORT.md").write_text(report, encoding="utf-8")
readme = f"""# m2-sat-outside-round14 — task-61 scratch (untracked; no commits/tracked edits)

**Result:** 8 distinct SAT models outside explicit1621 found in ~7m53s by parallel PySAT
enumerators; all valid 100-line 2-covers, all profile H_A, all walk-hit reconstructed
known1428 within <=240,064/20M steps, exact line-graph and bipartite Aut order 4.
Existing orbit only; no new/asymmetric 2-cover, no fixed-Y0 solution. Bounded, not exhaustive.

## Reproduce

```powershell
cd scratch/m2-sat-outside-round14
pwsh -NoProfile -File launch.ps1 -MaxTime 780   # launches models/*; stop via stopped.json PIDs if needed
python -u prepare_inputs.py
./spwalk.exe transvections.bin known1428_hex.txt models_hex.txt 20000000 2026122699 12
python -u classify.py                            # independent validation + orbit evidence -> results.jsonl
python -u make_ir_aut_m2.py; gcc -O3 -march=native -fopenmp -o ir_aut_m2.exe ir_aut_m2.c
python -u prep_aut.py; ./ir_aut_m2.exe geometry.txt tasks.bin aut_line_bip_final.jsonl 8 4096
python -u summarize.py; python -u make_report.py
```

`transvections.bin` is the 2400x400 uint16 symplectic-transvection table on the 400 lines
(built via tracked `orbit_search.build_orbit_tools`; copy hash in REPORT). `spwalk.c` is
copied from tracked round13. `ir_aut_m2.c` is generated from tracked round11 `ir_aut.c`
with only m=2 constants changed; calibration on round13 root model matches NetworkX Aut16.

Raw `models/*.models.jsonl` have a known worker-side `valid:false`/point-keyed `loads`
reporting bug; canonical independently validated data are `results.jsonl` and `summary.json`
(all `valid:true`). Fixed `worker.py` now writes `valid:true`, `loads_hist:{{"2":400}}`.

See `REPORT.md` for tables, full hex witnesses, evidence and limits. No tracked file edited.
"""
(HERE / "README.md").write_text(readme, encoding="utf-8")
print("wrote REPORT.md", (HERE / "REPORT.md").stat().st_size, "README.md", (HERE / "README.md").stat().st_size)
