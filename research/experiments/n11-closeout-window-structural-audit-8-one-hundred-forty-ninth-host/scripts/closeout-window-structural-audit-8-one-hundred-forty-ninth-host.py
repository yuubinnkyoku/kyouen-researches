"""Structural closeout chain audit of the window (1ed17999, 24726982]
on main of yuubinnkyoku/kyouen-researches, performed by the 149th host
(ninth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Third bound-bypass window of the audit series and second with a deep
second side: the 5-commit first-parent chain of the head
(24726982 -> ad7dc6f8 -> 7918a4fd -> 3cf67123 -> 29cfd28d) does NOT
reach the bound 1ed17999; it exits to b923c724, the merge one window
back (inside the kit 8 window). The bound is reached only through the
merge 3cf67123's second side, which consists of three commits - the
bound 1ed17999 itself plus 7696dafb and 5ec13ec2 (the 148th host's
kit 6 placeholder+repair pair, from the kit 8 window) - carried as
bound_commit_record + merge_second_side_records.

TWO NEW STRUCTURAL PHENOMENA, both firsts for the audit series:

(a) NET-LINE MERGE SIGNATURE. The second side contains a
create-then-modify pair (5ec13ec2 pushed 1-line placeholder files,
7696dafb replaced them with the real content). For such files the
per-file additions/deletions of the side commits do NOT sum to the
merge diff (placeholder +1 then +104/-1 nets to a 104-line file, not
105/-1). The correct invariant, implemented here: every file in the
merge diff is created within the side (first touch status "added") and
absent at the first parent, so merge additions == side additions -
side deletions (the final line count) and merge deletions == 0.
Verified per-file for all 11 files of the merge diff.

(b) THE WINDOW IS NOT A DATE-ORDER PREFIX. The window member 29cfd28d
(08:33:04Z) is dated one second BEFORE the bound 1ed17999
(08:33:05Z), so the date-ordered head walk shows the bound at offset 4
and 29cfd28d at offset 5. The ancestry check therefore verifies:
hw[0:4] == the four newer window commits, hw[4] == the bound, hw[5]
== window_member_below_bound (29cfd28d), then hw[6:20] continues the
bound walk from its second entry (14 positions, deepest bd6c4f00).
Earlier kits' prefix assumption would have silently mis-anchored this
window.

Window: 5 commits = 5 chain + 0 side arms, 1 merge. The window
contains this host's own kit 8 push (24726982, the head, so the window
is closed against further parallel-lane growth), the 148th host's kit
7 and kit 8 pushes (7918a4fd, ad7dc6f8 - second-host verifications of
the 149th kits 2 and 3, in the 148th's own namespaces), the merge
3cf67123, and one knowledge-lane commit (29cfd28d, K1729 duplicate
renumbering to K1732). All facts were collected live from main via
the connector API on 2026-12-06 (sha-pinned at the head 24726982) and
are embedded below; this driver is offline and re-derives every
aggregate from the embedded per-file data, then exercises negative
controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
in kits 5-8): a sha-scoped list_commits walk returns commits in date
order, NOT first-parent order. For the merge 3cf67123 the walk shows
both parents as the next two entries (newer first):

  3cf67123 = merge(first 29cfd28d, second 1ed17999, common ancestor
                  b923c724)
             diff +1697/-0, 11 files == net line counts of
             5ec13ec2 (+5, 5 placeholders) + 7696dafb (+535/-5,
             repair) + 1ed17999 (+1162, kit 7 payload).

The first-parent determination rests on (a) the net-line diff
signature above, and (b) the content probe: the kit 7 README, added
by the BOUND commit itself, is absent at the first parent 29cfd28d
on the bypassing chain, present at the bound 1ed17999 and at the
merge, byte-identical (5,752 chars).

Bypass shape (same family as kit 8): the bound's parent 7696dafb is
a second-side commit, distinct from the chain exit b923c724; both
links are checked separately in [4].

Continuity with the previous kit: the bound 1ed17999 was the HEAD of
the kit 8 window, and its commit record is pinned here against the
kit 8 shipped dataset (embedded below as KIT8_HEAD_RECORD; the kit 8
dataset sha256 at the head is recorded in the dataset). The bound
record collected fresh for this kit matches the kit 8 head record
field-for-field.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
additions/deletions and absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 5 commits (5 chain + 0 side), bound/head/chain
      exit, all shas distinct, chain exit != bound (bypass recorded);
      continuity: bound record == kit 8 head record and kit 8
      dataset sha256 pinned
  [2] arithmetic: per-file sums equal the recorded stats (8/8
      including the bound and second-side records); window aggregates
      re-derived from the 5 window records only (29 / 4749 / 4)
  [3] dates: chain committer dates strictly decreasing toward the
      chain exit, author == committer on all 8, all 8 dates distinct
  [4] adjacency: non-merge chain walk-next links, the chain exit link
      (29cfd28d -> b923c724, NOT the bound), the bound's own parent
      link (1ed17999 -> 7696dafb, NOT the chain exit)
  [5] merge characterization: both parents in walk(M,3); NET-LINE
      diff signature equals the second side's final line counts
      re-derived from bound_commit_record + merge_second_side_records
      (create-then-modify aware); probe consistent with the
      first-parent conclusion
  [6] ancestry (non-prefix shape): hw[0:4] == the four newer window
      commits, the bound at offset 4, window_member_below_bound at
      offset 5, then hw[6:20] == bound walk entries [1:15]; deepest
      bd6c4f00
  [7] namespace hygiene: every path under research/; kit publishing
      commits confined to their own namespace plus one log file
  [8] blob pins: 6 git blob sha1s at the head (the kit 8 payload),
      API sha == local recomputation
  [9] negative controls N1-N13 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec"

KIT8_DATASET_SHA256 = "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c"

DATA = json.loads(r"""{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "4d5a29f23f2466956b609df341857ce8b564d4d7",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 149th host kit 8 push 24726982 (the window head). The main HEAD observed at final collection was 4d5a29f2 (the 148th host kit 9 push, verifying the 149th kit 4), outside the window, which is frozen at the head. Window fixed as (1ed17999, 24726982]. Third bound-bypass window of the series and second with a deep second side: the 5-commit first-parent chain of the head (24726982 -> ad7dc6f8 -> 7918a4fd -> 3cf67123 -> 29cfd28d) does NOT reach the bound 1ed17999; it exits to b923c724, the merge one window back (inside the kit 8 window). The bound is reached only through the merge 3cf67123's second side, which consists of three commits - the bound 1ed17999 itself plus 7696dafb and 5ec13ec2 (the 148th host's kit 6 placeholder+repair pair, from the kit 8 window) - carried as bound_commit_record + merge_second_side_records. NEW IN THIS WINDOW: (a) the merge diff signature needed a net-line formulation: the second side contains a create-then-modify pair (5ec13ec2 placeholder + 7696dafb repair), so per-file additions/deletions do NOT sum to the merge diff; instead, for each file created within the side and absent at the first parent, merge additions == side additions - side deletions and merge deletions == 0. (b) The window is NOT a prefix of the date-ordered head walk: the window member 29cfd28d (08:33:04Z) is dated one second BEFORE the bound 1ed17999 (08:33:05Z), so the head walk shows the bound at offset 4 and 29cfd28d at offset 5 (recorded as window_member_below_bound); the continuation comparison starts from the bound walk's second entry. Continuity: the bound record equals the kit 8 dataset's head record (pinned in the driver as KIT8_HEAD_RECORD); the kit 8 dataset sha256 at the head is recorded.",
 "bound": "1ed17999c20d35842cc38cd85062d491fb86aa65",
 "head": "247269827edbb2b7c5726a7c5366351bffeb3865",
 "window": {
  "commits": 5,
  "chain": 5,
  "side": 0,
  "path_instances": 29,
  "adds_sum": 4749,
  "dels_sum": 4
 },
 "chain_head_first": [
  "247269827edbb2b7c5726a7c5366351bffeb3865",
  "ad7dc6f80328bc1ba30872d23eb41011537130f5",
  "7918a4fd256c234d3d9db2137c171ea49febd7cf",
  "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
  "29cfd28defd9138d31491a000debd284696c5f5e"
 ],
 "chain_exit": "b923c724a374b73cad31a92642fe9d5047de9710",
 "window_member_below_bound": "29cfd28defd9138d31491a000debd284696c5f5e",
 "side_arms": [],
 "commit_records": [
  {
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
  },
  {
   "sha": "ad7dc6f80328bc1ba30872d23eb41011537130f5",
   "author_date": "2026-12-06T08:38:51Z",
   "committer_date": "2026-12-06T08:38:51Z",
   "msg_head": "n11: 148th host kit 8 - second-host verification of the 149th host kit 3 (second host to reproduce the 149th kit 3 capture; third independent reproduction of the 148th kit 3 merge-aware window audit output; audit-only)",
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
  },
  {
   "sha": "7918a4fd256c234d3d9db2137c171ea49febd7cf",
   "author_date": "2026-12-06T08:35:29Z",
   "committer_date": "2026-12-06T08:35:29Z",
   "msg_head": "n11: 148th host kit 7 - second-host verification of the 149th host kit 2 (second host to reproduce the 149th kit 2 capture; third independent reproduction of the 148th kit 2 capture; audit-only)",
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
   "sha": "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "author_date": "2026-12-06T08:33:19Z",
   "committer_date": "2026-12-06T08:33:19Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 1697,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 104,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 41,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 310,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 109,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 88,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json",
     "status": "added",
     "additions": 244,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 641,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "29cfd28defd9138d31491a000debd284696c5f5e",
   "author_date": "2026-12-06T08:33:04Z",
   "committer_date": "2026-12-06T08:33:04Z",
   "msg_head": "knowledge: 重複した K1729 を解消 (自分の完成予想項目を K1732 へ再採番)",
   "stats": {
    "additions": 4,
    "deletions": 4
   },
   "files": [
    {
     "filename": "research/knowledge/items/K1731-w33-orbit-decomposition-two-covers-two-classes.md",
     "status": "modified",
     "additions": 3,
     "deletions": 3
    },
    {
     "filename": "research/knowledge/items/K1732-q4q-complete-m-ovoid-spectrum-conjecture.md",
     "status": "renamed",
     "additions": 1,
     "deletions": 1
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "1ed17999c20d35842cc38cd85062d491fb86aa65",
  "author_date": "2026-12-06T08:33:05Z",
  "committer_date": "2026-12-06T08:33:05Z",
  "msg_head": "n11 149th host kit 7: structural closeout chain audit of the window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest window of the series (no merges, no side arms, no bypass; chain reaches the bound directly); continuity pin: bound record == kit 6 head record; merge-free established by chain links + linear signature + empty merges list; 27 gates ALL PASS, negative controls N1-N8 (N8: fake merge injected) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
  "stats": {
   "additions": 1162,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 3,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md",
    "status": "added",
    "additions": 109,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt",
    "status": "added",
    "additions": 88,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json",
    "status": "added",
    "additions": 244,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py",
    "status": "added",
    "additions": 641,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md",
    "status": "added",
    "additions": 77,
    "deletions": 0
   }
  ]
 },
 "merge_second_side_records": [
  {
   "sha": "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
   "author_date": "2026-12-06T08:30:59Z",
   "committer_date": "2026-12-06T08:30:59Z",
   "msg_head": "n11: 148th host kit 6 - second-host verification of the 149th host kit 1 (second host to reproduce the 149th capture; third independent reproduction of the 147th kit 2 capture; audit-only)",
   "stats": {
    "additions": 5,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 1,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
   "author_date": "2026-12-06T08:31:20Z",
   "committer_date": "2026-12-06T08:31:20Z",
   "msg_head": "n11: repair 148th host kit 6 publishing - re-push all five paths with exact on-disk bytes (initial push 5ec13ec2 serialized the file-read envelope instead of raw content; kit payloads unchanged)",
   "stats": {
    "additions": 535,
    "deletions": 5
   },
   "files": [
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "modified",
     "additions": 3,
     "deletions": 1
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "modified",
     "additions": 104,
     "deletions": 1
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "modified",
     "additions": 41,
     "deletions": 1
    },
    {
     "filename": "research/experiments/n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-149th-kit1-second-host-one-hundred-forty-eighth-host.py",
     "status": "modified",
     "additions": 310,
     "deletions": 1
    },
    {
     "filename": "research/log/2026-12-06-n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "modified",
     "additions": 77,
     "deletions": 1
    }
   ]
  }
 ],
 "walks_perPage3": {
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
  ],
  "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc": [
   "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "1ed17999c20d35842cc38cd85062d491fb86aa65",
   "29cfd28defd9138d31491a000debd284696c5f5e"
  ],
  "29cfd28defd9138d31491a000debd284696c5f5e": [
   "29cfd28defd9138d31491a000debd284696c5f5e",
   "b923c724a374b73cad31a92642fe9d5047de9710",
   "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e"
  ],
  "1ed17999c20d35842cc38cd85062d491fb86aa65": [
   "1ed17999c20d35842cc38cd85062d491fb86aa65",
   "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463"
  ],
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463": [
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
   "b923c724a374b73cad31a92642fe9d5047de9710",
   "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e"
  ],
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5": [
   "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
   "b923c724a374b73cad31a92642fe9d5047de9710"
  ]
 },
 "merges": [
  {
   "merge": "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "first_parent": "29cfd28defd9138d31491a000debd284696c5f5e",
   "second_parent": "1ed17999c20d35842cc38cd85062d491fb86aa65",
   "common_ancestor": "b923c724a374b73cad31a92642fe9d5047de9710",
   "side_commits": [
    "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
    "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
    "1ed17999c20d35842cc38cd85062d491fb86aa65"
   ]
  }
 ],
 "probes": [
  {
   "merge": "3cf67123aaf7b1be7bd57f8e5dc0463262ed65fc",
   "file": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directory, or the file does not exist in the repository."
   },
   "at_second_parent": {
    "present": true,
    "len": 5752
   },
   "at_merge": {
    "present": true,
    "len": 5752
   },
   "sp_bytes_eq_mg": true
  }
 ],
 "head_walk_perPage25": [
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
  "bd6c4f00bde7299cfb5ae72705b8477584d56686",
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4"
 ],
 "bound_walk_perPage15": [
  "1ed17999c20d35842cc38cd85062d491fb86aa65",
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
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "f01423d711b0c71ff15a4b3761b7043e137383c1",
   "first_text": "successfully downloaded text file (SHA: f01423d711b0c71ff15a4b3761b7043e137383c1)",
   "local_git_blob_sha1": "f01423d711b0c71ff15a4b3761b7043e137383c1"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "eb97f3470fe4b186d7bd5fb6f2961a60a51f6890",
   "first_text": "successfully downloaded text file (SHA: eb97f3470fe4b186d7bd5fb6f2961a60a51f6890)",
   "local_git_blob_sha1": "eb97f3470fe4b186d7bd5fb6f2961a60a51f6890"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py",
   "api_blob_sha1": "b61565596d36d422c0dcc1cc716b128ce4d80855",
   "first_text": "successfully downloaded text file (SHA: b61565596d36d422c0dcc1cc716b128ce4d80855)",
   "local_git_blob_sha1": "b61565596d36d422c0dcc1cc716b128ce4d80855"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/window-audit-data-149-kit8.json",
   "api_blob_sha1": "7924dc63f9a8f3517a674ba38a7b16d698fd2635",
   "first_text": "successfully downloaded text file (SHA: 7924dc63f9a8f3517a674ba38a7b16d698fd2635)",
   "local_git_blob_sha1": "7924dc63f9a8f3517a674ba38a7b16d698fd2635"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "api_blob_sha1": "8a7cd0853877d30ee16052927a64e62438dd0709",
   "first_text": "successfully downloaded text file (SHA: 8a7cd0853877d30ee16052927a64e62438dd0709)",
   "local_git_blob_sha1": "8a7cd0853877d30ee16052927a64e62438dd0709"
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "5c15950baf1830eb6cd50a75b311ccdab9ce3a8c",
   "first_text": "successfully downloaded text file (SHA: 5c15950baf1830eb6cd50a75b311ccdab9ce3a8c)",
   "local_git_blob_sha1": "5c15950baf1830eb6cd50a75b311ccdab9ce3a8c"
  }
 ],
 "kit8_dataset_sha256_at_head": "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c"
}""")

KIT8_HEAD_RECORD = json.loads(r"""{
 "sha": "1ed17999c20d35842cc38cd85062d491fb86aa65",
 "author_date": "2026-12-06T08:33:05Z",
 "committer_date": "2026-12-06T08:33:05Z",
 "msg_head": "n11 149th host kit 7: structural closeout chain audit of the window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest window of the series (no merges, no side arms, no bypass; chain reaches the bound directly); continuity pin: bound record == kit 6 head record; merge-free established by chain links + linear signature + empty merges list; 27 gates ALL PASS, negative controls N1-N8 (N8: fake merge injected) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
 "stats": {
  "additions": 1162,
  "deletions": 0
 },
 "files": [
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "status": "added",
   "additions": 3,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md",
   "status": "added",
   "additions": 109,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "status": "added",
   "additions": 88,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json",
   "status": "added",
   "additions": 244,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py",
   "status": "added",
   "additions": 641,
   "deletions": 0
  },
  {
   "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md",
   "status": "added",
   "additions": 77,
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
    # no side arms in this window
    if data["side_arms"]:
        return False
    # the bound's own parent link: bound -> 7696dafb (a second-side
    # commit), NOT the chain exit
    if w[data["bound"]][1] != "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5":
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
    """Net-line formulation: the second side contains a create-then-
    modify pair, so per-file adds/dels do NOT sum to the merge diff.
    For files created within the side (first touch status "added")
    and absent at the first parent: merge additions == side additions
    - side deletions (final line count) and merge deletions == 0."""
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
    """Non-prefix shape: the window member 29cfd28d is dated before
    the bound, so the bound sits at hw offset 4 with 29cfd28d at 5."""
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    winset = {c["sha"] for c in data["commit_records"]}
    if set(hw[0:6]) != winset | {data["bound"]}:
        return False
    if hw[0:4] != data["chain_head_first"][0:4]:
        return False
    if hw[4] != data["bound"]:
        return False
    if hw[5] != data["window_member_below_bound"]:
        return False
    if hw[5] == data["bound"]:
        return False
    # continuation: 14 positions from the bound walk's second entry
    return hw[6:20] == bw[1:15]


def separation_ok(data):
    kit_ns = {
        "24726982": "n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host",
        "ad7dc6f8": "n11-149th-kit3-second-host-verification-one-hundred-forty-eighth-host",
        "7918a4fd": "n11-149th-kit2-second-host-verification-one-hundred-forty-eighth-host",
    }
    for c in data["commit_records"]:
        paths = [f["filename"] for f in c["files"]]
        if not all(p.startswith("research/") for p in paths):
            return False
        s8 = c["sha"][:8]
        if s8 in kit_ns:
            ns = kit_ns[s8]
            for p in paths:
                if not (ns in p or p.startswith("research/log/")):
                    return False
        expdirs = set()
        for p in paths:
            parts = p.split("/")
            if (len(parts) >= 3 and parts[0] == "research"
                    and parts[1] == "experiments"):
                expdirs.add(parts[2])
        if len(expdirs) > 2:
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
    return (data["bound_commit_record"] == KIT8_HEAD_RECORD
            and data["kit8_dataset_sha256_at_head"] == KIT8_DATASET_SHA256)


def main():
    print("n11 149th host kit 9: structural closeout chain audit of the")
    print("window (1ed17999, 24726982] - 5 commits, 1 merge, third")
    print("bound-bypass window of the series (chain exits to b923c724,")
    print("the merge one window back; bound reached only via the merge")
    print("second side). Two series firsts: (a) NET-LINE merge")
    print("signature - the second side contains a create-then-modify")
    print("placeholder+repair pair, so merge additions == side adds -")
    print("side dels per file; (b) the window is NOT a date-order")
    print("prefix - 29cfd28d is dated before the bound and sits at")
    print("head-walk offset 5, recorded as window_member_below_bound")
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
               "scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py",
               "output/window-audit-data-149-kit9.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-149-kit9.json"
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
    check("1.2 chain (5) + side arms (0) partition the window",
          len(chain_set) == 5 and len(side_set) == 0
          and chain_set.isdisjoint(side_set)
          and chain_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound/chain-exit recorded; exit != bound (bypass)",
          DATA["head"] == shas[0]
          and DATA["bound"] == "1ed17999c20d35842cc38cd85062d491fb86aa65"
          and DATA["chain_exit"]
          == "b923c724a374b73cad31a92642fe9d5047de9710"
          and DATA["chain_exit"] != DATA["bound"])
    check("1.4 continuity: bound record == kit 8 head record; kit 8",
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
    check("4.1 chain links + exit link (bypass) + bound parent link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of the merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge 3cf67123 diff == net-line signature of the "
          "3-commit second side (5ec13ec2+7696dafb+1ed17999, "
          "create-then-modify aware)",
          merge_signature_ok(DATA, "3cf67123"))
    check("5.3 content probe consistent with first-parent conclusion",
          probes_ok(DATA), f"{len(DATA['probes'])} probe")

    # [6] ancestry (non-prefix shape)
    check("6.1 hw[0:4] window prefix, bound at 4, below-bound member "
          "at 5, continuation hw[6:20] == bw[1:15], deepest bd6c4f00",
          ancestry_ok(DATA), DATA["bound_walk_perPage15"][14][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; kit publishing commits "
          "confined to own namespace + log; <=2 experiment dirs per commit",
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
    t["commit_records"][3]["committer_date"] = "2026-12-06T08:35:30Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][
        "ad7dc6f80328bc1ba30872d23eb41011537130f5"][1] = "0" * 40
    check("9.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][3]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff (net-line) detected",
          not merge_signature_ok(t, "3cf67123"))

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
    t["merge_second_side_records"][1]["files"][1]["additions"] += 1
    check("9.N10 tampered second-side record breaks net-line merge "
          "signature", not merge_signature_ok(t, "3cf67123"))

    t = copy.deepcopy(DATA)
    t["merges"].append({"merge": DATA["head"], "first_parent": "a" * 40,
                        "second_parent": "b" * 40,
                        "common_ancestor": "c" * 40, "side_commits": []})
    check("9.N11 fake merge injection detected", not merge_walks_ok(t))

    t = copy.deepcopy(DATA)
    t["bound_commit_record"]["msg_head"] += "x"
    check("9.N12 broken kit 8 continuity pin detected",
          not continuity_ok(t))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][5] = "3" * 40
    check("9.N13 tampered below-bound window member position detected",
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
