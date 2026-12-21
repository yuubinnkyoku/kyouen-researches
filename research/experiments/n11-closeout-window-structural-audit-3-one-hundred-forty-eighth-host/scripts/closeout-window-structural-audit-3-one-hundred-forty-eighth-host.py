"""Structural closeout chain audit of the window (451ff71a, 23801146]
on main of yuubinnkyoku/kyouen-researches, performed by the 148th host
(third kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

This is the first closeout window in the audit series that contains
MERGE COMMITS (3 of them). The window is the 14-commit set between the
previous closeout head 451ff71a (exclusive) and 23801146 (inclusive):
a 10-commit first-parent spine plus 4 side-arm commits brought in by
the merges. All facts were collected live from main via the connector
API on 2026-12-06 and are embedded below; this driver is offline and
re-derives every aggregate from the embedded per-file data, then
exercises negative controls on tampered copies.

Merge-aware methodology (new in this kit, recorded for future hosts):
- A sha-scoped list_commits walk returns commits in git-log (date)
  order, NOT first-parent order. For a non-merge commit the next walk
  entry is its only parent. For a MERGE the next walk entry is merely
  the NEWER of the two parents: for 437caaa6 the walk-next entry
  (95886868) is the SECOND parent, and the first parent (2e0c6e0c)
  appears one position later. Walk-next therefore does NOT determine
  the first parent of a merge.
- First-parent determination uses three independent signals:
  (a) walk(M, perPage=3) yields both parents as the next two entries
      (both are newer than the rest of the ancestry in this window);
  (b) diff signature: GitHub's get_commit stats/files for a merge are
      the diff against the FIRST parent, so the merge's per-file diff
      must equal exactly the second-parent side's net per-file changes
      vs the common ancestor (re-derived from the side commits' own
      records);
  (c) content probes: a file added on the second-parent side is absent
      at the first parent, present at the second-side commit, and
      present in the merge result (get_file_contents at pinned shas).

The three merges characterized:
  32062f52 = merge(first bf3e4eeb, second-side b8443670 from 97d463ac)
  2e0c6e0c = merge(first e35112e7, second-side 2ccc042c -> 49e8327e
                  from 32062f52)
  437caaa6 = merge(first 2e0c6e0c, second-side 95886868 from 49e8327e)
The spine (first-parent chain of the head): 23801146 -> fbcb75d2 ->
437caaa6 -> 2e0c6e0c -> e35112e7 -> 32062f52 -> bf3e4eeb -> 97d463ac
-> 3b48810a -> a6926edc -> 451ff71a (bound).

API zero-value omission convention (established live): the connector
omits falsy numeric fields; per-file deletions are derived as
changes - additions, absent additions/changes mean 0, absent stats
deletions mean 0.

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant)
  [1] window shape: 14 commits (10 spine + 4 side), bound/head,
      all shas distinct
  [2] arithmetic: per-commit per-file sums equal the recorded stats
      (14/14); window aggregates re-derived (68 / 27235 / 34)
  [3] dates: spine committer dates strictly increasing,
      author == committer on all 14, all 14 dates distinct
  [4] adjacency: non-merge spine walk-next links, side-arm links,
      bound link (merges deferred to [5])
  [5] merge characterization x3: both parents in walk(M,3);
      diff signature equals the second side's net changes; probe
      results consistent with the first-parent conclusion; the
      walk-order trap on 437caaa6 verified explicitly
  [6] ancestry: head walk (50) contains the bound walk (35) as an
      exact prefix at offset 14; deepest compared 41a01626
  [7] kit separation: every path in a research namespace; each
      commit touches at most 2 experiment dirs
  [8] blob pins: 11 README/item git blob sha1s at the head,
      API sha == independent local recomputation
  [9] negative controls N1-N8 (each must break its check)
  [10] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "9af29c297ad9bd8e2b578bf332b8873f5690ead3a5076e08a6f7bf879ffe4fde"

DATA = json.loads(r"""
{
 "collected_at_utc": "2026-12-06",
 "main_head_at_collection": "23801146",
 "bound": "451ff71a3c75e5faaf1edbc57e725823b0846785",
 "head": "238011469ab974d5ddedb9233558f01796992eb8",
 "window": {
  "commits": 14,
  "path_instances": 68,
  "adds_sum": 27235,
  "dels_sum": 34
 },
 "spine_head_first": [
  "238011469ab974d5ddedb9233558f01796992eb8",
  "fbcb75d2f3f9f7c53b328191b672df675b9570f8",
  "437caaa6f690771972707a4708961b0edde0e3f6",
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
  "e35112e7a0b5f404fa9de486a24fc015526a7e06",
  "32062f5293776e011c481437ab83811cd0cb2164",
  "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
  "97d463acef314642efc1bdf14075edbf87190449",
  "3b48810add9e37a6ab0d3be6c33b46b5efddbe14",
  "a6926edc7d103da3c17b3978343a34107379275d"
 ],
 "side_arms": {
  "b8443670ac8f3b7eedbe7a313017fe661f4dc11e": "97d463acef314642efc1bdf14075edbf87190449",
  "2ccc042c662e7510237d29594cd1c082b6e2f9db": "32062f5293776e011c481437ab83811cd0cb2164",
  "49e8327e404df2f654fccf6fd175844ab67d22ff": "2ccc042c662e7510237d29594cd1c082b6e2f9db",
  "95886868e1a6b19c70242dba947a791f21da6f10": "49e8327e404df2f654fccf6fd175844ab67d22ff"
 },
 "merges": {
  "32062f5293776e011c481437ab83811cd0cb2164": {
   "first_parent": "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
   "second_parent_side": [
    "b8443670ac8f3b7eedbe7a313017fe661f4dc11e"
   ],
   "common_ancestor": "97d463acef314642efc1bdf14075edbf87190449"
  },
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44": {
   "first_parent": "e35112e7a0b5f404fa9de486a24fc015526a7e06",
   "second_parent_side": [
    "2ccc042c662e7510237d29594cd1c082b6e2f9db",
    "49e8327e404df2f654fccf6fd175844ab67d22ff"
   ],
   "common_ancestor": "32062f5293776e011c481437ab83811cd0cb2164"
  },
  "437caaa6f690771972707a4708961b0edde0e3f6": {
   "first_parent": "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
   "second_parent_side": [
    "95886868e1a6b19c70242dba947a791f21da6f10"
   ],
   "common_ancestor": "49e8327e404df2f654fccf6fd175844ab67d22ff"
  }
 },
 "commits": [
  {
   "sha": "a6926edc7d103da3c17b3978343a34107379275d",
   "author_date": "2026-12-06T06:54:27Z",
   "committer_date": "2026-12-06T06:54:27Z",
   "msg_head": "n11 147th host kit 3: structural closeout chain audit of the window (a630ca6c, 451ff71a] - 9 commits, 97 path-instances, addsSum 29830 / delsSum 17, arithmetic 9/9, linear parent chain, ancestry 35/35, 5 blob pins, verifier 3x byte-identical (md5 8d5baafe...), FAILURES: 0 - publish kit + session log",
   "stats": {
    "additions": 1247
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host/MANIFEST-sha256",
     "status": "added",
     "additions": 2,
     "changes": 2
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host/README.md",
     "status": "added",
     "additions": 97,
     "changes": 97
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host/output/structural-audit.txt",
     "status": "added",
     "additions": 46,
     "changes": 46
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host/scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py",
     "status": "added",
     "additions": 1024,
     "changes": 1024
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host.md",
     "status": "added",
     "additions": 78,
     "changes": 78
    }
   ]
  },
  {
   "sha": "3b48810add9e37a6ab0d3be6c33b46b5efddbe14",
   "author_date": "2026-12-06T07:05:09Z",
   "committer_date": "2026-12-06T07:05:09Z",
   "msg_head": "K1729: Q(4,q) の完成予想 (m=1..q すべて存在) を立て、q=7 の負の校正を K1717 に記録",
   "stats": {
    "additions": 283,
    "deletions": 3
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     "status": "modified",
     "additions": 5,
     "changes": 5
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/q7_line_m3.log",
     "status": "added",
     "additions": 4,
     "changes": 4
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/q7_point_m3.log",
     "status": "modified",
     "additions": 2,
     "changes": 2
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q2.json",
     "status": "added",
     "additions": 102,
     "changes": 102
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_line_m3.json",
     "status": "added",
     "additions": 20,
     "changes": 20
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_point_m3.json",
     "status": "added",
     "additions": 20,
     "changes": 20
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 3,
     "changes": 3
    },
    {
     "filename": "research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md",
     "status": "modified",
     "additions": 20,
     "changes": 23
    },
    {
     "filename": "research/knowledge/items/K1729-q4q-complete-m-ovoid-spectrum-conjecture.md",
     "status": "added",
     "additions": 107,
     "changes": 107
    }
   ]
  },
  {
   "sha": "97d463acef314642efc1bdf14075edbf87190449",
   "author_date": "2026-12-06T07:06:28Z",
   "committer_date": "2026-12-06T07:06:28Z",
   "msg_head": "K1716 (7): spread を q=3,5 で全数 — 36 個・300 個、互いに素な 2 本は 0 組",
   "stats": {
    "additions": 164,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/README.md",
     "status": "modified",
     "additions": 3,
     "changes": 3
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/spreads_small_q.json",
     "status": "added",
     "additions": 20,
     "changes": 20
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/spreads.py",
     "status": "added",
     "additions": 123,
     "changes": 123
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 15,
     "changes": 15
    },
    {
     "filename": "research/knowledge/items/K1729-q4q-complete-m-ovoid-spectrum-conjecture.md",
     "status": "modified",
     "additions": 3,
     "changes": 4
    }
   ]
  },
  {
   "sha": "b8443670ac8f3b7eedbe7a313017fe661f4dc11e",
   "author_date": "2026-12-06T07:07:51Z",
   "committer_date": "2026-12-06T07:07:51Z",
   "msg_head": "q5 mu(4,21)=mu(4,22)=16 (K0857/K1197 deficient nonexistence + 16-stone witnesses 7/7 geometric PASS) + m=20 upper bound corrected to 15 (K0833 SAT witness s4x20q5_rowY3, not K1501) + K1641 update + honest negative (outer15 not maximal on 4x20)",
   "stats": {
    "additions": 340,
    "deletions": 8
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/README.md",
     "status": "added",
     "additions": 107,
     "changes": 107
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "changes": 5
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/negative_outer15_m20.json",
     "status": "added",
     "additions": 1,
     "changes": 1
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/verify_result.json",
     "status": "added",
     "additions": 1,
     "changes": 1
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/witnesses.jsonl",
     "status": "added",
     "additions": 8,
     "changes": 8
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/scripts/verify_witness_q5.py",
     "status": "added",
     "additions": 127,
     "changes": 127
    },
    {
     "filename": "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md",
     "status": "modified",
     "additions": 49,
     "changes": 57
    },
    {
     "filename": "research/log/2026-12-06-q5-mu-m21-m22-16-and-m20-upper-bound.md",
     "status": "added",
     "additions": 42,
     "changes": 42
    }
   ]
  },
  {
   "sha": "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
   "author_date": "2026-12-06T07:12:21Z",
   "committer_date": "2026-12-06T07:12:21Z",
   "msg_head": "K1716 (8): q=3 の厳密な個数を完全探索で確定 — 点側 0/432/0、直線側 36/324/36",
   "stats": {
    "additions": 468,
    "deletions": 1
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/enumerate_exact.py",
     "status": "added",
     "additions": 133,
     "changes": 133
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/enum_q3.json",
     "status": "added",
     "additions": 310,
     "changes": 310
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/enum_q5.log",
     "status": "added",
     "additions": 2,
     "changes": 2
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 23,
     "changes": 24
    }
   ]
  },
  {
   "sha": "32062f5293776e011c481437ab83811cd0cb2164",
   "author_date": "2026-12-06T07:12:33Z",
   "committer_date": "2026-12-06T07:12:33Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 340,
    "deletions": 8
   },
   "files": [
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/README.md",
     "status": "added",
     "additions": 107,
     "changes": 107
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "changes": 5
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/negative_outer15_m20.json",
     "status": "added",
     "additions": 1,
     "changes": 1
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/verify_result.json",
     "status": "added",
     "additions": 1,
     "changes": 1
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/output/witnesses.jsonl",
     "status": "added",
     "additions": 8,
     "changes": 8
    },
    {
     "filename": "research/experiments/four-row-q5-mu-m21-m22-20261206/scripts/verify_witness_q5.py",
     "status": "added",
     "additions": 127,
     "changes": 127
    },
    {
     "filename": "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md",
     "status": "modified",
     "additions": 49,
     "changes": 57
    },
    {
     "filename": "research/log/2026-12-06-q5-mu-m21-m22-16-and-m20-upper-bound.md",
     "status": "added",
     "additions": 42,
     "changes": 42
    }
   ]
  },
  {
   "sha": "2ccc042c662e7510237d29594cd1c082b6e2f9db",
   "author_date": "2026-12-06T07:15:56Z",
   "committer_date": "2026-12-06T07:15:56Z",
   "msg_head": "n11 148th host kit 1: second-host verification of the 147th kit 1 (closeout chain audit window (2f90acb9, a630ca6c]) - payload 4/4+log sha256-exact, verifier re-run x2 byte-identical (md5 304b93df), live re-collection at 451ff71a: chain 139/139, stats 746/746 path-instances, parents 139/139, ancestry 961/961 both sides, blobs 21/21 both refs, controls T1-T6 + external mirror tamper - publish kit + session log",
   "stats": {
    "additions": 10592
   },
   "files": [
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "changes": 5
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 147,
     "changes": 147
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/live-recol-148.json",
     "status": "added",
     "additions": 9798,
     "changes": 9798
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 55,
     "changes": 55
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 499,
     "changes": 499
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 88,
     "changes": 88
    }
   ]
  },
  {
   "sha": "49e8327e404df2f654fccf6fd175844ab67d22ff",
   "author_date": "2026-12-06T07:17:14Z",
   "committer_date": "2026-12-06T07:17:14Z",
   "msg_head": "K1728 experiment addendum: CRT mask-decomposition hunter script (exact maxhits for structured product moduli via component hit-mask AND + antichain pruning; DFS over prime-power products with disclosed prune/time-cap; sanity-anchored to published 63/441/693 values) - published during FS outage, rerun-diff deferred",
   "stats": {
    "additions": 321
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/maskhunt.js",
     "status": "added",
     "additions": 321,
     "changes": 321
    }
   ]
  },
  {
   "sha": "e35112e7a0b5f404fa9de486a24fc015526a7e06",
   "author_date": "2026-12-06T07:17:25Z",
   "committer_date": "2026-12-06T07:17:25Z",
   "msg_head": "enumerate_exact: 例の保存上限を分離 (個数は常に厳密) + q=5 line m=1 = 300 で校正",
   "stats": {
    "additions": 18,
    "deletions": 8
   },
   "files": [
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/enumerate_exact.py",
     "status": "modified",
     "additions": 12,
     "changes": 20
    },
    {
     "filename": "research/experiments/w3q-both-sides-spectrum-20261206/output/enum_q5_line.log",
     "status": "added",
     "additions": 2,
     "changes": 2
    },
    {
     "filename": "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md",
     "status": "modified",
     "additions": 4,
     "changes": 4
    }
   ]
  },
  {
   "sha": "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
   "author_date": "2026-12-06T07:17:32Z",
   "committer_date": "2026-12-06T07:17:32Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 10913
   },
   "files": [
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 5,
     "changes": 5
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 147,
     "changes": 147
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/live-recol-148.json",
     "status": "added",
     "additions": 9798,
     "changes": 9798
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 55,
     "changes": 55
    },
    {
     "filename": "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 499,
     "changes": 499
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/maskhunt.js",
     "status": "added",
     "additions": 321,
     "changes": 321
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 88,
     "changes": 88
    }
   ]
  },
  {
   "sha": "95886868e1a6b19c70242dba947a791f21da6f10",
   "author_date": "2026-12-06T07:17:43Z",
   "committer_date": "2026-12-06T07:17:43Z",
   "msg_head": "K1728 experiment addendum: maskhunt run records W=17..20 - h(17)<=8 via M=208593=3^2*7^2*11*43, h(18)<=8 via 360297=3^2*7^2*19*43, h(19),h(20)<=9 via 1323=3^3*7^2; witnesses double-verified (component-wise + single-QR0(M)); DFS exhaustive at W=17/19/20 (prune disclosed), W=18 time-capped; console captures transcribed during FS outage, rerun-diff deferred",
   "stats": {
    "additions": 101
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/maskhunt-w17-20.txt",
     "status": "added",
     "additions": 101,
     "changes": 101
    }
   ]
  },
  {
   "sha": "437caaa6f690771972707a4708961b0edde0e3f6",
   "author_date": "2026-12-06T07:17:54Z",
   "committer_date": "2026-12-06T07:17:54Z",
   "msg_head": "Merge remote-tracking branch 'origin/main'",
   "stats": {
    "additions": 101
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/output/maskhunt-w17-20.txt",
     "status": "added",
     "additions": 101,
     "changes": 101
    }
   ]
  },
  {
   "sha": "fbcb75d2f3f9f7c53b328191b672df675b9570f8",
   "author_date": "2026-12-06T07:18:34Z",
   "committer_date": "2026-12-06T07:18:34Z",
   "msg_head": "K1728 addendum 4: single modulus reaches the Vieta-side target at w=17..20 too (CRT mask-decomposition hunter: exact maxhits for structured product moduli; W=17: 8 via M=208593=3^2*7^2*11*43, W=18: 8 via 360297=3^2*7^2*19*43, W=19,20: 9 via 1323=3^3*7^2; witnesses double-verified) - band now w=9..20, previous certificate-work-essential assessment retracted; published during FS outage via GitHub-only path (Python cross-check, rerun-diff, W=16 sub-8 hunt deferred, disclosed) - README addendum 2 + item + log + MANIFEST",
   "stats": {
    "additions": 92,
    "deletions": 5
   },
   "files": [
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/MANIFEST-sha256",
     "status": "modified",
     "additions": 3,
     "changes": 4
    },
    {
     "filename": "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md",
     "status": "modified",
     "additions": 41,
     "changes": 41
    },
    {
     "filename": "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md",
     "status": "modified",
     "additions": 6,
     "changes": 10
    },
    {
     "filename": "research/log/2026-12-06-six-row-occupied-row-bound-mod9.md",
     "status": "modified",
     "additions": 42,
     "changes": 42
    }
   ]
  },
  {
   "sha": "238011469ab974d5ddedb9233558f01796992eb8",
   "author_date": "2026-12-06T07:25:41Z",
   "committer_date": "2026-12-06T07:25:41Z",
   "msg_head": "n11 148th host kit 2: second-host verification of the 147th host kit 3 (closeout window audit (a630ca6c, 451ff71a]) - mirror sha256-exact, verifier 2x byte-identical (output == published, d4edd187...), live re-collection 9 commits / 97 path-instances / 9 parents / 35 ancestry / 5 blob pins (triple agreement) all equal, driver 25 gates ALL PASS, N1-N7 detected - publish kit + session log",
   "stats": {
    "additions": 2255
   },
   "files": [
    {
     "filename": "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "changes": 3
    },
    {
     "filename": "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/README.md",
     "status": "added",
     "additions": 97,
     "changes": 97
    },
    {
     "filename": "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/output/live-recol-148-kit2.json",
     "status": "added",
     "additions": 949,
     "changes": 949
    },
    {
     "filename": "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/output/second-host-verification.txt",
     "status": "added",
     "additions": 39,
     "changes": 39
    },
    {
     "filename": "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py",
     "status": "added",
     "additions": 1106,
     "changes": 1106
    },
    {
     "filename": "research/log/2026-12-06-n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host.md",
     "status": "added",
     "additions": 61,
     "changes": 61
    }
   ]
  }
 ],
 "walk_next": {
  "a6926edc7d103da3c17b3978343a34107379275d": "451ff71a3c75e5faaf1edbc57e725823b0846785",
  "3b48810add9e37a6ab0d3be6c33b46b5efddbe14": "a6926edc7d103da3c17b3978343a34107379275d",
  "97d463acef314642efc1bdf14075edbf87190449": "3b48810add9e37a6ab0d3be6c33b46b5efddbe14",
  "b8443670ac8f3b7eedbe7a313017fe661f4dc11e": "97d463acef314642efc1bdf14075edbf87190449",
  "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64": "97d463acef314642efc1bdf14075edbf87190449",
  "32062f5293776e011c481437ab83811cd0cb2164": "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
  "2ccc042c662e7510237d29594cd1c082b6e2f9db": "32062f5293776e011c481437ab83811cd0cb2164",
  "49e8327e404df2f654fccf6fd175844ab67d22ff": "2ccc042c662e7510237d29594cd1c082b6e2f9db",
  "e35112e7a0b5f404fa9de486a24fc015526a7e06": "32062f5293776e011c481437ab83811cd0cb2164",
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44": "e35112e7a0b5f404fa9de486a24fc015526a7e06",
  "95886868e1a6b19c70242dba947a791f21da6f10": "49e8327e404df2f654fccf6fd175844ab67d22ff",
  "437caaa6f690771972707a4708961b0edde0e3f6": "95886868e1a6b19c70242dba947a791f21da6f10",
  "fbcb75d2f3f9f7c53b328191b672df675b9570f8": "437caaa6f690771972707a4708961b0edde0e3f6",
  "238011469ab974d5ddedb9233558f01796992eb8": "fbcb75d2f3f9f7c53b328191b672df675b9570f8"
 },
 "merge_walks": {
  "32062f5293776e011c481437ab83811cd0cb2164": [
   "32062f5293776e011c481437ab83811cd0cb2164",
   "bf3e4eeb61c08408ea733c49f59b95fc2aa99d64",
   "b8443670ac8f3b7eedbe7a313017fe661f4dc11e"
  ],
  "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44": [
   "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44",
   "e35112e7a0b5f404fa9de486a24fc015526a7e06",
   "49e8327e404df2f654fccf6fd175844ab67d22ff"
  ],
  "437caaa6f690771972707a4708961b0edde0e3f6": [
   "437caaa6f690771972707a4708961b0edde0e3f6",
   "95886868e1a6b19c70242dba947a791f21da6f10",
   "2e0c6e0c0e51c7ea3e2b4bad642c281361704f44"
  ]
 },
 "head_walk": [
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
  "451ff71a3c75e5faaf1edbc57e725823b0846785",
  "105e91b0a18beffb61a5e0d74164fd8acff696d2",
  "33dea4ebe4aeee4707cf71074b7754773c3a9724",
  "8aed750190989a687bd95d1326eddd991415c6a3",
  "23fcffd42c75987ce72671293713d9556b1bb3ec",
  "572b55bd28d44be90ec2a300afda383de861cc7f",
  "14c627ca0211bc38954e7cb612e1cae3230525b3",
  "80e3be102ca5fd2822842f98819bcacb1c226a06",
  "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0",
  "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
  "1a21d957529112c8c8fc52e960e42b1c3532754d",
  "c89b090459525890e3b59b533c429e559925f6a1",
  "b84a0cdcdb599929f2eae34a03fd4448b0992f11",
  "c4a81e923eb9ead3b3873b7bf18226fe5ceb233f",
  "e7d1e80cb2968f63c93f181d63f44f097cf5ae00",
  "827910520eb01b9f63acc8a5c6c6831266a5d18d",
  "7e4dd208c615eb9dfe403ee34a6ef8db70f52448",
  "24892fd721bf800224bdbda14fdfdd828d71cba5",
  "a3a26db3cafb0047528ecd0875000ded02b126a1",
  "0bb034d17243f6d222f6a416d0f5e63a7ec68864",
  "c8dd5c0e0326e3272d3141561d5964eb3090d6d3",
  "bb27ff8885cde9f02dbcd0a0c9dc1f9b8d035e47",
  "d7f060eec0fd0b9779d71ba1ae17a01a3de58642",
  "ff2009b4b2f0f55db3611e000407961091626020",
  "711213daae4db3fc60dd51dd1aa0c2d29ec988c5",
  "cde165108f145bbcb2a4cca26a232be7ee6871c2",
  "ad235b3c1f432f5718296e8ccc807c28d4bbbe9f",
  "d8e3391935728313f1ead8687a93de1a2a7fb66e",
  "2095b70ffa60462865f56754b748e83fa5fce3ff",
  "bf5018d952f7f1204017c03311135849480e0e89",
  "1012e06940073d90e0cf4752a56acd8927113670",
  "a412d1bff32443e1d50a9fe0929d1db3594739b3",
  "5e1994e17dccaef032ba5d7286d0aa7d472b16ea",
  "841c57299c84b3f06184dae0426f7c976a29eee5",
  "41a0162674d8ef01009e1fb0d352d2c858417b3c",
  "b83c3b690d12088752cfe6e5b665260b30a10c5d"
 ],
 "bound_walk": [
  "451ff71a3c75e5faaf1edbc57e725823b0846785",
  "105e91b0a18beffb61a5e0d74164fd8acff696d2",
  "33dea4ebe4aeee4707cf71074b7754773c3a9724",
  "8aed750190989a687bd95d1326eddd991415c6a3",
  "23fcffd42c75987ce72671293713d9556b1bb3ec",
  "572b55bd28d44be90ec2a300afda383de861cc7f",
  "14c627ca0211bc38954e7cb612e1cae3230525b3",
  "80e3be102ca5fd2822842f98819bcacb1c226a06",
  "998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0",
  "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
  "1a21d957529112c8c8fc52e960e42b1c3532754d",
  "c89b090459525890e3b59b533c429e559925f6a1",
  "b84a0cdcdb599929f2eae34a03fd4448b0992f11",
  "c4a81e923eb9ead3b3873b7bf18226fe5ceb233f",
  "e7d1e80cb2968f63c93f181d63f44f097cf5ae00",
  "827910520eb01b9f63acc8a5c6c6831266a5d18d",
  "7e4dd208c615eb9dfe403ee34a6ef8db70f52448",
  "24892fd721bf800224bdbda14fdfdd828d71cba5",
  "a3a26db3cafb0047528ecd0875000ded02b126a1",
  "0bb034d17243f6d222f6a416d0f5e63a7ec68864",
  "c8dd5c0e0326e3272d3141561d5964eb3090d6d3",
  "bb27ff8885cde9f02dbcd0a0c9dc1f9b8d035e47",
  "d7f060eec0fd0b9779d71ba1ae17a01a3de58642",
  "ff2009b4b2f0f55db3611e000407961091626020",
  "711213daae4db3fc60dd51dd1aa0c2d29ec988c5",
  "cde165108f145bbcb2a4cca26a232be7ee6871c2",
  "ad235b3c1f432f5718296e8ccc807c28d4bbbe9f",
  "d8e3391935728313f1ead8687a93de1a2a7fb66e",
  "2095b70ffa60462865f56754b748e83fa5fce3ff",
  "bf5018d952f7f1204017c03311135849480e0e89",
  "1012e06940073d90e0cf4752a56acd8927113670",
  "a412d1bff32443e1d50a9fe0929d1db3594739b3",
  "5e1994e17dccaef032ba5d7286d0aa7d472b16ea",
  "841c57299c84b3f06184dae0426f7c976a29eee5",
  "41a0162674d8ef01009e1fb0d352d2c858417b3c"
 ],
 "probes": [
  {
   "path": "four-row-q5-mu-m21-m22-20261206/README.md",
   "sha": "bf3e4eeb",
   "expect": "absent",
   "status": "absent",
   "apiSha": ""
  },
  {
   "path": "four-row-q5-mu-m21-m22-20261206/README.md",
   "sha": "b8443670",
   "expect": "present",
   "status": "present",
   "apiSha": "3ec89da65f8e"
  },
  {
   "path": "n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
   "sha": "e35112e7",
   "expect": "absent",
   "status": "absent",
   "apiSha": ""
  },
  {
   "path": "n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md",
   "sha": "49e8327e",
   "expect": "present",
   "status": "present",
   "apiSha": "6abcf67fc921"
  },
  {
   "path": "output/maskhunt-w17-20.txt",
   "sha": "2e0c6e0c",
   "expect": "absent",
   "status": "absent",
   "apiSha": ""
  },
  {
   "path": "output/maskhunt-w17-20.txt",
   "sha": "95886868",
   "expect": "present",
   "status": "present",
   "apiSha": "09a309d2e714"
  },
  {
   "path": "output/maskhunt-w17-20.txt",
   "sha": "437caaa6",
   "expect": "present",
   "status": "present",
   "apiSha": "09a309d2e714"
  },
  {
   "path": "output/enum_q3.json",
   "sha": "b8443670",
   "expect": "absent",
   "status": "absent",
   "apiSha": ""
  }
 ],
 "blob_pins": {
  "research/experiments/four-row-q5-mu-m21-m22-20261206/README.md": {
   "api_sha_at_head": "3ec89da65f8e0793b7094d03275b85973d4fc9d2",
   "local_git_blob_sha1": "3ec89da65f8e0793b7094d03275b85973d4fc9d2"
  },
  "research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/README.md": {
   "api_sha_at_head": "6abcf67fc9215bcc1ddcbf605a8c67082ef55324",
   "local_git_blob_sha1": "6abcf67fc9215bcc1ddcbf605a8c67082ef55324"
  },
  "research/experiments/n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host/README.md": {
   "api_sha_at_head": "127724ac3f0244127f49ff5ce3b7c70fff969012",
   "local_git_blob_sha1": "127724ac3f0244127f49ff5ce3b7c70fff969012"
  },
  "research/experiments/n11-closeout-window-structural-audit-2-one-hundred-forty-seventh-host/README.md": {
   "api_sha_at_head": "e4c544277aec736ef1b4aa0921ebfd7d061694a1",
   "local_git_blob_sha1": "e4c544277aec736ef1b4aa0921ebfd7d061694a1"
  },
  "research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md": {
   "api_sha_at_head": "26d841943cfb9350a88672f011aedc4f7bd6090c",
   "local_git_blob_sha1": "26d841943cfb9350a88672f011aedc4f7bd6090c"
  },
  "research/experiments/w3q-both-sides-spectrum-20261206/README.md": {
   "api_sha_at_head": "5899a1c3902ba88bd7554bf13ac4ddcea424420f",
   "local_git_blob_sha1": "5899a1c3902ba88bd7554bf13ac4ddcea424420f"
  },
  "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md": {
   "api_sha_at_head": "959e247759b82c1bd81504ccd004b6063acb0658",
   "local_git_blob_sha1": "959e247759b82c1bd81504ccd004b6063acb0658"
  },
  "research/knowledge/items/K1716-w3q-both-sides-spectrum-q2-q3-q5.md": {
   "api_sha_at_head": "126ca3a9d30898bdde1d3d16fb9c59bb745e8428",
   "local_git_blob_sha1": "126ca3a9d30898bdde1d3d16fb9c59bb745e8428"
  },
  "research/knowledge/items/K1717-w37-two-cover-and-q47-two-ovoid.md": {
   "api_sha_at_head": "779a9c476f8e5ca3b0f1e6ed766bc4b453912d9d",
   "local_git_blob_sha1": "779a9c476f8e5ca3b0f1e6ed766bc4b453912d9d"
  },
  "research/knowledge/items/K1728-six-row-mod9-occupied-row-bound.md": {
   "api_sha_at_head": "04022afcaf06140eaa24dba3b3d3dcd742fb4720",
   "local_git_blob_sha1": "04022afcaf06140eaa24dba3b3d3dcd742fb4720"
  },
  "research/knowledge/items/K1729-q4q-complete-m-ovoid-spectrum-conjecture.md": {
   "api_sha_at_head": "00768f3398e3a168f957ec39807892bddca8eff3",
   "local_git_blob_sha1": "00768f3398e3a168f957ec39807892bddca8eff3"
  }
 }
}
""")

failures = []


def check(name, ok, detail=""):
    print(f"[{name}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def sha256f(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


HEX40 = re.compile(r"^[0-9a-f]{40}$")


def norm_file(f):
    a = f.get("additions")
    a = 0 if a is None else a
    c = f.get("changes")
    d = (c - a) if c is not None else 0
    return {"filename": f["filename"], "status": f["status"],
            "additions": a, "deletions": d}


def norm_commit(c):
    return {
        "sha": c["sha"],
        "author_date": c["author_date"],
        "committer_date": c["committer_date"],
        "msg_head": c["msg_head"],
        "stats": {"additions": c["stats"]["additions"],
                  "deletions": c["stats"].get("deletions") or 0},
        "files": [norm_file(f) for f in c["files"]],
    }


def by_sha(data, s8):
    for c in data["commits"]:
        if c["sha"].startswith(s8):
            return c
    raise KeyError(s8)


def nfiles(data, s8):
    return norm_commit(by_sha(data, s8))["files"]


def per_commit_sums_ok(data):
    for c in data["commits"]:
        n = norm_commit(c)
        a = sum(f["additions"] for f in n["files"])
        d = sum(f["deletions"] for f in n["files"])
        if a != n["stats"]["additions"] or d != n["stats"]["deletions"]:
            return False
    return True


def aggregates(data):
    files = [f for c in data["commits"] for f in norm_commit(c)["files"]]
    return (len(files),
            sum(f["additions"] for f in files),
            sum(f["deletions"] for f in files))


def spine_dates_ok(data):
    # spine is head-first: committer dates must strictly DECREASE along the list
    spine = data["spine_head_first"]
    ds = [by_sha(data, s[:8])["committer_date"] for s in spine]
    return all(ds[i] > ds[i + 1] for i in range(len(ds) - 1))


def authors_ok(data):
    return all(c["author_date"] == c["committer_date"] for c in data["commits"])


def dates_distinct(data):
    ds = [c["committer_date"] for c in data["commits"]]
    return len(set(ds)) == len(ds)


def adjacency_ok(data):
    spine = data["spine_head_first"]
    merges = set(m[:8] for m in data["merges"])
    # non-merge spine links + bound link (spine and walk_next use full shas)
    for i in range(len(spine) - 1):
        child, parent = spine[i], spine[i + 1]
        if child[:8] in merges:
            continue  # handled by merge characterization
        if data["walk_next"][child] != parent:
            return False
    if data["walk_next"][spine[-1]] != data["bound"]:
        return False
    # side-arm links (full shas)
    for s, p in data["side_arms"].items():
        if data["walk_next"][s] != p:
            return False
    return True


def merge_signature_ok(data, m8):
    m = data["merges"][ [k for k in data["merges"] if k.startswith(m8)][0] ]
    side_files = []
    for s in m["second_parent_side"]:
        side_files.extend(nfiles(data, s[:8]))
    mf = nfiles(data, m8)
    key = lambda x: (x["filename"], x["status"], x["additions"], x["deletions"])
    return sorted(map(key, mf)) == sorted(map(key, side_files))


def merge_walks_ok(data):
    for mk, m in data["merges"].items():
        w = data["merge_walks"][mk]
        if len(w) < 3 or w[0] != mk:
            return False
        pair = {w[1], w[2]}
        expected = {m["first_parent"], m["second_parent_side"][-1]}
        if pair != expected:
            return False
    return True


def probes_ok(data):
    # each probe's recorded status must match its structural expectation
    for p in data["probes"]:
        if p["status"] != p["expect"]:
            return False
    return True


def walk_trap_ok(data):
    # 437caaa6: walk-next (perPage=2) is the SECOND parent, not the first
    mk = [k for k in data["merges"] if k.startswith("437caaa6")][0]
    m = data["merges"][mk]
    return (data["walk_next"][mk] == m["second_parent_side"][-1]
            and data["walk_next"][mk] != m["first_parent"])


def ancestry_ok(data):
    hw, bw = data["head_walk"], data["bound_walk"]
    if len(hw) != 50 or len(bw) != 35:
        return False
    off = data["window"]["commits"]
    if hw[0] != data["head"] or hw[off] != data["bound"]:
        return False
    return hw[off:off + 35] == bw


def separation_ok(data):
    pat = re.compile(r"^research/(experiments/[^/]+/|knowledge/items/|log/)")
    for c in data["commits"]:
        expdirs = set()
        for f in c["files"]:
            if not pat.match(f["filename"]):
                return False
            m = re.match(r"^research/experiments/([^/]+)/", f["filename"])
            if m:
                expdirs.add(m.group(1))
        if len(expdirs) > 2:
            return False
    return True


def pins_ok(data):
    for p, rec in data["blob_pins"].items():
        if not HEX40.match(rec["api_sha_at_head"]):
            return False
        if rec["api_sha_at_head"] != rec["local_git_blob_sha1"]:
            return False
    return len(data["blob_pins"]) == 11


def main():
    print("n11 148th host kit 3: structural closeout chain audit of the")
    print("window (451ff71a, 23801146] - 14 commits, 3 merges")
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
               "scripts/closeout-window-structural-audit-3-one-hundred-forty-eighth-host.py",
               "output/window-audit-data-148-kit3.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-148-kit3.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commits"]]
    spine_set = set(s[:8] for s in DATA["spine_head_first"])
    side_set = set(s[:8] for s in DATA["side_arms"])
    check("1.1 window has 14 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 14, str(len(shas)))
    check("1.2 spine (10) + side arms (4) partition the window",
          len(spine_set) == 10 and len(side_set) == 4
          and spine_set.isdisjoint(side_set)
          and spine_set | side_set == set(s[:8] for s in shas))
    check("1.3 head/bound recorded",
          DATA["head"] == shas[-1] and DATA["bound"] == "451ff71a3c75e5faaf1edbc57e725823b0846785")

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (14/14)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = aggregates(DATA)
    check("2.2 window aggregates re-derived",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"], w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 spine committer dates strictly increasing", spine_dates_ok(DATA))
    check("3.2 author == committer (14/14)", authors_ok(DATA))
    check("3.3 all 14 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 non-merge spine links + side-arm links + bound link",
          adjacency_ok(DATA))

    # [5] merge characterization
    check("5.1 both parents of each merge in walk(M, perPage=3)",
          merge_walks_ok(DATA))
    check("5.2 merge 32062f52 diff == b8443670 side net changes",
          merge_signature_ok(DATA, "32062f52"))
    check("5.3 merge 2e0c6e0c diff == 2ccc042c+49e8327e side net changes",
          merge_signature_ok(DATA, "2e0c6e0c"))
    check("5.4 merge 437caaa6 diff == 95886868 side net changes",
          merge_signature_ok(DATA, "437caaa6"))
    check("5.5 content probes consistent with first-parent conclusions",
          probes_ok(DATA), f"{len(DATA['probes'])} probes")
    check("5.6 walk-order trap on 437caaa6 verified (walk-next is the second parent)",
          walk_trap_ok(DATA))

    # [6] ancestry
    check("6.1 head walk prefix at offset 14, deepest 41a01626",
          ancestry_ok(DATA), DATA["bound_walk"][34][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; <=2 experiment dirs per commit",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (11/11)",
          pins_ok(DATA), str(len(DATA["blob_pins"])))

    # [9] negative controls
    t = copy.deepcopy(DATA)
    t["commits"][0]["files"][0]["additions"] = \
        (t["commits"][0]["files"][0].get("additions") or 0) + 1
    check("9.N1 tampered per-file addition detected", not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commits"][5]["files"][0]
    pi2, _, _ = aggregates(t)
    check("9.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commits"][13]["committer_date"] = "2026-12-06T06:00:00Z"
    check("9.N3 tampered spine date detected", not spine_dates_ok(t))

    t = copy.deepcopy(DATA)
    b8full = [k for k in t["walk_next"] if k.startswith("b8443670")][0]
    t["walk_next"][b8full] = "0" * 40
    check("9.N4 broken side-arm link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    for c in t["commits"]:
        if c["sha"].startswith("32062f52"):
            for f in c["files"]:
                if f.get("additions"):
                    f["additions"] += 1
                    if f.get("changes") is not None:
                        f["changes"] += 1
    check("9.N5 tampered merge diff signature detected",
          not merge_signature_ok(t, "32062f52"))

    t = copy.deepcopy(DATA)
    t["head_walk"][20] = "1" * 40
    check("9.N6 tampered ancestry position detected", not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    k = sorted(t["blob_pins"])[0]
    t["blob_pins"][k]["local_git_blob_sha1"] = "2" * 40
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
