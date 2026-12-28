# 2026-12-28 n11 third-party raw audit (1335z lane)

Independent re-parse (fresh parser, no kit code) of the two most
recent terminal closures on main: 33779 closure 3246dd0b
(STOP_AT_WIN 51/62, WIN child 954144) and 32518 terminal closure
4fce75ee (full-LOSS 62/62). Inputs fetched at a15da43a.

Results: 566 checks, 0 fails (audit-results.json).
- 33779: 51/51 verdict rows verified; WIN child 954144
  two-impl concordance independently re-verified (gate 4/4
  node-exact 6,326,681 result=1 + third pair-identical
  result=1 nodes=7,493,352); 954139 escalation pattern accepted.
- 32518: 62/62 full-LOSS independently confirmed, 0 WIN rows.

Finding: the 33779 closure publish's merged raw-gate-passes.txt
is truncated - 180/204 replay rows, cut mid-954143, missing the
last 6 done keys in priority order including the WIN child -
inconsistent with the closure commit's "204 gate rows" claim.
The per-key gate files are published and complete the evidence.
Corrigendum pushed in the same session: merged file rebuilt as
the pure concatenation of the published prefix + the six
published per-key gate files (72,617 bytes, 204 rows). Verdict
CSV and all other closure artifacts unchanged.

Kit: research/experiments/n11-third-party-raw-audit-1335z-20261228/

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
