# n11 session log: 149th host kit 7 - structural closeout chain audit of the window (22fd58ed, e8a6f2de] (2026-12-06)

Long-term lane, 149th host execution, seventh kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kit 6 audited and published the bound-bypass window (fe859c39,
22fd58ed] (commit e8a6f2de). This kit audits the next closeout window
(22fd58ed, e8a6f2de], fixed at this host's own kit 6 push as the
window head, so the window is closed against further parallel-lane
growth. Smallest window of the audit series so far: 2 commits, fully
linear - no merges, no side arms, and in contrast to the previous
window no bound bypass: the chain (e8a6f2de -> 71ce8c48) reaches the
bound 22fd58ed directly. The window contains exactly one math-lane
commit (71ce8c48, two new research logs on W57 C1/C2 window
conjectures) and the kit 6 push itself. Parallel-lane commits observed
during/after collection (b923c724, 5ec13ec2, 7696dafb - including the
148th host starting second-host verification of the 149th kits) are
all outside the window.

## What was done

1. Collected all window facts live from main via the connector API
   (sha-pinned at e8a6f2de; main HEAD observed at collection was
   b923c724): 3 x get_commit (detail=stats, perPage=100) for the 2
   window commits plus the bound, 3 x sha-scoped list_commits
   (perPage=3) walks, perPage=25/15 head-vs-bound ancestry walks, and
   6 blob pins at the head (the kit 6 payload, each cross-checked by
   an independent local git blob sha1 recomputation).
2. Established the merge-free character of the window: the connector
   get_commit does not expose the parents array, so linearity rests
   on (a) chain links (walk-next == recorded next), (b) the linear
   signature (walk(M,3)[2] == the next entry's own walk-next, the
   grandparent, for both window commits), and (c) the empty merges
   list with each commit's diff being its own payload. A fake merge
   injected into the merges list is detected (N8).
3. Window aggregates re-derived from per-file data: 2 commits (2
   chain + 0 side), 8 path-instances, addsSum 2,947, delsSum 0. Chain
   dates strictly decreasing 08:28:21Z -> 08:17:02Z; author ==
   committer 3/3 (including the bound record); all 3 dates distinct.
   Ancestry: the head walk (25) shows the window at [0:2], the bound
   at offset 2, then the bound walk (15) as an exact continuation
   (deepest compared 103f0df6). Namespace hygiene: the kit publishing
   commit confined to its own new experiment dir plus one log; the
   math-lane commit is log-only.
4. Continuity with kit 6: the bound 22fd58ed was the HEAD of the kit
   6 window; its commit record collected fresh for this kit matches
   the kit 6 shipped dataset's head record field-for-field (pinned in
   the driver as KIT6_HEAD_RECORD; kit 6 dataset sha256 at the head
   recorded in the dataset).
5. Built the offline audit driver embedding the full collected
   dataset and the kit 6 head record pin; checks [0]-[10] with
   negative controls N1-N8. Three runs byte-identical, ALL GATES
   PASS. Two control weaknesses were caught by the driver's own gates
   during bring-up and disclosed in the README: N3 initially tampered
   the chain date to a value still monotone (fixed), N5 initially
   tampered an ancestry position outside the compared range (fixed).

## Result

Window (22fd58ed, e8a6f2de] fully characterized: 2 commits, linear,
merge-free, no bypass; continuity with the kit 6 window pinned and
verified. Published as
research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/
(dataset sha256
bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48).

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point. This kit is a structural audit of the repository closeout
chain only; it performs no game-theoretic measurement and makes no
claim about any verdict. All rows are adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.
