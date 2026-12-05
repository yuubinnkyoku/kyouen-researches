# n11 136th host kit 5: closeout window structural audit of the window (89d586db, c5a256d9]

Experiment date: 2026-12-05. Long-term lane, 136th host execution,
fifth kit of the session (after the 134th-kit-3 second-host
verification, the (b154f8d2, 055eb25e] chain audit, the 132nd kit
second-host verification and the (055eb25e, 89d586db] window
structural audit). Audit-only profile identical to hosts 104-136
(no compiler toolchain, no git binary, direct network 403, node +
python3 only, GitHub via the connector API; cgroup 1-core CPU
quota and ~1 GB memory limit). No measurements were made in this
kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Window

(89d586db, c5a256d9] = the three commits that landed after the
136th host kit 3 (89d586db, the right bound of the previous window
audited by this session's kit 4). At publication time c5a256d9
was still the newest commit on main, so this window reaches the
current HEAD:

- 88b8e478 (18:41:18Z): four-row-q6 lane (parallel session),
  subwall census experiment part 1/2 - 30 files, 42043 adds
- cb5395ff (18:41:36Z): four-row-q6 lane (parallel session),
  part 2/2 + K1711 knowledge item + session log - 30 files,
  11026 adds
- c5a256d9 (18:42:40Z): 136th host kit 4, session closeout
  window structural audit of (055eb25e, 89d586db] - 5 files,
  443 adds

## Work

- Live re-collection on this host via the connector: list_commits
  first-parent order from the right bound down to the left bound,
  plus one get_commit per commit (detail=stats, perPage=100,
  single page per commit; the largest commit carries 30 files <
  100).
- All 65 window blobs fetched at their own window commit SHAs
  (not at a moving branch tip) and git-blob-sha1-verified locally
  before any check ran (65/65 exact); the fetched line counts
  equal the stats additions for 65/65 files.
- Kit script (embedded RECOL + 65 blob pins + negative controls
  A-F) run twice: both rc=0, FAILURES: 0, stdout byte-identical
  (md5 `47e9d4e1724d55840ff454d0733d9924`, 20 lines).

## Findings

- 3 commits, 65 path-instances (65 unique paths), all file
  statuses 'added' (0 deletions; the connector's stats omit
  deletions for all three commits, normalized to 0, matching the
  all-added statuses).
- addsSum == stats.additions 3/3 (42043, 11026, 443); window
  addsSum 53512.
- Timestamps strictly increasing: 18:41:18Z < 18:41:36Z <
  18:42:40Z; window start 89d586db exclusive, window end c5a256d9
  inclusive and newest.
- Lane and kit isolation exact, with a new structural fact for
  the audited chain: a lane may land an experiment namespace in a
  log-less first commit (88b8e478: 30/30 files in the
  four-row-q6 namespace, no session log, no knowledge item) and
  attach the knowledge item plus the session log only in its
  second commit (cb5395ff: 28 in the namespace + K1711 + its own
  log). c5a256d9 = 4 in the kit 4 namespace + its own log. All 65
  paths under research/; exactly 2 session logs (one per logging
  commit); exactly 1 knowledge item; the only 5 n11 paths are
  c5a256d9's own kit files; no cross-namespace leakage.
- Negative controls all fire: tampered pin (bad==1), missing pin
  (FileNotFoundError), tampered RECOL additions (exact==2),
  non-monotonic dates, cross-namespace swap, no-op replace
  guards.

## Provenance

Chain order and per-commit file lists were live-collected on this
host through the connector; the 65 pinned files were fetched
byte-exact at their window commit SHAs and git-blob-sha1-verified
locally before any check ran. The script reads only the repo tree
at run time; no network is used at run time. The pins describe
the window commits' state: a rerun against a future main fails
pin checks if and only if some window file changed after
c5a256d9, which is itself a detectable structural fact.

## Reproduce

```
python3 research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py <repo-root>
```

Expected: rc=0, `FAILURES: 0`, stdout byte-identical to
`output/structural-audit.txt` (md5
`47e9d4e1724d55840ff454d0733d9924`, 20 lines).
