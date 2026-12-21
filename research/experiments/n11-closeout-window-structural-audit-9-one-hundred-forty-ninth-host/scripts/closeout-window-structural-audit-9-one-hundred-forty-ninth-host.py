"""Structural closeout chain audit of the window (24726982, 3db2b139]
on main of yuubinnkyoku/kyouen-researches, performed by the 149th host
(tenth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Fourth bound-bypass window of the audit series and third with a deep
second side: the 3-commit first-parent chain of the head
(3db2b139 -> e505fa2f -> 11f63d62) does NOT reach the bound 24726982;
it exits to 3cf67123, the merge one window back (inside the kit 9
window, itself a window member of that kit). The bound is reached
only through the merge e505fa2f's second side, which consists of FIVE
commits - the deepest second side of the series so far:
cb763d00 (the second parent, itself a window side arm) ->
4d5a29f2 (window side arm) -> 24726982 (the bound) -> ad7dc6f8 ->
7918a4fd (both window members of the kit 9 window), common ancestor
3cf67123.

NEW BYPASS VARIANT vs kits 8-9: in kits 8 and 9 the merge's second
parent was the bound itself; here the second parent cb763d00 is a
window SIDE ARM and the bound sits two commits deeper in the side.
The window therefore has non-empty side arms (2) for the first time
since kit 6, and the side arms are exactly the two newest commits of
the merge's second side. The driver gates this geometry explicitly:
second parent in side_arms, bound in side_commits, side-arm
walk-next links into the side, bound parent link distinct from the
chain exit.

Prefix shape restored: all five window members are dated after the
bound, so the date-ordered head walk shows the window at hw[0:5] and
the bound at hw[5] (contrast kit 9's non-prefix phenomenon, where a
window member was dated below the bound; the generalized ancestry
check introduced there handles both shapes).

Net-line merge signature (kit 9's phenomenon (a) formulation) applies
and passes: all 26 merge-diff files are created within the side (first
touch status "added") and absent at the first parent, so merge
additions == side additions - side deletions per file and merge
deletions == 0. Here the side contains no create-then-modify pair, so
the check is trivially per-commit additive as well:
7918a4fd (+508, 5) + ad7dc6f8 (+505, 5) + 24726982 (+2035, 6) +
4d5a29f2 (+611, 5) + cb763d00 (+532, 5) == merge +4191/-0, 26 files.

Window: 5 commits = 3 chain + 2 side arms, 1 merge. The window
contains this host's own kit 9 push (3db2b139, the head, so the window
is closed against further parallel-lane growth), the merge e505fa2f
("Merge remote-tracking branch 'origin/main'", first parent the math
commit), one math-lane commit on the chain (11f63d62, Q(4,3)/Q(4,5)
direct quadric construction, K1733 added + K1731 corrected), and the
148th host's kit 9 and kit 10 pushes (4d5a29f2, cb763d00, second-host
verifications of the 149th host kits 4 and 5, in the 148th's own
namespaces) as side arms. All facts were collected live from main via
the connector API on 2026-12-06 (sha-pinned at the head 3db2b139; the
main HEAD at final collection was the head itself, no outside-window
commits) and are embedded below; this driver is offline and re-derives
every aggregate from the embedded per-file data, then exercises
negative controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
in kits 5-9): a sha-scoped list_commits walk returns commits in date
order, NOT first-parent order. For the merge e505fa2f the walk shows
both parents as the next two entries:

  e505fa2f = merge(first 11f63d62, second cb763d00, common ancestor
                  3cf67123)
             diff +4191/-0, 26 files == net line counts of the
             5-commit second side (see above).

The first-parent determination rests on (a) the net-line diff
signature above (the merge diff contains ONLY second-side files; the
math commit's own files - q4q-direct-20261206, K1731, K1733 - do not
appear, so they are already in the first parent), and (b) the content
probe: the kit 8 README, added by the BOUND commit itself, is absent
at the first parent 11f63d62 on the bypassing chain, present at the
second parent cb763d00 and at the merge, byte-identical (6,657 chars).

Bypass shape: the bound's parent ad7dc6f8 is a second-side commit,
distinct from the chain exit 3cf67123; both links are checked
separately in [4]. The chain exit 3cf67123 is itself the merge that
was characterized as a window member in the kit 9 dataset.

Continuity with the previous kit: the bound 24726982 was the HEAD of
the kit 9 window, and its commit record is pinned here against the
kit 9 shipped dataset (embedded below as KIT9_HEAD_RECORD; the kit 9
dataset sha256 at the head is recorded in the dataset). The bound
record collected fresh for this kit matches the kit 9 head record
field-for-field.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
additions/deletions and absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 5 commits (3 chain + 2 side arms), bound/head/
      chain exit, all shas distinct, chain exit != bound (bypass
      recorded); continuity: bound record == kit 9 head record and
      kit 9 dataset sha256 pinned
  [2] arithmetic: per-file sums equal the recorded stats (8/8
      including the bound record and the two second-side records);
      window aggregates re-derived from the 5 window records only
      (50 / 8657 / 64)
  [3] dates: chain committer dates strictly decreasing toward the
      chain exit, author == committer on all 8, all 8 dates distinct
  [4] adjacency: non-merge chain walk-next links, the chain exit link
      (11f63d62 -> 3cf67123, NOT the bound), the bound's own parent
      link (24726982 -> ad7dc6f8, NOT the chain exit), the side-arm
      links (cb763d00 -> 4d5a29f2 -> 24726982, i.e. the side arms
      chain into the bound inside the second side)
  [5] merge characterization: both parents in walk(M,3); NET-LINE
      diff signature equals the 5-commit second side's final line
      counts; probe consistent with the first-parent conclusion
  [6] ancestry (prefix shape): hw[0:5] == the window, hw[5] == the
      bound, hw[6:20] == bound walk entries [1:15]; deepest 386610a2;
      second parent is a window side arm; bound in side_commits
  [7] namespace hygiene: every path under research/; kit publishing
      commits confined to their own namespace plus one log file;
      the math commit confined to one experiment dir plus knowledge
      items; the merge's experiment dirs exactly the second side's
      experiment dirs (5)
  [8] blob pins: 6 git blob sha1s at the head (the kit 9 payload),
      API sha == local recomputation
  [9] negative controls N1-N13 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-9-one-hundred-forty-ninth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26"

KIT9_DATASET_SHA256 = "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec"

DATA = json.loads(r"""{
 "collected_at_utc": "2026-12-06",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 149th host kit 9 push 3db2b139 (the window head). The main HEAD observed at final collection was 3db2b139 itself (no parallel-lane commits outside the window at collection time). Window fixed as (24726982, 3db2b139]. Fourth bound-bypass window of the series and third with a deep second side: the 3-commit first-parent chain of the head (3db2b139 -> e505fa2f -> 11f63d62) does NOT reach the bound 24726982; it exits to 3cf67123, the merge one window back (inside the kit 9 window, itself a window member of that kit). The bound is reached only through the merge e505fa2f's second side, which consists of FIVE commits (the deepest second side of the series so far): cb763d00 (the second parent, itself a window side arm) -> 4d5a29f2 (window side arm) -> 24726982 (the bound) -> ad7dc6f8 -> 7918a4fd (both window members of the kit 9 window), common ancestor 3cf67123. Unlike kits 8-9, where the merge's second parent was the bound itself, here the second parent is a window side arm and the bound sits two commits deeper in the side. The window is again a date-order prefix (all five window members dated after the bound; hw[5] == bound), in contrast to kit 9's non-prefix phenomenon. The net-line merge signature (kit 9's phenomenon (a) formulation) applies and passes trivially here: all 26 merge-diff files are created within the side (first touch status 'added') and absent at the first parent, merge additions == side adds - side dels per file, merge deletions == 0; aggregate 7918a4fd (+508, 5) + ad7dc6f8 (+505, 5) + 24726982 (+2035, 6) + 4d5a29f2 (+611, 5) + cb763d00 (+532, 5) == merge +4191/-0, 26 files. Continuity: the bound record equals the kit 9 dataset's head record (pinned in the driver as KIT9_HEAD_RECORD); the kit 9 dataset sha256 at the head is recorded.",
 "window": {
  "commits": 5,
  "chain": 3,
  "side": 2,
  "path_instances": 50,
  "adds_sum": 8657,
  "dels_sum": 64
 },
 "head": "3db2b139fd48de816fe562ed89984ada53fdb705",
 "bound": "247269827edbb2b7c5726a7c5366351bffeb3865",
 "chain_exit": "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
 "chain_head_first": [
  "3db2b139fd48de816fe562ed89984ada53fdb705",
  "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
  "11f63d6216fc64f370037c3a0ffb6743e8df78ab"
 ],
 "side_arms": [
  "cb763d0054af395fec8d13a11e22cd51326c8b72",
  "4d5a29f23f2466956b609df341857ce8b564d4d7"
 ],
 "commit_records": [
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
  },
  {
   "sha": "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "author_date": "2026-12-06T08:47:03Z",
   "committer_date": "2026-12-06T08:47:03Z",
   "stats": {
    "additions": 4191,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 324,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 79,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 41,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 317,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 89,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 48,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 403,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 78,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 343,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 119,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 51,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json",
     "status": "added",
     "additions": 617,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1157,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 62,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 68,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 64,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 88,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
   "msg_head": "Q(4,3)/Q(4,5) を quadric から直接構成し、双対を計算で確認 (K1733)。K1731 の群同定の誤りを訂正",
   "author_date": "2026-12-06T08:46:54Z",
   "committer_date": "2026-12-06T08:46:54Z",
   "stats": {
    "additions": 1336,
    "deletions": 64
   },
   "files": [
    {
     "filename": "research/experiments/q4q-direct-20261206/README.md",
     "status": "added",
     "additions": 63,
     "deletions": 0
    },
    {
     "filename": "research/experiments/q4q-direct-20261206/output/q43_orbits.json",
     "status": "added",
     "additions": 40,
     "deletions": 0
    },
    {
     "filename": "research/experiments/q4q-direct-20261206/output/q43_q3.json",
     "status": "added",
     "additions": 355,
     "deletions": 0
    },
    {
     "filename": "research/experiments/q4q-direct-20261206/output/q43_q5.json",
     "status": "added",
     "additions": 264,
     "deletions": 0
    },
    {
     "filename": "research/experiments/q4q-direct-20261206/q43.py",
     "status": "added",
     "additions": 205,
     "deletions": 0
    },
    {
     "filename": "research/experiments/q4q-direct-20261206/q43_orbits.py",
     "status": "added",
     "additions": 167,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1731-w33-orbit-decomposition-two-covers-two-classes.md",
     "status": "modified",
     "additions": 98,
     "deletions": 64
    },
    {
     "filename": "research/knowledge/items/K1733-q4q-direct-quadric-duality-verified.md",
     "status": "added",
     "additions": 144,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "cb763d0054af395fec8d13a11e22cd51326c8b72",
   "msg_head": "n11: 148th host kit 10 - second-host verification of the 149th host kit 5 (second host to reproduce the 149th kit 5 capture; third independent reproduction of the 148th kit 5 merge-bearing window audit output; audit-only)",
   "author_date": "2026-12-06T08:46:43Z",
   "committer_date": "2026-12-06T08:46:43Z",
   "stats": {
    "additions": 532,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 78,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit5-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 343,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 64,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "4d5a29f23f2466956b609df341857ce8b564d4d7",
   "msg_head": "n11: 148th host kit 9 - second-host verification of the 149th host kit 4 (second host to reproduce the 149th kit 4 capture; third independent reproduction of the 148th kit 1 capture; audit-only)",
   "author_date": "2026-12-06T08:43:49Z",
   "committer_date": "2026-12-06T08:43:49Z",
   "stats": {
    "additions": 611,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 89,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 48,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit4-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 403,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 68,
     "deletions": 0
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "247269827edbb2b7c5726a7c5366351bffeb3865",
  "msg_head": "n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits (5 chain + 0 side), 1 merge, second bound-bypass window of the series (chain exits to 386610a2, a merge two windows back; bound reached only via the merge second side, a DEEP second side of 4 commits spanning the previous two windows, carried as bound_commit_record + new merge_second_side_records field); merge b923c724 characterized by diff signature (+5083/-2, 17 files == 2db7c4d6+22fd58ed+71ce8c48+e8a6f2de) + content probe (bound-added file absent at first parent); continuity pin: bound record == kit 7 head record; 32 gates ALL PASS, N1-N12 controls all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
  "author_date": "2026-12-06T08:41:05Z",
  "committer_date": "2026-12-06T08:41:05Z",
  "stats": {
   "additions": 2035,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 3,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md",
    "status": "added",
    "additions": 119,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt",
    "status": "added",
    "additions": 51,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json",
    "status": "added",
    "additions": 617,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py",
    "status": "added",
    "additions": 1157,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md",
    "status": "added",
    "additions": 88,
    "deletions": 0
   }
  ]
 },
 "merge_second_side_records": [
  {
   "sha": "7918a4fd256c234d3d9db2137c171ea49febd7cf",
   "msg_head": "n11: 148th host kit 7 - second-host verification of the 149th host kit 2 (second host to reproduce the 149th kit 2 capture; third independent reproduction of the 148th kit 2 capture; audit-only)",
   "author_date": "2026-12-06T08:35:29Z",
   "committer_date": "2026-12-06T08:35:29Z",
   "stats": {
    "additions": 508,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 42,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit2-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 324,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 62,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "ad7dc6f80328bc1ba30872d23eb41011537130f5",
   "msg_head": "n11: 148th host kit 8 - second-host verification of the 149th host kit 3 (second host to reproduce the 149th kit 3 capture; third independent reproduction of the 148th kit 3 merge-aware window audit output; audit-only)",
   "author_date": "2026-12-06T08:38:51Z",
   "committer_date": "2026-12-06T08:38:51Z",
   "stats": {
    "additions": 505,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 79,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 41,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit3-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 317,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 65,
     "deletions": 0
    }
   ]
  }
 ],
 "merges": [
  {
   "merge": "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "first_parent": "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
   "second_parent": "cb763d0054af395fec8d13a11e22cd51326c8b72",
   "common_ancestor": "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "side_commits": [
    "7918a4fd256c234d3d9db2137c171ea49febd7cf",
    "ad7dc6f80328bc1ba30872d23eb41011537130f5",
    "247269827edbb2b7c5726a7c5366351bffeb3865",
    "4d5a29f23f2466956b609df341857ce8b564d4d7",
    "cb763d0054af395fec8d13a11e22cd51326c8b72"
   ]
  }
 ],
 "walks_perPage3": {
  "3db2b139fd48de816fe562ed89984ada53fdb705": [
   "3db2b139fd48de816fe562ed89984ada53fdb705",
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab"
  ],
  "e505fa2fcaae126221e29dcfa8f3c6fac09ba466": [
   "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
   "cb763d0054af395fec8d13a11e22cd51326c8b72"
  ],
  "11f63d6216fc64f370037c3a0ffb6743e8df78ab": [
   "11f63d6216fc64f370037c3a0ffb6743e8df78ab",
   "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "1ed17999c20d35842cc38cd85062d491fb86aa65"
  ],
  "cb763d0054af395fec8d13a11e22cd51326c8b72": [
   "cb763d0054af395fec8d13a11e22cd51326c8b72",
   "4d5a29f23f2466956b609df341857ce8b564d4d7",
   "247269827edbb2b7c5726a7c5366351bffeb3865"
  ],
  "4d5a29f23f2466956b609df341857ce8b564d4d7": [
   "4d5a29f23f2466956b609df341857ce8b564d4d7",
   "247269827edbb2b7c5726a7c5366351bffeb3865",
   "ad7dc6f80328bc1ba30872d23eb41011537130f5"
  ],
  "247269827edbb2b7c5726a7c5366351bffeb3865": [
   "247269827edbb2b7c5726a7c5366351bffeb3865",
   "ad7dc6f80328bc1ba30872d23eb41011537130f5",
   "7918a4fd256c234d3d9db2137c171ea49febd7cf"
  ],
  "ad7dc6f80328bc1ba30872d23eb41011537130f5": [
   "ad7dc6f80328bc1ba30872d23eb41011537130f5",
   "7918a4fd256c234d3d9db2137c171ea49febd7cf",
   "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc"
  ],
  "7918a4fd256c234d3d9db2137c171ea49febd7cf": [
   "7918a4fd256c234d3d9db2137c171ea49febd7cf",
   "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "1ed17999c20d35842cc38cd85062d491fb86aa65"
  ]
 },
 "head_walk_perPage25": [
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
  "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
  "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
  "386610a290f310611a36724d0549665092e1ad5a",
  "b48ab02e674bdf4f06dbe36baf1d666d10487943",
  "ba680fa3b372f2ba9582427f63713b2018d53a5e",
  "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
  "f368352942c75e66b75fccff1351f51fd91b098f",
  "bd6c4f00bde7299cfb5ae72705b8477584d56686"
 ],
 "bound_walk_perPage15": [
  "247269827edbb2b7c5726a7c5366351bffeb3865",
  "ad7dc6f80328bc1ba30872d23eb41011537130f5",
  "7918a4fd256c234d3d9db2137c171ea49febd7cf",
  "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
  "1ed17999c20d35842cc38cd85062d491fb86aa65",
  "29cfd28defd9138d31491a000debd284696c5f5e",
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
  "b923c724a374b73cad31a92642fe9d5047de9710",
  "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
  "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
  "386610a290f310611a36724d0549665092e1ad5a"
 ],
 "probes": [
  {
   "file": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md",
   "merge": "e505fa2fcaae126221e29dcfa8f3c6fac09ba466",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directory, or the file does not exist in the repository."
   },
   "at_second_parent": {
    "present": true,
    "len": 6657
   },
   "at_merge": {
    "present": true,
    "len": 6657
   },
   "sp_bytes_eq_mg": true
  }
 ],
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "37926e1713fb69b01a21169ca58d9030418e4bf5",
   "local_git_blob_sha1": "37926e1713fb69b01a21169ca58d9030418e4bf5",
   "first_text": "# n11 149th host kit 9: structural closeout chain audit of the window (1ed17999,"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "0b0ff56c7afb6501218c154b2734dcfeccb87adb",
   "local_git_blob_sha1": "0b0ff56c7afb6501218c154b2734dcfeccb87adb",
   "first_text": "67c5d3c85c05285b927a0468805cff160431fda2c38370ae2e85079760a86bd7  README.md"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py",
   "api_blob_sha1": "86c6df0e1efe29fef28a77bee07628e1605d3056",
   "local_git_blob_sha1": "86c6df0e1efe29fef28a77bee07628e1605d3056",
   "first_text": "\"\"\"Structural closeout chain audit of the window (1ed17999, 24726982]"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/window-audit-data-149-kit9.json",
   "api_blob_sha1": "0b974ad2bcfdab3fa8b60bf35728c51835a6ae18",
   "local_git_blob_sha1": "0b974ad2bcfdab3fa8b60bf35728c51835a6ae18",
   "first_text": "{"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "api_blob_sha1": "7bd028793af3e49487c4eebe0836d760b3497ca0",
   "local_git_blob_sha1": "7bd028793af3e49487c4eebe0836d760b3497ca0",
   "first_text": "n11 149th host kit 9: structural closeout chain audit of the"
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "92af574e4d9c34d870348b6755421b050506f81c",
   "local_git_blob_sha1": "92af574e4d9c34d870348b6755421b050506f81c",
   "first_text": "# n11 session log: 149th host kit 9 - structural closeout chain audit of the win"
  }
 ],
 "kit9_dataset_sha256_at_head": "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec",
 "main_head_at_collection": "3db2b139fd48de816fe562ed89984ada53fdb705"
}""")

KIT9_HEAD_RECORD = json.loads(r"""{
 "sha": "247269827edbb2b7c5726a7c5366351bffeb3865",
 "author_date": "2026-12-06T08:41:05Z",
 "committer_date": "2026-12-06T08:41:05Z",
 "msg_head": "n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits (5 chain + 0 side), 1 merge, second bound-bypass window of the series (chain exits to 386610a2, a merge two windows back; bound reached only via the merge second side, a DEEP second side of 4 commits spanning the previous two windows, carried as bound_commit_record + new merge_second_side_records field); merge b923c724 characterized by diff signature (+5083/-2, 17 files == 2db7c4d6+22fd58ed+71ce8c48+e8a6f2de) + content probe (bound-added file absent at first parent); continuity pin: bound record == kit 7 head record; 32 gates ALL PASS, N1-N12 controls all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
 "stats": {
  "additions": 2035,
  "deletions": 0
 },
 "files": [
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "status": "added",
   "additions": 3,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md",
   "status": "added",
   "additions": 119,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "status": "added",
   "additions": 51,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json",
   "status": "added",
   "additions": 617,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py",
   "status": "added",
   "additions": 1157,
   "deletions": 0
  },
  {
   "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md",
   "status": "added",
   "additions": 88,
   "deletions": 0
  }
 ]
}""")

HEX40 = re.compile(r"^[0-9a-f]{40}$")

failures = []


def sha256f(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(name, ok, detail=""):
    line = "[" + name + "] " + ("PASS" if ok else "FAIL")
    if detail:
        line += "  " + detail
    print(line)
    if not ok:
        failures.append(name)


def all_records(data):
    return (list(data["commit_records"])
            + [data["bound_commit_record"]]
            + list(data["merge_second_side_records"]))


def recs_by_sha(data):
    return {c["sha"]: c for c in all_records(data)}


def per_commit_sums_ok(data):
    for c in all_records(data):
        a = sum(f["additions"] for f in c["files"])
        d = sum(f["deletions"] for f in c["files"])
        if a != c["stats"]["additions"] or d != c["stats"]["deletions"]:
            return False
    return True


def aggregates(data):
    pi = adds = dels = 0
    for c in data["commit_records"]:
        for f in c["files"]:
            pi += 1
            adds += f["additions"]
            dels += f["deletions"]
    return pi, adds, dels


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
    # the bypass: the chain exit is NOT the bound
    if data["chain_exit"] == data["bound"]:
        return False
    # this window HAS side arms (2), and they chain into the bound
    # inside the second side: cb763d00 -> 4d5a29f2 -> bound
    arms = data["side_arms"]
    if len(arms) != 2:
        return False
    if w[arms[0]][1] != arms[1] or w[arms[1]][1] != data["bound"]:
        return False
    # the bound's own parent link: bound -> ad7dc6dafb (a second-side
    # commit), NOT the chain exit
    if w[data["bound"]][1] != "ad7dc6f80328bc1ba30872d23eb41011537130f5":
        return False
    if w[data["bound"]][1] == data["chain_exit"]:
        return False
    return True


def merge_walks_ok(data):
    w = data["walks_perPage3"]
    for m in data["merges"]:
        ent = w[m["merge"]]
        if len(ent) < 3:
            return False
        if ent[0] != m["merge"]:
            return False
        if {ent[1], ent[2]} != {m["first_parent"], m["second_parent"]}:
            return False
    return True


def merge_signature_ok(data, m8):
    """Net-line formulation (kit 9 phenomenon (a)): every file in the
    merge diff is created within the side (first touch status
    "added") and absent at the first parent, so merge additions ==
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
            e["additions"] += f["additions"]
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
    # the second side must contain the bound itself
    if data["bound"] not in m["side_commits"]:
        return False
    # NEW this window: the second parent is a window side arm
    if m["second_parent"] not in data["side_arms"]:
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
    return len(data["probes"]) == 1


