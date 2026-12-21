# 2026-12-05 n11 136th host kit 2: session closeout chain audit of the window (b154f8d2, 055eb25e]

Long-term lane, 136th host execution, second kit. Audit-only host
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; cgroup 1-core CPU
quota, ~1 GB memory limit). Kit 1 of this session published the
second-host verification of the 134th kit 3 (commit 055eb25e); this
kit publishes the structural closeout audit of the window ending at
that commit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. Live pagination-aware re-collection of the window (b154f8d2,
   055eb25e] via the connector: list_commits chain order + one
   get_commit per commit (detail=stats, perPage=100 single page per
   commit). 9 commits, 128 path-instances, raw window addsSum 9672.
2. Structural checks, all machine-verified from the embedded RECOL:
   addsSum == stats.additions 9/9; timestamps strictly increasing
   8/8; kit isolation for the 5 kit commits (the 66ce4f04 + 3ba5e5cd
   fixup pair jointly covers the 134th kit 3 namespace + log);
   non-kit commits db91a11b / 95f0d692 / 55534277 touch 0 n11 paths.
3. Merge-commit characterization (the structural novelty of this
   window): b9811d5e ("Merge remote-tracking branch 'origin/main'")
   carries 71 files / 3977 additions that are exactly the union of
   the 5 second-parent-side commits of the previous window
   (9414eee0, 8c539521, 2e1cf9da, 7a0c8689, b154f8d2; 71/71
   filenames equal in both directions, 71/71 per-file additions
   equal; union derived from the 134th kit 3's published embedded
   RECOL, loaded as a module, no transcription). Branch point
   live-verified: db91a11b's parent is 428e0941. The merge
   introduces zero new content; the window's new-content addsSum is
   5695 and new-content path-instances 57. The merge's 32 n11 paths
   (28 experiment files + 4 session logs) all belong to the
   previous-window kits: recorded as a documented exception, not a
   violation.
4. Pagination fact live-verified: the merge at perPage=30 paginates
   30+30+11 = 71 files; a naive single-page default collection
   would miss 41 files.
5. Kit verifier (offline, deterministic, embedded RECOL +
   MERGE_UNION, negative controls A-E) run twice: FAILURES: 0,
   byte-identical output.

## Observations

- This is the first closeout window in the audit-lane series that
  contains a merge commit. The merge's stats.additions double-lists
  content already counted in the previous window; cross-window
  addsSum aggregation must subtract it (raw 9672 vs new-content
  5695). The per-file equality (71/71 both directions) makes the
  double-count claim exact rather than approximate.
- The 66ce4f04 + 3ba5e5cd fixup pattern is handled as a pair: the
  original push carried the kit's README/MANIFEST/output but missed
  the script and session log; the fixup added them 2 minutes later.
  Per-commit isolation holds for both, and the pair's union covers
  exactly the namespace plus the log.
- Environment lesson: the run_typescript 60 s program budget again
  forced the live re-collection to be split into persisted parts
  (5+4 commits) merged offline before embedding.

## Carry-over

- Deep closeout layers for a later host: 132nd-kit delegation
  recount; unchanged re-executions of the window's kit scripts
  (131st premeasure, 132nd closeout, 133rd k1-k4, 134th k1-k2,
  135th k1-k2, this session's kit 1).
- The 120th kit 4 end-to-end byte-identity remains single-host
  (needs a multi-core quota or a longer cap than this 1-core
  profile provides).
- The 16513 segment (53/53 third-impl premeasure scratch) awaits a
  compiler host for gate confirmation; chain insertion belongs to
  the chain owner.
- Next closeout window: (055eb25e, next HEAD].

## Files

- `research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/`
  (README, output, scripts, MANIFEST-sha256)
- This log.
