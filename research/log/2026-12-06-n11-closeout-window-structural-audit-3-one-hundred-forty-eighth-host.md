# n11 session log: 148th host kit 3 - structural closeout chain audit of the window (451ff71a, 23801146] (2026-12-06)

Long-term lane, 148th host execution, third kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

After kit 2 (second-host verification of the 147th kit 3, commit
23801146), the next closeout window (451ff71a, 23801146] was audited.
This is the first window in the audit series containing MERGE COMMITS
(3 of 32062f52, 2e0c6e0c, 437caaa6), which required a merge-aware
methodology.

## What was done

1. Enumerated the window live: 14 commits (10 first-parent spine + 4
   side-arm), 68 path-instances, addsSum 27,235 / delsSum 34.
2. Collected 14 x get_commit (detail=stats), 14 x sha-scoped
   list_commits (perPage=2), 3 x perPage=3 merge walks, perPage=50/35
   head-vs-bound ancestry walks, 8 content probes, and 11 blob pins at
   sha=23801146 (each cross-checked by local git blob sha1
   recomputation).
3. Established the merge-aware methodology: sha-scoped walk-next is
   NOT the first parent for merges (for 437caaa6 the walk-next entry
   95886868 is the SECOND parent; the first parent 2e0c6e0c appears one
   position later). First-parent determination uses (a) both parents
   from walk(M, perPage=3), (b) the diff signature (merge stats = diff
   vs first parent = exactly the second side's net changes), and
   (c) content probes (absent at first parent, present at second
   side, present in the merge result). All three merges characterized:
   32062f52 = merge(bf3e4eeb, side b8443670 from 97d463ac);
   2e0c6e0c = merge(e35112e7, side 2ccc042c -> 49e8327e from 32062f52);
   437caaa6 = merge(2e0c6e0c, side 95886868 from 49e8327e).
   The diff signatures verified exactly: +340/-8 == b8443670;
   +10913/7 == 2ccc042c (+10592/6) + 49e8327e (+321/1);
   +101/1 == 95886868.
4. Built the audit driver (31 gates): window shape, arithmetic 14/14,
   spine date monotonicity (head-first), adjacency (non-merge spine +
   side arms + bound link), merge characterization x3, ancestry prefix
   at offset 14 (deepest 41a01626), kit separation, 11 blob pins,
   negative controls N1-N8. Driver bugs found by its own gates during
   bring-up (head-first date comparison direction; full-sha key
   lookups; N5 tamper landing on a normalized copy instead of the raw
   record) - all fail-closed, all fixed; final driver 2 runs
   byte-identical, ALL GATES PASS.

## Result

The window (451ff71a, 23801146] is structurally audited with a
merge-aware methodology, FAILURES: 0. The closeout chain coverage now
runs from the 147th kit 1 window through this window; the next window
starts at 23801146.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit is a structural audit only.
