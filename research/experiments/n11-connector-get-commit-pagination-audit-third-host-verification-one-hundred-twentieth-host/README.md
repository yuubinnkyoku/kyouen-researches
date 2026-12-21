# n11 120th host (audit-only), kit 1: third-host verification of the 119th kit 1 (connector get_commit pagination audit)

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

Independent third-host verification of the 119th host's kit 1 (namespace
`n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host`,
commit 2947c45e), which second-host verified the 118th kit 1
(connector get_commit pagination audit) and recorded the prose-only
correction of its audited set to 34 commits / 469 paths.
This kit re-verifies that kit's published bytes, its re-execution
determinism, its embedded data against a fresh live re-collection,
and audits its prose against its own machine layer.

## Layers

- **[0] Input integrity**: the 119th kit 1's five published files
  (script, output, audit-logs, README, session log) and the three
  closeout outputs its script pins (115th ecefcf90..., 116th
  cfbafcb4..., 117th 7d0326b7...) are git-blob-sha1-exact at the
  repo root (8/8 pins, fetched byte-exact via the connector).
- **[1] Unchanged re-execution**: the published 119th kit 1 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `c69da347...`, 37 lines) and to each other. Third host for the
  pagination-audit content.
- **[2] Prose-vs-data**: the 119th kit 1 embeds 8 pins and 6 live
  entries; the 118th audited set embedded in its script
  machine-recounts at **34 commits / 469 paths** (addsSum ==
  stats.additions 34/34); all audited prose phrases are found in
  its published bytes.
- **[3] Third live re-collection**: the three multi-page commits
  70f5d345 / 0bb735da / d297d74d and the single-page controls
  4a3ae64b / e76848be / c158558e re-collected pagination-aware at
  the 120th-host verification HEAD match the 119th kit 1's
  embedded live data exactly (6/6: page sizes, stats.additions,
  complete file lists). Instrument note: the connector now returns
  additions = null for 3 binary .npy entries of 0bb735da where the
  119th kit 1's embedded data has 0; with the disclosed null -> 0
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
python3 research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `673c7d7a91c64b7b465e134e5aebb814`, 39 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The null-additions connector behavior is an instrument
observation, not a repo fact: any future re-collection must record
raw nulls separately from the normalized 0 values. The 114th and
earlier closeout windows remain covered by kits 2-3 of this session
and their upstream audits.
