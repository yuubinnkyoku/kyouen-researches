# beyond24-audit-round29 (task-137)

Independent audit of the tracked beyond-24 trade hints
`research/experiments/w37-trades25-20261226/output/a25_normalized_hint.json`
and `a28_trade.json`. Scratch only; no tracked edits, no commits.

## Result

* **a25 (`P`,`N`) is a genuine valid incidence trade**, volume 25, both sides
  25 distinct pairwise-skew lines (partial spreads) covering the same 200
  points once each; point histogram `{0:200,1:200}` on each side, signed
  incidence L1=0. Bipartite P-N graph: 25+25 vertices, 200 simple edges,
  8-regular, one component `[50]`. `common.verify` returns `ok:true` and
  indecomposable. No violations. It is a **solver hint only** (arrays, no
  status metadata), documented in K3390 as a round5 known a25 trade
  Sp-normalized to place line0 in the positive side; it is not a new object
  and not a CP-SAT/a28 output. Independent bipartite graph isomorphism
  matches tracked certificate trades T0 and T1 (not T2). Not contained in
  any of 1,176 tracked spreads/S0, and each side has **zero** candidate
  completion lines, so no full spread completion exists at all.
* **a28 (`A`,`R`) is a genuine valid general (non-partial) incidence trade**,
  volume 28, sides 28 distinct disjoint lines, identical point incidence
  `{0:192,1:192,2:16}` on each side, signed L1=0. `common.verify` returns
  `ok:true`, `partial_spread:false`. Its only failed predicate is partial
  spread: each side has 16 load-2 points and 16 same-side intersecting line
  pairs. This is accurate under both quotient and wplane geometry (their line
  orders are equal), not a line-order bug. Already tracked in K3390 as the
  first seedless CP-SAT FEASIBLE witness (objective56, a=28, bound24.0) and
  non-partial counterexample. Not new; no contradiction with min a=24.
* No other explicit tracked >24 trade hint/certificate was found; the
  round8 `a28_trade.json` is a byte-identical copy of the same witness.

Full evidence, explicit arrays/masks/hashes, violations and provenance:
[REPORT.md](REPORT.md). Machine-readable verdict:
[results/summary.json](results/summary.json). Complete raw audit:
[results/audit_results.json](results/audit_results.json).

## Reproduce

From repository root (PowerShell; python with numpy installed is sufficient;
networkx is only for the supplementary isomorphism check):

```powershell
python scratch/beyond24-audit-round29/audit.py
python scratch/beyond24-audit-round29/provenance.py
python scratch/beyond24-audit-round29/make_summary.py
```

`audit.py` loaded tracked `quotient.geometry(7)` and `wplane.build(7)` (both
tracked files read-only), asserted order-sensitive equality, reloaded and
re-verified all 1,176 tracked spreads, and called the tracked
`common.verify` from `w37-trade24-census-round26-20261227`. Logs:
`audit_run.log`, `provenance_run.log`.

## Files

| file | purpose |
|---|---|
| `audit.py` | main independent validator |
| `provenance.py` | graph-isomorphism provenance consistency check |
| `make_summary.py` | compact summary generator |
| `REPORT.md` | full report |
| `audit_run.log`, `provenance_run.log` | captured stdout/stderr |
| `results/audit_results.json` | detailed computed results |
| `results/summary.json` | compact result/provenance/hashes |
| `results/a25_graph_isomorphism.json` | hint vs T0/T1/T2 graph check |
