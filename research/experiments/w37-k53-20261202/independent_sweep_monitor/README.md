# Monitor of the `long` k=53 CDCL sweep (read-only watchdog)

2026-12-02, independent observer for the sweep launched by the parent from
`../independent_sat/`:

```sh
python run_sweep.py --job long --wall 1200 --conf-cap 30000000 --workers 14 \
                    --mode exact --cap-k 4 --cover-card 1 --use-cap 1
```

Nothing here touches the parent's job: `monitor.py` only reads
`../independent_sat/results_long.jsonl`. Every write stays in this directory.

| file | role |
|---|---|
| `monitor.py` | poller; appends one JSON snapshot to `progress_log.jsonl` (`--loop --interval 175`) |
| `progress_log.jsonl` | the progress log: record count, status counts, per-orbit conflicts/seconds, coverage of the 86 orbits |
| `verify_pipeline.py` | own driver: both controls + 3 orbits (+ one 300 s probe), own model extraction and own verifier |
| `verify_runs.jsonl` | output of `verify_pipeline.py` (one JSON record per case) |
| `analyze.py` | turns snapshots + records into `estimate.json`; per-orbit table in `per_orbit.json` |
| `estimate.json` | end-of-run state, survival bound, conflict-rate decay, projections |
| `per_orbit.json` | the 86 orbits: extras, required lines M, waste budget, candidate count, status |
| `SUMMARY.md` | what the monitor saw, the control verification, and the estimate |

Nothing in this directory is imported by `../independent_sat/`; `verify_pipeline.py` imports
`sat_common` (read-only) with `sys.dont_write_bytecode = True` so it cannot even create a
`__pycache__` there.

Reproduce:

```sh
python monitor.py                              # one snapshot
python monitor.py --loop --interval 175        # keep polling
python verify_pipeline.py --wall 60 --ctl-wall 180 --conf-cap 6000000
python analyze.py
```
