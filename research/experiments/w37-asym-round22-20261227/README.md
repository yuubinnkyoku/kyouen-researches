# asym-round22 (task-100) — fresh asymmetric 2-cover constructions

Scratch-only, untracked, <=150 MB (~2.5 MB); **no commits, no tracked edits**. Full details and honest limits in [REPORT.md](REPORT.md).

## Result

* **CEGAR multi-iteration SAT:** 17 launched Glucose42/CaDiCaL153/MapleSAT worker configurations (6 active max after CPU coordination), 8 distinct valid 100-line 2-covers of W(3,7), all with loads `{2:400}`. Exact complete Aut census: 5 × `Y0_type` (line = bip Aut 16), 3 × `H_A` (line = bip Aut 4). **Zero Aut-order-1/asymmetric models, zero new orbit/profile, zero Y0-disjoint/container.** Two arms completed 2 full CEGAR iterations each (seed6109 and seed6110); all 8 transports hit tracked `known1428` and all 8 recovered `h` independently verified (`h^2=-I`, 8 fixed lines/196 pairs). No arm reported UNSAT; zero-model arms were externally stopped/censored.
* **Novel symmetric-quadric probe:** 242,450 symmetric forms over F7 (120,000 uniform random, all 2,400 nonzero diagonal, 2,401 circulant, 117,649 block-2×2) scanned for lines by projective zero count `t_l ∈ {0,1,2,8}`. **Zero forms gave even 100 lines of any single type**, hence zero candidate covers; t1 random max 96, t2 modes 224/168 etc. Bounded probe, not exhaustive over all 7^10 forms.

## Layout / reproduce

* `REPORT.md` — methods, model table, arm accounting, quadrics histograms, limits.
* `results/results.json`, `results/results.jsonl` — 8 validated models with full hex/lines/Aut/overlaps/transports.
* `results/arms.json`, `out/launched_arms*.json`, `out/stopped_arms.json` — launched configs, PIDs, outcomes.
* `results/quadrics_scan.json`, `results/quadrics_digest.json`, `logs/quadrics_scan.out` — quadrics probe complete histograms/digest.
* `src/` — `quadrics_scan.py`, `cegar_worker.py`, `cegar_worker_maple.py`, `classify_fast.py`, `aggregate.py`, read-only copies/adaptations of round19 `common.py`/`transport.py`/`quick_check.py`/`ir_aut_m2.c`.
* `models/`, `logs/`, `out/` — raw worker rows/logs, copied read-only transvection tables, validation/Aut outputs.

```powershell
cd scratch/asym-round22/src
python -u quadrics_scan.py 120000
python -u classify_fast.py
..\ir_aut_m2.exe ..\out\geometry.txt ..\out\tasks.bin ..\out\aut_results.jsonl 4 4096
python -u aggregate.py
```
