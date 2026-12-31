# n11-12124 closure third-party xcheck (0630z long-term lane, 2026-12-31)

Independent re-verification of the published n11-12124 battery closure
(63/63 = 63 LOSS(2), WIN 0; closed by the 1950z lane, closure commits
c07e0fbe + dcc12c93), from published main raws only. Same pattern as the
6526 / 34848 closure xchecks (0147z lane) and the 14672 closure xcheck
(this lane, same session).

## Scope and result

- Inputs: the three published battery-kit files
  (`output/costchild-verdict-12124.csv` 5,509B,
  `output/raw/raw-gate-passes.txt` 91,583B,
  `output/raw/raw-third.txt` 18,324B of
  `research/experiments/n11-12124-battery-1230z-20261229`), fetched
  byte-exact from main. No local/unpublished state used.
- `xcheck_12124_closure.py` re-derives every verdict row from the merged
  raws: gate resolving-cap / node-exactness / result, third resolving-cap
  / pair-identity (excluding tag and wall_s) / result / nodes, verdict and
  third_verdict both 2 on all 63 rows, third_pair identical on all rows.
- Result: 126/126 cross-checks PASS, 0 issues
  (`output/xcheck.stdout.txt`, exit 0).
- Publish-truncation guards (6526 DEFECT D1 class) PASS: merged gate
  file 91,583 bytes (matching the published chunked-read size), ends with
  a newline, final key's rows present; merged third 18,324 bytes /
  128 data rows.
- Gate merged structure: 256 data rows, 63 kids; third merged structure:
  128 data rows, all pair-identical. The 389993 trailing-newline repair
  (09422498) is confirmed effective: no row-glue artifacts remain in the
  published merged third file.

## Reproduce

```sh
python3 xcheck_12124_closure.py \
  <battery-kit>/output/costchild-verdict-12124.csv \
  <battery-kit>/output/raw/raw-gate-passes.txt \
  <battery-kit>/output/raw/raw-third.txt
```

Exit 0 iff 0 issues.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck does NOT consume verdicts; all rows
stay adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
