"""Structural closeout chain audit of the window (e8a6f2de, 1ed17999]
on main of yuubinnkyoku/kyouen-researches, performed by the 149th host
(eighth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

Second bound-bypass window of the audit series, and the first with a
DEEP SECOND SIDE: the 5-commit first-parent chain of the head
(1ed17999 -> 7696dafb -> 5ec13ec2 -> b923c724 -> ddc2e76e) does NOT
reach the bound e8a6f2de; it exits to 386610a2, a merge two windows
back (inside the kit 6 window). The bound is reached only through the
merge b923c724's second side, which consists of FOUR commits - the
bound e8a6f2de itself plus 71ce8c48, 22fd58ed, 2db7c4d6, all from the
previous two windows. Consequently this window's dataset carries, in
addition to the bound's own record (bound_commit_record, as in kit
6), a NEW field merge_second_side_records with the other three
second-side commits' records, so the merge diff signature can be
re-derived offline.

Window: 5 commits = 5 chain + 0 side arms, 1 merge. The window
contains this host's own kit 7 push (1ed17999, the head), the 148th
host's kit 6 publishing pair (5ec13ec2 placeholder + 7696dafb
repair, in the 148th's own namespace), the merge b923c724, and one
math-lane commit (ddc2e76e, a q=8 line-side m=2 timeout record -
explicitly no existence claim). All facts were collected live from
main via the connector API on 2026-12-06 (sha-pinned at the head
1ed17999) and are embedded below; this driver is offline and
re-derives every aggregate from the embedded per-file data, then
exercises negative controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
in kits 5-7): a sha-scoped list_commits walk returns commits in date
order, NOT first-parent order. For the merge b923c724 the walk shows
both parents as the next two entries (newer first):

  b923c724 = merge(first ddc2e76e, second e8a6f2de, common ancestor
                  386610a2)
             diff +5083/-2, 17 files == 2db7c4d6 (+136/-2, 3) +
             22fd58ed (+2000/-0, 6) + 71ce8c48 (+722/-0, 2) +
             e8a6f2de (+2225/-0, 6).

The first-parent determination rests on (a) the diff signature:
GitHub's get_commit stats/files for a merge are the diff against the
FIRST parent, so the merge's per-file diff must equal exactly the
second-parent side's net per-file changes vs the common ancestor
(re-derived from the side commits' own records, here
bound_commit_record + merge_second_side_records); and (b) the content
probe: the kit 6 README, added by the BOUND commit itself, is absent
at the first parent ddc2e76e on the bypassing chain, present at the
bound e8a6f2de and at the merge b923c724, byte-identical.

New bypass shape vs kit 6: there the bound's own parent WAS the chain
exit (43e45348); here the bound's parent 71ce8c48 is a second-side
commit, distinct from the chain exit 386610a2. Both links are checked
separately in [4].

Continuity with the previous kit: the bound e8a6f2de was the HEAD of
the kit 7 window, and its commit record is pinned here against the
kit 7 shipped dataset (embedded below as KIT7_HEAD_RECORD; the kit 7
dataset sha256 at the head is recorded in the dataset). The bound
record collected fresh for this kit matches the kit 7 head record
field-for-field.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
additions/deletions and absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 5 commits (5 chain + 0 side), bound/head/chain
      exit, all shas distinct, chain exit != bound (bypass recorded);
      continuity: bound record == kit 7 head record and kit 7
      dataset sha256 pinned
  [2] arithmetic: per-file sums equal the recorded stats (9/9
      including the bound and second-side records); window aggregates
      re-derived from the 5 window records only (36 / 6823 / 7)
  [3] dates: chain committer dates strictly decreasing toward the
      chain exit, author == committer on all 9, all 9 dates distinct
  [4] adjacency: non-merge chain walk-next links, the chain exit link
      (ddc2e76e -> 386610a2, NOT the bound), the bound's own parent
      link (e8a6f2de -> 71ce8c48, NOT the chain exit)
  [5] merge characterization: both parents in walk(M,3); diff
      signature equals the second side's net changes re-derived from
      bound_commit_record + merge_second_side_records; probe
      consistent with the first-parent conclusion
  [6] ancestry: head walk (25) shows the 5 window commits first, the
      bound at offset 5, then the bound walk (15) as an exact
      continuation; 15 positions compared, deepest 0f4e1c30
  [7] namespace hygiene: every path under research/; kit publishing
      commits confined to their own namespace plus one log file
  [8] blob pins: 6 git blob sha1s at the head (the kit 7 payload),
      API sha == local recomputation
  [9] negative controls N1-N12 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c"

KIT7_DATASET_SHA256 = "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48"

DATA = json.loads(r"""{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "7918a4fd256c234d3d9db2137c171ea49febd7cf",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 149th host kit 7 push 1ed17999 (the window head). The main HEAD observed at final collection was 7918a4fd (the 148th host kit 7 push); the commits 29cfd28d (knowledge renumbering, 08:33:04Z), 3cf67123 (merge, 08:33:19Z) and 7918a4fd (08:35:29Z) are NOT ancestors of the head and lie outside the window, which is frozen at the head. Window fixed as (e8a6f2de, 1ed17999]. Second bound-bypass window of the series: the 5-commit first-parent chain of the head does NOT reach the bound e8a6f2de; it exits to 386610a2, a merge two windows back (the kit 6 window). The bound is reached only through the merge b923c724's second side. Deep second side (series first): the merge's second side consists of four commits - the bound e8a6f2de plus 71ce8c48, 22fd58ed, 2db7c4d6, all from the previous two windows - so the dataset carries their records (bound_commit_record plus the new merge_second_side_records field) and the merge diff signature is re-derived offline from them. Continuity: the bound record equals the kit 7 dataset's head record (pinned in the driver as KIT7_HEAD_RECORD); the kit 7 dataset sha256 at the head is recorded.",
 "bound": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
 "head": "1ed17999c20d35842cc38cd85062d491fb86aa65",
 "window": {
  "commits": 5,
  "chain": 5,
  "side": 0,
  "path_instances": 36,
  "adds_sum": 6823,
  "dels_sum": 7
 },
 "chain_head_first": [
  "1ed17999c20d35842cc38cd85062d491fb86aa65",
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
  "b923c724a374b73cad31a92642fe9d5047de9710",
  "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e"
 ],
 "chain_exit": "386610a290f310611a36724d0549665092e1ad5a",
 "side_arms": [],
 "commit_records": [
  {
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
  },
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
   "sha": "b923c724a374b73cad31a92642fe9d5047de9710",
   "author_date": "2026-12-06T08:29:06Z",
   "committer_date": "2026-12-06T08:29:06Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 5083,
    "deletions": 2
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 100,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit5.json",
     "status": "added",
     "additions": 1168,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 579,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 140,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 96,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json",
     "status": "added",
     "additions": 721,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 1180,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K0706-p2647-no-parabola-equality-witness.md",
     "status": "modified",
     "additions": 4,
     "deletions": 1
    },
    {
     "filename": "research/knowledge/items/K0871-p2647-size1322-three-class-drat-audit.md",
     "status": "modified",
     "additions": 17,
     "deletions": 1
    },
    {
     "filename": "research/knowledge/items/K1729-p2647-113-lrat-verified-a-1321.md",
     "status": "added",
     "additions": 115,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-c1-c2-window-conjectures-omp.md",
     "status": "added",
     "additions": 299,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 83,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 85,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-x1-x2-lemmas-omp.md",
     "status": "added",
     "additions": 423,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
   "author_date": "2026-12-06T08:29:04Z",
   "committer_date": "2026-12-06T08:29:04Z",
   "msg_head": "q=8 直線側 m=2 は 1500 秒で timeout (存在について何も言わない)",
   "stats": {
    "additions": 38,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/q8_line_m2.log",
     "status": "added",
     "additions": 4,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q8_line_m2.json",
     "status": "added",
     "additions": 21,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 13,
     "deletions": 0
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
  "author_date": "2026-12-06T08:28:21Z",
  "committer_date": "2026-12-06T08:28:21Z",
  "msg_head": "n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series (chain exits to 43e45348, the bound's parent; bound reached via side arm 34aa3cae; merge f3683529 second side includes the bound commit, carried as bound_commit_record); 30 gates ALL PASS, negative controls N1-N9 (N9: bypass erased) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
  "stats": {
   "additions": 2225,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 3,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
    "status": "added",
    "additions": 140,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt",
    "status": "added",
    "additions": 96,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json",
    "status": "added",
    "additions": 721,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
    "status": "added",
    "additions": 1180,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md",
    "status": "added",
    "additions": 85,
    "deletions": 0
   }
  ]
 },
 "merge_second_side_records": [
  {
   "sha": "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "author_date": "2026-12-06T08:16:20Z",
   "committer_date": "2026-12-06T08:16:20Z",
   "msg_head": "knowledge: K1729 (1,1,3) LRAT verification establishes A(2647) <= 1321; update K0706/K0871",
   "stats": {
    "additions": 136,
    "deletions": 2
   },
   "files": [
    {
     "filename": "research/knowledge/items/K0706-p2647-no-parabola-equality-witness.md",
     "status": "modified",
     "additions": 4,
     "deletions": 1
    },
    {
     "filename": "research/knowledge/items/K0871-p2647-size1322-three-class-drat-audit.md",
     "status": "modified",
     "additions": 17,
     "deletions": 1
    },
    {
     "filename": "research/knowledge/items/K1729-p2647-113-lrat-verified-a-1321.md",
     "status": "added",
     "additions": 115,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "author_date": "2026-12-06T08:16:31Z",
   "committer_date": "2026-12-06T08:16:31Z",
   "msg_head": "n11 149th host kit 5: second-host verification of the 148th kit 5 (merge-bearing closeout audit (23801146, fe859c39]): triple agreement on window shape/15 records/106 paths/walks/4 merge signatures/4 probes/11 blob pins, window frozen at current-HEAD offset 5, driver x2 byte-identical to published capture, FAILURES: 0. 11x11 empty board UNKNOWN.",
   "stats": {
    "additions": 2000,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 100,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit5.json",
     "status": "added",
     "additions": 1168,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 65,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 579,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 83,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "author_date": "2026-12-06T08:17:02Z",
   "committer_date": "2026-12-06T08:17:02Z",
   "msg_head": "research(log): W57 C1/C2 window conjectures (C1 refuted as stated, C2 supported) and W58 X1/X2 lemmas (both open, Lemma S proved)",
   "stats": {
    "additions": 722,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/log/2026-12-06-c1-c2-window-conjectures-omp.md",
     "status": "added",
     "additions": 299,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-x1-x2-lemmas-omp.md",
     "status": "added",
     "additions": 423,
     "deletions": 0
    }
   ]
  }
 ],
 "walks_perPage3": {
  "1ed17999c20d35842cc38cd85062d491fb86aa65": [
   "1ed17999c20d35842cc38cd85062d491fb86aa65",
   "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463"
  ],
  "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5": [
   "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5",
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
   "b923c724a374b73cad31a92642fe9d5047de9710"
  ],
  "5ec13ec210a1acbbc34932dbf0ba3caf395e7463": [
   "5ec13ec210a1acbbc34932dbf0ba3caf395e7463",
   "b923c724a374b73cad31a92642fe9d5047de9710",
   "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e"
  ],
  "b923c724a374b73cad31a92642fe9d5047de9710": [
   "b923c724a374b73cad31a92642fe9d5047de9710",
   "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
   "e8a6f2de04c1ef5dec1943f505708c8f9711e883"
  ],
  "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e": [
   "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
   "386610a290f310611a36724d0549665092e1ad5a",
   "b48ab02e674bdf4f06dbe36baf1d666d10487943"
  ],
  "e8a6f2de04c1ef5dec1943f505708c8f9711e883": [
   "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
   "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "22fd58edd7bd588efab3b941863654d28d2eef8a"
  ],
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e": [
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "386610a290f310611a36724d0549665092e1ad5a",
   "b48ab02e674bdf4f06dbe36baf1d666d10487943"
  ],
  "22fd58edd7bd588efab3b941863654d28d2eef8a": [
   "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "386610a290f310611a36724d0549665092e1ad5a"
  ],
  "71ce8c48deb52d2da17df8b8d629da06bf08e1ff": [
   "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
   "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e"
  ]
 },
 "merges": [
  {
   "merge": "b923c724a374b73cad31a92642fe9d5047de9710",
   "first_parent": "ddc2e76e99d43fcd2d3e5f1c759f419d0888e87e",
   "second_parent": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
   "common_ancestor": "386610a290f310611a36724d0549665092e1ad5a",
   "side_commits": [
    "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
    "22fd58edd7bd588efab3b941863654d28d2eef8a",
    "71ce8c48deb52d2da17df8b8d629da06bf08e1ff",
    "e8a6f2de04c1ef5dec1943f505708c8f9711e883"
   ]
  }
 ],
 "probes": [
  {
   "merge": "b923c724a374b73cad31a92642fe9d5047de9710",
   "file": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directory, or the file does not exist in the repository."
   },
   "at_second_parent": {
    "present": true,
    "len": 7335
   },
   "at_merge": {
    "present": true,
    "len": 7335
   },
   "sp_bytes_eq_mg": true
  }
 ],
 "head_walk_perPage25": [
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
  "bd6c4f00bde7299cfb5ae72705b8477584d56686",
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
  "c2ffea745cd0889390fb0db17582cbdce17d1e01",
  "103f0df65b2210571899faa36b37eed488d9f5ec",
  "4055f2a945c7fad0946a8a8570d0459d84b8da67",
  "17ede09545735eef3532d46ba427f3255f492174",
  "50493fa5fadae3afd7961b480d087d0a433840f9"
 ],
 "bound_walk_perPage15": [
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
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "5b6a836cd69fb7b57b118c5884b35ae4b72294be",
   "first_text": "successfully downloaded text file (SHA: 5b6a836cd69fb7b57b118c5884b35ae4b72294be)",
   "local_git_blob_sha1": "5b6a836cd69fb7b57b118c5884b35ae4b72294be"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "4a5617bb7a5462bcb33ef9113fc6b0136efa7920",
   "first_text": "successfully downloaded text file (SHA: 4a5617bb7a5462bcb33ef9113fc6b0136efa7920)",
   "local_git_blob_sha1": "4a5617bb7a5462bcb33ef9113fc6b0136efa7920"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py",
   "api_blob_sha1": "5184d04e49a8c5b4b1f165593cdd2235cc9e2891",
   "first_text": "successfully downloaded text file (SHA: 5184d04e49a8c5b4b1f165593cdd2235cc9e2891)",
   "local_git_blob_sha1": "5184d04e49a8c5b4b1f165593cdd2235cc9e2891"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/window-audit-data-149-kit7.json",
   "api_blob_sha1": "3cd415f77036bd106a95a7bf9f107f00e5cec79f",
   "first_text": "successfully downloaded text file (SHA: 3cd415f77036bd106a95a7bf9f107f00e5cec79f)",
   "local_git_blob_sha1": "3cd415f77036bd106a95a7bf9f107f00e5cec79f"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "api_blob_sha1": "53d82046d1a7e650845a9c1e9ec4f9592a0faf54",
   "first_text": "successfully downloaded text file (SHA: 53d82046d1a7e650845a9c1e9ec4f9592a0faf54)",
   "local_git_blob_sha1": "53d82046d1a7e650845a9c1e9ec4f9592a0faf54"
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "052480536f20f6a2ccd6960447a1cbf04edf9819",
   "first_text": "successfully downloaded text file (SHA: 052480536f20f6a2ccd6960447a1cbf04edf9819)",
   "local_git_blob_sha1": "052480536f20f6a2ccd6960447a1cbf04edf9819"
  }
 ],
 "kit7_dataset_sha256_at_head": "bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48"
}""")

KIT7_HEAD_RECORD = json.loads(r"""{
 "sha": "e8a6f2de04c1ef5dec1943f505708c8f9711e883",
 "author_date": "2026-12-06T08:28:21Z",
 "committer_date": "2026-12-06T08:28:21Z",
 "msg_head": "n11 149th host kit 6: structural closeout chain audit of the window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first bound-bypass window of the series (chain exits to 43e45348, the bound's parent; bound reached via side arm 34aa3cae; merge f3683529 second side includes the bound commit, carried as bound_commit_record); 30 gates ALL PASS, negative controls N1-N9 (N9: bypass erased) all detected, 3 runs byte-identical; audit-only, 11x11 UNKNOWN",
 "stats": {
  "additions": 2225,
  "deletions": 0
 },
 "files": [
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "status": "added",
   "additions": 3,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/README.md",
   "status": "added",
   "additions": 140,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/structural-audit.txt",
   "status": "added",
   "additions": 96,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/output/window-audit-data-149-kit6.json",
   "status": "added",
   "additions": 721,
   "deletions": 0
  },
  {
   "filename": "research/experiments/n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host/scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
   "status": "added",
   "additions": 1180,
   "deletions": 0
  },
  {
   "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-5-one-hundred-forty-ninth-host.md",
   "status": "added",
   "additions": 85,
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
    # the bound's own parent link: bound -> 71ce8c48 (a second-side
    # commit), NOT the chain exit (new bypass shape vs kit 6)
    if w[data["bound"]][1] != "71ce8c48deb52d2da17df8b8d629da06bf08e1ff":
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
    by = recs_by_sha(data)
    m = [x for x in data["merges"] if x["merge"].startswith(m8)][0]
    net = {}
    for sc in m["side_commits"]:
        for f in by[sc]["files"]:
            e = net.setdefault(f["filename"],
                               {"additions": 0, "deletions": 0})
            e["additions"] += f["additions"]
            e["deletions"] += f["deletions"]
    mf = {f["filename"]: f for f in by[m["merge"]]["files"]}
    if set(mf) != set(net):
        return False
    for k in net:
        if mf[k]["additions"] != net[k]["additions"] \
           or mf[k]["deletions"] != net[k]["deletions"]:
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
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    off = data["window"]["commits"]
    winset = {c["sha"] for c in data["commit_records"]}
    if len(set(hw[:off])) != off or set(hw[:off]) != winset:
        return False
    if hw[off] != data["bound"]:
        return False
    n = min(len(hw) - off, len(bw))
    return hw[off:off + n] == bw[:n] and n >= 15


def separation_ok(data):
    kit_ns = {
        "1ed17999": "n11-closeout-window-structural-audit-6-one-hundred-forty-ninth-host",
        "7696dafb": "n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host",
        "5ec13ec2": "n11-149th-kit1-second-host-verification-one-hundred-forty-eighth-host",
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
            if len(parts) >= 3 and parts[0] == "research" \
               and parts[1] == "experiments":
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
    return (data["bound_commit_record"] == KIT7_HEAD_RECORD
            and data["kit7_dataset_sha256_at_head"] == KIT7_DATASET_SHA256)


def main():
    print("n11 149th host kit 8: structural closeout chain audit of the")
    print("window (e8a6f2de, 1ed17999] - 5 commits, 1 merge, second")
    print("bound-bypass window of the series (chain exits to 386610a2,")
    print("a merge two windows back; bound reached only via the merge")
    print("second side, a DEEP second side of 4 commits spanning the")
    print("previous two windows, carried as bound_commit_record +")
    print("merge_second_side_records)")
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
               "scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py",
               "output/window-audit-data-149-kit8.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-149-kit8.json"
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
          and DATA["bound"] == "e8a6f2de04c1ef5dec1943f505708c8f9711e883"
          and DATA["chain_exit"]
          == "386610a290f310611a36724d0549665092e1ad5a"
          and DATA["chain_exit"] != DATA["bound"])
    check("1.4 continuity: bound record == kit 7 head record; kit 7",
          continuity_ok(DATA))

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (9/9 incl bound+side)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived (5 window records only)",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward exit",
          chain_dates_ok(DATA))
    check("3.2 author == committer (9/9)", authors_ok(DATA))
    check("3.3 all 9 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links + exit link (bypass) + bound parent link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of the merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge b923c724 diff == 4-commit deep second side net "
          "(2db7c4d6+22fd58ed+71ce8c48+e8a6f2de)",
          merge_signature_ok(DATA, "b923c724"))
    check("5.3 content probe consistent with first-parent conclusion",
          probes_ok(DATA), f"{len(DATA['probes'])} probe")

    # [6] ancestry
    check("6.1 window [0:5], bound at 5, bound walk continuation (15), "
          "deepest 0f4e1c30",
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
    t["commit_records"][2]["committer_date"] = "2026-12-06T08:31:30Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][
        "7696dafbb6e957c41365c3ceb77c36ed0e59a6d5"][1] = "0" * 40
    check("9.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][3]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff signature detected",
          not merge_signature_ok(t, "b923c724"))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][10] = "1" * 40
    check("9.N6 tampered ancestry position detected", not ancestry_ok(t))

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
    t["merge_second_side_records"][0]["files"][2]["additions"] += 1
    check("9.N10 tampered second-side record breaks merge signature",
          not merge_signature_ok(t, "b923c724"))

    t = copy.deepcopy(DATA)
    t["merges"].append({"merge": DATA["head"], "first_parent": "a" * 40,
                        "second_parent": "b" * 40,
                        "common_ancestor": "c" * 40, "side_commits": []})
    check("9.N11 fake merge injection detected", not merge_walks_ok(t))

    t = copy.deepcopy(DATA)
    t["bound_commit_record"]["msg_head"] += "x"
    check("9.N12 broken kit 7 continuity pin detected",
          not continuity_ok(t))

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
