# 2026-12-05 n11 121st host kit 2: second-host verification of the 120th kit 1 (connector get_commit pagination audit, fourth host)

121st long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 120th host's kit 1 (namespace
n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host,
commit 0fb6b713), which third-host verified the 119th kit 1
(connector get_commit pagination audit). With the 120th kit 1's
own chain this makes the pagination-audit content fourth-host
verified.

- Input integrity: the 120th kit 1's five published files are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched
  byte-exact via the connector), and its own 8 embedded pins
  (the 119th kit 1's five published files plus the
  115th/116th/117th closeout outputs) recount exact (8/8).
- Unchanged re-execution: the published script re-run twice from
  the repo root exits 0 both times; both runs byte-identical to
  the published output (md5 673c7d7a91c64b7b465e134e5aebb814, 39
  lines) and to each other (~0.9 s per run). Fourth host;
  determinism holds.
- Prose-vs-data: the 120th kit 1 embeds 8 pins, 6 live entries
  and 3 raw-null entries; the audited set recounts at 34 commits
  / 469 paths with addsSum == stats.additions 34/34; all audited
  prose phrases are found in its published bytes.
- Fourth live re-collection: 70f5d345 / 0bb735da / d297d74d and
  4a3ae64b / e76848be / c158558e re-collected pagination-aware at
  the 121st-host verification HEAD match the 120th kit 1's
  embedded live data exactly (6/6: page sizes, stats.additions,
  complete file lists), and the raw-null set is identical (3
  binary .npy entries of 0bb735da; null -> 0 normalization as
  disclosed; stats.additions unaffected).
- Negative controls: tampered re-collection entry, tampered pin,
  tampered published-output byte all detected; no-op guards.

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
all data embedded, no network at run time).

## Files

- scripts/connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host.py
- output/second-host-verification.txt (md5 91c635afe44b37342ebd5d367710e5b1, 37 lines)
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
