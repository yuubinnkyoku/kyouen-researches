# 2026-12-05 n11 120th host kit 3: third-host verification of the 119th kit 3 (session closeout chain audit, window (6ea5319d, b77e442a])

120th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Third-host verification of the 119th host's kit 3 (namespace
n11-session-closeout-chain-audit-one-hundred-nineteenth-host,
commit 4a19f22b), which audited the 22-commit closeout window
(6ea5319d, b77e442a]: window enumeration, non-n11 isolation, kit
structure, and re-execution of the five window kit scripts
(commit 4a19f22b).

- Input integrity: the 119th kit 3's five published files plus
  the 25 kit-file pins its script embeds are git-blob-sha1-exact
  at the repo root (30/30 pins, fetched byte-exact via the
  connector).
- Unchanged re-execution: the published script re-run twice from
  the repo root exits 0 both times; both runs byte-identical to
  the published output (md5 081952b0cb93b00cd89a9a3645f58d8a, 35
  lines) and to each other. Each run internally re-executes the
  five window kit scripts (~27 s per re-execution). Third host
  for the window chain-audit content; determinism holds.
- Prose-vs-data: the 119th kit 3 embeds 22 window commits
  recounting at 88 paths with addsSum == stats.additions 22/22;
  17 non-kit commits / 63 paths / 0 n11 paths; 5 kit commits each
  exactly 5 files; 25 kit-file pins and 5 re-execution entries;
  22 timestamps strictly increasing; all audited prose phrases
  are found in its published bytes.
- Third live re-collection: all 22 window commits re-collected
  pagination-aware at the 120th-host verification HEAD match the
  embedded window exactly (22/22) and all 22 commit timestamps
  match the embedded dates. 0 raw-null additions entries this
  time (contrast: 3 in kit 1 and 1 in kit 2 of this session).
- Negative controls A-D all fire (tampered re-collection entry,
  swapped timestamp pair, tampered pin blob, tampered output
  byte); no-op replace guards.

FAILURES: 0; two consecutive runs byte-identical.
Script md5 3f8d108008cafbaf882f761493ded2bc (280 lines), output md5 dfff782d94d98b127618a11ffa998ed3 (39 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits observation-instrument integrity and
published path counts only; no measurement was made.
