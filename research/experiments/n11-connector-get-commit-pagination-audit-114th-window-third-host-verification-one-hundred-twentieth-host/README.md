# n11 120th host (audit-only), kit 2: third-host verification of the 119th kit 2 (114th closeout window pagination re-audit)

Experiment date: 2026-12-05. Long-term lane, 120th host execution,
audit-only profile identical to hosts 104-119 (no compiler toolchain,
no git binary, direct network 403, python3 only, GitHub via the
connector API). No measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Independent third-host verification of the 119th host's kit 2 (namespace
`n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host`,
commit b77e442a), which second-host verified the 118th kit 2 (114th
closeout window pagination re-audit) and found its prose and machine
layer in EXACT agreement (11 commits / 84 paths).
This kit re-verifies that kit's published bytes, its re-execution
determinism, its embedded data against a fresh live re-collection,
and audits its prose against its own machine layer.

## Layers

- **[0] Input integrity**: the 119th kit 2's five published files
  (script, output, audit-logs, README, session log) and the 114th
  closeout output its script pins (cd5dee64...) are
  git-blob-sha1-exact at the repo root (6/6 pins, fetched
  byte-exact via the connector).
- **[1] Unchanged re-execution**: the published 119th kit 2 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `d93bb2f5...`, 35 lines) and to each other. Third host for the
  114th-window pagination-audit content.
- **[2] Prose-vs-data**: the 119th kit 2 embeds 6 pins and 11 live
  entries; the 118th kit 2's audited set recounts at **11 commits /
  84 paths** with addsSum == stats.additions 11/11; all audited
  prose phrases are found in its published bytes.
- **[3] Third live re-collection**: all 11 window commits (multi-page
  ea86bc9d [30, 5] and ten single-page controls) re-collected
  pagination-aware at the 120th-host verification HEAD match the
  119th kit 2's embedded live data exactly (11/11: page sizes,
  stats.additions, complete file lists). Instrument note: the
  connector now returns additions = null for 1 entry
  (K1656-four-row-q8-mu-values.md in ea86bc9d) where the 119th
  kit 2's embedded data has 0; with the disclosed null -> 0
  normalization the match is exact and stats.additions is
  unaffected.
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin, and a tampered published-output byte are all
  detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.4 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `d3b3a6cc9cc14f2cc18fb9412504d9a1`, 40 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The null-additions connector behavior now also affects a
markdown file (K1656), not only binary .npy entries; future
re-collections must keep recording raw nulls separately from the
normalized 0 values. The 114th window's audited set (11/84) is
confirmed on a third host; earlier windows remain with their own
upstream audits.
