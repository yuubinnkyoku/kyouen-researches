# 2026-12-04 n11 118th host kit 1: connector get_commit pagination audit (audit-only)

118th long-term-lane execution, first kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Instrument audit of the connector's get_commit, triggered by an
inconsistency found while independently re-collecting the 116th
session window: the recovery commit 70f5d345 reported
stats.additions = 1803 but a 30-file page summing to 374.

- get_commit returns at most 30 FILES PER PAGE (page parameter);
  the files array is silently truncated at the boundary; stats
  (additions) is not truncated. Recovery commit spans pages
  [30,30,30,30,30,30,2] = 182 files, addsSum == stats == 1803.
- Corrections to published closeout path counts (each published
  number is exactly the page-1 sum of the full lists):
  115th "97 paths" -> 100 (d297d74d 33 files vs page-1 30);
  116th "93 paths" -> 99 (0bb735da 36 files vs page-1 30);
  116th recovery "30 paths" -> 182 (181 inside its own recovery
  namespace + exactly its own session log);
  117th "57 paths" -> EXACT (max commit 29 files, no truncation).
- Survivals on the complete lists: 0 of the 100+99+57 non-n11
  paths contains 'n11'; recovery disjoint from the 116th session's
  30 kit paths and all six 115th kit namespaces; additions==
  line-sum layers used 5-file kit commits; blob-sha1 layers are
  per-file. No verdict, blob verification, or re-execution result
  is affected; corrections are to path COUNTS only.
- Completeness proof: addsSum == stats.additions for all 24
  audited commits (537 paths).
- Negative controls A-F all fire; no-op replace guards.
- Residual risk recorded: 114th and earlier closeout windows not
  re-audited here; same page-1 hazard until re-audited.

FAILURES: 0; two consecutive runs byte-identical (deterministic,
~0.1 s per run; data embedded, no network at run time). Script
md5 b71fd4d19193ceb846758eeb9e097615 (327 lines), output md5
fdfe014dd332a53af8c82ad66fc0e41d (40 lines).

Also recorded for the record: earlier this session a second-host
re-execution of the 116th kit 7 completed cleanly (two runs rc=0,
byte-identical to the published output md5
770b321930ec37568a47b5f537a04d55), but a mid-session host reset
destroyed the local mirror and raw logs before publication; that
verification is deferred to a future session. The 117th kit-7
second-host verification planned as this session's kit 1 was
superseded by this higher-value instrument audit.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits observation-instrument integrity and
published path counts only; no measurement was made.