def ancestry_ok(data):
    """Prefix shape: all window members dated after the bound, so
    hw[0:5] == the window and hw[5] == the bound."""
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    winset = {c["sha"] for c in data["commit_records"]}
    if set(hw[0:5]) != winset:
        return False
    if hw[5] != data["bound"]:
        return False
    if hw[0:3] != data["chain_head_first"]:
        return False
    if hw[3:5] != data["side_arms"]:
        return False
    # continuation: 14 positions from the bound walk's second entry
    return hw[6:20] == bw[1:15]


def expdir(p):
    parts = p.split("/")
    if (len(parts) >= 3 and parts[0] == "research"
            and parts[1] == "experiments"):
        return parts[2]
    return None


def separation_ok(data):
    kit_ns = {
        "3db2b139": "n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host",
        "cb763d00": "n11-149th-kit5-second-host-verification-one-hundred-forty-eighth-host",
        "4d5a29f2": "n11-149th-kit4-second-host-verification-one-hundred-forty-eighth-host",
        "24726982": "n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host",
        "ad7dc6f8": "n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host",
        "7918a4fd": "n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host",
    }
    by = recs_by_sha(data)
    m = data["merges"][0]
    side_dirs = set()
    for sc in m["side_commits"]:
        for f in by[sc]["files"]:
            d = expdir(f["filename"])
            if d:
                side_dirs.add(d)
    for c in all_records(data):
        paths = [f["filename"] for f in c["files"]]
        if not all(p.startswith("research/") for p in paths):
            return False
        if c["sha"] == m["merge"]:
            # the merge's experiment dirs are exactly the side's
            mdirs = {expdir(p) for p in paths} - {None}
            if mdirs != side_dirs:
                return False
            continue
        dirs = {expdir(p) for p in paths} - {None}
        if len(dirs) > 2:
            return False
        s8 = c["sha"][:8]
        if s8 in kit_ns:
            ns = kit_ns[s8]
            for p in paths:
                if not (ns in p or p.startswith("research/log/")):
                    return False
    return True


