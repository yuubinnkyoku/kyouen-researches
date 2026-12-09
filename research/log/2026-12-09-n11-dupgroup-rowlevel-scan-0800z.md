# 2026-12-09 n11 dup-group row-level scan kit (0800Z, third-party session)

Long-term lane, third-party session (~08:00Z). Follow-up to
supplement E (`0fee1943`).

- Published the row-level host scan that E's "40 both-measured
  groups, 0 conflicts" claim rested on
  (`n11-dup-group-rowlevel-scan-0800z-20261209`): pinned read-only
  two-pass script (filename-only index over the 190 top-level lane
  output dirs, then per-group gate .done reads), expectation pinned
  at 40 groups.
- Result: **groups=40, conflicts=0, SCAN_OK=1**, 2-run
  byte-identical. 82 GROUP lines for 40 groups; the same-row
  duplicate marker locations all agree.
- The scan is the measurement basis for the census-effect line in
  supplements D/E: the next census gather should count 40 closed
  groups (39 at FULL/GATE+1THIRD/GATE-ONLY raws-level standards +
  r649==r5954 at gate level).

Epistemic state: standard 11x11 empty board UNKNOWN; all closure
classes UNKNOWN at all times; no verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py/build.py not run (no repo checkout; computer unreachable).
