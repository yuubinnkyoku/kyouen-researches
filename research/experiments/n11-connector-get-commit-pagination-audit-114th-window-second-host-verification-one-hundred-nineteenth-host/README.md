# n11 119th host (audit-only), kit 2: second-host verification of the 118th kit 2 (114th closeout window pagination audit)

Experiment date: 2026-12-04. Long-term lane, 119th host execution,
second kit of the session. Profile identical to hosts 104-118:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

Independent second-host verification of the 118th host's kit 2
(namespace `n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host`),
which re-audited the 114th closeout window [start ea86bc9d, HEAD
f5830b4b] pagination-aware (correcting the published non-n11 path
count 49 -> 54) and closed the page-1 residual risk for the entire
closeout chain. This kit re-verifies that kit's published bytes,
its re-execution determinism, its embedded data against a fresh
live re-collection, and audits its prose against its own machine
layer.

## Layers

- **[0] Input integrity**: the 118th kit 2's five published files
  (script, output, audit-logs, README, session log) and the 114th
  closeout output it reads are git-blob-sha1-exact at the repo
  root (6/6 pins, fetched byte-exact via the connector).
- **[1] Unchanged re-execution**: the published script re-run twice
  from the repo root on this host exits 0 both times; both runs are
  byte-identical to the published output (md5 `769c6ad0...`, 52
  lines) and to each other.
- **[2] Prose-vs-data audit**: the embedded audited set
  machine-counts at **11 commits / 84 paths** (addsSum ==
  stats.additions for all 11). The published prose says "all 11
  window commits (84 paths total)" (output), "11 distinct commits
  (6 kit + 5 non-n11), 84 paths total" (audit-logs), "(11
  commits, 84 paths)" (README), and the published script
  machine-checks `total_paths == 84` and `q_commits == 11` itself:
  prose and machine layer agree EXACTLY, no correction needed
  (contrast: the 118th kit 1 prose undercounted; corrected by the
  119th kit 1).
- **[3] Live re-collection**: all 11 window commits (multi-page
  ea86bc9d [30, 5] and ten single-page controls) re-collected
  pagination-aware at the current HEAD match the published
  embedded data exactly (11/11: page sizes, stats.additions,
  complete file lists).
- **[4] Negative controls**: tampered live entry, tampered script
  byte, injected n11 path, tampered stats all detected; no-op
  replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.3 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `d93bb2f5c2d066fddfccf53b4cbb3f1c`, 35 lines), deterministic
across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

None identified for this kit's scope. With the 119th kits 1 and 2,
both 118th kits are now second-host verified; the closeout chain
(114th/115th/116th/117th) has been re-audited pagination-aware and
the page-1 hazard is closed for it. The 118th kit 1's prose
undercount (24/537 vs machine-checked 34/469) is corrected by the
119th kit 1 and does not affect any checked claim.
