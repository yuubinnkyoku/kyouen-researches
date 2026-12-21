# 2026-12-04 n11 119th host kit 1: second-host verification of the 118th kit 1 (pagination audit; audit-only)

119th long-term-lane execution, first kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Independent second-host verification of the 118th host's kit 1
(connector get_commit pagination audit, commit 41af6af0).

- Input integrity: the 118th kit 1's five published files plus the
  three closeout outputs it reads are git-blob-sha1-exact at the
  repo root (8/8 pins, fetched byte-exact via the connector).
- Unchanged re-execution: the published script re-run twice from
  the repo root exits 0 both times; both runs byte-identical to
  the published output (md5 fdfe014dd332a53af8c82ad66fc0e41d, 40
  lines) and to each other. Determinism holds on a second host.
- Prose-vs-data correction: the audited set embedded in the
  published script machine-counts at 34 commits / 469 paths
  (addsSum == stats.additions for all 34). The published prose
  undercounts: output 'all 24 audited commits (537 paths total)',
  audit-logs 'all 24 audited commits (537 paths)', README '(24
  commits, 537 paths)'. Both numbers occur only inside the two
  static [0] print statements; no machine check references 24 or
  537, so every checked claim of the 118th kit 1 is unaffected.
  Correction recorded: audited set = 34 commits / 469 paths
  (prose-only; the machine layer is a superset of the prose).
- Live re-collection: six commits (multi-page 70f5d345 [30x6, 2] /
  0bb735da [30, 6] / d297d74d [30, 3] and single-page controls
  4a3ae64b / e76848be / c158558e) re-collected pagination-aware at
  the current HEAD match the published embedded data exactly
  (6/6: page sizes, stats.additions, complete file lists). The
  pagination-truncation diagnosis is confirmed live on this host.
- Negative controls A-D all fire (tampered live entry, tampered
  script byte, injected n11 path, tampered stats); no-op replace
  guards.

FAILURES: 0; two consecutive runs byte-identical (deterministic,
~0.3 s per run; data embedded, no network at run time). Script
md5 85d90c9d129c6a332d8fb3c876884e60 (280 lines), output md5
c69da34720132c8b9f0b34fbb1cdbadd (37 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits observation-instrument integrity and
published path counts only; no measurement was made.
