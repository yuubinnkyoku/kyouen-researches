# 2026-12-05 n11 120th host kit 2: third-host verification of the 119th kit 2 (114th closeout window pagination re-audit)

120th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Third-host verification of the 119th host's kit 2 (namespace
n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host,
commit b77e442a), which second-host verified the 118th kit 2 (114th
closeout window pagination re-audit) and found its prose and machine
layer in EXACT agreement (11 commits / 84 paths)
(commit b77e442a).

- Input integrity: the 119th kit 2's five published files plus
  the 114th closeout output its script pins are git-blob-sha1-exact
  at the repo root (6/6 pins, fetched byte-exact via the connector).
- Unchanged re-execution: the published script re-run twice from
  the repo root exits 0 both times; both runs byte-identical to
  the published output (md5 d93bb2f5c2d066fddfccf53b4cbb3f1c, 35
  lines) and to each other. Third host for the 114th-window
  pagination-audit content; determinism holds.
- Prose-vs-data: the 119th kit 2 embeds 6 pins and 11 live entries;
  the 118th kit 2's audited set recounts at 11 commits / 84 paths
  with addsSum == stats.additions 11/11; all audited prose phrases
  are found in its published bytes.
- Third live re-collection: all 11 window commits (multi-page
  ea86bc9d [30, 5] and ten single-page controls) re-collected
  pagination-aware at the 120th-host verification HEAD match the
  embedded live data exactly (11/11). Instrument note: the
  connector now returns additions = null for 1 entry
  (K1656-four-row-q8-mu-values.md in ea86bc9d) where the embedded
  data has 0; with the disclosed null -> 0 normalization the
  match is exact and stats.additions is unaffected.
- Negative controls A-C all fire (tampered re-collection entry,
  tampered pin blob, tampered output byte); no-op replace guards.

FAILURES: 0; two consecutive runs byte-identical.
Script md5 b173601ec18d9758b3bf25e8a37a5f93 (264 lines), output md5 d3b3a6cc9cc14f2cc18fb9412504d9a1 (40 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits observation-instrument integrity and
published path counts only; no measurement was made.
