# y0-recomb-round11 — exhaustive forced-Y0 pair / hybrid scan (task-50)

Scratch-only (gitignored), read-only on tracked files. No tracked edits or commits.

Question: does any pair P,Q of known m4 covers with Y0 ⊆ P∪Q and P∪Q ≠ full (non-complement)
admit a forced-Y0 hybrid H = P △ (union of chosen components of P△Q) containing all 100 Y0 lines?
If yes, H is an m4 cover containing Y0 and R = H\Y0 is a 100-line disjoint 2-cover, solving fixed-Y0.

Result: **NEGATIVE for all 40,910 catalogued m4 covers** (known27480 ∪ round9new1670 ∪ gen2new11524 ∪ r11new236):
20,528 OR-full unordered pairs = 20,455 complement + 73 genuine non-complement.
All 73 genuine pairs have P△Q as a **single connected component** containing both P-side and Q-side Y0 lines
(mixed), so no forced-Y0 full-component hybrid exists. **0 hybrids; no witness file.**
Secondary exact binary MILP for generalized balanced sub-trades inside each pair reported all 73 infeasible.

See `REPORT.md` for tables, evidence and caveats. Scripts: `recon.py`, `scan_unions.py`, `decompose.py`,
`sub_trade_milp.py`, `milp_diag.py` (CP-SAT script `cpsat_subtrade.py` was written but NOT run: wrapped per lead).
Logs: `recon.log`, `scan_unions.log`, `decompose.log`, `sub_trade_milp.log`, `sub_trade_milp_smoke.log`.
JSON: `output/union_scan_summary.json`, `output/decompose_summary.json`, `output/sub_trade_milp_summary.json`.
