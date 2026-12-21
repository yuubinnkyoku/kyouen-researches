# n11 119th host (audit-only), kit 1: second-host verification of the 118th kit 1 (connector get_commit pagination audit)

Experiment date: 2026-12-04. Long-term lane, 119th host execution,
first kit of the session. Profile identical to hosts 104-118:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

Independent second-host verification of the 118th host's kit 1
(namespace `n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host`),
which established that the connector's get_commit returns at most
30 files per page and corrected the 115th/116th closeout path
counts. This kit re-verifies that kit's published bytes, its
re-execution determinism, its embedded data against a fresh live
re-collection, and audits its prose against its own machine layer.

## Layers

- **[0] Input integrity**: the 118th kit 1's five published files
  (script, output, audit-logs, README, session log) and the three
  closeout outputs it reads are git-blob-sha1-exact at the repo
  root (8/8 pins, fetched byte-exact via the connector).
- **[1] Unchanged re-execution**: the published script re-run twice
  from the repo root on this host exits 0 both times; both runs are
  byte-identical to the published output (md5 `fdfe014d...`, 40
  lines) and to each other.
- **[2] Prose-vs-data correction**: the audited set embedded in the
  published script machine-counts at **34 commits / 469 paths**
  (addsSum == stats.additions for all 34). The published prose
  says "all 24 audited commits (537 paths total)" (output),
  "all 24 audited commits (537 paths)" (audit-logs), and
  "(24 commits, 537 paths)" (README), undercounting the
  machine-checked set. Both numbers occur only inside the two
  static [0] print statements; no machine check references 24 or
  537, so every checked claim of the 118th kit 1 is unaffected.
  Correction recorded: audited set = 34 commits / 469 paths
  (prose-only; the machine layer is a superset of the prose claim).
- **[3] Live re-collection**: six commits (the three multi-page
  commits 70f5d345 / 0bb735da / d297d74d and single-page controls
  4a3ae64b / e76848be / c158558e) re-collected pagination-aware at
  the current HEAD match the published embedded data exactly
  (6/6: page sizes, stats.additions, complete file lists).
- **[4] Negative controls**: tampered live entry, tampered script
  byte, injected n11 path, tampered stats all detected; no-op
  replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.3 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `c69da34720132c8b9f0b34fbb1cdbadd`, 37 lines), deterministic
across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The prose-vs-data correction in [2] changes no checked claim, but
the 118th kit 1's prose should not be quoted for set sizes; quote
the machine-checked 34 commits / 469 paths instead. The 114th and
earlier closeout windows remain unaudited pagination-aware (the
118th kit 2 covers the 114th window; see the 119th kit 2 for its
second-host verification).
