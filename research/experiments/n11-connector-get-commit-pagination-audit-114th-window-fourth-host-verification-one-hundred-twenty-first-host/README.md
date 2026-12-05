# n11 121st host (audit-only), kit 3: second-host verification of the 120th kit 2 (114th closeout window pagination re-audit, fourth host)

Experiment date: 2026-12-05. Long-term lane, 121st host execution,
audit-only profile identical to hosts 104-120 (no compiler toolchain,
no git binary, direct network 403, python3 only, GitHub via the
connector API). No measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Independent second-host verification of the 120th host's kit 2
(namespace
`n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host`,
commit 2d979183), which third-host verified the 119th kit 2
(114th closeout window pagination re-audit) and recorded the
connector's null-additions instrument observation for 1 markdown
entry (K1656-four-row-q8-mu-values.md in ea86bc9d). With the 120th
kit 2's own target chain this makes the 114th-window pagination
audit content fourth-host verified.

## Layers

- **[0] Input integrity**: the 120th kit 2's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched byte-exact
  via the connector), and its own 6 embedded pins (the 119th kit 2's
  five published files plus the 114th closeout output cd5dee64...)
  recount exact (6/6).
- **[1] Unchanged re-execution**: the published 120th kit 2 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `d3b3a6cc9cc14f2cc18fb9412504d9a1`, 40 lines) and to each other.
  Fourth host for the 114th-window pagination-audit content.
- **[2] Prose-vs-data**: the 120th kit 2 embeds 6 pins, 11 live
  entries and 1 raw-null entry; the audited set embedded in its
  script machine-recounts at **11 commits / 84 paths** (addsSum ==
  stats.additions 11/11); all audited prose phrases are found in
  its published bytes.
- **[3] Fourth live re-collection**: all 11 window commits
  (multi-page ea86bc9d [30, 5] and ten single-page controls)
  re-collected pagination-aware at the 121st-host verification HEAD
  match the 120th kit 2's embedded live data exactly (11/11: page
  sizes, stats.additions, complete file lists), and the raw-null set
  is identical (1 markdown entry K1656-four-row-q8-mu-values.md in
  ea86bc9d; null -> 0 normalization as disclosed; stats.additions
  unaffected).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin, and a tampered published-output byte are all
  detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~1.1 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `cec8c04a5d34a97fe48656b5875d63c5`, 38 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The null-additions connector behavior remains an instrument
observation, not a repo fact, and now spans binary .npy and markdown
entries: any future re-collection must record raw nulls separately
from the normalized 0 values. The 114th window's audited set (11/84)
is confirmed on a fourth host; earlier windows remain with their own
upstream audits.
