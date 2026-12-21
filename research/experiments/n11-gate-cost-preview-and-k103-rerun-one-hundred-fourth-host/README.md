# n11 104th host (audit-only): third-host re-run of the 103rd host's publications plus the first gate-side (4-pass fresh-cold) cost preview

Date: 2026-12-04. Host: 104th long-term-lane execution, audit-only
(no compiler toolchain, direct network 403, python3 only, GitHub via
the connector API). No new measurements; everything below is
machine-verified arithmetic on published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this host did

1. **Third-host re-run of the 103rd host's publications.** All four
   published scripts (verify-k102-kits, verify-frontier-identity,
   battery-cost-preview, build-and-verify-k102) were re-run
   unchanged against freshly fetched, git-blob-sha1-verified bytes:
   FAILURES: 0 everywhere, and battery-cost-preview output is
   byte-identical to the published one. The 102nd build script has
   now been run identically on three hosts (102nd, 103rd, 104th).
2. **Gate-side cost preview (new, this host).** The 103rd's preview
   estimated only third-impl costs and explicitly deferred the
   gate-side ("budget them from the 97th gate raws"). This kit closes
   that gap: `reaudit/scripts/gate-cost-preview-one-hundred-fourth-host.py`
   derives the empirical gate/third node ratio and gate throughput
   from the published 97th-host gate raws, then applies them to the
   96th-host premeasure totals.

## Gate-side cost preview results (output/gate-cost-preview.txt)

- 42 gate rows from four published raw files, 4/4 node-exact per
  row, all node counts cross-checked against the published CSVs.
- gate throughput (168 raw passes): 98,770 nodes/s.
- gate/third ratio, 36 clean published pairs: min 0.8446 / median
  0.8677 / max 0.8842 - tightly clustered.
- Point estimates (median ratio, 4 passes, observed throughput):
  13758 gate battery 50 LOSS rows ~2.83 h; 14103 WIN 11 rows
  ~1.33 h; 14103 LOSS 40 rows ~2.75 h. Combined with the 103rd's
  third-side numbers, the next measurement host can budget the
  whole ready-to-run backlog in ~8.3 h of wall clock (third ~1.35 h
  + gate ~6.9 h) before any fresh rows.
- Falsifiable predictions for the next measurement host: 14103
  rows expected to need a 30M gate budget: r608, r611, r616, r617,
  r644. 13758 battery: none (max est 13.11M at r597). These are
  predictions, not measurements; the ratio sample is 12643/13758
  -heavy and 14103/16513 gate ratios are unobserved.

## Contents

- `reaudit/scripts/gate-cost-preview-one-hundred-fourth-host.py` -
  the new preview script (published bytes only, no verdict logic).
- `reaudit/output/gate-cost-preview.txt` - its final output.
- `reaudit/output/rerun-outputs.txt` - the four unchanged re-runs
  (sections [1/4]..[4/4]) as executed on this host.
- `reaudit/output/audit-logs.txt` - fetch-back record (219 files,
  git blob sha1 verified), re-run results, and parsing notes
  (two raw layouts in the 97th gate raws; mawk segfault caveat).

## Next-host guidance (unchanged run order)

1. 12643 rows 529-544 measurement (kit: 99th host, third-host
   verified), then 13758 gate battery 50 rows, then 14103 WIN
   candidates (run first), then 14103 LOSS + fresh 648/650, then
   16513 rows 651-703. Gate budgets: start at 15M; escalate the
   five predicted rows to 30M when their 15M pass caps.
2. The gate-side hours above are estimates from a 12643/13758-heavy
   ratio sample; treat the first measured 14103 gate row as a
   checkpoint to confirm or falsify the 0.8677 median.
