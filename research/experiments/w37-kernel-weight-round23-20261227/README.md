# kernel-weight-round23 — task-104 scratch

Verified signed ternary kernel CNFs for W(3,7), controls, and bounded S40 portfolio.
See `REPORT.md` for derivations, test results, and honest conclusions.

**Status:** no SAT witness, no UNSAT proof; S40 UNKNOWN. Two arms returned bounded
UNKNOWN; two proof-enabled CaDiCaL arms exited abnormally without a result. No
trade lower-bound improvement is claimed. Total scratch size ~99 KB.

## Files

- `cnf_model.py` — generic `build_direct` shared-threshold and `build_totalizer`
  PySAT-totalizer-with-reverse-clauses exact encodings, plus `decode_model`.
- `common.py` — local byte copy of tracked round22 geometry helper (reads
  tracked `quotient.py`; writes nothing).
- `unit_tests.py`, `unit_tests.json` — exhaustive projected-equivalence tests on
  14 tiny instances x 2 encodings = 28 checks / 21,708 assignment solves; all pass.
- `controls.py`, `controls.json` — full W(3,7) tracked a24 hint forced at S48
  (SAT, decoded exactly), S47 (UNSAT), S40 (UNSAT), both encodings; all pass.
- `run_solver.py` — one bounded arm; independent SAT verifier; optional gzip DRUP
  proof extraction. `run_portfolio.py` — launches four 600 s arms concurrently.
- `portfolio_summary.json`, `results/*.json`, `logs/*.log` — arm statuses/stats.
  `S40_totalizer_maplecm` and `S40_direct_glucose42` are completed UNKNOWN bounded
  timeouts. The two `*_cadical195` arms are `NO_RESULT_NATIVE_EXIT_DURING_SOLVE`
  (not valid UNKNOWN verdicts and not evidence).
- `proofs/` — empty; no `FOUND*` exists.

## Reproduce

From this directory (Python with pysat/ortools/scipy/numpy; incremental tests and
controls take only a few seconds): `python unit_tests.py`, `python controls.py`.
The solver run was `python run_portfolio.py 600`; do not rerun heavy arms
casually (long-running search is manual, bounded). No tracked edits/commits.
