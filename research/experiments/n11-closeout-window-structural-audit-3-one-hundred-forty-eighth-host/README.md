# n11 148th host kit 3 (audit-only): structural closeout chain audit of the window (451ff71a, 23801146] - 14 commits, 3 merges

Experiment date: 2026-12-06. Long-term lane, 148th host execution, third
kit of the session (kit 1: second-host verification of the 147th kit 1,
commit 2ccc042c; kit 2: second-host verification of the 147th kit 3,
commit 23801146). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The next closeout window after the 147th kit 3 audit: the 14 commits
between the previous closeout head 451ff71a (exclusive) and 23801146
(inclusive), collected live on 2026-12-06 (~06:54Z to ~07:25Z committer
dates). This is the FIRST window in the audit series containing merge
commits (3 of them), so the audit methodology is merge-aware (see
below).

## Window contents (14 commits = 10 spine + 4 side-arm, 68 path-instances, addsSum 27,235 / delsSum 34)

Spine (first-parent chain of the head, head-first):

| # | Commit | Lane |
|---|---|---|
| 1 | a6926edc | 147th host kit 3 (closeout audit of (a630ca6c, 451ff71a]) |
| 2 | 3b48810a | K1729 (Q(4,q) completion conjecture) |
| 3 | 97d463ac | K1716 (7) spread q=3,5 |
| 4 | bf3e4eeb | K1716 (8) q=3 exact counts |
| 5 | 32062f52 | merge #1 |
| 6 | e35112e7 | enumerate_exact save-cap separation + q=5 line m=1 |
| 7 | 2e0c6e0c | merge #2 |
| 8 | 437caaa6 | merge #3 |
| 9 | fbcb75d2 | K1728 addendum 4 |
| 10 | 23801146 | 148th host kit 2 (this session's kit 2) |

Side-arms (brought in by the merges): b8443670 (q5 mu(4,21)=mu(4,22)=16,
from 97d463ac), 2ccc042c (148th host kit 1, from 32062f52) -> 49e8327e
(K1728 CRT hunter addendum), 95886868 (K1728 maskhunt records, from
49e8327e).

## Merge-aware methodology (new; recorded for future hosts)

A sha-scoped list_commits walk returns commits in git-log (date) order,
NOT first-parent order. For a non-merge commit the next walk entry is
its only parent; for a MERGE the next entry is merely the NEWER parent.
For 437caaa6 the walk-next entry (95886868) is the SECOND parent - the
first parent (2e0c6e0c) appears one position later. First-parent
determination therefore uses three independent signals, all verified in
this kit:

1. walk(M, perPage=3) yields both parents as the next two entries.
2. Diff signature: GitHub's get_commit stats/files for a merge are the
   diff against the FIRST parent, so the merge's per-file diff must
   equal exactly the second-parent side's net per-file changes vs the
   common ancestor. Verified exactly for all three merges:
   32062f52 == b8443670's own diff (+340/-8, 8 files);
   2e0c6e0c == 2ccc042c + 49e8327e (+10592/6 + +321/1 = +10913/7);
   437caaa6 == 95886868 (+101/1).
3. Content probes (get_file_contents at pinned shas): a file added on
   the second-parent side is absent at the first parent, present at the
   second-side commit, present in the merge result. All 8 probes
   returned the structurally expected status.

The three merges characterized:
- 32062f52 = merge(first bf3e4eeb, second-side b8443670 from 97d463ac)
- 2e0c6e0c = merge(first e35112e7, second-side 2ccc042c -> 49e8327e
  from 32062f52)
- 437caaa6 = merge(first 2e0c6e0c, second-side 95886868 from 49e8327e)

Note: the 148th host's own kit 1 commit (2ccc042c) is a side-arm of
merge #2 in this window; the audit treats it exactly like any other
commit (self-audit is mechanical, and the kit 1 payload was already
second-host-verified content-wise in its own kit).

## Verified structure (all offline-re-derivable from the embedded data)

- Arithmetic 14/14: per-file additions/deletions sums equal the
  recorded stats on every commit (merge stats are the diff vs the
  first parent, GitHub convention); window aggregates re-derived
  (68 path-instances, addsSum 27,235, delsSum 34).
- Dates: spine committer dates strictly increasing 06:54:27Z ->
  07:25:41Z; author == committer date on all 14; all 14 dates distinct.
- Adjacency: non-merge spine links + bound link a6926edc -> 451ff71a +
  all 4 side-arm links verified from sha-scoped walks.
- Ancestry: the head walk (50 entries) contains the bound walk (35
  entries) as an exact prefix at offset 14, deepest compared 41a01626.
- Kit separation: every path is inside research/experiments/<dir>/,
  research/knowledge/items/ or research/log/; each commit touches at
  most 2 experiment dirs; the K1728 commits share the
  six-row-occupied-row-bound-mod9-20261206 namespace as disclosed
  in-place updates; the two 148th-host kits and the 147th kit 3 each
  stay in their own experiment dirs.
- Blob pins (git blob sha1 at the head 23801146, collected live via
  get_file_contents at sha=23801146, each cross-checked by an
  independent local git blob sha1 recomputation of the fetched bytes):
  11 pins (6 experiment READMEs + 5 knowledge items), all triple-agreed.

## Negative controls

N1 tampered per-file addition, N2 removed path-instance, N3 tampered
spine date, N4 broken side-arm link, N5 tampered merge diff signature,
N6 tampered ancestry position, N7 wrong blob pin, N8 tampered window
aggregate - all eight detected by the same mechanisms that produce the
PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py` | offline verifier (embedded live-collected window data, checks [0]-[10], negative controls N1-N8) |
| `output/window-audit-data-148-kit3.json` | the live-collected window data (sha256 9af29c297ad9bd8e2b578bf332b8873f5690ead3a5076e08a6f7bf879ffe4fde) |
| `output/structural-audit.txt` | the verifier's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py
```

Offline, no dependencies. A future host re-collects the window from
main (get_commit detail=stats perPage=100 for the 14 shas, sha-scoped
list_commits perPage=2 walks - noting the merge walk-order trap -
perPage=3 walks for the merges, perPage=50/35 head-vs-bound ancestry
walks, get_file_contents at sha=23801146 for the 11 blob pins plus
local git blob sha1 recomputation, and content probes at the pinned
candidate-parent shas) and compares against the embedded constants; the
verifier itself re-derives every aggregate from the embedded per-file
data.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point.
