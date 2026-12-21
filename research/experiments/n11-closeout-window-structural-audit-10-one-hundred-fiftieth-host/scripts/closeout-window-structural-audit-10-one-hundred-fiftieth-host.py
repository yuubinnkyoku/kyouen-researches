"""Structural closeout chain audit of the window (3db2b139, 63976e47]
on main of yuubinnkyoku/kyouen-researches, performed by the 150th host
(second kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Fifth bound-bypass window of the audit series and the FIRST WITH TWO
MERGES: the 7-commit first-parent chain of the head
(63976e47 -> ae00b2f1 -> b53564a6 -> eb50bf88 -> 8bc077af ->
7b79638f -> c24ba37a) does NOT reach the bound 3db2b139; it exits to
e505fa2f, the merge characterized as a window member of the kit 10
window.

NEW BYPASS VARIANT (series first): the chain exit IS the bound's
parent - both are e505fa2f. In kits 8-10 the bound's parent was
distinct from the chain exit; here the bypassing chain and the bound
converge on the same commit one level below the window. The bound is
reached only through merge 8bc077af's second side
(37154dc8 -> 3db2b139, common ancestor e505fa2f).

TWO MERGES (series first):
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
recorded as second_merge_walk_perPage4. The driver gates the
date-order explanation explicitly (second parent committer date
strictly older than the intervening entry's date).

NEW STATS PHENOMENON (b): b53564a6 is the first window member of the
series whose API commit-level stats are irreproducible from the
API's own per-file data. The stats claim +6950/-12; the visible
per-file data sums to +6130/-0 and one file
(orbinc_q7_4a_points.txt) carries no per-file numbers at all. A full
31-blob measurement (all 30 files at b53564a6 plus the parent README
at eb50bf88; the byte length and line count of each downloaded blob
verified against its git blob sha1) gives the TRUE diffstat
+6189/-0: the README grew 82 -> 131 lines (+49/-0, single hunk,
re-derived from the measured line counts), and all 29 added files'
measured line counts equal the API per-file additions exactly,
including the stat-less file at 59 lines. The API stats are
therefore inflated by +761/-12. The window aggregates in the dataset
are API-stats-based (adds 20536, dels 14) and carry that inflation;
the true-measured window totals are adds 19775, dels 2. The driver
re-derives the whole measurement from the embedded measured_blobs
table and gates every step.

Window: 12 commits = 7 chain + 5 side arms, 2 merges. The window
contains this host's own kit 1 push (63976e47, the head, so the
window is closed against further parallel-lane growth), the merge
ae00b2f1 ("Merge origin/main into main"), two math-lane commits on
the chain (eb50bf88 and b53564a6, the Sp(4,7) odd-order symmetry
census, K1734), two K1733 knowledge-item corrections on the chain
(7b79638f, c24ba37a), the merge 8bc077af ("Merge remote-tracking
branch 'origin/main'"), the 149th host's kit 10 push (37154dc8,
audit of the kit 9 window) and the 149th host's kits 11-14 pushes
(509a8d22, 1cfcc3d5, 68b8ae70, f9c02888, second-host verifications
of the 148th host kits 7-10, in the 149th's own namespaces) as side
arms. All facts were collected live from main via the connector API
on 2026-12-06 (sha-pinned at the head 63976e47; the main HEAD at
final collection was the head itself, no outside-window commits) and
are embedded below; this driver is offline and re-derives every
aggregate from the embedded per-file data, then exercises negative
controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
in kits 5-10): a sha-scoped list_commits walk returns commits in
date order, NOT first-parent order, and the connector get_commit
does not expose the parents array. The first-parent determinations
rest on (a) the net-line diff signatures above (each merge diff
contains ONLY second-side files; the first parents' own files do not
appear, so they are already in the first parents), and (b) the two
content probes: the kit 10 payload README, added by the BOUND commit
3db2b139 itself, is absent at the first parent 7b79638f, present at
the second parent 37154dc8 and at the merge 8bc077af, byte-identical
(8,008 chars); the kit 11 payload README (the 149th host's
verification of the 148th host kit 7), added by the side commit
509a8d22, is absent at the first parent b53564a6, present at the
second parent f9c02888 and at the merge ae00b2f1, byte-identical
(5,399 chars).

Bypass shape: the bound's parent IS the chain exit (both e505fa2f);
the driver checks the bound parent link and the chain exit link as
the same target, in contrast to kits 8-10 where they were distinct.

Continuity with the previous kit: the bound 3db2b139 was the HEAD of
the kit 10 window, and its commit record is pinned here against the
kit 10 shipped dataset (embedded below as KIT10_HEAD_RECORD; the kit
10 dataset sha256 at the head is recorded in the dataset). The bound
record collected fresh for this kit matches the kit 10 head record
field-for-field.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
deletions and absent stats deletions mean 0. This window adds a
stronger phenomenon: a file with NO per-file numbers at all
(b53564a6's orbinc_q7_4a_points.txt), recorded with additions null,
and commit-level stats that disagree with the per-file data
(phenomenon (b) above).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 12 commits (7 chain + 5 side arms), bound/head/
      chain exit, all shas distinct, chain exit != bound (bypass
      recorded) and chain exit == the bound's parent (new variant);
      continuity: bound record == kit 10 head record and kit 10
      dataset sha256 pinned
  [2] arithmetic: per-file sums equal the recorded stats (12/13
      records; b53564a6 deferred to its own gate); window aggregates
      re-derived from the 12 records' stats (102 / 20536 / 14);
      b53564a6 anomaly gate: visible sums, 31-blob measurement,
      true +6189/-0, inflation +761/-12
  [3] dates: chain committer dates strictly decreasing toward the
      chain exit, author == committer on all 13, all 13 dates distinct
  [4] adjacency: non-merge chain walk-next links, the chain exit link
      (c24ba37a -> e505fa2f, NOT the bound), the bound's own parent
      link (3db2b139 -> e505fa2f, IS the chain exit - new variant),
      the side-arm links (f9c02888 -> 68b8ae70 -> 1cfcc3d5 ->
      509a8d22 -> 8bc077af chaining into the common ancestor;
      37154dc8 -> 3db2b139 chaining into the bound)
  [5] merge characterization: 8bc077af both parents in walk(M,3);
      ae00b2f1 first parent at walk(M,3) position 1 and second
      parent at walk(M,4) position 3 with the date-order explanation;
      NET-LINE diff signatures equal the second sides' final line
      counts; both probes consistent
  [6] ancestry (prefix shape): hw[0:12] == the window (date-ordered),
      hw[12] == the bound, hw[13:25] == bound walk entries [1:13];
      deepest 5ec13ec2
  [7] namespace hygiene: every path under research/; kit publishing
      commits confined to their own namespace plus one log file; the
      math commits confined to one experiment dir; the K1733 commits
      confined to knowledge items; each merge's experiment dirs
      exactly its second side's experiment dirs
  [8] blob pins: 5 git blob sha1s at the head (the kit 1 payload),
      API sha == local recomputation
  [9] negative controls N1-N17 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8"

DATA = json.loads(r"""
{
 "collected_at_utc": "2026-12-06",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 150th host kit 1 push 63976e47 (the window head). The main HEAD observed at final collection was 63976e47 itself (no parallel-lane commits outside the window at collection time). Window fixed as (3db2b139, 63976e47]. Fifth bound-bypass window of the series and the first with TWO merges: the 7-commit first-parent chain of the head (63976e47 -> ae00b2f1 -> b53564a6 -> eb50bf88 -> 8bc077af -> 7b79638f -> c24ba37a) does NOT reach the bound 3db2b139; it exits to e505fa2f, the merge of the kit 10 window. NEW phenomenon: the chain exit IS the bound's parent (both e505fa2f) - the bound is reached only through merge 8bc077af's second side (37154dc8 -> 3db2b139), so the bypass closes one commit below the exit instead of diverging from it. Merge 8bc077af = merge(first 7b79638f, second 37154dc8, common ancestor e505fa2f), second side {3db2b139 (the bound), 37154dc8}, merge diff +4269/-0, 12 files == 3db2b139 (+1987, 6) + 37154dc8 (+2282, 6). Merge ae00b2f1 = merge(first b53564a6, second f9c02888, common ancestor 8bc077af), second side {509a8d22, 1cfcc3d5, 68b8ae70, f9c02888} (the 149th host kits 11-14), merge diff +2632/-0, 20 files == 609+612+754+657. In walk(ae00b2f1, perPage=3) the second parent is NOT at position 2: the walk is committer-date-ordered and f9c02888 (09:16:46) is older than eb50bf88 (09:26:29), so the second parent sits at position 3 of walk(ae00b2f1, perPage=4) - recorded as second_merge_walk_perPage4. The window is a date-order prefix (all 12 members dated after the bound; hw[0:12] == window, hw[12] == bound). NEW phenomenon (b): b53564a6 is the first window member of the series whose API commit-level stats are irreproducible from the API's own per-file data: stats claim +6950/-12 while the visible per-file data sums to +6130/-0 with one stat-less file; a full 31-blob measurement (all 30 files at b53564a6 plus the parent README, byte-length and line-count verified against the git blob sha1 of each downloaded blob) gives a true diffstat of +6189/-0 (README 82 -> 131 lines, +49/-0 single hunk; 29 added files whose measured line counts equal the API per-file additions exactly, including the stat-less file at 59 lines), so the API stats are inflated by +761/-12. The window aggregates in this dataset are API-stats-based (adds_sum 20536, dels_sum 14) and therefore carry that inflation; the true-measured window adds are 20536 - 761 = 19775 and true dels 14 - 12 = 2. Net-line merge signature applies to both merges (all merge-diff files created within the side, first touch status 'added', absent at the first parent, merge deletions == 0). Continuity: the bound record equals the kit 10 dataset's head record (pinned in the driver as KIT10_HEAD_RECORD); the kit 10 dataset sha256 at the head is recorded.",
 "window": {
  "commits": 12,
  "chain": 7,
  "side": 5,
  "path_instances": 102,
  "adds_sum": 20536,
  "dels_sum": 14
 },
 "head": "63976e47eedde881907d67dfd0462d11ae56ac12",
 "bound": "3db2b139fd48de816fe562ed89984ada53fdb705",
 "chain_exit": "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
 "chain_head_first": [
  "63976e47eedde881907d67dfd0462d11ae56ac12",
  "ae00b2f1445228be4d12a256c91d769bfee3c18d",
  "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
  "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
  "8bc077afac00079b935a4401628ce7aefc7909e2",
  "7b79638f415f5109fb674b6c5f0048c61207419d",
  "c24ba37a4a8a823d675693d435e20abaa7aa5ca3"
 ],
 "side_arms": [
  "f9c02888280252101aacbef7b5bcd88de629d9ee",
  "68b8ae70d6c58e763403b4d8d92794c842749619",
  "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
  "509a8d2214b842ae608165a6c575c6e17c8cff3b",
  "37154dc860509848bf1f4bd903c35006c5daa022"
 ],
 "commit_records": [
  {
   "sha": "63976e47eedde881907d67dfd0462d11ae56ac12",
   "msg_head": "n11 150th host kit 1: second-host verification of the 148th host kit 6 (5ec13ec2/7696dafb repair pair, the SH verification of the 149th kit 1 / 147th kit 2 / 139th kit 1 w3q chain) - payload mirror pins (4 kits, 45 files), unchanged driver 2 runs byte-identical with the published capture ece8dee4..., live scipy/HiGHS MIP re-solves through three nested driver generations, T1 tampered-driver control (9 gates fail-closed, measured then pinned), T2/T3 controls, 22 checks ALL PASS; closes the 148th kits 6-10 second-host gap completely; audit-only, standard 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T10:09:34Z",
   "committer_date": "2026-12-06T10:09:34Z",
   "stats": {
    "additions": 675,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/README.md",
     "status": "added",
     "additions": 141,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 41,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/scripts/verify-148th-kit6-second-host-one-hundred-fiftieth-host.py",
     "status": "added",
     "additions": 382,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host.md",
     "status": "added",
     "additions": 108,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "msg_head": "Merge origin/main into main",
   "author_date": "2026-12-06T10:01:48Z",
   "committer_date": "2026-12-06T10:01:48Z",
   "stats": {
    "additions": 2632,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 111,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit10-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 409,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 105,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 375,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 111,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 372,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 116,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 50,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 487,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 90,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 84,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 84,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 98,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
   "msg_head": "K1734: Sp(4,7) の素数位数類の完全分類と 3-ovoid の奇数位数対称性の census",
   "author_date": "2026-12-06T10:01:42Z",
   "committer_date": "2026-12-06T10:01:42Z",
   "stats": {
    "additions": 6950,
    "deletions": 12
   },
   "files": [
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/README.md",
     "status": "modified",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/calibrate_q3.py",
     "status": "added",
     "additions": 109,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/decide_m3.py",
     "status": "added",
     "additions": 56,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/extend_census.py",
     "status": "added",
     "additions": 69,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/calibrate_q3.json",
     "status": "added",
     "additions": 38,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/classes.json",
     "status": "added",
     "additions": 2536,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/decide_m3.json",
     "status": "added",
     "additions": 404,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/extra_classes.json",
     "status": "added",
     "additions": 1046,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_00_lines.txt",
     "status": "added",
     "additions": 141,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_00_points.txt",
     "status": "added",
     "additions": 145,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_01_lines.txt",
     "status": "added",
     "additions": 145,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_01_points.txt",
     "status": "added",
     "additions": 141,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p5_02_lines.txt",
     "status": "added",
     "additions": 81,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p5_02_points.txt",
     "status": "added",
     "additions": 81,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_03_lines.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_03_points.txt",
     "status": "added",
     "additions": 107,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_04_lines.txt",
     "status": "added",
     "additions": 71,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_04_points.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_05_lines.txt",
     "status": "added",
     "additions": 59,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_05_points.txt",
     "status": "added",
     "additions": 59,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211a_lines.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211a_points.txt",
     "status": "added",
     "additions": 107,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211b_lines.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211b_points.txt",
     "status": "added",
     "additions": 107,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22a_lines.txt",
     "status": "added",
     "additions": 59,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22a_points.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22b_lines.txt",
     "status": "added",
     "additions": 71,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22b_points.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_4a_lines.txt",
     "status": "added",
     "additions": 59,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_4a_points.txt",
     "status": "added",
     "additions": null,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
   "msg_head": "K1734 準備: Sp(4,7) の奇数位数類の完全分類と W(3,7) の軌道部分集合エンジン",
   "author_date": "2026-12-06T09:26:29Z",
   "committer_date": "2026-12-06T09:26:29Z",
   "stats": {
    "additions": 1090,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/README.md",
     "status": "added",
     "additions": 82,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/census.py",
     "status": "added",
     "additions": 208,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/ilp.py",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/orbsearch.c",
     "status": "added",
     "additions": 103,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/orbsearch2.c",
     "status": "added",
     "additions": 116,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/run_census.py",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w37-odd-order-symmetry-20261206/sp47.py",
     "status": "added",
     "additions": 490,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "f9c02888280252101aacbef7b5bcd88de629d9ee",
   "msg_head": "n11 149th host kit 14: second-host verification of the 148th host kit 10 (cb763d00, the SH verification of the 149th kit 5 / 148th kit 5 merge-bearing closeout window (23801146, fe859c39]) - payload mirror pins, unchanged driver 2 runs byte-identical with the published capture, T1/T2/T3 negative controls, 23 checks ALL PASS; with this kit the 148th kits 7-10 are all second-host verified; audit-only, 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T09:16:46Z",
   "committer_date": "2026-12-06T09:16:46Z",
   "stats": {
    "additions": 657,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 111,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit10-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 409,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit10-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 90,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "68b8ae70d6c58e763403b4d8d92794c842749619",
   "msg_head": "n11 149th host kit 13: second-host verification of the 148th host kit 9 (4d5a29f2, the SH verification of the 149th kit 4 / 148th kit 1 / 147th kit 1 closeout window (2f90acb9, a630ca6c]) - payload mirror pins, unchanged driver 2 runs byte-identical with the published capture, T1/T2/T3 negative controls, 29 checks ALL PASS; audit-only, 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T09:12:43Z",
   "committer_date": "2026-12-06T09:12:43Z",
   "stats": {
    "additions": 754,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 116,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 50,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit9-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 487,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 98,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
   "msg_head": "n11 149th host kit 12: second-host verification of the 148th host kit 8 (ad7dc6f8, the SH verification of the 149th kit 3 / 148th kit 3 merge-aware closeout window (451ff71a, 23801146]) - payload mirror pins, unchanged driver 2 runs byte-identical with the published capture, T1/T2/T3 negative controls, 23 checks ALL PASS; audit-only, 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T09:06:14Z",
   "committer_date": "2026-12-06T09:06:14Z",
   "stats": {
    "additions": 612,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 111,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit8-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 372,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 84,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "509a8d2214b842ae608165a6c575c6e17c8cff3b",
   "msg_head": "n11 149th host kit 11: second-host verification of the 148th host kit 7 (7918a4fd, the SH verification of the 149th kit 2 / 148th kit 2 / 147th kit 3 window (a630ca6c, 451ff71a] audit chain) - payload sha256-exact, unchanged driver re-run rc=0 x2 byte-identical with the published capture 42a51e49..., T1 tamper propagation (7 gates fail-closed), T2/T3 controls detected; 23 checks ALL PASS, 3 runs byte-identical; audit-only, standard 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T09:01:02Z",
   "committer_date": "2026-12-06T09:01:02Z",
   "stats": {
    "additions": 609,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 105,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit7-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 375,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 84,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "8bc077afac00079b935a4401628ce7aefc7909e2",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "author_date": "2026-12-06T08:56:06Z",
   "committer_date": "2026-12-06T08:56:06Z",
   "stats": {
    "additions": 4269,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 140,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 55,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/window-audit-data-149-kit9.json",
     "status": "added",
     "additions": 552,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1137,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 142,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 54,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/output/window-audit-data-149-kit10.json",
     "status": "added",
     "additions": 680,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-9-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1303,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 100,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 100,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "7b79638f415f5109fb674b6c5f0048c61207419d",
   "msg_head": "K1733: 51840 が全群であることの上下界の議論を明示",
   "author_date": "2026-12-06T08:56:03Z",
   "committer_date": "2026-12-06T08:56:03Z",
   "stats": {
    "additions": 5,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/knowledge/items/K1733-q4q-direct-quadric-duality-verified.md",
     "status": "modified",
     "additions": 5,
     "deletions": 1
    }
   ]
  },
  {
   "sha": "c24ba37a4a8a823d675693d435e20abaa7aa5ca3",
   "msg_head": "K1733: relation type を語彙に合わせる (corrects -> related)",
   "author_date": "2026-12-06T08:53:24Z",
   "committer_date": "2026-12-06T08:53:24Z",
   "stats": {
    "additions": 1,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/knowledge/items/K1733-q4q-direct-quadric-duality-verified.md",
     "status": "modified",
     "additions": 1,
     "deletions": 1
    }
   ]
  },
  {
   "sha": "37154dc860509848bf1f4bd903c35006c5daa022",
   "msg_head": "n11 149th host kit 10: structural closeout chain audit of the window (24726982, 3db2b139] - 5 commits (3 chain + 2 side arms), 1 merge, fourth bound-bypass window (chain exit 3cf67123, the merge one window back; deepest second side of the series: 5 commits, second parent is a window side arm and the bound sits two commits deeper); prefix shape restored; net-line merge signature (+4191/-0, 26 files == 7918a4fd+ad7dc6f8+24726982+4d5a29f2+cb763d00); audit-only, 33 gates ALL PASS, 13/13 negative controls detected, 3 runs byte-identical; standard 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T08:54:05Z",
   "committer_date": "2026-12-06T08:54:05Z",
   "stats": {
    "additions": 2282,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 142,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 54,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/output/window-audit-data-149-kit10.json",
     "status": "added",
     "additions": 680,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-9-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1303,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 100,
     "deletions": 0
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "3db2b139fd48de816fe562ed89984ada53fdb705",
  "msg_head": "n11 149th host kit 9: structural closeout chain audit of the window (1ed17999, 24726982] - 5 commits, 1 merge, third bound-bypass window (chain exit b923c724, deep 3-commit second side), two series firsts: net-line merge signature (create-then-modify pair in the second side) and non-prefix window (29cfd28d dated before the bound, window_member_below_bound); audit-only, 33 gates ALL PASS, 13/13 negative controls detected, 3 runs byte-identical; standard 11x11 empty board UNKNOWN",
  "author_date": "2026-12-06T08:47:21Z",
  "committer_date": "2026-12-06T08:47:21Z",
  "stats": {
   "additions": 1987,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 3,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/README.md",
    "status": "added",
    "additions": 140,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/structural-audit.txt",
    "status": "added",
    "additions": 55,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/window-audit-data-149-kit9.json",
    "status": "added",
    "additions": 552,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py",
    "status": "added",
    "additions": 1137,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host.md",
    "status": "added",
    "additions": 100,
    "deletions": 0
   }
  ]
 },
 "merge_second_side_records": [],
 "merges": [
  {
   "merge": "8bc077afac00079b935a4401628ce7aefc7909e2",
   "first_parent": "7b79638f415f5109fb674b6c5f0048c61207419d",
   "second_parent": "37154dc860509848bf1f4bd903c35006c5daa022",
   "common_ancestor": "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "side_commits": [
    "3db2b139fd48de816fe562ed89984ada53fdb705",
    "37154dc860509848bf1f4bd903c35006c5daa022"
   ]
  },
  {
   "merge": "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "first_parent": "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
   "second_parent": "f9c02888280252101aacbef7b5bcd88de629d9ee",
   "common_ancestor": "8bc077afac00079b935a4401628ce7aefc7909e2",
   "side_commits": [
    "509a8d2214b842ae608165a6c575c6e17c8cff3b",
    "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
    "68b8ae70d6c58e763403b4d8d92794c842749619",
    "f9c02888280252101aacbef7b5bcd88de629d9ee"
   ]
  }
 ],
 "walks_perPage3": {
  "63976e47eedde881907d67dfd0462d11ae56ac12": [
   "63976e47eedde881907d67dfd0462d11ae56ac12",
   "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b"
  ],
  "ae00b2f1445228be4d12a256c91d769bfee3c18d": [
   "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
   "eb50bf883ece5b023bd446908b6a9c5d36a0099b"
  ],
  "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": [
   "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
   "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
   "8bc077afac00079b935a4401628ce7aefc7909e2"
  ],
  "eb50bf883ece5b023bd446908b6a9c5d36a0099b": [
   "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
   "8bc077afac00079b935a4401628ce7aefc7909e2",
   "7b79638f415f5109fb674b6c5f0048c61207419d"
  ],
  "f9c02888280252101aacbef7b5bcd88de629d9ee": [
   "f9c02888280252101aacbef7b5bcd88de629d9ee",
   "68b8ae70d6c58e763403b4d8d92794c842749619",
   "1cfcc3d5d91c638cac04b8a46b6616be12701fdd"
  ],
  "68b8ae70d6c58e763403b4d8d92794c842749619": [
   "68b8ae70d6c58e763403b4d8d92794c842749619",
   "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
   "509a8d2214b842ae608165a6c575c6e17c8cff3b"
  ],
  "1cfcc3d5d91c638cac04b8a46b6616be12701fdd": [
   "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
   "509a8d2214b842ae608165a6c575c6e17c8cff3b",
   "8bc077afac00079b935a4401628ce7aefc7909e2"
  ],
  "509a8d2214b842ae608165a6c575c6e17c8cff3b": [
   "509a8d2214b842ae608165a6c575c6e17c8cff3b",
   "8bc077afac00079b935a4401628ce7aefc7909e2",
   "7b79638f415f5109fb674b6c5f0048c61207419d"
  ],
  "8bc077afac00079b935a4401628ce7aefc7909e2": [
   "8bc077afac00079b935a4401628ce7aefc7909e2",
   "7b79638f415f5109fb674b6c5f0048c61207419d",
   "37154dc860509848bf1f4bd903c35006c5daa022"
  ],
  "7b79638f415f5109fb674b6c5f0048c61207419d": [
   "7b79638f415f5109fb674b6c5f0048c61207419d",
   "c24ba37a4a8a823d675693d435e20abaa7aa5ca3",
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466"
  ],
  "c24ba37a4a8a823d675693d435e20abaa7aa5ca3": [
   "c24ba37a4a8a823d675693d435e20abaa7aa5ca3",
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab"
  ],
  "37154dc860509848bf1f4bd903c35006c5daa022": [
   "37154dc860509848bf1f4bd903c35006c5daa022",
   "3db2b139fd48de816fe562ed89984ada53fdb705",
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466"
  ],
  "3db2b139fd48de816fe562ed89984ada53fdb705": [
   "3db2b139fd48de816fe562ed89984ada53fdb705",
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab"
  ],
  "e505fa2fcaae126221e29dcfa8f3c6fac09ba466": [
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
   "cb763d0054af395fec8d13a11e22cd51326c8b72"
  ]
 },
 "second_merge_walk_perPage4": [
  "ae00b2f1445228be4d12a256c91d769bfee3c18d",
  "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
  "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
  "f9c02888280252101aacbef7b5bcd88de629d9ee"
 ],
 "head_walk_perPage25": [
  "63976e47eedde881907d67dfd0462d11ae56ac12",
  "ae00b2f1445228be4d12a256c91d769bfee3c18d",
  "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b",
  "eb50bf883ece5b023bd446908b6a9c5d36a0099b",
  "f9c02888280252101aacbef7b5bcd88de629d9ee",
  "68b8ae70d6c58e763403b4d8d92794c842749619",
  "1cfcc3d5d91c638cac04b8a46b6616be12701fdd",
  "509a8d2214b842ae608165a6c575c6e17c8cff3b",
  "8bc077afac00079b935a4401628ce7aefc7909e2",
  "7b79638f415f5109fb674b6c5f0048c61207419d",
  "37154dc860509848bf1f4bd903c35006c5daa022",
  "c24ba37a4a8a823d675693d435e20abaa7aa5ca3",
  "3db2b139fd48de816fe562ed89984ada53fdb705",
  "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
  "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
  "cb763d0054af395fec8d13a11e22cd51326c8b72",
  "4d5a29f23f2466956b609df341857ce8b564d4d7",
  "247269827edbb2b7c5726a7c5366351bffeb3865",
  "ad7dc6f80328bc1ba30872d23eb41011537130f5",
  "7918a4fd256c234d3d9db2137c171ea49febd7cf",
  "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
  "1ed17999c20d35842cc38cd85062d491fb86aa65",
  "29cfd28defd9138d31491a000debd284696c5f5e",
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463"
 ],
 "bound_walk_perPage15": [
  "3db2b139fd48de816fe562ed89984ada53fdb705",
  "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
  "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
  "cb763d0054af395fec8d13a11e22cd51326c8b72",
  "4d5a29f23f2466956b609df341857ce8b564d4d7",
  "247269827edbb2b7c5726a7c5366351bffeb3865",
  "ad7dc6f80328bc1ba30872d23eb41011537130f5",
  "7918a4fd256c234d3d9db2137c171ea49febd7cf",
  "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
  "1ed17999c20d35842cc38cd85062d491fb86aa65",
  "29cfd28defd9138d31491a000debd284696c5f5e",
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
  "b923c724a374b73cad31a92642fe9d5047de9710",
  "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e"
 ],
 "probes": [
  {
   "file": "research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/README.md",
   "merge": "8bc077afac00079b935a4401628ce7aefc7909e2",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directory, or the file does not exist in the repository."
   },
   "at_second_parent": {
    "present": true,
    "len": 8008
   },
   "at_merge": {
    "present": true,
    "len": 8008
   },
   "sp_bytes_eq_mg": true
  },
  {
   "file": "research/experiments/n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "merge": "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directory, or the file does not exist in the repository."
   },
   "at_second_parent": {
    "present": true,
    "len": 5399
   },
   "at_merge": {
    "present": true,
    "len": 5399
   },
   "sp_bytes_eq_mg": true
  }
 ],
 "b53564a6_stats_anomaly": {
  "api_stats": {
   "additions": 6950,
   "deletions": 12,
   "total": 6962
  },
  "api_visible_per_file": {
   "additions": 6130,
   "deletions": 0,
   "files": 30
  },
  "stat_less_files": [
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_4a_points.txt"
  ],
  "measured_blobs": {
   "research/experiments/w37-odd-order-symmetry-20261206/README.md@eb50bf883ece5b023bd446908b6a9c5d36a0099b": {
    "sha_env": "ec2d2a7d078187fb30664146a084fd4c60ebcc9b",
    "bytes": 4232,
    "nl": 82,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/README.md@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "aec77a4c133ce1e523729e38679d3d0260a7e69b",
    "bytes": 6984,
    "nl": 131,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/calibrate_q3.py@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "31b0a1bda8704162e4551fe8f9bed3921bc4cbc3",
    "bytes": 3598,
    "nl": 109,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/decide_m3.py@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "b3ec90adb44939ddd7be368926d4b2e3bb73ccec",
    "bytes": 2333,
    "nl": 56,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/extend_census.py@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "3e8d40925929682f667e1eac60e219d8e8859782",
    "bytes": 3092,
    "nl": 69,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/calibrate_q3.json@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "7474bca670f264202b88c376a1a36b8542d843e2",
    "bytes": 358,
    "nl": 37,
    "trailing": false
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/decide_m3.json@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "8d937685015ba55f6c2b7a6144fb834507683bad",
    "bytes": 7913,
    "nl": 403,
    "trailing": false
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/extra_classes.json@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "d02e620d69c619c088678bfba09444fe8e90cb53",
    "bytes": 6832,
    "nl": 1045,
    "trailing": false
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_00_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "38e8dc974d29a7fd27141fc5b8a5dd6be68a7025",
    "bytes": 112008,
    "nl": 141,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_00_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "4c903ec86f4abedd3ad9078aa7225814e260e266",
    "bytes": 115208,
    "nl": 145,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_01_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "075d6658bd333e7810c9b2a2b6978b9149dd7a24",
    "bytes": 115208,
    "nl": 145,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p3_01_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "3604972a0b6557ddb519255a5f8356ea44b6c457",
    "bytes": 112008,
    "nl": 141,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p5_02_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "a112e6e1decbc8058556017e77a107aa7bd662b0",
    "bytes": 64007,
    "nl": 81,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p5_02_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "029f3a9db6bf4b3226041f125a2dcccec555a6ca",
    "bytes": 64007,
    "nl": 81,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_03_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "7e7a0ae5f09d15363be6114869bf8c5a65a64001",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_03_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "a998fe4eb9b76b966486d6e91e21174b8d5b7f6f",
    "bytes": 84808,
    "nl": 107,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_04_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "c0a0bbe9086ddb2a1d4313aa6cc55b2636fac68f",
    "bytes": 56007,
    "nl": 71,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_04_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "39be015c0b3c2238b5d86143f0b25ea501d85f15",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_05_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "08a9bb313cfb743e0f80d87d3a69d8caff86b287",
    "bytes": 46407,
    "nl": 59,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_p7_05_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "a5c2aa77333f30864e8f588668fa53159614fd8b",
    "bytes": 46407,
    "nl": 59,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211a_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "50c232f2db2d20a787046ed5fe892c273feed4c9",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211a_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "48e7a548ddefd91e65367f5537308c35c0c0f1f7",
    "bytes": 84808,
    "nl": 107,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211b_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "50c232f2db2d20a787046ed5fe892c273feed4c9",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_211b_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "48e7a548ddefd91e65367f5537308c35c0c0f1f7",
    "bytes": 84808,
    "nl": 107,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22a_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "b5d7937c971df9c0726d135df206c7b9d2e10637",
    "bytes": 46407,
    "nl": 59,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22a_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "dc80a9555521c7a2251573285ced9ddaedde4ce5",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22b_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "835d3b4b940f8d7352f7df69067688a5e5fcce58",
    "bytes": 56007,
    "nl": 71,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_22b_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "e94012e46ae7d6f78972809150f8b766b1c9486b",
    "bytes": 51207,
    "nl": 65,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_4a_lines.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "673abd3eb6a098f20ad6e7b2eb18c74d03627c33",
    "bytes": 46407,
    "nl": 59,
    "trailing": true
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/classes.json@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "805113a539e2df365600c9459a42038e7d1cbb4e",
    "bytes": 20893,
    "nl": 2535,
    "trailing": false
   },
   "research/experiments/w37-odd-order-symmetry-20261206/output/orbinc_q7_4a_points.txt@b53564a6bb7f4f4c3dbca184a3d956dda36fff3b": {
    "sha_env": "42c8ea15b6534635fa920b8fab2f45aaf8dbacf7",
    "bytes": 46407,
    "nl": 59,
    "trailing": true
   }
  },
  "true_diffstat": {
   "additions": 6189,
   "deletions": 0
  },
  "stats_minus_true": {
   "additions": 761,
   "deletions": 12
  }
 },
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/README.md",
   "api_blob_sha1": "1dcda96be049dbac46045bec75eb572f920c6579",
   "local_git_blob_sha1": "1dcda96be049dbac46045bec75eb572f920c6579",
   "first_text": "# n11 150th host kit 1 (audit-only): second-host verificatio"
  },
  {
   "path": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/MANIFEST-sha256",
   "api_blob_sha1": "3ba9712d06039734129202a247bcce6e0405459a",
   "local_git_blob_sha1": "3ba9712d06039734129202a247bcce6e0405459a",
   "first_text": "daa5de611ff71365a9f6cfcacbfd1a871d4832734863683c041349eff7b8"
  },
  {
   "path": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/scripts/verify-148th-kit6-second-host-one-hundred-fiftieth-host.py",
   "api_blob_sha1": "f4d51740ecc32a1f753373011bf8abc3d7523f89",
   "local_git_blob_sha1": "f4d51740ecc32a1f753373011bf8abc3d7523f89",
   "first_text": "\"\"\"Offline second-host verification of the n11 148th host ki"
  },
  {
   "path": "research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host/output/second-host-verification.txt",
   "api_blob_sha1": "c080bca6700f3542fa88458b381476d7ad0fef50",
   "local_git_blob_sha1": "c080bca6700f3542fa88458b381476d7ad0fef50",
   "first_text": "n11 150th host kit 1: second-host verification of the 148th"
  },
  {
   "path": "research/log/2026-12-06-n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host.md",
   "api_blob_sha1": "f9c62c877dfd6968758ff34e48cfc29ef8119e2c",
   "local_git_blob_sha1": "f9c62c877dfd6968758ff34e48cfc29ef8119e2c",
   "first_text": "# n11 session log: 150th host kit 1 - second-host verificat"
  }
 ],
 "kit10_dataset_sha256_at_head": "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26",
 "main_head_at_collection": "63976e47eedde881907d67dfd0462d11ae56ac12"
}
""")

KIT10_HEAD_RECORD = json.loads(r"""
{
 "sha": "3db2b139fd48de816fe562ed89984ada53fdb705",
 "msg_head": "n11 149th host kit 9: structural closeout chain audit of the window (1ed17999, 24726982] - 5 commits, 1 merge, third bound-bypass window (chain exit b923c724, deep 3-commit second side), two series firsts: net-line merge signature (create-then-modify pair in the second side) and non-prefix window (29cfd28d dated before the bound, window_member_below_bound); audit-only, 33 gates ALL PASS, 13/13 negative controls detected, 3 runs byte-identical; standard 11x11 empty board UNKNOWN",
 "author_date": "2026-12-06T08:47:21Z",
 "committer_date": "2026-12-06T08:47:21Z",
 "stats": {
  "additions": 1987,
  "deletions": 0
 },
 "files": [
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "status": "added",
   "additions": 3,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/README.md",
   "status": "added",
   "additions": 140,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "status": "added",
   "additions": 55,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/window-audit-data-149-kit9.json",
   "status": "added",
   "additions": 552,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py",
   "status": "added",
   "additions": 1137,
   "deletions": 0
  },
  {
   "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host.md",
   "status": "added",
   "additions": 100,
   "deletions": 0
  }
 ]
}
""")

KIT10_DATASET_SHA256 = "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26"

HEX40 = re.compile(r"^[0-9a-f]{40}$")

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    line = f"[{name}] {tag}"
    if detail:
        line += f"  {detail}"
    print(line)
    if not ok:
        failures.append(name)


def all_records(data):
    return (data["commit_records"]
            + [data["bound_commit_record"]]
            + data["merge_second_side_records"])


def recs_by_sha(data):
    return {c["sha"]: c for c in all_records(data)}


def per_commit_sums_ok(data):
    """Per-file sums equal the recorded stats for every record except
    b53564a6, whose API per-file data is incomplete (phenomenon (b),
    gated separately in anomaly_ok)."""
    for c in all_records(data):
        if c["sha"].startswith("b53564a6"):
            continue
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        if a != c["stats"]["additions"] or d != c["stats"]["deletions"]:
            return False
    return True


def stats_aggregates(data):
    pi = adds = dels = 0
    for c in data["commit_records"]:
        pi += len(c["files"])
        adds += c["stats"]["additions"]
        dels += c["stats"]["deletions"]
    return pi, adds, dels


def anomaly_ok(data):
    """Phenomenon (b) gate: re-derive the b53564a6 measurement from
    the embedded per-file data and the 31-blob measured_blobs table."""
    a = data["b53564a6_stats_anomaly"]
    by = recs_by_sha(data)
    rec = [c for c in all_records(data) if c["sha"].startswith("b53564a6")][0]
    # exactly one stat-less file, matching the recorded list
    statless = [f["filename"] for f in rec["files"]
                if f["additions"] is None]
    if statless != a["stat_less_files"]:
        return False
    # visible per-file sums equal the recorded constants
    va = sum(f["additions"] for f in rec["files"]
             if f["additions"] is not None)
    vd = sum(f["deletions"] for f in rec["files"])
    if (va != a["api_visible_per_file"]["additions"]
            or vd != a["api_visible_per_file"]["deletions"]
            or len(rec["files"]) != a["api_visible_per_file"]["files"]):
        return False
    # the record's stats equal the recorded api_stats, internally
    # consistent
    if (rec["stats"]["additions"] != a["api_stats"]["additions"]
            or rec["stats"]["deletions"] != a["api_stats"]["deletions"]):
        return False
    if (a["api_stats"]["total"]
            != a["api_stats"]["additions"] + a["api_stats"]["deletions"]):
        return False
    # 31 measured blobs, hex40 pins
    mb = a["measured_blobs"]
    if len(mb) != 31:
        return False
    for m in mb.values():
        if not HEX40.match(m["sha_env"]):
            return False
    b = rec["sha"]
    e = [c["sha"] for c in all_records(data)
         if c["sha"].startswith("eb50bf88")][0]
    readme = "research/experiments/w37-odd-order-symmetry-20261206/README.md"
    # every commit file measured at b53564a6, plus the parent README
    for f in rec["files"]:
        if f["filename"] + "@" + b not in mb:
            return False
    if readme + "@" + e not in mb:
        return False
    # README delta equals the API per-file addition (single hunk,
    # pure addition)
    old_nl = mb[readme + "@" + e]["nl"]
    new_nl = mb[readme + "@" + b]["nl"]
    api_readme_add = [f["additions"] for f in rec["files"]
                      if f["filename"] == readme][0]
    if new_nl - old_nl != api_readme_add:
        return False
    # true additions: README delta + measured lines of the 29 added
    # files; every visible per-file addition equals the measured line
    # count; the stat-less file measures 59 lines
    true_adds = new_nl - old_nl
    statless_lines = None
    for f in rec["files"]:
        if f["filename"] == readme:
            continue
        m = mb[f["filename"] + "@" + b]
        lines = m["nl"] if m["trailing"] else m["nl"] + 1
        if f["additions"] is not None:
            if f["additions"] != lines:
                return False
        else:
            statless_lines = lines
        true_adds += lines
    if statless_lines != 59:
        return False
    if true_adds != a["true_diffstat"]["additions"]:
        return False
    if a["true_diffstat"]["deletions"] != 0:
        return False
    # the inflation is exactly stats minus true
    if (a["stats_minus_true"]["additions"]
            != a["api_stats"]["additions"] - true_adds):
        return False
    if (a["stats_minus_true"]["deletions"]
            != a["api_stats"]["deletions"]):
        return False
    return True


def chain_dates_ok(data):
    by = recs_by_sha(data)
    dates = [by[s]["committer_date"] for s in data["chain_head_first"]]
    return all(dates[i] > dates[i + 1] for i in range(len(dates) - 1))


def authors_ok(data):
    return all(c["author_date"] == c["committer_date"]
               for c in all_records(data))


def dates_distinct(data):
    ds = [c["committer_date"] for c in all_records(data)]
    return len(set(ds)) == len(ds)


def adjacency_ok(data):
    w = data["walks_perPage3"]
    merge_shas = {m["merge"] for m in data["merges"]}
    chain = data["chain_head_first"]
    for i, s in enumerate(chain):
        if s in merge_shas:
            continue
        nxt = chain[i + 1] if i + 1 < len(chain) else data["chain_exit"]
        if w[s][1] != nxt:
            return False
    # the bypass: the chain exit is NOT the bound, but IS the bound's
    # parent (new variant of the series)
    if data["chain_exit"] == data["bound"]:
        return False
    if w[data["bound"]][1] != data["chain_exit"]:
        return False
    arms = data["side_arms"]
    if len(arms) != 5:
        return False
    # arm 1: the 149th host kits 11-14 chain into the common ancestor
    # 8bc077af of merge ae00b2f1
    m2 = [x for x in data["merges"]
          if x["merge"].startswith("ae00b2f1")][0]
    for i, s in enumerate(arms[:4]):
        nxt = arms[i + 1] if i + 1 < 4 else m2["common_ancestor"]
        if w[s][1] != nxt:
            return False
    # arm 2: 37154dc8 chains into the bound
    if w[arms[4]][1] != data["bound"]:
        return False
    return True


def merge_walks_ok(data):
    w = data["walks_perPage3"]
    by = recs_by_sha(data)
    for m in data["merges"]:
        ent = w[m["merge"]]
        if ent[0] != m["merge"]:
            return False
        if m["merge"].startswith("8bc077af"):
            # both parents at walk positions 1-2
            if {ent[1], ent[2]} != {m["first_parent"],
                                    m["second_parent"]}:
                return False
        else:
            # ae00b2f1: first parent at position 1; the second parent
            # is NOT in the perPage=3 walk; it sits at position 3 of
            # the perPage=4 walk, explained by date order
            if ent[1] != m["first_parent"]:
                return False
            if m["second_parent"] in ent[:3]:
                return False
            w4 = data["second_merge_walk_perPage4"]
            if w4[0] != m["merge"] or w4[3] != m["second_parent"]:
                return False
            if w4[1] != m["first_parent"]:
                return False
            # the intervening entry is dated strictly between the two
            if (by[m["second_parent"]]["committer_date"]
                    >= by[w4[2]]["committer_date"]):
                return False
    return True


def merge_signature_ok(data, m8):
    """Net-line formulation (kit 9 phenomenon (a)): every file in the
    merge diff is created within the side (first touch status
    \"added\") and absent at the first parent, so merge additions ==
    side additions - side deletions (final line count) and merge
    deletions == 0."""
    by = recs_by_sha(data)
    m = [x for x in data["merges"] if x["merge"].startswith(m8)][0]
    net = {}
    first_touch = {}
    for sc in m["side_commits"]:
        for f in by[sc]["files"]:
            e = net.setdefault(f["filename"],
                               {"additions": 0, "deletions": 0})
            e["additions"] += (f["additions"] if f["additions"]
                               is not None else 0)
            e["deletions"] += f["deletions"]
            first_touch.setdefault(f["filename"], f["status"])
    mf = {f["filename"]: f for f in by[m["merge"]]["files"]}
    if set(mf) != set(net):
        return False
    for k in net:
        if first_touch[k] != "added":
            return False
        if mf[k]["additions"] != net[k]["additions"] - net[k]["deletions"]:
            return False
        if mf[k]["deletions"] != 0:
            return False
    # every second-side commit links into the side or to the ancestor
    for sc in m["side_commits"]:
        w = data["walks_perPage3"][sc]
        if w[1] != m["common_ancestor"] and w[1] not in m["side_commits"]:
            return False
    # both merges' second parents are window side arms
    if m["second_parent"] not in data["side_arms"]:
        return False
    # the 8bc077af second side contains the bound itself
    if m["merge"].startswith("8bc077af"):
        if data["bound"] not in m["side_commits"]:
            return False
    return True


def probes_ok(data):
    by = recs_by_sha(data)
    for p in data["probes"]:
        m = [x for x in data["merges"] if x["merge"] == p["merge"]][0]
        if p["at_first_parent"].get("present"):
            return False
        if not p["at_second_parent"].get("present"):
            return False
        if not p["at_merge"].get("present"):
            return False
        if p["at_second_parent"].get("len") != p["at_merge"].get("len"):
            return False
        if not p.get("sp_bytes_eq_mg"):
            return False
        side_files = set()
        for sc in m["side_commits"]:
            side_files |= {f["filename"] for f in by[sc]["files"]}
        if p["file"] not in side_files:
            return False
    return len(data["probes"]) == 2


def ancestry_ok(data):
    """Prefix shape: all 12 window members dated after the bound, so
    hw[0:12] == the window (as a set; date-ordered) and hw[12] == the
    bound."""
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    winset = {c["sha"] for c in data["commit_records"]}
    if len(winset) != 12:
        return False
    if set(hw[0:12]) != winset:
        return False
    if hw[12] != data["bound"]:
        return False
    if hw[13:25] != bw[1:13]:
        return False
    # the prefix is date-ordered (strictly decreasing committer dates)
    by = recs_by_sha(data)
    dates = [by[s]["committer_date"] for s in hw[0:13]]
    if not all(dates[i] > dates[i + 1] for i in range(len(dates) - 1)):
        return False
    return True


def expdir(p):
    parts = p.split("/")
    if (len(parts) >= 3 and parts[0] == "research"
            and parts[1] == "experiments"):
        return parts[2]
    return None


def separation_ok(data):
    kit_ns = {
        "63976e47": "n11-148th-kit6-second-host-verification"
                    "-one-hundred-fiftieth-host",
        "37154dc8": "n11-closeout-window-structural-audit-9"
                    "-one-hundred-forty-ninth-host",
        "f9c02888": "n11-148th-kit10-second-host-verification"
                    "-one-hundred-forty-ninth-host",
        "68b8ae70": "n11-148th-kit9-second-host-verification"
                    "-one-hundred-forty-ninth-host",
        "1cfcc3d5": "n11-148th-kit8-second-host-verification"
                    "-one-hundred-forty-ninth-host",
        "509a8d22": "n11-148th-kit7-second-host-verification"
                    "-one-hundred-forty-ninth-host",
    }
    by = recs_by_sha(data)
    for c in all_records(data):
        paths = [f["filename"] for f in c["files"]]
        if not all(p.startswith("research/") for p in paths):
            return False
        s8 = c["sha"][:8]
        if s8 in kit_ns:
            ns = kit_ns[s8]
            for p in paths:
                if not (ns in p or p.startswith("research/log/")):
                    return False
        elif s8 in ("7b79638f", "c24ba37a"):
            for p in paths:
                if not p.startswith("research/knowledge/items/"):
                    return False
        elif s8 in ("eb50bf88", "b53564a6"):
            for p in paths:
                if not p.startswith(
                        "research/experiments/"
                        "w37-odd-order-symmetry-20261206/"):
                    return False
    # each merge's experiment dirs are exactly its second side's
    for m in data["merges"]:
        side_dirs = set()
        for sc in m["side_commits"]:
            for f in by[sc]["files"]:
                d = expdir(f["filename"])
                if d:
                    side_dirs.add(d)
        mdirs = ({expdir(p) for p in
                  (f["filename"] for f in by[m["merge"]]["files"])}
                 - {None})
        if mdirs != side_dirs:
            return False
    return True


def pins_ok(data):
    for p in data["blob_pins_at_head"]:
        if not HEX40.match(p["api_blob_sha1"]):
            return False
        if p["api_blob_sha1"] != p["local_git_blob_sha1"]:
            return False
    return len(data["blob_pins_at_head"]) == 5


def continuity_ok(data):
    return (data["bound_commit_record"] == KIT10_HEAD_RECORD
            and data["kit10_dataset_sha256_at_head"] == KIT10_DATASET_SHA256)


def main():
    print("n11 150th host kit 2: structural closeout chain audit of")
    print("the window (3db2b139, 63976e47] - 12 commits (7 chain + 5")
    print("side arms), 2 merges (both series firsts), fifth")
    print("bound-bypass window of the series with a new variant: the")
    print("chain exit e505fa2f IS the bound's parent. New walk")
    print("phenomenon: ae00b2f1's second parent sits at walk position")
    print("3 (date-ordered), gated via second_merge_walk_perPage4. New")
    print("stats phenomenon (b): b53564a6's API stats (+6950/-12) are")
    print("irreproducible from the API per-file data (+6130/-0, one")
    print("stat-less file); a 31-blob measurement gives the true")
    print("diffstat +6189/-0, so the API stats are inflated by")
    print("+761/-12, re-derived and gated from measured_blobs.")
    print("audit-only; no game-theoretic measurement; standard 11x11")
    print("empty board UNKNOWN; all rows adoption-pending; verdict not")
    print("consumed; nodes/wall_s are df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/closeout-window-structural-audit-10"
               "-one-hundred-fiftieth-host.py",
               "output/window-audit-data-150-kit2.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-150-kit2.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commit_records"]]
    chain_set = set(s[:8] for s in DATA["chain_head_first"])
    side_set = set(s[:8] for s in DATA["side_arms"])
    check("1.1 window has 12 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 12,
          str(len(shas)))
    check("1.2 chain (7) + side arms (5) partition the window",
          len(chain_set) == 7 and len(side_set) == 5
          and chain_set.isdisjoint(side_set)
          and chain_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound/chain-exit recorded; exit != bound and "
          "exit == the bound's parent (new bypass variant)",
          DATA["head"] == shas[0]
          and DATA["bound"]
          == "3db2b139fd48de816fe562ed89984ada53fdb705"
          and DATA["chain_exit"]
          == "e505fa2fcaae126221e29dcfa8f3c6fac09ba466"
          and DATA["chain_exit"] != DATA["bound"])
    check("1.4 continuity: bound record == kit 10 head record; kit 10",
          continuity_ok(DATA))

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (12/13 records; "
          "b53564a6 deferred to 2.3)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = stats_aggregates(DATA)
    check("2.2 window aggregates re-derived from stats (12 records; "
          "API-stats-based, see 2.3)",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")
    check("2.3 b53564a6 stats anomaly: visible sums +6130/-0, one "
          "stat-less file, 31-blob measurement, true +6189/-0, "
          "inflation +761/-12",
          anomaly_ok(DATA))

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward exit",
          chain_dates_ok(DATA))
    check("3.2 author == committer (13/13)", authors_ok(DATA))
    check("3.3 all 13 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links + exit link + both side-arm chains + bound "
          "parent link == chain exit (new variant)",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 merge 8bc077af: both parents in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge ae00b2f1: first parent at walk(M,3) position 1, "
          "second parent at walk(M,4) position 3 (date-ordered, "
          "gated)",
          merge_walks_ok(DATA))
    check("5.3 merge 8bc077af diff == net-line signature of the "
          "2-commit second side (3db2b139+37154dc8)",
          merge_signature_ok(DATA, "8bc077af"))
    check("5.4 merge ae00b2f1 diff == net-line signature of the "
          "4-commit second side (509a8d22+1cfcc3d5+68b8ae70+f9c02888)",
          merge_signature_ok(DATA, "ae00b2f1"))
    check("5.5 content probes consistent with first-parent "
          "conclusions",
          probes_ok(DATA), f"{len(DATA['probes'])} probes")

    # [6] ancestry (prefix shape)
    check("6.1 hw[0:12] == window (date-ordered set), hw[12] == "
          "bound, continuation hw[13:25] == bw[1:13], deepest "
          "5ec13ec2",
          ancestry_ok(DATA), DATA["head_walk_perPage25"][24][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; publishing commits "
          "confined to own namespace + log; math commits one "
          "experiment dir; K1733 commits knowledge items only; each "
          "merge's dirs == its side's dirs",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (5/5)",
          pins_ok(DATA), str(len(DATA["blob_pins_at_head"])))

    # [9] negative controls
    t = copy.deepcopy(DATA)
    t["commit_records"][0]["files"][0]["additions"] += 1
    check("9.N1 tampered per-file addition detected",
          not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commit_records"][0]["files"][0]
    pi2, _, _ = stats_aggregates(t)
    check("9.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][0]["committer_date"] = "2026-12-06T10:00:00Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][
        "c24ba37a4a8a823d675693d435e20abaa7aa5ca3"][1] = "0" * 40
    check("9.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][8]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff (net-line, 8bc077af) detected",
          not merge_signature_ok(t, "8bc077af"))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][13] = "1" * 40
    check("9.N6 tampered ancestry continuation position detected",
          not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    t["blob_pins_at_head"][0]["local_git_blob_sha1"] = "2" * 40
    check("9.N7 wrong blob pin detected", not pins_ok(t))

    t = copy.deepcopy(DATA)
    t["window"]["adds_sum"] += 1
    _, adds2, _ = stats_aggregates(t)
    check("9.N8 tampered window aggregate detected",
          adds2 != t["window"]["adds_sum"])

    t = copy.deepcopy(DATA)
    t["chain_exit"] = t["bound"]
    check("9.N9 chain exit rewritten to the bound (bypass erased) "
          "detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][7]["files"][0]["additions"] += 1
    check("9.N10 tampered second-side record breaks the net-line "
          "merge signature (ae00b2f1)",
          not merge_signature_ok(t, "ae00b2f1"))

    t = copy.deepcopy(DATA)
    t["merges"].append({"merge": DATA["head"], "first_parent": "a" * 40,
                        "second_parent": "b" * 40,
                        "common_ancestor": "c" * 40, "side_commits": []})
    check("9.N11 fake merge injection detected", not merge_walks_ok(t))

    t = copy.deepcopy(DATA)
    t["bound_commit_record"]["msg_head"] += "x"
    check("9.N12 broken kit 10 continuity pin detected",
          not continuity_ok(t))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][4] = "3" * 40
    check("9.N13 tampered side-arm position (hw offset 4) detected",
          not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    key = ("research/experiments/w37-odd-order-symmetry-20261206/"
           "output/orbinc_p3_00_lines.txt@b53564a6"
           "bb7f4f4c3dbca184a3d956dda36fff3b")
    t["b53564a6_stats_anomaly"]["measured_blobs"][key]["nl"] += 1
    check("9.N14 tampered measured blob line count detected",
          not anomaly_ok(t))

    t = copy.deepcopy(DATA)
    rec = [c for c in t["commit_records"]
           if c["sha"].startswith("b53564a6")][0]
    for f in rec["files"]:
        if f["additions"] is None:
            f["additions"] = 59
    check("9.N15 stat-less file given fake stats detected",
          not anomaly_ok(t))

    t = copy.deepcopy(DATA)
    t["second_merge_walk_perPage4"][3] = "4" * 40
    check("9.N16 tampered second-parent walk position detected",
          not merge_walks_ok(t))

    t = copy.deepcopy(DATA)
    t["b53564a6_stats_anomaly"]["stats_minus_true"]["additions"] += 1
    check("9.N17 tampered stats inflation constant detected",
          not anomaly_ok(t))

    print()
    if failures:
        print(f"summary: FAILURES: {len(failures)} ({', '.join(failures)})")
        raise SystemExit(1)
    print("summary: ALL GATES PASS")
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    print("closure classes remain UNKNOWN at every point of this kit. This")
    print("kit is a structural audit of the repository closeout chain")
    print("only; it performs no game-theoretic measurement and makes no")
    print("claim about any verdict.")


if __name__ == "__main__":
    main()
