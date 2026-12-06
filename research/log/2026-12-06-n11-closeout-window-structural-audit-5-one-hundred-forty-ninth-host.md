# n11 session log: 149th host kit 6 - structural closeout chain audit of the window (fe859c39, 22fd58ed] (2026-12-06)

Long-term lane, 149th host execution, sixth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kits 1-5 of this session closed the second-host verification of the
147th kits 1-3 and the 148th kits 1-5 (all second-host gaps of the
previous two host sessions are now covered). This kit audits the next
closeout window (fe859c39, 22fd58ed], fixed at this host's own kit 5
push as the window head, so the window is closed against further
parallel-lane growth. Third merge-bearing window of the audit series
and the FIRST WITH A BOUND BYPASS: the 6-commit first-parent chain of
the head exits to 43e45348 (the bound's own parent), not to the bound;
the bound fe859c39 is reached only through the side arm 34aa3cae, and
the merge f3683529 folds the bound itself back into the first-parent
line.

## What was done

1. Collected all window facts live from main via the connector API
   (sha-pinned at 22fd58ed, the main HEAD at collection): 10 x
   get_commit (detail=stats, perPage=100) for the 9 window commits
   plus the bound, 10 x sha-scoped list_commits (perPage=3) parent
   walks, perPage=25/15 head-vs-bound ancestry walks, 6 content
   probe fetches (3 points per merge), and 11 blob pins at the head
   (get_file_contents at sha=22fd58ed, each cross-checked by an
   independent local git blob sha1 recomputation).
2. Characterized the 2 merges with the established methodology
   (walk(M,3) shows both parents; merge diff == second side's net
   per-file changes vs the common ancestor, re-derived from side
   records; 3-point content probes):
   - f3683529 = merge(first bd6c4f00, side fe859c39 -> 34aa3cae from
     43e45348): +758/-9, 10 files == 745+13, 6+4 files. The bound
     commit itself is on the second side, so the dataset carries the
     bound's own commit record (bound_commit_record), excluded from
     the window aggregates.
   - 386610a2 = merge(first b48ab02e, side fc481cbd -> ba680fa3 from
     f3683529): +13607/-0, 12 files == 2973+10634, 6+6 files.
   In this window walk-next is the FIRST parent for both merges, so
   first-parent identification rests on the diff signature and
   probes. The bypass makes probe-0 the series' first probe whose
   second-side file was added by the BOUND commit itself: the 148th
   kit 4 README is absent at bd6c4f00 on the bypassing chain,
   present at 34aa3cae and at the merge f3683529.
3. Window aggregates re-derived from per-file data: 9 commits
   (6 chain + 3 side), 52 path-instances, addsSum 30,931, delsSum 20.
   Chain dates strictly decreasing 08:16:31Z -> 08:04:50Z; author ==
   committer 10/10 (including the bound record); all 10 dates
   distinct. Ancestry: the head walk (25) shows the 9 window commits
   first, the bound at offset 9, then the bound walk (15) as an
   exact continuation (deepest compared 80e5564e). Namespace
   hygiene: 3 kit-publishing commits (22fd58ed, ba680fa3, fc481cbd)
   each confined to their own new experiment dir plus one log; the 4
   math-lane commits (2db7c4d6, b48ab02e, bd6c4f00, 34aa3cae) are
   disclosed in-place updates of existing dirs; at most 2 experiment
   dirs per commit.
4. Built the offline audit driver embedding the full collected
   dataset; checks [0]-[10] with negative controls N1-N9 (N9 is new:
   chain exit rewritten to the bound, i.e. the bypass erased, must
   be detected). Three runs byte-identical, ALL GATES PASS. One
   builder bug was caught by the build assertions before shipping:
   the chain/side partition was initially derived from date order,
   which does not coincide with first-parent order in this window;
   fixed to an explicit chain list verified against the walk links.

## Result

Window (fe859c39, 22fd58ed] fully characterized: 9 commits, 2 merges,
bound bypass confirmed and recorded as data with a fail-closed gate.
Published as
research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/
(dataset sha256
8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3).

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point. This kit is a structural audit of the repository closeout
chain only; it performs no game-theoretic measurement and makes no
claim about any verdict. All rows are adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.
