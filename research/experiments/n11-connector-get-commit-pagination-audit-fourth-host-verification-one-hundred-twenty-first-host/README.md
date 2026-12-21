# n11 121st host (audit-only), kit 2: second-host verification of the 120th kit 1 (connector get_commit pagination audit, fourth host)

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

Independent second-host verification of the 120th host's kit 1
(namespace
`n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host`,
commit 0fb6b713), which third-host verified the 119th kit 1
(connector get_commit pagination audit) and recorded the connector's
null-additions instrument observation for 3 binary .npy entries of
0bb735da. This kit re-verifies that kit's published bytes, its
re-execution determinism, its embedded data against a fresh live
re-collection, and audits its prose against its own machine layer.
With the 120th kit 1's own target chain this makes the pagination
audit content fourth-host verified.

## Layers

- **[0] Input integrity**: the 120th kit 1's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched byte-exact
  via the connector), and its own 8 embedded pins (the 119th kit 1's
  five published files plus the 115th ecefcf90... / 116th
  cfbafcb4... / 117th 7d0326b7... closeout outputs) recount exact
  (8/8).
- **[1] Unchanged re-execution**: the published 120th kit 1 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `673c7d7a91c64b7b465e134e5aebb814`, 39 lines) and to each other.
  Fourth host for the pagination-audit content.
- **[2] Prose-vs-data**: the 120th kit 1 embeds 8 pins, 6 live
  entries and 3 raw-null entries; the audited set embedded in its
  script machine-recounts at **34 commits / 469 paths** (addsSum ==
  stats.additions 34/34); all audited prose phrases are found in
  its published bytes.
- **[3] Fourth live re-collection**: the three multi-page commits
  70f5d345 / 0bb735da / d297d74d and the single-page controls
  4a3ae64b / e76848be / c158558e re-collected pagination-aware at
  the 121st-host verification HEAD match the 120th kit 1's embedded
  live data exactly (6/6: page sizes, stats.additions, complete file
  lists), and the raw-null set is identical (3 binary .npy entries
  of 0bb735da; null -> 0 normalization as disclosed; stats.additions
  unaffected).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin, and a tampered published-output byte are all
  detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.9 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `91c635afe44b37342ebd5d367710e5b1`, 37 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The null-additions connector behavior remains an instrument
observation, not a repo fact: any future re-collection must record
raw nulls separately from the normalized 0 values. The 114th and
earlier closeout windows remain covered by the 120th session's
kits 2-3 and their upstream audits.
