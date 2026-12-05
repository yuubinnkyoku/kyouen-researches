# n11 120th host (audit-only), kit 3: third-host verification of the 119th kit 3 (session closeout chain audit, window (6ea5319d, b77e442a])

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

Independent third-host verification of the 119th host's kit 3 (namespace
`n11-session-closeout-chain-audit-one-hundred-nineteenth-host`,
commit 4a19f22b), which audited the 22-commit closeout window
(6ea5319d, b77e442a]: window enumeration, non-n11 isolation, kit
structure, and re-execution of the five window kit scripts.
This kit re-verifies that kit's published bytes, its re-execution
determinism, its embedded data against a fresh live re-collection,
and audits its prose against its own machine layer.

## Layers

- **[0] Input integrity**: the 119th kit 3's five published files
  (script, output, audit-logs, README, session log) and the 25
  kit-file pins its script embeds are git-blob-sha1-exact at the
  repo root (30/30 pins, fetched byte-exact via the connector).
- **[1] Unchanged re-execution**: the published 119th kit 3 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `081952b0...`, 35 lines) and to each other. Each run internally
  re-executes the five window kit scripts (118th k1, 118th k2,
  parallel prereg kit, 119th k1, 119th k2); ~27 s per
  re-execution. Third host for the window chain-audit content.
- **[2] Prose-vs-data**: the 119th kit 3 embeds 22 window commits
  recounting at **88 paths** with addsSum == stats.additions 22/22;
  **17 non-kit commits / 63 paths / 0 n11 paths**; 5 kit commits
  each exactly 5 files; 25 kit-file pins and 5 re-execution
  entries; 22 timestamps strictly increasing; all audited prose
  phrases are found in its published bytes.
- **[3] Third live re-collection**: all 22 window commits re-collected
  pagination-aware at the 120th-host verification HEAD match the
  119th kit 3's embedded window exactly (22/22: page sizes,
  stats.additions, complete file lists) and all 22 commit
  timestamps match its embedded dates. 0 raw-null additions
  entries this time (contrast: 3 in kit 1 and 1 in kit 2 of this
  session).
- **[4] Negative controls**: a tampered re-collection entry, a swapped
  timestamp pair, a tampered pin, and a tampered published-output
  byte are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~54 s per run, dominated by the internal re-execution of the five
window kit scripts; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host/scripts/session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `dfff782d94d98b127618a11ffa998ed3`, 39 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The closeout window (b77e442a, current HEAD] remains
unaudited until the next closeout chain audit; it contains the
119th kit 3 itself (4a19f22b), the 118th kit 6 (d993d032), the
encoding-repair commit a3116eab (which touched no n11 file), and
other-lane commits. The null-additions connector behavior did not
appear in this window's re-collection but remains an instrument
fact to record per re-collection.
