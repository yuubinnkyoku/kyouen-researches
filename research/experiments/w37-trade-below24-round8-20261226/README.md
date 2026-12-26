# Round8 scratch: trade-below24 (task-29)

See [REPORT.md](REPORT.md). Result: no trade below a=24 found; fixed a=23
partial-spread and general CP-SAT runs with a24 hint both UNKNOWN after
600 s (8 workers each).

Files:
- `trade_search.py` — reproducible CP-SAT model (partial/general, fixed a or
  min objective, optional a24 hint and optional matrix symmetry).
- `a24_hint.json`, `a28_trade.json` — read-only copies of root round7 hints.
- `runs/partial_a23_asis.json.log`, `runs/partial_a23_asis.reconstructed.json`
  — solver log and log-reconstructed summary for the partial-spread run.
- `runs/general_a23_asis.json`, `runs/general_a23_asis.json.log` — general run.
- `runs/smoke_partial_a23.json(.log)` — 8 s smoke test only, no result claim.
- `logs/` — captured stdout (partial stdout empty because wrapper exited on
  its post-solve bug; general stdout has JSON summary).

All files are under 100 MB total. No tracked files were changed or committed.
