# n11 150th host kit 2: structural closeout chain audit of the window (3db2b139, 63976e47] - 12 commits (7 chain + 5 side arms), 2 merges, fifth bound-bypass window, chain exit IS the bound's parent (series first), first window member with irreproducible API stats

Experiment date: 2026-12-06. Long-term lane, 150th host execution, second
kit of the session (kit 1: second-host verification of the 148th host
kit 6, commit 63976e47 - the head of this window). Audit-only profile.
No game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The closeout window fixed as (3db2b139, 63976e47]: 12 commits = 7 chain
+ 5 side arms, 2 merges (both series firsts). This is the FIFTH
bound-bypass window of the audit series. The 7-commit first-parent
chain of the head (63976e47 -> ae00b2f1 -> b53564a6 -> eb50bf88 ->
8bc077af -> 7b79638f -> c24ba37a) does NOT reach the bound 3db2b139;
it exits to e505fa2f, the merge characterized as a window member of
the kit 10 window.

NEW BYPASS VARIANT (series first): the chain exit IS the bound's
parent - both are e505fa2f. In kits 8-10 the bound's parent was
distinct from the chain exit; here the bypassing chain and the bound
converge on the same commit one level below the window. The bound is
reached only through merge 8bc077af's second side
(37154dc8 -> 3db2b139, common ancestor e505fa2f).

The window contains this host's own kit 1 push (63976e47, the head,
so the window is closed against further parallel-lane growth), the
merge ae00b2f1 ("Merge origin/main into main"), two math-lane commits
on the chain (eb50bf88 and b53564a6, the Sp(4,7) odd-order symmetry
census, K1734), two K1733 knowledge-item corrections on the chain
(7b79638f, c24ba37a), the merge 8bc077af ("Merge remote-tracking
branch 'origin/main'"), the 149th host's kit 10 push (37154dc8, audit
of the kit 9 window) and the 149th host's kits 11-14 pushes
(509a8d22, 1cfcc3d5, 68b8ae70, f9c02888, second-host verifications of
the 148th host kits 7-10, in the 149th's own namespaces) as side arms.

No parallel-lane commits outside the window at collection time: the
main HEAD observed at final collection was the window head 63976e47
itself.

## Two merges (series first)

  8bc077af = merge(first 7b79638f, second 37154dc8, common ancestor
                  e505fa2f)
             diff +4269/-0, 12 files == net line counts of the
             2-commit second side: 3db2b139 (+1987, 6) +
             37154dc8 (+2282, 6). The second side contains the bound
             itself.
  ae00b2f1 = merge(first b53564a6, second f9c02888, common ancestor
                  8bc077af)
             diff +2632/-0, 20 files == net line counts of the
             4-commit second side (the 149th host kits 11-14):
             509a8d22 (+609, 5) + 1cfcc3d5 (+612, 5) +
             68b8ae70 (+754, 5) + f9c02888 (+657, 5).

NEW WALK PHENOMENON: in walk(ae00b2f1, perPage=3) the second parent
is NOT at position 2. The sha-scoped walk is committer-date-ordered,
and the second parent f9c02888 (09:16:46Z) is older than eb50bf88
(09:26:29Z), so the walk shows [ae00b2f1, b53564a6, eb50bf88] and the
second parent sits at position 3 of walk(ae00b2f1, perPage=4),
recorded as second_merge_walk_perPage4 and gated with the explicit
date-order explanation.

## New stats phenomenon (b): b53564a6's API stats are irreproducible

b53564a6 is the first window member of the series whose API
commit-level stats are irreproducible from the API's own per-file
data. The stats claim +6950/-12; the visible per-file data sums to
+6130/-0 and one file (orbinc_q7_4a_points.txt) carries no per-file
numbers at all. A full 31-blob measurement (all 30 files at b53564a6
plus the parent README at eb50bf88; the byte length and line count of
each downloaded blob verified against its git blob sha1) gives the
TRUE diffstat +6189/-0: the README grew 82 -> 131 lines (+49/-0,
single hunk), and all 29 added files' measured line counts equal the
API per-file additions exactly, including the stat-less file at 59
lines. The API stats are therefore inflated by +761/-12. The window
aggregates in the dataset are API-stats-based (adds 20536, dels 14)
and carry that inflation; the true-measured window totals are adds
19775, dels 2. The driver re-derives the whole measurement from the
embedded measured_blobs table and gates every step (visible sums,
per-file equality, README delta, true total, inflation constant).

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 63976e47)

