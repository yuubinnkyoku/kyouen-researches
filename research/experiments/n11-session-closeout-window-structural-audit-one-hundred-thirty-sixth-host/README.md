# n11 136th host kit 4: session closeout window structural audit of the window (055eb25e, 89d586db]

Experiment date: 2026-12-05. Long-term lane, 136th host execution,
fourth kit of the session (after the 134th-kit-3 second-host
verification, the (b154f8d2, 055eb25e] chain audit and the 132nd
kit second-host verification). Audit-only profile identical to
hosts 104-135 (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API;
cgroup 1-core CPU quota and ~1 GB memory limit). No measurements
were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Window

(055eb25e, 89d586db] = the three commits that landed after the
136th host kit 1 (055eb25e, the right bound of the previous
window audited by this session's kit 2):

- a783a5b8 (18:16:35Z): 136th host kit 2, session closeout chain
  audit of (b154f8d2, 055eb25e] - 5 files, 741 adds
- 5f2e8c3b (18:21:54Z): 135th host kit 3, second-host verification
  of the 133rd kit 3 (parallel session) - 8 files, 725 adds
- 89d586db (18:39:44Z): 136th host kit 3, second-host verification
  of the 132nd kit - 7 files, 669 adds

## Work

- Live re-collection on this host via the connector: list_commits
  first-parent order from the right bound down to the left bound,
  plus one get_commit per commit (detail=stats, perPage=100,
  single page per commit; the largest commit carries 8 files < 100).
- All 20 window files fetched byte-exact via the connector and
  git-blob-sha1-verified locally before any check ran (20/20
  exact).
- Kit script (embedded RECOL + 20 blob pins + negative controls
  A-F) run twice: both rc=0, FAILURES: 0, stdout byte-identical
  (md5 `3e2d6b050ab7adf4c22c89a1746ff481`, 17 lines).

## Findings

- 3 commits, 20 path-instances, all file statuses 'added'
  (0 deletions; the connector's stats omit deletions for all
  three commits, normalized to 0, matching the all-added
  statuses).
- addsSum == stats.additions 3/3 (741, 725, 669); window addsSum
  2135.
- Timestamps strictly increasing: 18:16:35Z < 18:21:54Z <
  18:39:44Z; window start 055eb25e exclusive, window end 89d586db
  inclusive and newest.
- Kit isolation exact: each commit's files lie entirely in its own
  experiment namespace plus its own session log (4+1, 7+1, 6+1);
  no cross-namespace leakage; all 20 paths under research/;
  exactly 3 session-log paths, one per kit.
- Negative controls all fire: tampered pin (bad==1), missing pin
  (FileNotFoundError), tampered RECOL additions (exact==2),
  non-monotonic dates, cross-namespace swap, no-op replace guards.

## Provenance

Chain order and per-commit file lists were live-collected on this
host through the connector; the 20 pinned files were fetched
byte-exact and git-blob-sha1-verified locally before any check
ran. The script reads only the repo tree at run time; no network
is used at run time.

## Reproduce

```
python3 research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-sixth-host/scripts/session-closeout-window-structural-audit-one-hundred-thirty-sixth-host.py <repo-root>
```

Expected: rc=0, `FAILURES: 0`, stdout byte-identical to
`output/structural-audit.txt` (md5
`3e2d6b050ab7adf4c22c89a1746ff481`, 17 lines).
