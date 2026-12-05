# 2026-12-05 n11 121st host kit 3: second-host verification of the 120th kit 2 (114th closeout window pagination re-audit, fourth host)

121st long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements.

## What was done

Second-host verification of the 120th host's kit 2 (namespace
n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host,
commit 2d979183), which third-host verified the 119th kit 2
(114th closeout window pagination re-audit). With the 120th
kit 2's own chain this makes the 114th-window pagination-audit
content fourth-host verified.

- Input integrity: the 120th kit 2's five published files are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched
  byte-exact via the connector), and its own 6 embedded pins
  (the 119th kit 2's five published files plus the 114th
  closeout output) recount exact (6/6).
- Unchanged re-execution: the published script re-run twice from
  the repo root exits 0 both times; both runs byte-identical to
  the published output (md5 d3b3a6cc9cc14f2cc18fb9412504d9a1,
  40 lines) and to each other (~1.1 s per run). Fourth host;
  determinism holds.
- Prose-vs-data: the 120th kit 2 embeds 6 pins, 11 live entries
  and 1 raw-null entry; the audited set recounts at 11 commits /
  84 paths with addsSum == stats.additions 11/11; all audited
  prose phrases are found in its published bytes.
- Fourth live re-collection: all 11 window commits (multi-page
  ea86bc9d [30, 5] and ten single-page controls) re-collected
  pagination-aware at the 121st-host verification HEAD match
  the 120th kit 2's embedded live data exactly (11/11: page
  sizes, stats.additions, complete file lists), and the
  raw-null set is identical (1 markdown entry
  K1656-four-row-q8-mu-values.md in ea86bc9d; null -> 0
  normalization as disclosed; stats.additions unaffected).
- Negative controls: tampered re-collection entry, tampered
  pin, tampered published-output byte all detected; no-op
  guards.

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
all data embedded, no network at run time).

## Files

- scripts/connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py
- output/second-host-verification.txt (md5 cec8c04a5d34a97fe48656b5875d63c5, 38 lines)
- output/audit-logs.txt
- README.md
- this session log

## Epistemic status

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No
verdict is consumed; all rows are adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s
are df-pn bookkeeping. This kit audits observation-instrument
integrity and published path counts only; no measurement was
made.
