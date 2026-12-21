# n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window

Experiment date: 2026-12-06. Long-term lane, 149th host execution, sixth
kit of the session (kit 1: second-host verification of the 147th kit 2,
commit 42e62ba0; kit 2: second-host verification of the 148th kit 2,
commit 4055f2a9; kit 3: second-host verification of the 148th kit 3,
commit 0f4e1c30; kit 4: second-host verification of the 148th kit 1,
commit ba680fa3; kit 5: second-host verification of the 148th kit 5,
commit 22fd58ed). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The third merge-bearing closeout window of the audit series and the
FIRST WITH A BOUND BYPASS, fixed as (fe859c39, 22fd58ed]: 9 commits =
a 6-commit first-parent chain plus 3 side-arm commits, with 2 merge
commits. The window head 22fd58ed is this host's own kit 5 push, so
the window is closed against further parallel-lane growth.

The bypass: the first-parent chain of the head (22fd58ed -> 2db7c4d6
-> 386610a2 -> b48ab02e -> f3683529 -> bd6c4f00) does NOT reach the
bound fe859c39. It exits to 43e45348, the bound's own parent. The
bound is reached only through the side arm 34aa3cae (-> fe859c39),
and the merge f3683529 folds the bound itself back into the
first-parent line: its second side consists of the bound commit
fe859c39 plus 34aa3cae from the common ancestor 43e45348. The
dataset therefore carries the bound's own commit record
(bound_commit_record) so the merge diff signature can be re-derived
offline; the bound record is excluded from the window aggregates.

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 22fd58ed)

1. **Window shape**: 9 commits, all distinct; chain (6) + side arms
   (3) partition; bound fe859c39, head 22fd58ed, chain exit 43e45348
   with chain exit != bound (the bypass recorded as data, not
   assumption).
2. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (10/10 including the bound record, per-file deletions derived as
   changes - additions under the established zero-value omission
   convention); window aggregates re-derived from the 9 window
   records only: 52 path-instances, addsSum 30,931, delsSum 20.
3. **Dates**: chain committer dates strictly decreasing toward the
   chain exit (08:16:31Z -> 08:04:50Z); author == committer on all
   10; all 10 committer dates distinct.
4. **Adjacency**: non-merge chain walk-next links, the chain exit
   link (bd6c4f00 -> 43e45348, NOT the bound), side-arm links
   (ba680fa3 -> fc481cbd, fc481cbd -> f3683529, 34aa3cae ->
   fe859c39), and the bound's own parent link (fe859c39 ->
   43e45348).
5. **Merge characterization x2** (merge-aware methodology of the
   148th kit 3): both parents visible in walk(M, perPage=3); the
   merge diff equals the second-parent side's net per-file changes
   vs the common ancestor, re-derived from the side commits' own
   records; content probes (a second-side file absent at the first
   parent, present at the second side, present at the merge, byte
   lengths equal) - 2 probes, all consistent. In this window
   walk-next happens to be the FIRST parent for both merges, so the
   first-parent determination rests on the diff signature and
   probes:
   - f3683529 = merge(first bd6c4f00, second-side fe859c39 ->
     34aa3cae from 43e45348): diff +758/-9, 10 files == fe859c39
     (+745/-0, 6) + 34aa3cae (+13/-9, 4). The bound commit is on
     the second side.
   - 386610a2 = merge(first b48ab02e, second-side fc481cbd ->
     ba680fa3 from f3683529): diff +13607/-0, 12 files == fc481cbd
     (+2973/-0, 6) + ba680fa3 (+10634/-0, 6).
   The bypass makes probe-0 the series' first probe whose
   second-side file was added by the BOUND commit itself: the 148th
   kit 4 README (fe859c39's own payload) is absent at bd6c4f00 on
   the bypassing chain, present at 34aa3cae and at the merge
   f3683529.
6. **Ancestry**: the head walk (perPage=25) shows the 9 window
   commits first, the bound at offset 9, then the bound walk
   (perPage=15) as an exact continuation; 15 positions compared,
   deepest 80e5564e.
7. **Namespace hygiene**: every path under research/; each of the 3
   kit-publishing commits (22fd58ed, ba680fa3, fc481cbd) touches
   only its own new experiment dir plus one log file; the math-lane
   commits (2db7c4d6, b48ab02e, bd6c4f00, 34aa3cae) touch existing
   dirs as disclosed in-place updates; the 2 merges touch exactly
   the union of their sides' files; at most 2 experiment dirs per
   commit.
8. **Blob pins**: 11 git blob sha1s at the window head 22fd58ed (the
   three second-host kit READMEs of this session's kits 4-5 and the
   148th kit 5, their MANIFESTs and logs, the K1729 knowledge item,
   and the w3q spectrum_q4_ff.json), each with API sha ==
   independent local recomputation (sha1("blob <len>\0" +
   content)).

## Negative controls

N1 tampered per-file addition, N2 removed path-instance, N3 tampered
chain date, N4 broken side-arm link, N5 tampered merge diff
signature, N6 tampered ancestry position, N7 wrong blob pin, N8
tampered window aggregate, N9 chain exit rewritten to the bound
(bypass erased) - all nine detected by the same check functions that
produce the PASS results (fail-closed). One builder bug was caught
by the build assertions before shipping: the chain/side partition
was initially derived from date order, which does not coincide with
first-parent order in this window (ba680fa3 and fc481cbd predate
the merge f3683529); fixed to an explicit chain list verified
against the walk links.

## Files

| Path | Role |
|---|---|
| `scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py` | offline audit driver (embeds the full collected dataset; checks [0]-[10], negative controls N1-N9) |
| `output/window-audit-data-149-kit6.json` | the shipped dataset (sha256 8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3) |
| `output/structural-audit.txt` | the driver's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py
```

Offline, no dependencies. A future host re-derives the window facts
by fetching live from main (get_commit detail=stats perPage=100 for
the 9 window shas plus the bound, sha-scoped list_commits perPage=3
walks, perPage=25/15 ancestry walks, get_file_contents at
sha=22fd58ed for the blob pins plus an independent local git blob
sha1 recomputation, and 3-point content probes per merge), then
comparing against both the embedded CLAIMED data and the shipped
JSON.

## Epistemic statement

This kit is a structural audit of the repository closeout chain
only. It performs no game-theoretic measurement and makes no claim
about any verdict. The standard 11x11 empty board, 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point.
