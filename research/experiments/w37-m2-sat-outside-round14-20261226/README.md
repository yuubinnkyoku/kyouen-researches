# m2-sat-outside-round14 — task-61 scratch (untracked; no commits/tracked edits)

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
(all `valid:true`). Fixed `worker.py` now writes `valid:true`, `loads_hist:{"2":400}`.

See `REPORT.md` for tables, full hex witnesses, evidence and limits. No tracked file edited.
