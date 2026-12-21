# 2026-12-05 n11 134th host kit 3: structural re-collection audit of the closeout window (82cd61b6, b154f8d2]

Long-term lane, 134th host execution, third kit. Audit-only host
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). Kit 1 published
the third-host re-execution of the 124th kit 4 + sixth live
re-collection + first independent re-verification of the 133rd kit 3
(commit 8c539521); kit 2 published the third-host verification of the
125th kit 1 + first independent re-verification of the 133rd kit 4
(commit b154f8d2). This kit publishes the structural layer of the
carried-over closeout-window audit (item 3).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. Live pagination-aware re-collection of the window (82cd61b6,
   b154f8d2] via the connector: list_commits chain order + one
   get_commit per commit (detail=stats). 17 commits, 243
   path-instances, window addsSum 20854.
2. Structural checks, all machine-verified from the embedded RECOL:
   addsSum == stats.additions 17/17; timestamps strictly increasing
   16/16; 8/8 kit commits isolated to their own namespace + own
   session log; 9 non-kit commits touch 0 n11 paths except the 1
   documented exception (b97c0c6b, the 100th-host battery-kit README
   status addendum, 1 path, additions 17).
3. Pagination fact recorded: 986c35fa (K1705/K1706 hmirror census)
   carries 64 files, collected in 3 pages at perPage=30 (30+30+4);
   the largest per-commit file count observed by the audit lane so
   far; a naive single-page default collection would miss 34 files.
4. Kit verifier (offline, deterministic, embedded RECOL, negative
   controls A-D) run twice: FAILURES: 0, byte-identical output.

## Observations

- The window is structurally clean. The only cross-kit touch is the
  documented battery-status addendum (b97c0c6b), which the 131st
  host recorded in its commit message; the audit records it as an
  explained exception, not a violation.
- The window contains 8 kit commits from 4 different hosts
  (131st, 132nd, 133rd, 134th) plus 9 fast-lane commits
  (K1701/K1704/K1705/K1706/K1707/K1708/K1709 and two K1704 fixes);
  all are namespace-isolated.
- Scope honesty: the deep closeout layers (unchanged re-execution of
  the window's kit scripts, delegation recount into the 132nd kit's
  embedded 146-pin-scale claims) are NOT done here. The 132nd kit
  script is 941 lines; its delegation recount is the natural next
  heavy item for a later host, together with re-execution of the
  133rd host's kits 1-4 scripts.

## Next

- Deep closeout layers for a later host: 132nd-kit delegation
  recount; unchanged re-executions of the window's kit scripts
  (131st premeasure, 132nd closeout, 133rd k1-k4, 134th k1-k2).
- Measurement lane: rows 545-703 all resolved as third-impl scratch;
  gate confirmation requires a compiler (out of reach on this host
  profile); chain insertion belongs to the chain owner.

## Files

- `research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/`
  (README, output, scripts, MANIFEST-sha256)
- This log.
