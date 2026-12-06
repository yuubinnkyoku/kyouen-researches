"""Structural closeout chain audit of the window (23801146, fe859c39]
on main of yuubinnkyoku/kyouen-researches, performed by the 148th host
(fifth kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

This is the second merge-bearing closeout window in the audit series:
4 merge commits among 15 (a 10-commit first-parent spine plus 5
side-arm commits brought in by the merges). The window is fixed as
(23801146, fe859c39]: the previous closeout head 23801146 (exclusive)
up to and including fe859c39 (the 148th host kit 4 push). All facts
were collected live from main via the connector API on 2026-12-06 and
are embedded below; this driver is offline and re-derives every
aggregate from the embedded per-file data, then exercises negative
controls on tampered copies.

Merge-aware methodology (established in the 148th host kit 3, applied
here):
- A sha-scoped list_commits walk returns commits in date order, NOT
  first-parent order. For a MERGE the walk(M, perPage=3) shows both
  parents as the next two entries (newer first). In THIS window the
  walk-next happens to be the FIRST parent for all 4 merges (unlike
  kit 3's 437caaa6, where walk-next was the SECOND parent), so the
  first-parent determination again rests on the independent signals:
  (a) diff signature: GitHub's get_commit stats/files for a merge are
      the diff against the FIRST parent, so the merge's per-file diff
      must equal exactly the second-parent side's net per-file changes
      vs the common ancestor (re-derived from the side commits' own
      records);
  (b) content probes: a file added on the second-parent side is absent
      at the first parent, present at the second-side commit, and
      present in the merge result (get_file_contents at pinned shas).

The four merges characterized:
  07d6cacf = merge(first 0cd1084c, second-side 80e5564e -> 674a23c2
                  from common ancestor 23801146)
             diff +3357/-2, 24 files == 80e5564e (+997/-2, 18) +
             674a23c2 (+2360/-0, 6)
  50493fa5 = merge(first d3a6bf70, second-side 42e62ba0 from 07d6cacf)
             diff +376/-0, 5 files == 42e62ba0
  c2ffea74 = merge(first 103f0df6, second-side 4055f2a9 from 17ede095)
             diff +1293/-0, 6 files == 4055f2a9
  43e45348 = merge(first 947a0bdf, second-side 0f4e1c30 from c2ffea74)
             diff +1420/-0, 6 files == 0f4e1c30
The spine (first-parent chain of the head): fe859c39 -> 43e45348 ->
947a0bdf -> c2ffea74 -> 103f0df6 -> 17ede095 -> 50493fa5 -> d3a6bf70
-> 07d6cacf -> 0cd1084c -> 23801146 (bound).
Side arms: 0f4e1c30 (149th kit 3), 4055f2a9 (149th kit 2), 42e62ba0
(149th kit 1), 674a23c2 (148th kit 3) and 80e5564e (K1730/K1641
erratum lane, parent of 674a23c2).

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; per-file deletions
are derived as changes - additions; absent additions/changes mean 0;
absent stats deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 15 commits (10 spine + 5 side), bound/head,
      all shas distinct
  [2] arithmetic: per-commit per-file sums equal the recorded stats
      (15/15); window aggregates re-derived (106 / 14744 / 15)
  [3] dates: spine committer dates strictly decreasing toward the
      bound, author == committer on all 15, all 15 dates distinct
  [4] adjacency: non-merge spine walk-next links, side-arm links,
      bound link (merges deferred to [5])
  [5] merge characterization x4: both parents in walk(M,3); diff
      signature equals the second side's net changes; probe results
      consistent with the first-parent conclusion
  [6] ancestry: head walk (25) contains the bound walk (15) as an
      exact prefix at offset 15; deepest compared bf3e4eeb
  [7] namespace hygiene: every path under research/; each kit commit
      touches only its own new experiment dir plus one log file;
      math-lane commits touch existing dirs (disclosed in-place
      updates)
  [8] blob pins: 11 git blob sha1s at the head, API sha == local
      recomputation
  [9] negative controls N1-N8 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150"

DATA = json.loads(r"""
{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "fe859c391786ae3714530cf98c2fe9fb1e03c960",
 "collection_note": "All facts collected live from main via the connector API; window fixed as (23801146, fe859c39].",
 "bound": "238011469ab974d5ddedb9233558f01796992eb8",
 "head": "fe859c391786ae3714530cf98c2fe9fb1e03c960",
 "window": {
  "commits": 15,
  "spine": 10,
  "side": 5,
  "path_instances": 106,
  "adds_sum": 14744,
  "dels_sum": 15
 },
 "spine_head_first": [
  "fe859c391786ae3714530cf98c2fe9fb1e03c960",
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
  "c2ffea745cd0889390fb0db17582cbdce17d1e01",
  "103f0df65b2210571899faa36b37eed488d9f5ec",
  "17ede09545735eef3532d46ba427f3255f492174",
  "50493fa5fadae3afd7961b480d087d0a433840f9",
  "d3a6bf70864eb16442cd98e829e6e47b44340699",
  "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
  "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1"
 ],
 "side_arms": [
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
  "4055f2a945c7fad0946a8a8570d0459d84b8da67",
  "42e62ba0cd1dd06425cf908f16617029a2d640f3",
  "674a23c20652e0fddc84f8f558c6577232398cab",
  "80e5564e1a769c75095104bf742c64a2708cb287"
 ],
 "commit_records": [
  {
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
  {
   "sha": "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "author_date": "2026-12-06T07:55:40Z",
   "committer_date": "2026-12-06T07:55:40Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 1420,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/output/window-audit-data-149-kit3.json",
     "status": "added",
     "additions": 926,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 356,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 9,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
   "author_date": "2026-12-06T07:55:38Z",
   "committer_date": "2026-12-06T07:55:38Z",
   "msg_head": "q=5 \u306e\u76f4\u7dda\u5074 m=2 \u306f 272 \u500b\u3067\u6253\u3061\u5207\u308a = \u4e0b\u754c\u3067\u3042\u3063\u3066\u500b\u6570\u3067\u306f\u306a\u3044",
   "stats": {
    "additions": 10,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     "status": "modified",
     "additions": 5,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/enum_q5_line.log",
     "status": "modified",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 4,
     "deletions": 1
    }
   ]
  },
  {
   "sha": "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
   "author_date": "2026-12-06T07:45:25Z",
   "committer_date": "2026-12-06T07:45:25Z",
   "msg_head": "n11 149th host kit 3: second-host verification of the 148th host kit 3 (merge-aware closeout window audit (451ff71a, 23801146]) - unchanged verifier 2x byte-identical == published output (868beb2d...), fresh live re-collection all-equal (14 commits / 68 path-instances / walks / merge walks / ancestry / 8 probes / 11 blob pins), merge first-parent characterization independently re-derived from diff signatures, walk-order trap reconfirmed, 32 gates ALL PASS, N1-N5 controls - publish kit + session log",
   "stats": {
    "additions": 1420,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 77,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 49,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/output/window-audit-data-149-kit3.json",
     "status": "added",
     "additions": 926,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 356,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 9,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "author_date": "2026-12-06T07:40:51Z",
   "committer_date": "2026-12-06T07:40:51Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 1293,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 75,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit2.json",
     "status": "added",
     "additions": 859,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 40,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 306,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 10,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "103f0df65b2210571899faa36b37eed488d9f5ec",
   "author_date": "2026-12-06T07:40:50Z",
   "committer_date": "2026-12-06T07:40:50Z",
   "msg_head": "K1716 (8): q=5 \u70b9\u5074 m=1 = 0 \u3092\u5b8c\u5168\u63a2\u7d22\u3067\u7db2\u7f85\u78ba\u8a8d (Thas \u306e\u500b\u6570\u3048\u7248)",
   "stats": {
    "additions": 3,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 3,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "4055f2a945c7fad0946a8a8570d0459d84b8da67",
   "author_date": "2026-12-06T07:39:39Z",
   "committer_date": "2026-12-06T07:39:39Z",
   "msg_head": "n11 149th host kit 2: second-host verification of the 148th host kit 2 (147th kit 3 SH, closeout window (a630ca6c, 451ff71a]) - unchanged 25-gate driver 2x byte-identical == published capture (78b216ee...), fresh live re-collection triple agreement (9 commits / 97 path-instances / parents / walks / ancestry / 5 blob pins all equal), 26 gates ALL PASS, N1-N5 controls, API zero-value omission patterns recorded - publish kit + session log",
   "stats": {
    "additions": 1293,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 75,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/live-recol-149-kit2.json",
     "status": "added",
     "additions": 859,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 40,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 306,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 10,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "17ede09545735eef3532d46ba427f3255f492174",
   "author_date": "2026-12-06T07:37:26Z",
   "committer_date": "2026-12-06T07:37:26Z",
   "msg_head": "K1731 (5): mod 3 \u306e\u5224\u5b9a\u306f\u5168 104,652 \u5bfe\u3067\u6210\u7acb (\u4ee3\u8868 1 \u500b\u3068\u306e\u6bd4\u8f03\u3067\u306f\u306a\u304f\u5b8c\u5168\u306a\u540c\u5024)",
   "stats": {
    "additions": 38,
    "deletions": 6
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/orbit_invariants.py",
     "status": "modified",
     "additions": 20,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/orbit_invariants_q3.json",
     "status": "modified",
     "additions": 10,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1731-w33-orbit-decomposition-two-covers-two-classes.md",
     "status": "modified",
     "additions": 8,
     "deletions": 6
    }
   ]
  },
  {
   "sha": "50493fa5fadae3afd7961b480d087d0a433840f9",
   "author_date": "2026-12-06T07:36:26Z",
   "committer_date": "2026-12-06T07:36:26Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 376,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 2,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 98,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 32,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-147th-kit2-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 235,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 9,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "d3a6bf70864eb16442cd98e829e6e47b44340699",
   "author_date": "2026-12-06T07:36:24Z",
   "committer_date": "2026-12-06T07:36:24Z",
   "msg_head": "\u518d\u63a1\u756a: \u81ea\u5206\u306e K1730 \u3092 K1731 \u306b\u79fb\u3059 (\u5225 lane \u306e K1730 \u304c main \u306b\u5148\u306b\u5165\u3063\u305f\u305f\u3081) + q=2 \u306e\u5bfe\u7167",
   "stats": {
    "additions": 48,
    "deletions": 4
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     "status": "modified",
     "additions": 1,
     "deletions": 1
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/orbits_q2.json",
     "status": "added",
     "additions": 35,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 1,
     "deletions": 1
    },
    {
     "filename": "research/knowledge/items/K1731-w33-orbit-decomposition-two-covers-two-classes.md",
     "status": "renamed",
     "additions": 11,
     "deletions": 2
    }
   ]
  },
  {
   "sha": "42e62ba0cd1dd06425cf908f16617029a2d640f3",
   "author_date": "2026-12-06T07:35:30Z",
   "committer_date": "2026-12-06T07:35:30Z",
   "msg_head": "n11 149th host kit 1: second-host verification of the 147th host kit 2 (139th kit 1 w3q second-host + payload repair) - closes the last 147th-kit second-host gap; unchanged 27-check driver re-run vs fresh 33-file mirror139 + fresh 8-file payload mirror, 2x byte-identical, output == published capture (7ccf3372...), 16 gates ALL PASS, T1-T3 controls - publish kit + session log",
   "stats": {
    "additions": 376,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 2,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
     "status": "added",
     "additions": 98,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 32,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/scripts/verify-147th-kit2-second-host-one-hundred-forty-ninth-host.py",
     "status": "added",
     "additions": 235,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host.md",
     "status": "added",
     "additions": 9,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "author_date": "2026-12-06T07:34:18Z",
   "committer_date": "2026-12-06T07:34:18Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 3357,
    "deletions": 2
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/README.md",
     "status": "added",
     "additions": 115,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/MANIFEST-sha256",
     "status": "added",
     "additions": 14,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/catalog_census.txt",
     "status": "added",
     "additions": 13,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/counts_m4_13.txt",
     "status": "added",
     "additions": 8,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/crosscheck_count.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/crosscheck_py.json",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/mstar_witnesses.jsonl",
     "status": "added",
     "additions": 4,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/sample_equivalence.txt",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/verify_result.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/witness_mode_rerun.txt",
     "status": "added",
     "additions": 13,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/build_catalog.py",
     "status": "added",
     "additions": 92,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_count.py",
     "status": "added",
     "additions": 76,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_py.py",
     "status": "added",
     "additions": 103,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/mstar_search.js",
     "status": "added",
     "additions": 188,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/verify_witness_q5.py",
     "status": "added",
     "additions": 127,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 142,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/output/window-audit-data-148-kit3.json",
     "status": "added",
     "additions": 851,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1260,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md",
     "status": "modified",
     "additions": 33,
     "deletions": 2
    },
    {
     "filename": "research/knowledge/items/K1730-four-row-q5-full-row-16-mstar-7.md",
     "status": "added",
     "additions": 112,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 60,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-q5-full-row-16-mstar-7-l3-erratum.md",
     "status": "added",
     "additions": 50,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
   "author_date": "2026-12-06T07:34:16Z",
   "committer_date": "2026-12-06T07:34:16Z",
   "msg_head": "K1730: W(3,3) \u306e\u89e3\u96c6\u5408\u3092 PSp(4,3) \u3067\u5206\u89e3 \u2014 2-cover \u3060\u3051\u304c 162+162 \u306e 2 \u985e\u306b\u5206\u304b\u308c\u308b",
   "stats": {
    "additions": 1008,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     "status": "modified",
     "additions": 26,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/orbit_invariants.py",
     "status": "added",
     "additions": 216,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/orbits.py",
     "status": "added",
     "additions": 136,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/orbit_invariants_q3.json",
     "status": "added",
     "additions": 471,
     "deletions": 0
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/orbits_q3.json",
     "status": "added",
     "additions": 46,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1730-w33-orbit-decomposition-two-covers-two-classes.md",
     "status": "added",
     "additions": 110,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "674a23c20652e0fddc84f8f558c6577232398cab",
   "author_date": "2026-12-06T07:33:30Z",
   "committer_date": "2026-12-06T07:33:30Z",
   "msg_head": "n11 148th host kit 3: structural closeout chain audit of the window (451ff71a, 23801146] - 14 commits (10 spine + 4 side-arm), 3 merges characterized merge-aware (diff signature + content probes; walk-order trap on 437caaa6 documented), 68 path-instances, addsSum 27235 / delsSum 34, ancestry prefix at offset 14, 11 blob pins triple-agreed, driver 31 gates ALL PASS, N1-N8 detected - publish kit + session log",
   "stats": {
    "additions": 2360,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 142,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/output/window-audit-data-148-kit3.json",
     "status": "added",
     "additions": 851,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1260,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 60,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "80e5564e1a769c75095104bf742c64a2708cb287",
   "author_date": "2026-12-06T07:31:27Z",
   "committer_date": "2026-12-06T07:31:27Z",
   "msg_head": "K1730 + K1641 erratum: \u6e80\u884c (4,4,4,4) 16 \u77f3\u5b89\u5168\u914d\u7f6e\u306e\u6700\u5c0f\u5e45 m*=7 \u2014 m=4,5,6 \u5b8c\u5168\u5217\u6319 0 \u4ef6\u30fbm\u22657 witness\uff08\u5e7e\u4f55\u691c\u8a3c 4/4 PASS\uff09\u30fb\u30b5\u30a4\u30ba16\u30af\u30e9\u30b9\u53b3\u5bc6\u500b\u6570 m=7:257\u30fbm=8:38,427\u30fbm=9:2,668,217\u30fbm=10:62,508,741\u30fbm=11:889,258,631\uff08m=12,13 \u306f addendum \u4e88\u5b9a\uff09\u30fb\u03bc(4,m)\u226416 \u5168\u79f0\u30ad\u30e3\u30c3\u30d7\u30fbK1641 L3\u300c16\u77f3\u6e80\u676f\u306f\u5fc5\u305a\u4e0d\u5b89\u5168\u300d\u306f m\u22657 \u3067\u507d\uff08\u03bc \u5024\u306f m=4..22 \u5168\u5e45\u3067\u4e0d\u5909\u30fbm=7..10 \u30d2\u30b9\u30c8\u30b0\u30e9\u30e0\u306e16\u30af\u30e9\u30b9\u53d6\u308a\u3053\u307c\u3057\u3092\u8a02\u6b63\u30fb\u7d4c\u9a13\u5247\u306e \u03bc(4,23) \u4e88\u6e2c\u306f 16 \u3067\u306a\u304f 17 \u306e\u7b97\u8853\u8aa4\u308a\u3092\u8a02\u6b63\uff09",
   "stats": {
    "additions": 997,
    "deletions": 2
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/README.md",
     "status": "added",
     "additions": 115,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/MANIFEST-sha256",
     "status": "added",
     "additions": 14,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/catalog_census.txt",
     "status": "added",
     "additions": 13,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/counts_m4_13.txt",
     "status": "added",
     "additions": 8,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/crosscheck_count.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/crosscheck_py.json",
     "status": "added",
     "additions": 44,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/mstar_witnesses.jsonl",
     "status": "added",
     "additions": 4,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/sample_equivalence.txt",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/verify_result.json",
     "status": "added",
     "additions": 1,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/output/witness_mode_rerun.txt",
     "status": "added",
     "additions": 13,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/build_catalog.py",
     "status": "added",
     "additions": 92,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_count.py",
     "status": "added",
     "additions": 76,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_py.py",
     "status": "added",
     "additions": 103,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/mstar_search.js",
     "status": "added",
     "additions": 188,
     "deletions": 0
    },
    {
     "filename": "research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/verify_witness_q5.py",
     "status": "added",
     "additions": 127,
     "deletions": 0
    },
    {
     "filename": "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md",
     "status": "modified",
     "additions": 33,
     "deletions": 2
    },
    {
     "filename": "research/knowledge/items/K1730-four-row-q5-full-row-16-mstar-7.md",
     "status": "added",
     "additions": 112,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-q5-full-row-16-mstar-7-l3-erratum.md",
     "status": "added",
     "additions": 50,
     "deletions": 0
    }
   ]
  }
 ],
 "walks_perPage3": {
  "fe859c391786ae3714530cf98c2fe9fb1e03c960": [
   "fe859c391786ae3714530cf98c2fe9fb1e03c960",
   "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "947a0bdfbae707e534e7736ac1e63aee55e7f3cc"
  ],
  "43e45348c87ac8e4a55f893fb4d98ca19477bf6f": [
   "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
   "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4"
  ],
  "947a0bdfbae707e534e7736ac1e63aee55e7f3cc": [
   "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
   "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "103f0df65b2210571899faa36b37eed488d9f5ec"
  ],
  "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4": [
   "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
   "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "103f0df65b2210571899faa36b37eed488d9f5ec"
  ],
  "c2ffea745cd0889390fb0db17582cbdce17d1e01": [
   "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "103f0df65b2210571899faa36b37eed488d9f5ec",
   "4055f2a945c7fad0946a8a8570d0459d84b8da67"
  ],
  "103f0df65b2210571899faa36b37eed488d9f5ec": [
   "103f0df65b2210571899faa36b37eed488d9f5ec",
   "17ede09545735eef3532d46ba427f3255f492174",
   "50493fa5fadae3afd7961b480d087d0a433840f9"
  ],
  "4055f2a945c7fad0946a8a8570d0459d84b8da67": [
   "4055f2a945c7fad0946a8a8570d0459d84b8da67",
   "17ede09545735eef3532d46ba427f3255f492174",
   "50493fa5fadae3afd7961b480d087d0a433840f9"
  ],
  "17ede09545735eef3532d46ba427f3255f492174": [
   "17ede09545735eef3532d46ba427f3255f492174",
   "50493fa5fadae3afd7961b480d087d0a433840f9",
   "d3a6bf70864eb16442cd98e829e6e47b44340699"
  ],
  "50493fa5fadae3afd7961b480d087d0a433840f9": [
   "50493fa5fadae3afd7961b480d087d0a433840f9",
   "d3a6bf70864eb16442cd98e829e6e47b44340699",
   "42e62ba0cd1dd06425cf908f16617029a2d640f3"
  ],
  "d3a6bf70864eb16442cd98e829e6e47b44340699": [
   "d3a6bf70864eb16442cd98e829e6e47b44340699",
   "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1"
  ],
  "42e62ba0cd1dd06425cf908f16617029a2d640f3": [
   "42e62ba0cd1dd06425cf908f16617029a2d640f3",
   "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1"
  ],
  "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9": [
   "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
   "674a23c20652e0fddc84f8f558c6577232398cab"
  ],
  "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1": [
   "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
   "238011469ab974d5ddedb9233558f01796992eb8",
   "fbcb75d2f3f9f7c53b328191b672df675b9570f8"
  ],
  "674a23c20652e0fddc84f8f558c6577232398cab": [
   "674a23c20652e0fddc84f8f558c6577232398cab",
   "80e5564e1a769c75095104bf742c64a2708cb287",
   "238011469ab974d5ddedb9233558f01796992eb8"
  ],
  "80e5564e1a769c75095104bf742c64a2708cb287": [
   "80e5564e1a769c75095104bf742c64a2708cb287",
   "238011469ab974d5ddedb9233558f01796992eb8",
   "fbcb75d2f3f9f7c53b328191b672df675b9570f8"
  ]
 },
 "merges": [
  {
   "merge": "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "first_parent": "0cd1084cdccbc79fb25c080abbd7dcce342f4ff1",
   "second_parent": "674a23c20652e0fddc84f8f558c6577232398cab",
   "common_ancestor": "238011469ab974d5ddedb9233558f01796992eb8",
   "side_commits": [
    "80e5564e1a769c75095104bf742c64a2708cb287",
    "674a23c20652e0fddc84f8f558c6577232398cab"
   ]
  },
  {
   "merge": "50493fa5fadae3afd7961b480d087d0a433840f9",
   "first_parent": "d3a6bf70864eb16442cd98e829e6e47b44340699",
   "second_parent": "42e62ba0cd1dd06425cf908f16617029a2d640f3",
   "common_ancestor": "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "side_commits": [
    "42e62ba0cd1dd06425cf908f16617029a2d640f3"
   ]
  },
  {
   "merge": "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "first_parent": "103f0df65b2210571899faa36b37eed488d9f5ec",
   "second_parent": "4055f2a945c7fad0946a8a8570d0459d84b8da67",
   "common_ancestor": "17ede09545735eef3532d46ba427f3255f492174",
   "side_commits": [
    "4055f2a945c7fad0946a8a8570d0459d84b8da67"
   ]
  },
  {
   "merge": "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "first_parent": "947a0bdfbae707e534e7736ac1e63aee55e7f3cc",
   "second_parent": "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4",
   "common_ancestor": "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "side_commits": [
    "0f4e1c307a0577e1f7b99163c64f3c22c6215dd4"
   ]
  }
 ],
 "probes": [
  {
   "merge": "07d6cacf5a6e8add1ac9d4627be3bb762f4b5ab9",
   "file": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does "
   },
   "at_second_parent": {
    "present": true,
    "len": 6969
   },
   "at_merge": {
    "present": true,
    "len": 6969
   }
  },
  {
   "merge": "50493fa5fadae3afd7961b480d087d0a433840f9",
   "file": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does "
   },
   "at_second_parent": {
    "present": true,
    "len": 5080
   },
   "at_merge": {
    "present": true,
    "len": 5080
   }
  },
  {
   "merge": "c2ffea745cd0889390fb0db17582cbdce17d1e01",
   "file": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does "
   },
   "at_second_parent": {
    "present": true,
    "len": 3683
   },
   "at_merge": {
    "present": true,
    "len": 3683
   }
  },
  {
   "merge": "43e45348c87ac8e4a55f893fb4d98ca19477bf6f",
   "file": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "at_first_parent": {
    "present": false,
    "err": "Error: Failed to get file contents. The path does "
   },
   "at_second_parent": {
    "present": true,
    "len": 3823
   },
   "at_merge": {
    "present": true,
    "len": 3823
   }
  }
 ],
 "head_walk_perPage25": [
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
  "238011469ab974d5ddedb9233558f01796992eb8",
  "fbcb75d2f3f9f7c53b328191b672df675b9570f8",
  "437caaa6f690771972707a4708961b0edde0e3f6",
  "95886868e1a6b19c70242dba947a791f21da6f10",
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
  "e35112e7a0b5f404fa9de486a24fc015526a7e06",
  "49e8327e404df2f654fccf6fd175844ab67d22ff",
  "2ccc042c662e7510237d29594cd1c082b6e2f9db",
  "32062f5293776e011c481437ab83811cd0cb2164",
  "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64"
 ],
 "bound_walk_perPage15": [
  "238011469ab974d5ddedb9233558f01796992eb8",
  "fbcb75d2f3f9f7c53b328191b672df675b9570f8",
  "437caaa6f690771972707a4708961b0edde0e3f6",
  "95886868e1a6b19c70242dba947a791f21da6f10",
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
  "e35112e7a0b5f404fa9de486a24fc015526a7e06",
  "49e8327e404df2f654fccf6fd175844ab67d22ff",
  "2ccc042c662e7510237d29594cd1c082b6e2f9db",
  "32062f5293776e011c481437ab83811cd0cb2164",
  "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
  "b8443670ac8f3b7eedbe7a313017fe661f4dc11e",
  "97d463acef314642efc1bdf14075edbf87190449",
  "3b48810add9e37a6ab0d3be6c33b46b5efddbe14",
  "a6926edc7d103da3c17b3978343a34107379275d",
  "451ff71a3c75e5faaf1edbc57e725823b0846785"
 ],
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/README.md",
   "api_blob_sha1": "f8ab630e6910569229f7a68be541f702e85cf93b",
   "first_text": "successfully downloaded text file (SHA: f8ab630e6910569229f7a68be541f702e85cf93b",
   "local_git_blob_sha1": "f8ab630e6910569229f7a68be541f702e85cf93b"
  },
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
   "api_blob_sha1": "24e8885f8e822ecdf34bfd778cd26285445bb001",
   "first_text": "successfully downloaded text file (SHA: 24e8885f8e822ecdf34bfd778cd26285445bb001",
   "local_git_blob_sha1": "24e8885f8e822ecdf34bfd778cd26285445bb001"
  },
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit2-second-host-one-hundred-forty-eighth-host.py",
   "api_blob_sha1": "6611ad2c01336939ba659ae262861aaed5c6fcca",
   "first_text": "successfully downloaded text file (SHA: 6611ad2c01336939ba659ae262861aaed5c6fcca",
   "local_git_blob_sha1": "6611ad2c01336939ba659ae262861aaed5c6fcca"
  },
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
   "api_blob_sha1": "e0bf1bfd51faaf2b291878f2e0b52eda7beac6e7",
   "first_text": "successfully downloaded text file (SHA: e0bf1bfd51faaf2b291878f2e0b52eda7beac6e7",
   "local_git_blob_sha1": "e0bf1bfd51faaf2b291878f2e0b52eda7beac6e7"
  },
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host/output/live-trees-148-kit4.json",
   "api_blob_sha1": "b9c99ab591fd71c3a38a8295984f8a8735af2698",
   "first_text": "successfully downloaded text file (SHA: b9c99ab591fd71c3a38a8295984f8a8735af2698",
   "local_git_blob_sha1": "b9c99ab591fd71c3a38a8295984f8a8735af2698"
  },
  {
   "path": "research/experiments/n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "1c89d64c1eb58eb5bc492d292c152302c4a07569",
   "first_text": "successfully downloaded text file (SHA: 1c89d64c1eb58eb5bc492d292c152302c4a07569",
   "local_git_blob_sha1": "1c89d64c1eb58eb5bc492d292c152302c4a07569"
  },
  {
   "path": "research/experiments/n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "c6725748a607263dd40c47ccecffcf60fda5dcb2",
   "first_text": "successfully downloaded text file (SHA: c6725748a607263dd40c47ccecffcf60fda5dcb2",
   "local_git_blob_sha1": "c6725748a607263dd40c47ccecffcf60fda5dcb2"
  },
  {
   "path": "research/experiments/n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host/README.md",
   "api_blob_sha1": "3ed14aea50cdf06a8de4e474c671a26475eaa3da",
   "first_text": "successfully downloaded text file (SHA: 3ed14aea50cdf06a8de4e474c671a26475eaa3da",
   "local_git_blob_sha1": "3ed14aea50cdf06a8de4e474c671a26475eaa3da"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host/README.md",
   "api_blob_sha1": "56974d352cceba517a421190a7d40df0fa78426c",
   "first_text": "successfully downloaded text file (SHA: 56974d352cceba517a421190a7d40df0fa78426c",
   "local_git_blob_sha1": "56974d352cceba517a421190a7d40df0fa78426c"
  },
  {
   "path": "research/knowledge/items/K1731-w33-orbit-decomposition-two-covers-two-classes.md",
   "api_blob_sha1": "0074a9962349366fb763988c7c062f0dd5492bcf",
   "first_text": "successfully downloaded text file (SHA: 0074a9962349366fb763988c7c062f0dd5492bcf",
   "local_git_blob_sha1": "0074a9962349366fb763988c7c062f0dd5492bcf"
  },
  {
   "path": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
   "api_blob_sha1": "c91d97d16eb67b95e741cfaf7560698861b34542",
   "first_text": "successfully downloaded text file (SHA: c91d97d16eb67b95e741cfaf7560698861b34542",
   "local_git_blob_sha1": "c91d97d16eb67b95e741cfaf7560698861b34542"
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


def recs_by_sha(data):
    return {c["sha"]: c for c in data["commit_records"]}


def per_commit_sums_ok(data):
    for c in data["commit_records"]:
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


def spine_dates_ok(data):
    by = recs_by_sha(data)
    dates = [by[s]["committer_date"] for s in data["spine_head_first"]]
    return all(dates[i] > dates[i + 1] for i in range(len(dates) - 1))


def authors_ok(data):
    return all(c["author_date"] == c["committer_date"]
               for c in data["commit_records"])


def dates_distinct(data):
    ds = [c["committer_date"] for c in data["commit_records"]]
    return len(set(ds)) == len(ds)


def adjacency_ok(data):
    w = data["walks_perPage3"]
    by = recs_by_sha(data)
    merge_shas = {m["merge"] for m in data["merges"]}
    spine = data["spine_head_first"]
    # non-merge spine links: walk-next == next spine entry (or bound)
    for i, s in enumerate(spine):
        if s in merge_shas:
            continue
        nxt = spine[i + 1] if i + 1 < len(spine) else data["bound"]
        if w[s][1] != nxt:
            return False
    # side-arm links
    for s in data["side_arms"]:
        if s in merge_shas:
            return False
        if len(w[s]) < 2:
            return False
        # side-arm parent must be some window commit or the bound
        if w[s][1] not in by and w[s][1] != data["bound"]:
            return False
        if s in merge_shas:
            return False
    # explicit side-arm parents
    expect = {"0f4e1c30": "c2ffea74", "4055f2a9": "17ede095",
              "42e62ba0": "07d6cacf", "674a23c2": "80e5564e",
              "80e5564e": "23801146"}
    for s8, p8 in expect.items():
        s = [x for x in data["side_arms"] if x.startswith(s8)][0]
        if not w[s][1].startswith(p8):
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
        # the probed file must belong to the second side's changes
        side_files = set()
        for sc in m["side_commits"]:
            side_files |= {f["filename"] for f in by[sc]["files"]}
        if p["file"] not in side_files:
            return False
    return len(data["probes"]) == 4


def ancestry_ok(data):
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    off = data["window"]["commits"]
    n = min(len(hw) - off, len(bw))
    return hw[off:off + n] == bw[:n] and n >= 10


def separation_ok(data):
    kit_ns = {
        "fe859c39": "n11-147th-kit2-second-host-verification-one-hundred-forty-eighth-host",
        "674a23c2": "n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host",
        "42e62ba0": "n11-147th-kit2-second-host-verification-one-hundred-forty-ninth-host",
        "4055f2a9": "n11-148th-kit2-second-host-verification-one-hundred-forty-ninth-host",
        "0f4e1c30": "n11-148th-kit3-second-host-verification-one-hundred-forty-ninth-host",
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
    print("n11 148th host kit 5: structural closeout chain audit of the")
    print("window (23801146, fe859c39] - 15 commits, 4 merges")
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
               "scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py",
               "output/window-audit-data-148-kit5.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-148-kit5.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commit_records"]]
    spine_set = set(s[:8] for s in DATA["spine_head_first"])
    side_set = set(s[:8] for s in DATA["side_arms"])
    check("1.1 window has 15 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 15, str(len(shas)))
    check("1.2 spine (10) + side arms (5) partition the window",
          len(spine_set) == 10 and len(side_set) == 5
          and spine_set.isdisjoint(side_set)
          and spine_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound recorded",
          DATA["head"] == shas[0]
          and DATA["bound"] == "238011469ab974d5ddedb9233558f01796992eb8")

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (15/15)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 spine committer dates strictly decreasing toward bound",
          spine_dates_ok(DATA))
    check("3.2 author == committer (15/15)", authors_ok(DATA))
    check("3.3 all 15 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 non-merge spine links + side-arm links + bound link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of each merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge 07d6cacf diff == 80e5564e+674a23c2 side net changes",
          merge_signature_ok(DATA, "07d6cacf"))
    check("5.3 merge 50493fa5 diff == 42e62ba0 side net changes",
          merge_signature_ok(DATA, "50493fa5"))
    check("5.4 merge c2ffea74 diff == 4055f2a9 side net changes",
          merge_signature_ok(DATA, "c2ffea74"))
    check("5.5 merge 43e45348 diff == 0f4e1c30 side net changes",
          merge_signature_ok(DATA, "43e45348"))
    check("5.6 content probes consistent with first-parent conclusions",
          probes_ok(DATA), f"{len(DATA['probes'])} probes")

    # [6] ancestry
    check("6.1 head walk prefix at offset 15, deepest bf3e4eeb",
          ancestry_ok(DATA), DATA["bound_walk_perPage15"][9][:8])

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
    t["commit_records"][5]["committer_date"] = "2026-12-06T06:00:00Z"
    check("9.N3 tampered spine date detected", not spine_dates_ok(t))

    t = copy.deepcopy(DATA)
    sfull = [x for x in t["side_arms"] if x.startswith("674a23c2")][0]
    t["walks_perPage3"][sfull][1] = "0" * 40
    check("9.N4 broken side-arm link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for f in t["commit_records"][11]["files"]:
        if f.get("additions"):
            f["additions"] += 1
    check("9.N5 tampered merge diff signature detected",
          not merge_signature_ok(t, "07d6cacf"))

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
