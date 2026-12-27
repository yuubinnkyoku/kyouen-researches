# kernel-proof-round26 — task-120 scratch

Rigorous signed-kernel S40 proof attempt with the verified round23 CNFs, longer
bounded arms, fresh solver backends and an external watchdog for solvers whose
PySAT wrapper has no interrupt. Only NEW scratch files; no tracked edits/commits.

See `REPORT.md` for the full evidence and honest verdict.

**Status (final):** no SAT witness, no UNSAT proof; S40 remains **UNKNOWN**.
Final 780 s bounded portfolio: Glucose42 (direct, seed 20261227) graceful
UNKNOWN at 780.019 s / 1,304,742 conflicts; MapleCM (totalizer) graceful
UNKNOWN at 780.003 s / 691,163 conflicts; CaDiCaL300 (totalizer) and CaDiCaL195
(direct) were still solving when the external watchdog killed them at the
825.943 s driver cutoff, so they have no solver result or statistics. No trade
lower-bound improvement is claimed. Scratch total ~0.11 MB. Probe finding:
PySAT 1.9.dev27 CaDiCaL/Kissat `interrupt()` are unimplemented, which explains
round23's killed CaDiCaL rc=1 arms (not proof logging); Kissat404 gave native
0xC0000005 twice and was excluded.

## Provenance of copied builder

`cnf_model.py` and `common.py` are byte copies of the tracked tracked
`research/experiments/w37-kernel-weight-round23-20261227` files (SHA-256 equal).
`unit_tests.py` and `controls.py` are copied unchanged from the same directory
and rerun here from scratch.

| encoding | nvars | clauses | full-clause SHA-256 of builder output |
|---|---:|---:|---|
| direct shared-threshold | 11,592 | 306,674 | `41563f6722abeb278ff42a7dcde13b07b2875e197423732acff5c007adccba32` |
| totalizer+reverse | 29,192 | 177,874 | `aeaf408916f770ea7126ed8640995cc2d31cf0979bbcaa8002052ea636f83559` |

Exhaustive projected-equivalence tests: `unit_tests.json` (28 checks / 21,708
assignment solves, all pass). Full W(3,7) controls with the known a24 hint:
`controls.json` (`all_ok=true`: forced hint SAT at S48 decoding exactly to the
hint; forced S47 and S40 UNSAT for both encodings).

## Round26 files

- `run_arm.py` — one bounded arm: build via copied verified builder, run solver,
  independent SAT verification (all clauses satisfied + ternary/support +
  `Mx=0` point loads equal), optional DRUP proof save, final JSON via `os._exit`.
- `run_portfolio26.py` — launches the arms from a JSON list (<=4) as separate
  single-core OS processes, enforces a shared wall deadline, records whether a
  process returned a result or was killed by the external watchdog. Timer-based
  graceful results are written by `run_arm.py`.
- `arms_probe.json`, `arms_probe2.json`, `arms_final.json` — arm definitions.
- `logs/`, `results/`, `portfolio_final.json`, `probe*_summary.json`,
  `FOUND_*.json` (none expected unless SAT), `proofs/` — run evidence.
- `unit_tests.py/.json`, `controls.py/.json`, `cnf_model.py`, `common.py` — copied
  verified builder and rerun checks.

## Reproduce

From this directory:

```powershell
python unit_tests.py
python controls.py
python run_portfolio26.py --arms arms_final.json --secs 780 --grace 45 --summary portfolio_final.json
```

Do not rerun heavy arms casually (bounded manual search only). Python 3.12,
PySAT 1.9.dev27, OR-Tools 9.15.6755 installed. No tracked file was modified by
this task.