1. **Window shape**: 12 commits, all distinct; chain (7) + side arms
   (5) partition; bound 3db2b139, head 63976e47, chain exit e505fa2f
   (bypass recorded: exit != bound; new variant: exit == the bound's
   parent).
2. **Continuity with kit 10**: the bound 3db2b139 was the HEAD of the
   kit 10 window; its commit record collected fresh for this kit
   matches the kit 10 shipped dataset's head record field-for-field
   (pinned in the driver as KIT10_HEAD_RECORD; kit 10 dataset sha256
   at the head recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (12/13 records; b53564a6 deferred to its own anomaly gate under the
   established zero-value omission convention); window aggregates
   re-derived from the 12 records' stats: 102 path-instances, addsSum
   20,536, delsSum 14 (API-stats-based; true-measured 19,775 / 2);
   b53564a6 anomaly gate: visible sums +6130/-0, one stat-less file,
   31-blob measurement, true +6189/-0, inflation +761/-12.
4. **Dates**: chain committer dates strictly decreasing toward the
   chain exit (10:09:34Z -> 08:53:24Z); author == committer on all 13
   records; all 13 committer dates distinct.
5. **Adjacency**: non-merge chain walk-next links; the chain exit link
   (c24ba37a -> e505fa2f, NOT the bound); the bound's own parent link
   (3db2b139 -> e505fa2f, IS the chain exit - new variant); the
   side-arm links (f9c02888 -> 68b8ae70 -> 1cfcc3d5 -> 509a8d22 ->
   8bc077af chaining into the common ancestor of ae00b2f1;
   37154dc8 -> 3db2b139 chaining into the bound).
6. **Merge characterization** (merge-aware methodology, established in
   the 148th host kit 3): the connector get_commit does not expose the
   parents array, so the first-parent determinations rest on (a) the
   net-line diff signatures (each merge diff contains ONLY
   second-side files, so the first parents' own files are already in
   the first parents), and (b) the two content probes: the kit 10
   payload README, added by the BOUND commit 3db2b139 itself, is
   absent at the first parent 7b79638f, present at the second parent
   37154dc8 and at the merge 8bc077af, byte-identical (8,008 chars);
   the kit 11 payload README (the 149th host's verification of the
   148th host kit 7), added by the side commit 509a8d22, is absent at
   the first parent b53564a6, present at the second parent f9c02888
   and at the merge ae00b2f1, byte-identical (5,399 chars). Both
   parents of 8bc077af appear in walk(M, perPage=3); for ae00b2f1 the
   first parent is at walk(M,3) position 1 and the second parent at
   walk(M,4) position 3 (date-ordered, gated).
7. **Ancestry (prefix shape)**: the head walk (perPage=25) shows the
   window at hw[0:12] (date-ordered, strictly decreasing committer
   dates), the bound at offset 12, then the bound walk (perPage=15) as
   an exact continuation from its second entry; 12 positions compared,
   deepest 5ec13ec2 (a member of the repair pair verified by this
   host's kit 1).
8. **Namespace hygiene**: every path under research/; the kit
   publishing commits confined to their own namespaces plus one log
   file each; the math commits confined to one experiment dir
   (w37-odd-order-symmetry-20261206); the K1733 commits confined to
   knowledge items; each merge's experiment dirs exactly its second
   side's experiment dirs (2 and 4, all inherited from the side).
9. **Blob pins**: 5 git blob sha1s at the head (the kit 1 payload:
   README, MANIFEST, driver, capture, log), API sha == local
   recomputation, all equal.

## Negative controls (each must break its check)

N1 tampered per-file addition; N2 removed path-instance; N3 tampered
chain date; N4 broken chain link; N5 tampered merge diff (net-line,
8bc077af); N6 tampered ancestry continuation position (offset 13);
N7 wrong blob pin; N8 tampered window aggregate; N9 chain exit
rewritten to the bound (bypass erased); N10 tampered second-side
record breaking the net-line merge signature (ae00b2f1); N11 fake
merge injection; N12 broken kit 10 continuity pin; N13 tampered
side-arm position (hw offset 4); N14 tampered measured blob line
count; N15 stat-less file given fake stats; N16 tampered
second-parent walk position; N17 tampered stats inflation constant.
All 17 detected.

## Result

Driver: scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py
(offline; all facts embedded). 28 gates ALL PASS, 17/17 negative
controls detected, 3 runs byte-identical. Dataset:
output/window-audit-data-150-kit2.json (sha256 pinned in the driver),
captured output: output/structural-audit.txt.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
