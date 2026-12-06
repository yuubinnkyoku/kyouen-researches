"""Structural closeout chain audit of the window (fe859c39, 22fd58ed]
on main of yuubinnkyoku/kyouen-researches, performed by the 149th host
(sixth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

This is the third merge-bearing closeout window in the audit series
and the FIRST WITH A BOUND BYPASS: the 6-commit first-parent chain of
the head (22fd58ed -> 2db7c4d6 -> 386610a2 -> b48ab02e -> f3683529 ->
bd6c4f00) does NOT reach the bound fe859c39; it exits to 43e45348,
the bound's own parent. The bound is reached only through the side
arm 34aa3cae (-> fe859c39), and the merge f3683529 brings the bound
itself back into the first-parent line: its second side consists of
the bound commit fe859c39 plus 34aa3cae, from the common ancestor
43e45348. Consequently this window's dataset carries the bound's own
commit record (bound_commit_record) so the merge diff signature can
be re-derived offline; the bound record is excluded from the window
aggregates. The second merge, 386610a2, folds in the side arm
fc481cbd (148th kit 5 push) -> ba680fa3 (149th kit 4 push) from the
common ancestor f3683529.

Window: 9 commits = 6 chain + 3 side arms, 2 merges. All facts were
collected live from main via the connector API on 2026-12-06
(sha-pinned at the kit 5 push 22fd58ed, the main HEAD at collection)
and are embedded below; this driver is offline and re-derives every
aggregate from the embedded per-file data, then exercises negative
controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
here): a sha-scoped list_commits walk returns commits in date order,
NOT first-parent order. For a MERGE the walk(M, perPage=3) shows both
parents as the next two entries (newer first); in THIS window the
walk-next happens to be the FIRST parent for both merges, so the
first-parent determination rests on the independent signals:
  (a) diff signature: GitHub's get_commit stats/files for a merge are
      the diff against the FIRST parent, so the merge's per-file diff
      must equal exactly the second-parent side's net per-file changes
      vs the common ancestor (re-derived from the side commits' own
      records);
  (b) content probes: a file added on the second-parent side is absent
      at the first parent, present at the second-side commit, and
      present in the merge result (get_file_contents at pinned shas).

The two merges characterized:
  f3683529 = merge(first bd6c4f00, second-side fe859c39 -> 34aa3cae
                  from common ancestor 43e45348)
             diff +758/-9, 10 files == fe859c39 (+745/-0, 6) +
             34aa3cae (+13/-9, 4). The bound commit is on the second
             side; its record is carried as bound_commit_record.
  386610a2 = merge(first b48ab02e, second-side fc481cbd -> ba680fa3
                  from common ancestor f3683529)
             diff +13607/-0, 12 files == fc481cbd (+2973/-0, 6) +
             ba680fa3 (+10634/-0, 6)

The bypass makes probe-0 the series' first probe whose second-side
file was added by the BOUND commit itself: the 148th kit 4 README
(fe859c39's own payload) is absent at bd6c4f00 on the bypassing chain,
present at 34aa3cae and at the merge f3683529.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
additions/deletions and absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 9 commits (6 chain + 3 side), bound/head/chain
      exit, all shas distinct, chain exit != bound (bypass recorded)
  [2] arithmetic: per-file sums equal the recorded stats (10/10
      including the bound record); window aggregates re-derived from
      the 9 window records only (52 / 30931 / 20)
  [3] dates: chain committer dates strictly decreasing toward the
      chain exit, author == committer on all 10, all 10 dates
      distinct
  [4] adjacency: non-merge chain walk-next links, the chain exit link
      (bd6c4f00 -> 43e45348, NOT the bound), side-arm links, the
      bound's own parent link (fe859c39 -> 43e45348)
  [5] merge characterization x2: both parents in walk(M,3); diff
      signature equals the second side's net changes; probe results
      consistent with the first-parent conclusion
  [6] ancestry: head walk (25) shows the 9 window commits first, the
      bound at offset 9, then the bound walk (15) as an exact
      continuation; 15 positions compared, deepest 80e5564e
  [7] namespace hygiene: every path under research/; each kit
      publishing commit touches only its own new experiment dir plus
      one log file; math-lane commits touch existing dirs (disclosed
      in-place updates)
  [8] blob pins: 11 git blob sha1s at the head, API sha == local
      recomputation
  [9] negative controls N1-N9 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "8730baf206981bf655f8fdbed1c2aa0a93a0848eaf2c1e25c372cd999abc53b3"

DATA = json.loads(r"""{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "22fd58edd7bd588efab3b941863654d28d2eef8a",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 149th host kit 5 push (main HEAD at collection); window fixed as (fe859c39, 22fd58ed]. First window in the audit series with a bound bypass: the first-parent chain exits to 43e45348 (the bound's own parent), not to the bound; the bound fe859c39 is reached only through the side arm 34aa3cae. The merge f3683529 brings the bound itself back into the first-parent line, so its second side includes the bound commit (recorded separately as bound_commit_record).",
 "bound": "fe859c391786ae3714530cf98c2fe9fb1e03c960",
 "head": "22fd58edd7bd588efab3b941863654d28d2eef8a",
 "window": {
  "commits": 9,
  "chain": 6,
  "side": 3,
  "path_instances": 52,
  "adds_sum": 30931,
  "dels_sum": 20
 },
 "chain_head_first": [
  "22fd58edd7bd588efab3b941863654d28d2eef8a",
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
  "386610a290f310611a36724d0549665092e1ad5a",
  "b48ab02e674bdf4f06dbe36baf1d666d10487943",
  "f368352942c75e66b75fccff1351f51fd91b098f",
  "bd6c4f00bde7299cfb5ae72705b8477584d56686"
 ],
 "chain_exit": "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
 "side_arms": [
  "ba680fa3b372f2ba9582427f63713b2018d53a5e",
  "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965"
 ],
 "commit_records": [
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
   "sha": "386610a290f310611a36724d0549665092e1ad5a",
   "author_date": "2026-12-06T08:14:48Z",
   "committer_date": "2026-12-06T08:14:48Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 13607,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 104,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit4.json",
     "status": "added",
     "additions": 9824,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 60,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 572,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 119,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/output/window-audit-data-148-kit5.json",
     "status": "added",
     "additions": 1146,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1586,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 69,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 75,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "b48ab02e674bdf4f06dbe36baf1d666d10487943",
   "author_date": "2026-12-06T08:14:45Z",
   "committer_date": "2026-12-06T08:14:45Z",
   "msg_head": "q=4 で gfext を外部照合: K1688 (独立実装) と同じ 17/34/51/68、両側一致",
   "stats": {
    "additions": 463,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q4_ff.json",
     "status": "added",
     "additions": 458,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 5,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "ba680fa3b372f2ba9582427f63713b2018d53a5e",
   "author_date": "2026-12-06T08:09:06Z",
   "committer_date": "2026-12-06T08:09:06Z",
   "msg_head": "n11 149th host kit 4: second-host verification of the 148th kit 1 (closeout chain audit (2f90acb9, a630ca6c]): triple agreement on chain/139 commits/746 paths/139 parents/961 ancestry/21 blobs, driver x2 byte-identical to published capture, FAILURES: 0. 11x11 empty board UNKNOWN.",
   "stats": {
    "additions": 10634,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 104,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit4.json",
     "status": "added",
     "additions": 9824,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 60,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 572,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 69,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
   "author_date": "2026-12-06T08:07:13Z",
   "committer_date": "2026-12-06T08:07:13Z",
   "msg_head": "n11 148th host kit 5: structural closeout chain audit of the window (23801146, fe859c39] - 15 commits (10 spine + 5 side), 4 merges characterized by diff signature + probes (both-parents-share-parent concurrent-push pattern on c2ffea74/43e45348), 106 path-instances, addsSum 14744, ancestry prefix at offset 15, 11 blob pins; audit-only, 11x11 UNKNOWN",
   "stats": {
    "additions": 2973,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 119,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/output/window-audit-data-148-kit5.json",
     "status": "added",
     "additions": 1146,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1586,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 75,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "f368352942c75e66b75fccff1351f51fd91b098f",
   "author_date": "2026-12-06T08:04:52Z",
   "committer_date": "2026-12-06T08:04:52Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 758,
    "deletions": 9
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/README.md",
     "status": "modified",
     "additions": 4,
     "deletions": 3
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/counts_m4_13.txt",
     "status": "modified",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 4,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 115,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/live-trees-148-kit4.json",
     "status": "added",
     "additions": 217,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 45,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 292,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1730-four-row-q5-full-row-16-mstar-7.md",
     "status": "modified",
     "additions": 5,
     "deletions": 4
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 72,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-q5-full-row-16-mstar-7-l3-erratum.md",
     "status": "modified",
     "additions": 3,
     "deletions": 2
    }
   ]
  },
  {
   "sha": "bd6c4f00bde7299cfb5ae72705b8477584d56686",
   "author_date": "2026-12-06T08:04:50Z",
   "committer_date": "2026-12-06T08:04:50Z",
   "msg_head": "GF(p^m) を実装して W(3,q) を全素数冪に拡張 (q=8 が構成可能に)",
   "stats": {
    "additions": 347,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/gfext.py",
     "status": "added",
     "additions": 166,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/spectrum_mip_ff.py",
     "status": "added",
     "additions": 162,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 19,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
   "author_date": "2026-12-06T08:03:30Z",
   "committer_date": "2026-12-06T08:03:30Z",
   "msg_head": "K1730 addendum: サイズ 16 クラスの厳密個数 m=12 = 7,790,070,066（nodes 121,532,400・2342.9s）を追加 — m=4..12 完了・m=13 は計算中",
   "stats": {
    "additions": 13,
    "deletions": 9
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/README.md",
     "status": "modified",
     "additions": 4,
     "deletions": 3
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/counts_m4_13.txt",
     "status": "modified",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1730-four-row-q5-full-row-16-mstar-7.md",
     "status": "modified",
     "additions": 5,
     "deletions": 4
    },
    {
     "filename": "research/log/2026-12-06-q5-full-row-16-mstar-7-l3-erratum.md",
     "status": "modified",
     "additions": 3,
     "deletions": 2
    }
   ]
  }
 ],
 "bound_commit_record": {
  "sha": "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "author_date": "2026-12-06T07:59:21Z",
  "committer_date": "2026-12-06T07:59:21Z",
  "msg_head": "n11 148th host kit 4: second-host verification of the 147th host kit 2 (139th kit 1 second-host verification + payload repair, K1716/K1717); 147th driver 2x unchanged byte-identical with published capture, 139th post-repair capture re-derived on a third host, live tree pins 8+33 blob sha1, tamper propagation 6-gate rejection; audit-only, 11x11 UNKNOWN",
  "stats": {
   "additions": 745,
   "deletions": 0
  },
  "files": [
   {
    "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
    "status": "added",
    "additions": 4,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
    "status": "added",
    "additions": 115,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/live-trees-148-kit4.json",
    "status": "added",
    "additions": 217,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
    "status": "added",
    "additions": 45,
    "deletions": 0
   },
   {
    "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py",
    "status": "added",
    "additions": 292,
    "deletions": 0
   },
   {
    "filename": "research/log/2026-12-06-n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host.md",
    "status": "added",
    "additions": 72,
    "deletions": 0
   }
  ]
 },
 "walks_perPage3": {
  "22fd58edd7bd588efab3b941863654d28d2eef8a": [
   "22fd58edd7bd588efab3b941863654d28d2eef8a",
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "386610a290f310611a36724d0549665092e1ad5a"
  ],
  "2db7c4d6134ec047df911bb4f3dfa03d75378c0e": [
   "2db7c4d6134ec047df911bb4f3dfa03d75378c0e",
   "386610a290f310611a36724d0549665092e1ad5a",
   "b48ab02e674bdf4f06dbe36baf1d666d10487943"
  ],
  "386610a290f310611a36724d0549665092e1ad5a": [
   "386610a290f310611a36724d0549665092e1ad5a",
   "b48ab02e674bdf4f06dbe36baf1d666d10487943",
   "ba680fa3b372f2ba9582427f63713b2018d53a5e"
  ],
  "b48ab02e674bdf4f06dbe36baf1d666d10487943": [
   "b48ab02e674bdf4f06dbe36baf1d666d10487943",
   "f368352942c75e66b75fccff1351f51fd91b098f",
   "bd6c4f00bde7299cfb5ae72705b8477584d56686"
  ],
  "ba680fa3b372f2ba9582427f63713b2018d53a5e": [
   "ba680fa3b372f2ba9582427f63713b2018d53a5e",
   "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
   "f368352942c75e66b75fccff1351f51fd91b098f"
  ],
  "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9": [
   "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
   "f368352942c75e66b75fccff1351f51fd91b098f",
   "bd6c4f00bde7299cfb5ae72705b8477584d56686"
  ],
  "f368352942c75e66b75fccff1351f51fd91b098f": [
   "f368352942c75e66b75fccff1351f51fd91b098f",
   "bd6c4f00bde7299cfb5ae72705b8477584d56686",
   "34aa3cae55840afe51a5a39f5b25a724ff8e4965"
  ],
  "bd6c4f00bde7299cfb5ae72705b8477584d56686": [
   "bd6c4f00bde7299cfb5ae72705b8477584d56686",
   "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "947a0bdfbae707e534e7736ac1e63aee55e7f3cc"
  ],
  "34aa3cae55840afe51a5a39f5b25a724ff8e4965": [
   "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
   "fe859c391786ae3714530cf98c2fe9fb1e03c960",
   "43e45348c87ac8e4a55f893fb4d98ca19477bf6f"
  ],
  "fe859c391786ae3714530cf98c2fe9fb1e03c960": [
   "fe859c391786ae3714530cf98c2fe9fb1e03c960",
   "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "947a0bdfbae707e534e7736ac1e63aee55e7f3cc"
  ]
 },
 "merges": [
  {
   "merge": "f368352942c75e66b75fccff1351f51fd91b098f",
   "first_parent": "bd6c4f00bde7299cfb5ae72705b8477584d56686",
   "second_parent": "34aa3cae55840afe51a5a39f5b25a724ff8e4965",
   "common_ancestor": "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "side_commits": [
    "fe859c391786ae3714530cf98c2fe9fb1e03c960",
    "34aa3cae55840afe51a5a39f5b25a724ff8e4965"
   ]
  },
  {
   "merge": "386610a290f310611a36724d0549665092e1ad5a",
   "first_parent": "b48ab02e674bdf4f06dbe36baf1d666d10487943",
   "second_parent": "ba680fa3b372f2ba9582427f63713b2018d53a5e",
   "common_ancestor": "f368352942c75e66b75fccff1351f51fd91b098f",
   "side_commits": [
    "fc481cbd09e09cbd6da1bc57cdb49e61f970e1a9",
    "ba680fa3b372f2ba9582427f63713b2018d53a5e"
   ]
  }
 ],
 "probes": [
  {
   "merge": "f368352942c75e66b75fccff1351f51fd91b098f",
   "file": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directo"
   },
   "at_second_parent": {
    "present": true,
    "len": 6282
   },
   "at_merge": {
    "present": true,
    "len": 6282
   },
   "sp_bytes_eq_mg": true
  },
  {
   "merge": "386610a290f310611a36724d0549665092e1ad5a",
   "file": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does not point to a file or directo"
   },
   "at_second_parent": {
    "present": true,
    "len": 5481
   },
   "at_merge": {
    "present": true,
    "len": 5481
   },
   "sp_bytes_eq_mg": true
  }
 ],
 "head_walk_perPage25": [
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
  "50493fa5fadae3afd7961b480d087d0a433840f9",
  "d3a6bf70864eb16442cd98e829e6e47b44340699",
  "42e62ba0cd1dd06425cf908f16617029a2d640f3",
  "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
  "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
  "674a23c20652e0fddc84f8f558c6577232398cab",
  "80e5564e1a769c75095104bf742c64a2708cb287",
  "238011469ab974d5ddedb9233558f01796992eb8"
 ],
 "bound_walk_perPage15": [
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
  "c2ffea745cd0889390fb0db17582cbdce17d1e01",
  "103f0df65b2210571899faa36b37eed488d9f5ec",
  "4055f2a945c7fad0946a8a8570d0459d84b8da67",
  "17ede09545735eef3532d46ba427f3255f492174",
  "50493fa5fadae3afd7961b480d087d0a433840f9",
  "d3a6bf70864eb16442cd98e829e6e47b44340699",
  "42e62ba0cd1dd06425cf908f16617029a2d640f3",
  "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
  "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
  "674a23c20652e0fddc84f8f558c6577232398cab",
  "80e5564e1a769c75095104bf742c64a2708cb287"
 ],
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "6390ebc90534becc2da529ee5f918341fc5fcfd7",
   "first_text": "successfully downloaded text file (SHA: 6390ebc90534becc2da529ee5f918341fc5fcfd7)",
   "local_git_blob_sha1": "6390ebc90534becc2da529ee5f918341fc5fcfd7"
  },
  {
   "path": "research/experiments/n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "d641c06b0231c68d997f1d979163e324ce63142e",
   "first_text": "successfully downloaded text file (SHA: d641c06b0231c68d997f1d979163e324ce63142e)",
   "local_git_blob_sha1": "d641c06b0231c68d997f1d979163e324ce63142e"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/README.md",
   "api_blob_sha1": "36e77278a277908b1df8d45c47992cd0e13a1ea7",
   "first_text": "successfully downloaded text file (SHA: 36e77278a277908b1df8d45c47992cd0e13a1ea7)",
   "local_git_blob_sha1": "36e77278a277908b1df8d45c47992cd0e13a1ea7"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host/MANIFEST-sha256",
   "api_blob_sha1": "2b330a6c98cedc4b8e271c954345b2013d26d132",
   "first_text": "successfully downloaded text file (SHA: 2b330a6c98cedc4b8e271c954345b2013d26d132)",
   "local_git_blob_sha1": "2b330a6c98cedc4b8e271c954345b2013d26d132"
  },
  {
   "path": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "ec644d6102fc5f9fdd34725c94ca64639e8cf479",
   "first_text": "successfully downloaded text file (SHA: ec644d6102fc5f9fdd34725c94ca64639e8cf479)",
   "local_git_blob_sha1": "ec644d6102fc5f9fdd34725c94ca64639e8cf479"
  },
  {
   "path": "research/experiments/n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
   "api_blob_sha1": "d57e7f53a6822ed13984ac2dee690ebb9e4a932a",
   "first_text": "successfully downloaded text file (SHA: d57e7f53a6822ed13984ac2dee690ebb9e4a932a)",
   "local_git_blob_sha1": "d57e7f53a6822ed13984ac2dee690ebb9e4a932a"
  },
  {
   "path": "research/log/2026-12-06-n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "5bf4a6a5d62ef61479fafeb05741fa6d25f1e2a9",
   "first_text": "successfully downloaded text file (SHA: 5bf4a6a5d62ef61479fafeb05741fa6d25f1e2a9)",
   "local_git_blob_sha1": "5bf4a6a5d62ef61479fafeb05741fa6d25f1e2a9"
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host.md",
   "api_blob_sha1": "9ed4259550d785bb67b3221790088b9bd6324bf0",
   "first_text": "successfully downloaded text file (SHA: 9ed4259550d785bb67b3221790088b9bd6324bf0)",
   "local_git_blob_sha1": "9ed4259550d785bb67b3221790088b9bd6324bf0"
  },
  {
   "path": "research/log/2026-12-06-n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host.md",
   "api_blob_sha1": "50e4ca296a5b2aebbd6856eb70194af613e4be7f",
   "first_text": "successfully downloaded text file (SHA: 50e4ca296a5b2aebbd6856eb70194af613e4be7f)",
   "local_git_blob_sha1": "50e4ca296a5b2aebbd6856eb70194af613e4be7f"
  },
  {
   "path": "research/knowledge/items/K1729-p2647-113-lrat-verified-a-1321.md",
   "api_blob_sha1": "3b32b4562b03d88888a2993a017379790b9c754d",
   "first_text": "successfully downloaded text file (SHA: 3b32b4562b03d88888a2993a017379790b9c754d)",
   "local_git_blob_sha1": "3b32b4562b03d88888a2993a017379790b9c754d"
  },
  {
   "path": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q4_ff.json",
   "api_blob_sha1": "b33ad40bef207fea54e23a076cf6d670b4f45b24",
   "first_text": "successfully downloaded text file (SHA: b33ad40bef207fea54e23a076cf6d670b4f45b24)",
   "local_git_blob_sha1": "b33ad40bef207fea54e23a076cf6d670b4f45b24"
  }
 ]
}
""")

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
    return list(data["commit_records"]) + [data["bound_commit_record"]]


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
    # non-merge chain links; the LAST chain commit exits to chain_exit
    for i, s in enumerate(chain):
        if s in merge_shas:
            continue
        nxt = chain[i + 1] if i + 1 < len(chain) else data["chain_exit"]
        if w[s][1] != nxt:
            return False
    # the bypass: the chain exit is NOT the bound
    if data["chain_exit"] == data["bound"]:
        return False
    # side-arm links
    expect = {"ba680fa3": "fc481cbd", "fc481cbd": "f3683529",
              "34aa3cae": "fe859c39"}
    for s8, p8 in expect.items():
        s = [x for x in data["side_arms"] if x.startswith(s8)][0]
        if not w[s][1].startswith(p8):
            return False
    # the bound's own parent link: bound -> chain exit
    if w[data["bound"]][1] != data["chain_exit"]:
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
    # the second side must start at the common ancestor
    for sc in m["side_commits"]:
        w = data["walks_perPage3"][sc]
        if w[1] != m["common_ancestor"] and w[1] not in m["side_commits"]:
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
        # the probed file must belong to the second side's changes
        side_files = set()
        for sc in m["side_commits"]:
            side_files |= {f["filename"] for f in by[sc]["files"]}
        if p["file"] not in side_files:
            return False
    return len(data["probes"]) == 2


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
        "22fd58ed": "n11-148th-kit5-second-host-verification-one-hundred-forty-ninth-host",
        "ba680fa3": "n11-148th-kit1-second-host-verification-one-hundred-forty-ninth-host",
        "fc481cbd": "n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host",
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
    return len(data["blob_pins_at_head"]) == 11


def main():
    print("n11 149th host kit 6: structural closeout chain audit of the")
    print("window (fe859c39, 22fd58ed] - 9 commits, 2 merges, first")
    print("bound-bypass window of the series (chain exits to 43e45348,")
    print("the bound's parent; bound reached via side arm 34aa3cae)")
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
               "scripts/closeout-window-structural-audit-5-one-hundred-forty-ninth-host.py",
               "output/window-audit-data-149-kit6.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-149-kit6.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commit_records"]]
    chain_set = set(s[:8] for s in DATA["chain_head_first"])
    side_set = set(s[:8] for s in DATA["side_arms"])
    check("1.1 window has 9 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 9, str(len(shas)))
    check("1.2 chain (6) + side arms (3) partition the window",
          len(chain_set) == 6 and len(side_set) == 3
          and chain_set.isdisjoint(side_set)
          and chain_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound/chain-exit recorded; exit != bound (bypass)",
          DATA["head"] == shas[0]
          and DATA["bound"] == "fe859c391786ae3714530cf98c2fe9fb1e03c960"
          and DATA["chain_exit"]
          == "43e45348c87ac8e4a55f893fb4d98ca19477bf6f"
          and DATA["chain_exit"] != DATA["bound"])

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (10/10 incl bound)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived (9 window records only)",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward exit",
          chain_dates_ok(DATA))
    check("3.2 author == committer (10/10)", authors_ok(DATA))
    check("3.3 all 10 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links + exit link (bypass) + side links + bound link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of each merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge f3683529 diff == fe859c39(bound)+34aa3cae side net",
          merge_signature_ok(DATA, "f3683529"))
    check("5.3 merge 386610a2 diff == fc481cbd+ba680fa3 side net",
          merge_signature_ok(DATA, "386610a2"))
    check("5.4 content probes consistent with first-parent conclusions",
          probes_ok(DATA), f"{len(DATA['probes'])} probes")

    # [6] ancestry
    check("6.1 window [0:9], bound at 9, bound walk continuation (15), "
          "deepest 80e5564e",
          ancestry_ok(DATA), DATA["bound_walk_perPage15"][14][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; kit commits confined to "
          "own namespace + log; <=2 experiment dirs per commit",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (11/11)",
          pins_ok(DATA), str(len(DATA["blob_pins_at_head"])))

    # [9] negative controls
    t = copy.deepcopy(DATA)
    t["commit_records"][0]["files"][0]["additions"] += 1
    check("9.N1 tampered per-file addition detected",
          not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commit_records"][5]["files"][0]
    pi2, _, _ = aggregates(t)
    check("9.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][7]["committer_date"] = "2026-12-06T08:16:00Z"
    check("9.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    sfull = [x for x in t["side_arms"] if x.startswith("ba680fa3")][0]
    t["walks_perPage3"][sfull][1] = "0" * 40
    check("9.N4 broken side-arm link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][6]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff signature detected",
          not merge_signature_ok(t, "f3683529"))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][20] = "1" * 40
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