def pins_ok(data):
    for p in data["blob_pins_at_head"]:
        if not HEX40.match(p["api_blob_sha1"]):
            return False
        if p["api_blob_sha1"] != p["local_git_blob_sha1"]:
            return False
    return len(data["blob_pins_at_head"]) == 6


def continuity_ok(data):
    return (data["bound_commit_record"] == KIT9_HEAD_RECORD
            and data["kit9_dataset_sha256_at_head"] == KIT9_DATASET_SHA256)


def main():
    print("n11 149th host kit 10: structural closeout chain audit of")
    print("the window (24726982, 3db2b139] - 5 commits (3 chain + 2 side")
    print("arms), 1 merge, fourth bound-bypass window of the series")
    print("(chain exits to 3cf67123, the merge one window back; bound")
    print("reached only via the merge second side, the deepest second")
    print("side of the series so far: 5 commits, second parent is a")
    print("window side arm and the bound sits two commits deeper).")
    print("Prefix shape restored (hw[5] == bound) after kit 9's")
    print("non-prefix window. Net-line merge signature applies.")
    print("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    print("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    print("df-pn bookkeeping.")
    print()

    # [0] own payload integrity
    man = {}
    for line in (KIT / "MANIFEST-sha256").read_text().splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    payload = ["README.md",
               "scripts/closeout-window-structural-audit-9-one-hundred-forty-ninth-host.py",
               "output/window-audit-data-149-kit10.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-149-kit10.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commit_records"]]
    chain_set = set(s[:8] for s in DATA["chain_head_first"])
    side_set = set(s[:8] for s in DATA["side_arms"])
    check("1.1 window has 5 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 5, str(len(shas)))
    check("1.2 chain (3) + side arms (2) partition the window",
          len(chain_set) == 3 and len(side_set) == 2
          and chain_set.isdisjoint(side_set)
          and chain_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound/chain-exit recorded; exit != bound (bypass)",
          DATA["head"] == shas[0]
          and DATA["bound"] == "247269827edbb2b7c5726a7c5366351bffeb3865"
          and DATA["chain_exit"]
          == "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc"
          and DATA["chain_exit"] != DATA["bound"])
    check("1.4 continuity: bound record == kit 9 head record; kit 9",
          continuity_ok(DATA))

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (8/8 incl bound+side)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived (5 window records only)",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward exit",
          chain_dates_ok(DATA))
    check("3.2 author == committer (8/8)", authors_ok(DATA))
    check("3.3 all 8 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links + exit link (bypass) + side-arm links + "
          "bound parent link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of the merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge e505fa2f diff == net-line signature of the "
          "5-commit second side (7918a4fd+ad7dc6f8+24726982+4d5a29f2"
          "+cb763d00)",
          merge_signature_ok(DATA, "e505fa2f"))
    check("5.3 content probe consistent with first-parent conclusion",
          probes_ok(DATA), f"{len(DATA['probes'])} probe")

    # [6] ancestry (prefix shape)
    check("6.1 hw[0:5] == window (chain then side arms), hw[5] == "
          "bound, continuation hw[6:20] == bw[1:15], deepest 386610a2",
          ancestry_ok(DATA), DATA["bound_walk_perPage15"][14][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; publishing commits "
          "confined to own namespace + log; math commit 1 experiment "
          "dir + knowledge items; merge dirs == side dirs (5)",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (6/6)",
          pins_ok(DATA), str(len(DATA["blob_pins_at_head"])))

    # [9] negative controls
    t = copy.deepcopy(DATA)
    t["commit_records"][0]["files"][0]["additions"] += 1
    check("9.N1 tampered per-file addition detected",
          not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commit_records"][4]["files"][0]
    pi2, _, _ = aggregates(t)
    check("9.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][2]["committer_date"] = "2026-12-06T08:47:10Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][
        "11f63d6216fc64f370037c3a0ffb6743e8df78ab"][1] = "0" * 40
    check("9.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][1]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff (net-line) detected",
          not merge_signature_ok(t, "e505fa2f"))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][10] = "1" * 40
    check("9.N6 tampered ancestry continuation position detected",
          not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    t["blob_pins_at_head"][0]["local_git_blob_sha1"] = "2" * 40
    check("9.N7 wrong blob pin detected", not pins_ok(t))

    t = copy.deepcopy(DATA)
    t["window"]["adds_sum"] += 1
    _, adds2, _ = aggregates(t)
    check("9.N8 tampered window aggregate detected",
          adds2 != t["window"]["adds_sum"])

    t = copy.deepcopy(DATA)
    t["chain_exit"] = t["bound"]
    check("9.N9 chain exit rewritten to the bound (bypass erased) "
          "detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    t["merge_second_side_records"][0]["files"][1]["additions"] += 1
    check("9.N10 tampered second-side record breaks net-line merge "
          "signature", not merge_signature_ok(t, "e505fa2f"))

    t = copy.deepcopy(DATA)
    t["merges"].append({"merge": DATA["head"], "first_parent": "a" * 40,
                        "second_parent": "b" * 40,
                        "common_ancestor": "c" * 40, "side_commits": []})
    check("9.N11 fake merge injection detected", not merge_walks_ok(t))

    t = copy.deepcopy(DATA)
    t["bound_commit_record"]["msg_head"] += "x"
    check("9.N12 broken kit 9 continuity pin detected",
          not continuity_ok(t))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][3] = "3" * 40
    check("9.N13 tampered side-arm position (hw offset 3) detected",
          not ancestry_ok(t))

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
