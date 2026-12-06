# n11 session log: 148th host kit 5 - structural closeout chain audit of the window (23801146, fe859c39] (2026-12-06)

Long-term lane, 148th host execution, fifth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kits 1-4 of this session closed the second-host verification of all
three 147th-host kits and the merge-bearing window (451ff71a, 23801146].
This kit audits the next closeout window (23801146, fe859c39], fixed at
this host's own kit 4 push as the window head, so the window is closed
against further parallel-lane growth. Second merge-bearing window of
the audit series: 4 merges among 15 commits.

## What was done

1. Collected all window facts live from main via the connector API:
   16 x get_commit (detail=stats, perPage=100) for the 15 window
   commits plus the bound, 15 x sha-scoped list_commits (perPage=3)
   parent walks, perPage=25/15 head-vs-bound ancestry walks, 12
   content probes (3 points per merge), and 11 blob pins at the head
   (get_file_contents at sha=fe859c39, each cross-checked by an
   independent local git blob sha1 recomputation).
2. Characterized the 4 merges with the kit 3 methodology (walk(M,3)
   shows both parents; merge diff == second side's net per-file
   changes vs the common ancestor, re-derived from side records;
   3-point content probes):
   - 07d6cacf = merge(first 0cd1084c, side 80e5564e -> 674a23c2 from
     23801146): +3357/-2, 24 files == 997+2360, 18+6 files
   - 50493fa5 = merge(first d3a6bf70, side 42e62ba0 from 07d6cacf):
     +376/-0 == 42e62ba0
   - c2ffea74 = merge(first 103f0df6, side 4055f2a9 from 17ede095):
     +1293/-0 == 4055f2a9; both parents share the SAME parent
     (17ede095) - concurrent-push fork resolved by the merge
   - 43e45348 = merge(first 947a0bdf, side 0f4e1c30 from c2ffea74):
     +1420/-0 == 0f4e1c30; both parents share the same parent
     (c2ffea74) - the same pattern
   In this window walk-next is the FIRST parent for all 4 merges
   (unlike kit 3's 437caaa6), so first-parent identification rests on
   the diff signature and probes.
3. Window aggregates re-derived from per-file data: 15 commits
   (10 spine + 5 side), 106 path-instances, addsSum 14,744,
   delsSum 15. Spine dates strictly decreasing 07:59:21Z -> 07:34:16Z;
   author == committer 15/15; all dates distinct. Ancestry: head walk
   contains the bound walk as an exact prefix at offset 15 (deepest
   compared bf3e4eeb). Namespace hygiene: 5 kit-publishing commits
   each confined to their own new experiment dir + one log file;
   math-lane commits are disclosed in-place updates of existing dirs.
4. Built and published this audit kit (driver embedding the full
   dataset, shipped data JSON, negative controls N1-N8). Two driver
   bugs caught by the driver's own gates during bring-up: (a) the
   c2ffea74 common ancestor was initially mis-recorded as 50493fa5 -
   gate 5.4's side-start check caught it because walk(4055f2a9)[1] is
   17ede095 (both merge parents share 17ede095 as their parent; the
   149th host pushed kit 2 concurrently with the K1716 lane's
   103f0df6, both on top of 17ede095); (b) N3 initially tampered a
   side-arm date invisible to the spine date check. Both fixed; the
   fixed driver: 31 checks, ALL GATES PASS, two runs byte-identical.

## Result

The window (23801146, fe859c39] is structurally audited: arithmetic,
dates, adjacency, 4 merge characterizations, ancestry, namespace
hygiene, and 11 blob pins all verified from live-collected data.
FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit is a structural audit of the repository
closeout chain only; it performs no game-theoretic measurement and
makes no claim about any verdict.
