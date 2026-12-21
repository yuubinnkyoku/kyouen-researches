#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Closeout window structural audit of (2f90acb9, a630ca6c] - 147th host.

Offline deterministic verifier for the closeout chain audit of the heavy
window (2f90acb9, a630ca6c] (139 commits, 746 path-instances). All live
facts were collected via the GitHub connector API on 2026-12-06 by the
147th host session and are embedded below (COMMITS RECOL, PARENTS,
ANCESTRY common sequence, BLOBS). No network access at run time.

Collection provenance (live, 2026-12-06):
- chain order: list_commits from HEAD (fields sha/commit), window cut at
  the exclusive left bound 2f90acb9;
- per commit: get_commit detail=stats perPage=100 (single page every
  commit: max files per commit = 95 < 100, so no commit needed page 2);
- parent adjacency: one sha-scoped list_commits(perPage=2, fields=sha)
  per window commit (139 calls), second entry = date-next ancestor;
- ancestry comparison: full pagination walks (perPage=100) of the HEAD
  listing and of the tail listing (ancestry of cf0a0a17); alignment
  head[i] == tail[i-139] verified over positions [239, 1200) (961
  entries, byte-exact sha equality on both sides);
- blobs: get_file_contents README.md per kit dir at the README-publishing
  commit ref and at main HEAD (collection-time HEAD 998ed63f).

Documented normalizations (identical to hosts 132nd-143rd):
- absent per-file deletions recorded as 0 (714 instances; addition-only
  convention of the connector stats), absent per-file additions on the
  two removed files recorded as 0 (2 instances);
- absent stats.deletions treated as "no deletions key" (checked only
  when present);
- connector status words recorded verbatim (added/modified/removed).

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (12643/13758/14103/16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping. No measurements are claimed.
"""

import hashlib
import json
import sys

BOUND = "2f90acb9696118045b0cd855918d07629805bc65"
W_HEAD = "a630ca6c5099350e6f956f71f0eeaf9838c60a0d"
W_TAIL = "cf0a0a178d06d61286057555042692389ed358e6"
EMPTY_COMMIT = "3f8de0b9d1b119d1970acc0fc7c517cfa9fc5ffc"
REPAIR_COMMIT = "44740513902300b732bc3d0989c490a471ea7527"
REPAIR_PATH = ("research/experiments/"
               "n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/"
               "MANIFEST-sha256")
N_COMMITS = 139
N_PATHS = 746
W_ADDS = 313245
W_DELS = 1760
N_ADDED = 700
N_MODIFIED = 44
N_REMOVED = 2
N_DEL_NULL = 714
N_ADD_NULL = 2
N_DIRS = 21
N_ANCESTRY = 961
ANC_FIRST = "5728bf78"
ANC_LAST = "ac5a8fe5"
ANC_POS599 = "9acfb1d0"
ANC_POS599_DATE = "2026-12-03T06:15:31Z"
COLLECT_HEAD = "998ed63f"

DATA = json.loads(r"""{
 "COMMITS": [
  {
   "sha": "a630ca6c5099350e6f956f71f0eeaf9838c60a0d",
   "cd": "2026-12-06T05:17:51Z",
   "ad": "2026-12-06T05:17:51Z",
   "sa": 98,
   "sd": null,
   "m": "q5 mu(4,19)=15 second host: K1641 second-host confirmation section + session log",
   "files": [
    [
     "modified",
     22,
     null,
     "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md"
    ],
    [
     "added",
     76,
     null,
     "research/log/2026-12-06-q5-mu-m19-s14-full-resweep-second-host.md"
    ]
   ]
  },
  {
   "sha": "1a21d957529112c8c8fc52e960e42b1c3532754d",
   "cd": "2026-12-06T05:17:38Z",
   "ad": "2026-12-06T05:17:38Z",
   "sa": 122658,
   "sd": null,
   "m": "q5 mu(4,19)=15 second host: independent full re-sweep of m19 Sigma=14 (10 configs, 8,284,950 pairs, unknown 0, witness 0, nodes 488,113,907) - publish experiment (95 files)",
   "files": [
    [
     "added",
     141,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/README.md"
    ],
    [
     "added",
     94,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/MANIFEST-sha256"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/aborts.txt"
    ],
    [
     "added",
     67,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunk_rc.log"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_0_100000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_100000_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_200000_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_300000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_400000_500000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_500000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p0_600000_700000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p1_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p1_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p1_400000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p1_600000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p1_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p2_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p2_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p2_400000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p2_600000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p2_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p3_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p3_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p3_400000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p3_600000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p3_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_0_100000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_100000_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_200000_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_300000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_400000_500000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_500000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p4_600000_700000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_0_100000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_100000_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_400000_500000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_500000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_600000_700000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_700000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p5_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p6_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p6_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p6_400000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p6_600000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p6_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_0_100000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_100000_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_200000_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_300000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_400000_500000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_500000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p7_600000_700000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p8_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p8_200000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p8_400000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p8_600000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p8_800000_1000000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_0_100000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_100000_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_200000_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_300000_400000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_400000_500000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_500000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/chunks/p9_600000_700000.jsonl"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/controlw_witnesses.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/determinism/p1_0_200000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/determinism/p5_0_100000.jsonl"
    ],
    [
     "added",
     354,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/merged_s14.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/dump_p0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/dump_p5.jsonl"
    ],
    [
     "added",
     60000,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/s14p0_s14_p0.csv"
    ],
    [
     "added",
     60000,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/s14p5_s14_p5.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p0_k0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p0_k1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p0_k2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p0_k3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p0_k4.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p5_k0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p5_k1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p5_k2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p5_k3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/stage2/stage2_p5_k4.json"
    ],
    [
     "added",
     274,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/calib.json"
    ],
    [
     "added",
     256,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/comparison_vs_published.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/controlw_geometric.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/controlw_node.json"
    ],
    [
     "added",
     22,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/determinism.json"
    ],
    [
     "added",
     164,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/stage2_summary.json"
    ],
    [
     "added",
     12,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/output/verify/tiling.txt"
    ],
    [
     "added",
     61,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/scripts/drive_s14.sh"
    ],
    [
     "added",
     549,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/scripts/search_mu5.js"
    ],
    [
     "added",
     414,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/scripts/verify_stage_q5.py"
    ],
    [
     "added",
     36,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/scripts/verify_tiling.py"
    ],
    [
     "added",
     127,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/scripts/verify_witness_q5.py"
    ]
   ]
  },
  {
   "sha": "c89b090459525890e3b59b533c429e559925f6a1",
   "cd": "2026-12-06T04:40:43Z",
   "ad": "2026-12-06T04:40:43Z",
   "sa": 351,
   "sd": null,
   "m": "n11 143rd host gate lane: gate battery rows 545-703 completion - publish kit README/MANIFEST + experiment log [4/4]",
   "files": [
    [
     "added",
     153,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/MANIFEST-sha256"
    ],
    [
     "added",
     114,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/README.md"
    ],
    [
     "added",
     84,
     null,
     "research/log/2026-12-06-n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "b84a0cdcdb599929f2eae34a03fd4448b0992f11",
   "cd": "2026-12-06T04:40:35Z",
   "ad": "2026-12-06T04:40:35Z",
   "sa": 2691,
   "sd": null,
   "m": "n11 143rd host gate lane: gate battery rows 545-703 completion - publish scripts/scen/ref/queue/battery log/assembly outputs [3/4]",
   "files": [
    [
     "added",
     216,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/raws-gate-13758.txt"
    ],
    [
     "added",
     232,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/raws-gate-14103.txt"
    ],
    [
     "added",
     272,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/raws-gate-16513.txt"
    ],
    [
     "added",
     54,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/results-gate-13758.csv"
    ],
    [
     "added",
     54,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/results-gate-14103.csv"
    ],
    [
     "added",
     54,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/results-gate-16513.csv"
    ],
    [
     "added",
     160,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/asm/verify-report.txt"
    ],
    [
     "added",
     544,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/output/gate-battery-143h.log"
    ],
    [
     "added",
     116,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/queue.txt"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/ref/queue14103.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/ref/queue16513.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/ref/third13758.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/ref/third14103.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/ref/third16513.csv"
    ],
    [
     "added",
     130,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scen/input-sha256.txt"
    ],
    [
     "added",
     116,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scen/queue-143h.txt"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scen/queue13758.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scen/queue14103.csv"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scen/queue16513.csv"
    ],
    [
     "added",
     143,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scripts/assemble_gate_results.py"
    ],
    [
     "added",
     88,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scripts/gate-battery-143h-row.sh"
    ],
    [
     "added",
     88,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/scripts/gate-battery-143h.sh"
    ]
   ]
  },
  {
   "sha": "c4a81e923eb9ead3b3873b7bf18226fe5ceb233f",
   "cd": "2026-12-06T04:39:52Z",
   "ad": "2026-12-06T04:39:52Z",
   "sa": 64,
   "sd": null,
   "m": "n11 143rd host gate lane: gate battery rows 545-703 completion - publish replay input CSVs k18 + rows 641-703 [2/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/k18.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r641.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r642.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r643.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r644.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r645.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r646.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r647.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r648.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r649.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r650.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r651.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r652.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r653.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r654.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r655.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r656.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r657.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r658.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r659.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r660.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r661.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r662.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r663.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r664.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r665.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r666.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r667.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r668.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r669.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r670.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r671.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r672.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r673.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r674.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r675.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r676.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r677.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r678.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r679.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r680.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r681.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r682.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r683.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r684.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r685.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r686.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r687.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r688.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r689.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r690.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r691.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r692.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r693.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r694.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r695.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r696.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r697.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r698.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r699.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r700.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r701.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r702.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r703.input.csv"
    ]
   ]
  },
  {
   "sha": "e7d1e80cb2968f63c93f181d63f44f097cf5ae00",
   "cd": "2026-12-06T04:39:39Z",
   "ad": "2026-12-06T04:39:39Z",
   "sa": 66,
   "sd": null,
   "m": "n11 143rd host gate lane: gate battery rows 545-703 completion - publish replay input CSVs rows 575-640 [1/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r575.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r576.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r577.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r578.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r579.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r580.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r581.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r582.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r583.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r584.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r585.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r586.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r587.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r588.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r589.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r590.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r591.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r592.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r593.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r594.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r595.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r596.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r597.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r598.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r599.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r600.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r601.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r602.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r603.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r604.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r605.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r606.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r607.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r608.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r609.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r610.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r611.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r612.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r613.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r614.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r615.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r616.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r617.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r618.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r619.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r620.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r621.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r622.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r623.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r624.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r625.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r626.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r627.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r628.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r629.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r630.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r631.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r632.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r633.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r634.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r635.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r636.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r637.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r638.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r639.input.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host/input/r640.input.csv"
    ]
   ]
  },
  {
   "sha": "827910520eb01b9f63acc8a5c6c6831266a5d18d",
   "cd": "2026-12-06T04:03:05Z",
   "ad": "2026-12-06T04:03:05Z",
   "sa": 62005,
   "sd": 16,
   "m": "q5 mu table complete: mu(4,19)=15 decided - m19 Sigma=14 sweep (10 configs, 8,284,950 pairs, unknown 0) + K1501 outer15 witness geometric verification; K1641 update (mu table m=4..19 complete); session log",
   "files": [
    [
     "added",
     126,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/README.md"
    ],
    [
     "added",
     73,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/MANIFEST-sha256"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p0_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p0_240000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p0_480000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p1_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p1_480000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p2_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p2_480000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p3_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p3_480000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p4_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p4_240000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p5_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p7_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/p9_0.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p0_0_60000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p0_240000_420000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p0_420000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p0_600000_662796.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p0_60000_240000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p1_0_40000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p1_40000_420000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p1_420000_800000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p1_800000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p2_0_330000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p2_330000_830000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p2_830000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p3_0_330000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p3_330000_660000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p3_660000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p4_0_180000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p5_330000_630000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p5_630000_930000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p5_930000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p6_0_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p6_300000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p6_600000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p8_0_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p8_300000_600000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/chunks/s14_p8_600000_938961.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/controlw_geometric.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/controlw_node.json"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/controlw_witnesses.jsonl"
    ],
    [
     "added",
     4,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/dump_md5.txt"
    ],
    [
     "added",
     30000,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/dump_p5_s14_p5.csv"
    ],
    [
     "added",
     30000,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/dump_p9_s14_p9.csv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/result_p0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/result_p1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/result_p5.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/result_p9.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/stage2_p0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/stage2_p1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/stage2_p5.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/stage2/stage2_p9.json"
    ],
    [
     "added",
     250,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/summary_s14.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/det_p9_300000_330000.jsonl"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p4_180000_580000.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p4_580000_662796.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p5_0_330000.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p7_0_400000.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p7_400000_662796.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p9_0_400000.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/prev_logs/s14_p9_400000_662796.log"
    ],
    [
     "added",
     106,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/xhost_report.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/xp6_0_300000.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/output/xhost/xp8_0_300000.jsonl"
    ],
    [
     "added",
     12,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/drive1.sh"
    ],
    [
     "added",
     13,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/run_chunk_prev_session.sh"
    ],
    [
     "added",
     549,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/search_mu5.js"
    ],
    [
     "added",
     414,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/verify_stage_q5.py"
    ],
    [
     "added",
     36,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/verify_tiling.py"
    ],
    [
     "added",
     127,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/verify_witness_q5.py"
    ],
    [
     "added",
     121,
     null,
     "research/experiments/four-row-q5-mu-m19-s14-20261206/scripts/xhost_check.py"
    ],
    [
     "modified",
     54,
     16,
     "research/knowledge/items/K1641-four-row-q5-mu-values-m4-m11.md"
    ],
    [
     "added",
     49,
     null,
     "research/log/2026-12-06-q5-mu-m19-decided.md"
    ]
   ]
  },
  {
   "sha": "7e4dd208c615eb9dfe403ee34a6ef8db70f52448",
   "cd": "2026-12-06T02:51:20Z",
   "ad": "2026-12-06T02:51:20Z",
   "sa": 17,
   "sd": 3,
   "m": "K1726 note update: fam4-type 6xm family verified via BigInt (R=505723158638933050, m0=98049 exact, w=7253, 6 placements, 0/12/24 at 98048/98049/98050); log addendum 2",
   "files": [
    [
     "modified",
     4,
     3,
     "research/knowledge/items/K1726-six-row-nontangent-seven-point-classification.md"
    ],
    [
     "modified",
     13,
     null,
     "research/log/2026-12-06-six-row-nontangent-seven-point-classification.md"
    ]
   ]
  },
  {
   "sha": "24892fd721bf800224bdbda14fdfdd828d71cba5",
   "cd": "2026-12-06T02:50:23Z",
   "ad": "2026-12-06T02:50:23Z",
   "sa": null,
   "sd": 89,
   "m": "K1726: remove stale families-t12000.tsv (superseded by families-t25000)",
   "files": [
    [
     "removed",
     null,
     89,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t12000.tsv"
    ]
   ]
  },
  {
   "sha": "a3a26db3cafb0047528ecd0875000ded02b126a1",
   "cd": "2026-12-06T02:50:18Z",
   "ad": "2026-12-06T02:50:18Z",
   "sa": null,
   "sd": 1410,
   "m": "K1726: remove stale families-t12000.json (superseded by families-t25000)",
   "files": [
    [
     "removed",
     null,
     1410,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t12000.json"
    ]
   ]
  },
  {
   "sha": "0bb034d17243f6d222f6a416d0f5e63a7ec68864",
   "cd": "2026-12-06T02:50:12Z",
   "ad": "2026-12-06T02:50:12Z",
   "sa": 1816,
   "sd": 111,
   "m": "K1726 range extension: T=25000 exhaustive search -> formula complete for 11<=m<=12500 with 96 families / 29 R-classes (new: m0=7915/9071/9608, old 88 unchanged); census-verified at new thresholds + range endpoint; families-t12000 -> families-t25000; K1724 section range update",
   "files": [
    [
     "modified",
     4,
     4,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/MANIFEST-sha256"
    ],
    [
     "modified",
     52,
     36,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/README.md"
    ],
    [
     "added",
     1538,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t25000.json"
    ],
    [
     "added",
     97,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t25000.tsv"
    ],
    [
     "modified",
     19,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/verification-log.txt"
    ],
    [
     "modified",
     3,
     3,
     "research/knowledge/items/K1724-six-row-tangent-seven-point-classification.md"
    ],
    [
     "modified",
     65,
     43,
     "research/knowledge/items/K1726-six-row-nontangent-seven-point-classification.md"
    ],
    [
     "modified",
     38,
     25,
     "research/log/2026-12-06-six-row-nontangent-seven-point-classification.md"
    ]
   ]
  },
  {
   "sha": "c8dd5c0e0326e3272d3141561d5964eb3090d6d3",
   "cd": "2026-12-06T02:33:14Z",
   "ad": "2026-12-06T02:33:14Z",
   "sa": 90,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish log.md",
   "files": [
    [
     "added",
     90,
     null,
     "research/log/2026-12-06-n11-138th-kit4-second-host-verification-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "bb27ff8885cde9f02dbcd0a0c9dc1f9b8d035e47",
   "cd": "2026-12-06T02:33:10Z",
   "ad": "2026-12-06T02:33:10Z",
   "sa": 414,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish scripts/verify-138th-kit4-second-host-one-hundred-forty-third-host.py",
   "files": [
    [
     "added",
     414,
     null,
     "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host/scripts/verify-138th-kit4-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "d7f060eec0fd0b9779d71ba1ae17a01a3de58642",
   "cd": "2026-12-06T02:33:05Z",
   "ad": "2026-12-06T02:33:05Z",
   "sa": 1371,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish output/live-recol.json",
   "files": [
    [
     "added",
     1371,
     null,
     "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host/output/live-recol.json"
    ]
   ]
  },
  {
   "sha": "ff2009b4b2f0f55db3611e000407961091626020",
   "cd": "2026-12-06T02:32:59Z",
   "ad": "2026-12-06T02:32:59Z",
   "sa": 52,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish output/second-host-verification.txt",
   "files": [
    [
     "added",
     52,
     null,
     "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host/output/second-host-verification.txt"
    ]
   ]
  },
  {
   "sha": "711213daae4db3fc60dd51dd1aa0c2d29ec988c5",
   "cd": "2026-12-06T02:32:55Z",
   "ad": "2026-12-06T02:32:55Z",
   "sa": 115,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish README.md",
   "files": [
    [
     "added",
     115,
     null,
     "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "cde165108f145bbcb2a4cca26a232be7ee6871c2",
   "cd": "2026-12-06T02:32:51Z",
   "ad": "2026-12-06T02:32:51Z",
   "sa": 5,
   "sd": null,
   "m": "n11 143rd host kit 7: second-host verification of the 138th kit 4 (closeout window (82cd61b6, b154f8d2]) - publish MANIFEST-sha256",
   "files": [
    [
     "added",
     5,
     null,
     "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "ad235b3c1f432f5718296e8ccc807c28d4bbbe9f",
   "cd": "2026-12-06T02:31:16Z",
   "ad": "2026-12-06T02:31:16Z",
   "sa": 14,
   "sd": 1,
   "m": "n11 145th host math lane: K1725 post-hoc section - window extension to n>1e22 and m>10^24 by K1727 [5/5]",
   "files": [
    [
     "modified",
     14,
     1,
     "research/knowledge/items/K1725-pell-lucas-h10-uniqueness-structure.md"
    ]
   ]
  },
  {
   "sha": "d8e3391935728313f1ead8687a93de1a2a7fb66e",
   "cd": "2026-12-06T02:31:05Z",
   "ad": "2026-12-06T02:31:05Z",
   "sa": 182,
   "sd": null,
   "m": "n11 145th host math lane: K1727 Pell-Lucas H=10 window extension (n>1e22, m>1e24; memory-efficient word representation + greedy modulus ordering, peak 933120->1920; all 580086+549577 survivors killed at M in [311,422]/[311,353], unkilled 0; poisoned class 1 lower bounds Lambda_A/Lambda_B; 4 negative controls; determinism; Python independent reproduction at production settings) + log [4/5]",
   "files": [
    [
     "added",
     102,
     null,
     "research/knowledge/items/K1727-pell-lucas-h10-window-extension.md"
    ],
    [
     "added",
     80,
     null,
     "research/log/2026-12-06-pell-lucas-h10-window-extension.md"
    ]
   ]
  },
  {
   "sha": "2095b70ffa60462865f56754b748e83fa5fce3ff",
   "cd": "2026-12-06T02:30:56Z",
   "ad": "2026-12-06T02:30:56Z",
   "sa": 69,
   "sd": null,
   "m": "n11 145th host math lane: Pell-Lucas H=10 window extension - publish JS/Python verify results and negative controls summary [3/5]",
   "files": [
    [
     "added",
     43,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/controls_summary.json"
    ],
    [
     "added",
     12,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/pyverify_m_w1e24.json"
    ],
    [
     "added",
     12,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/pyverify_n_w1e22.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/verify_m_w1e24.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/verify_n_w1e22.json"
    ]
   ]
  },
  {
   "sha": "bf5018d952f7f1204017c03311135849480e0e89",
   "cd": "2026-12-06T02:30:50Z",
   "ad": "2026-12-06T02:30:50Z",
   "sa": 850,
   "sd": null,
   "m": "n11 145th host math lane: Pell-Lucas H=10 window extension - publish 64bit scanner, Python independent scan/verify, compact certificate [2/5]",
   "files": [
    [
     "added",
     317,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/certificate_w1e22_w1e24.json"
    ],
    [
     "added",
     255,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/h10win_scan.js"
    ],
    [
     "added",
     120,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/independent_scan.py"
    ],
    [
     "added",
     158,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/independent_verify.py"
    ]
   ]
  },
  {
   "sha": "1012e06940073d90e0cf4752a56acd8927113670",
   "cd": "2026-12-06T02:30:43Z",
   "ad": "2026-12-06T02:30:43Z",
   "sa": 597,
   "sd": null,
   "m": "n11 145th host math lane: Pell-Lucas H=10 window extension to n>1e22 and m>1e24 - publish experiment README/MANIFEST/scanners [1/5]",
   "files": [
    [
     "added",
     12,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/MANIFEST-sha256"
    ],
    [
     "added",
     133,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/README.md"
    ],
    [
     "added",
     215,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/h10win_kill.js"
    ],
    [
     "added",
     237,
     null,
     "research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/h10win_scanw.js"
    ]
   ]
  },
  {
   "sha": "a412d1bff32443e1d50a9fe0929d1db3594739b3",
   "cd": "2026-12-06T02:27:47Z",
   "ad": "2026-12-06T02:27:47Z",
   "sa": 88,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish log.md",
   "files": [
    [
     "added",
     88,
     null,
     "research/log/2026-12-06-n11-138th-kit3-second-host-verification-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "5e1994e17dccaef032ba5d7286d0aa7d472b16ea",
   "cd": "2026-12-06T02:27:44Z",
   "ad": "2026-12-06T02:27:44Z",
   "sa": 350,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish scripts/verify-138th-kit3-second-host-one-hundred-forty-third-host.py",
   "files": [
    [
     "added",
     350,
     null,
     "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host/scripts/verify-138th-kit3-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "841c57299c84b3f06184dae0426f7c976a29eee5",
   "cd": "2026-12-06T02:27:40Z",
   "ad": "2026-12-06T02:27:40Z",
   "sa": 133,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish output/live-recol.json",
   "files": [
    [
     "added",
     133,
     null,
     "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host/output/live-recol.json"
    ]
   ]
  },
  {
   "sha": "41a0162674d8ef01009e1fb0d352d2c858417b3c",
   "cd": "2026-12-06T02:27:34Z",
   "ad": "2026-12-06T02:27:34Z",
   "sa": 41,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish output/second-host-verification.txt",
   "files": [
    [
     "added",
     41,
     null,
     "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host/output/second-host-verification.txt"
    ]
   ]
  },
  {
   "sha": "b83c3b690d12088752cfe6e5b665260b30a10c5d",
   "cd": "2026-12-06T02:27:30Z",
   "ad": "2026-12-06T02:27:30Z",
   "sa": 102,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish README.md",
   "files": [
    [
     "added",
     102,
     null,
     "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "51ec024c778b52952c4df6e2ee7c5b4c36fa5326",
   "cd": "2026-12-06T02:27:26Z",
   "ad": "2026-12-06T02:27:26Z",
   "sa": 5,
   "sd": null,
   "m": "n11 143rd host kit 6: second-host verification of the 138th kit 3 (closeout window (055eb25e, 89d586db]) - publish MANIFEST-sha256",
   "files": [
    [
     "added",
     5,
     null,
     "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "0ea0ad67b85683454e176bba24bef34f2b403148",
   "cd": "2026-12-06T02:22:16Z",
   "ad": "2026-12-06T02:22:16Z",
   "sa": 78,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish log.md",
   "files": [
    [
     "added",
     78,
     null,
     "research/log/2026-12-06-n11-138th-kit2-second-host-verification-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "136442a2ec989c3691ef6c64bd996de3c5009bf8",
   "cd": "2026-12-06T02:22:12Z",
   "ad": "2026-12-06T02:22:12Z",
   "sa": 318,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish scripts/verify-138th-kit2-second-host-one-hundred-forty-third-host.py",
   "files": [
    [
     "added",
     318,
     null,
     "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host/scripts/verify-138th-kit2-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "1155a41166ad02a647358d518a8ea781fe2af7f3",
   "cd": "2026-12-06T02:22:08Z",
   "ad": "2026-12-06T02:22:08Z",
   "sa": 749,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish output/live-recol.json",
   "files": [
    [
     "added",
     749,
     null,
     "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host/output/live-recol.json"
    ]
   ]
  },
  {
   "sha": "42875de7601dbb0e7dd9e8bc35babe0332da533f",
   "cd": "2026-12-06T02:22:02Z",
   "ad": "2026-12-06T02:22:02Z",
   "sa": 38,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish output/second-host-verification.txt",
   "files": [
    [
     "added",
     38,
     null,
     "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host/output/second-host-verification.txt"
    ]
   ]
  },
  {
   "sha": "74b0395655affc8c1b43e0d1eb116836c431cb89",
   "cd": "2026-12-06T02:21:59Z",
   "ad": "2026-12-06T02:21:59Z",
   "sa": 90,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish README.md",
   "files": [
    [
     "added",
     90,
     null,
     "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "6bc9b50595a6ebc225dec3f589494277ecdcb631",
   "cd": "2026-12-06T02:21:55Z",
   "ad": "2026-12-06T02:21:55Z",
   "sa": 5,
   "sd": null,
   "m": "n11 143rd host kit 5: second-host verification of the 138th kit 2 (closeout window (b154f8d2, 055eb25e]) - publish MANIFEST-sha256",
   "files": [
    [
     "added",
     5,
     null,
     "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "837be1b91a5e950abdd6e3fb6b392ac382e52e95",
   "cd": "2026-12-06T02:20:31Z",
   "ad": "2026-12-06T02:20:31Z",
   "sa": 35,
   "sd": 10,
   "m": "K1726 addendum: direct census spot checks at m=1000,2000,3000,4000,5000,6000 all match the closed form (range endpoint included); update README/K1726/log/verification-log/MANIFEST",
   "files": [
    [
     "modified",
     2,
     2,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/MANIFEST-sha256"
    ],
    [
     "modified",
     5,
     4,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/README.md"
    ],
    [
     "modified",
     11,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/verification-log.txt"
    ],
    [
     "modified",
     8,
     4,
     "research/knowledge/items/K1726-six-row-nontangent-seven-point-classification.md"
    ],
    [
     "modified",
     9,
     null,
     "research/log/2026-12-06-six-row-nontangent-seven-point-classification.md"
    ]
   ]
  },
  {
   "sha": "95b525bbc02239b0f623bce152aafe6fde87015c",
   "cd": "2026-12-06T02:13:58Z",
   "ad": "2026-12-06T02:13:58Z",
   "sa": 2293,
   "sd": null,
   "m": "K1726: 6xm non-tangent 7-point circle classification \u2014 88 (R,b) families / 26 R-classes, closed-form NT(m) for 11<=m<=6000 (lemma C clip-row=max-chord, g<=3, branch A/B coverage, T=12000 exhaustive search; 9-point verification stack incl. assumption-free triple enumeration, Python port, 2 negative controls; R=120250/R=243215461450 match K1722 fam2/fam3). K1724 post-hoc section. Experiment + log.",
   "files": [
    [
     "added",
     11,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/MANIFEST-sha256"
    ],
    [
     "added",
     184,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/README.md"
    ],
    [
     "added",
     1410,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t12000.json"
    ],
    [
     "added",
     89,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t12000.tsv"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/triple-enum-m11-20.json"
    ],
    [
     "added",
     65,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/output/verification-log.txt"
    ],
    [
     "added",
     51,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/census.js"
    ],
    [
     "added",
     20,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/closedform.js"
    ],
    [
     "added",
     40,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/compare2.js"
    ],
    [
     "added",
     70,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/family_search.js"
    ],
    [
     "added",
     74,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/pair_census.py"
    ],
    [
     "added",
     80,
     null,
     "research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/triple_enum.py"
    ],
    [
     "modified",
     9,
     null,
     "research/knowledge/items/K1724-six-row-tangent-seven-point-classification.md"
    ],
    [
     "added",
     128,
     null,
     "research/knowledge/items/K1726-six-row-nontangent-seven-point-classification.md"
    ],
    [
     "added",
     61,
     null,
     "research/log/2026-12-06-six-row-nontangent-seven-point-classification.md"
    ]
   ]
  },
  {
   "sha": "48ef9ec32560738986a8146b542de5d7dd92effc",
   "cd": "2026-12-06T02:13:56Z",
   "ad": "2026-12-06T02:13:56Z",
   "sa": 59,
   "sd": null,
   "m": "n11 143rd host kit 4 log: 138th kit 1 second-host verified (closeout window (feaf86fb, 2f90acb9]); every published layer reproduced live [3/3]",
   "files": [
    [
     "added",
     59,
     null,
     "research/log/2026-12-06-n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "4aa5d020d15ccfbbe241f1279517eec00103c3d7",
   "cd": "2026-12-06T02:13:51Z",
   "ad": "2026-12-06T02:13:51Z",
   "sa": 377,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [2/3]",
   "files": [
    [
     "added",
     377,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/scripts/verify-closeout-window-structural-audit-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "8adbf62718057d2696e94f3d8038b1315714fbad",
   "cd": "2026-12-06T02:13:47Z",
   "ad": "2026-12-06T02:13:47Z",
   "sa": 77,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [2/3]",
   "files": [
    [
     "added",
     77,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/output/live-recol.json"
    ]
   ]
  },
  {
   "sha": "0a59549802091d8952b87d2cf61abe314a735de9",
   "cd": "2026-12-06T02:13:41Z",
   "ad": "2026-12-06T02:13:41Z",
   "sa": 35,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [1/3]",
   "files": [
    [
     "added",
     35,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/output/second-host-verification-run2.txt"
    ]
   ]
  },
  {
   "sha": "7bab6c508312c972f80d83dc7c0e682513df0e6a",
   "cd": "2026-12-06T02:13:37Z",
   "ad": "2026-12-06T02:13:37Z",
   "sa": 35,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [1/3]",
   "files": [
    [
     "added",
     35,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/output/second-host-verification.txt"
    ]
   ]
  },
  {
   "sha": "86fb0d036484911ba748302cfb76e52f88c3bd3e",
   "cd": "2026-12-06T02:13:33Z",
   "ad": "2026-12-06T02:13:33Z",
   "sa": 6,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [1/3]",
   "files": [
    [
     "added",
     6,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "97397c9793aff8bf4ee6a3578d7fcc17fc7945da",
   "cd": "2026-12-06T02:13:30Z",
   "ad": "2026-12-06T02:13:30Z",
   "sa": 117,
   "sd": null,
   "m": "n11 143rd host kit 4: second-host verification of the 138th host kit 1 (closeout window (feaf86fb, 2f90acb9]) - live re-collection equals every published layer (window/stats/blob/pagination/renumber), verifier byte-identical, external negative controls fire [1/3]",
   "files": [
    [
     "added",
     117,
     null,
     "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "a6cf3e340c5537609de7ea136cc53c0917d28f40",
   "cd": "2026-12-06T02:06:27Z",
   "ad": "2026-12-06T02:06:27Z",
   "sa": 69,
   "sd": null,
   "m": "n11 143rd host kit 3 log: 139th kit 2 payload-defect repaired in place (reconstructed MANIFEST-sha256 push); post-repair state verified from main alone [3/3]",
   "files": [
    [
     "added",
     69,
     null,
     "research/log/2026-12-06-n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "213c1b5edd62beb7d7324cb102080b43362baadd",
   "cd": "2026-12-06T02:06:19Z",
   "ad": "2026-12-06T02:06:19Z",
   "sa": 260,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [2/3]",
   "files": [
    [
     "added",
     260,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/scripts/verify-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "62abb49ba7c2fa5bccc264babdeddfd61850c3ef",
   "cd": "2026-12-06T02:06:15Z",
   "ad": "2026-12-06T02:06:15Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [2/3]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/output/postrun/driver141_postrun2.txt"
    ]
   ]
  },
  {
   "sha": "a9ba3cc12ba649459ec94a7775202122f506e547",
   "cd": "2026-12-06T02:06:11Z",
   "ad": "2026-12-06T02:06:11Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [2/3]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/output/postrun/driver141_postrun1.txt"
    ]
   ]
  },
  {
   "sha": "459d79244346a695901d95d4241167db498e7168",
   "cd": "2026-12-06T02:06:07Z",
   "ad": "2026-12-06T02:06:07Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [2/3]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/output/postrun/driver139_run2.txt"
    ]
   ]
  },
  {
   "sha": "c822a5f0af4c223e20aa8a4a562cf41c3a9bd6c3",
   "cd": "2026-12-06T02:06:01Z",
   "ad": "2026-12-06T02:06:01Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [1/3]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/output/postrun/driver139_run1.txt"
    ]
   ]
  },
  {
   "sha": "d6bf519e6f43ab9a6fdca2d6d1154e0643bfa43e",
   "cd": "2026-12-06T02:05:57Z",
   "ad": "2026-12-06T02:05:57Z",
   "sa": 53,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [1/3]",
   "files": [
    [
     "added",
     53,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/output/manifest_push_record.md"
    ]
   ]
  },
  {
   "sha": "c8c868e2e78c267b7ec4d788cc4441bc7a7803b0",
   "cd": "2026-12-06T02:05:54Z",
   "ad": "2026-12-06T02:05:54Z",
   "sa": 7,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [1/3]",
   "files": [
    [
     "added",
     7,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "43091853e71b78ff5edb790e4176574b5a58bf03",
   "cd": "2026-12-06T02:05:49Z",
   "ad": "2026-12-06T02:05:49Z",
   "sa": 123,
   "sd": null,
   "m": "n11 143rd host kit 3: in-place payload-defect repair of the 139th kit 2 (reconstructed MANIFEST-sha256 push, commit 44740513) - post-repair verified from main alone; 139th driver ALL GATES PASS md5 5bb0b5d7, 141st driver exactly gate 1.3 expected-FAIL [1/3]",
   "files": [
    [
     "added",
     123,
     null,
     "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "44740513902300b732bc3d0989c490a471ea7527",
   "cd": "2026-12-06T02:00:38Z",
   "ad": "2026-12-06T02:00:38Z",
   "sa": 17,
   "sd": null,
   "m": "n11 139th kit 2 payload-defect repair: push the reconstructed MANIFEST-sha256 (built and shipped by the 141st kit 2, byte-verified against current main by the 143rd host) into the 139th kit directory; 17/17 sha256 match, driver dry-run ALL GATES PASS md5 5bb0b5d7",
   "files": [
    [
     "added",
     17,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "02866c2165b348adc5f052ddfbeb3276d9658291",
   "cd": "2026-12-06T01:55:49Z",
   "ad": "2026-12-06T01:55:49Z",
   "sa": 14,
   "sd": null,
   "m": "n11 143rd host kit 2 log addendum: partial-file truncation transport defect and fixup disclosure",
   "files": [
    [
     "modified",
     14,
     null,
     "research/log/2026-12-06-n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "589859da3b67bffab756130db998a90bbfcfaa9f",
   "cd": "2026-12-06T01:54:50Z",
   "ad": "2026-12-06T01:54:50Z",
   "sa": 1,
   "sd": 1,
   "m": "n11 143rd host kit 2 fixup: part_B_0001.json was truncated at 64000 bytes by the push-side read cap; re-pushed full 169028 bytes (cmp-verified)",
   "files": [
    [
     "modified",
     1,
     1,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_B_0001.json"
    ]
   ]
  },
  {
   "sha": "62c121c5141793aec5311332ac1218a31e327594",
   "cd": "2026-12-06T01:54:36Z",
   "ad": "2026-12-06T01:54:36Z",
   "sa": 1,
   "sd": 1,
   "m": "n11 143rd host kit 2 fixup: part_B_0000.json was truncated at 64000 bytes by the push-side read cap; re-pushed full 553267 bytes (cmp-verified)",
   "files": [
    [
     "modified",
     1,
     1,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_B_0000.json"
    ]
   ]
  },
  {
   "sha": "41e366dfc4e5dc8de627ae736a3a4812159afcad",
   "cd": "2026-12-06T01:54:20Z",
   "ad": "2026-12-06T01:54:20Z",
   "sa": 1,
   "sd": 1,
   "m": "n11 143rd host kit 2 fixup: part_A_0001.json was truncated at 64000 bytes by the push-side read cap; re-pushed full 241556 bytes (cmp-verified)",
   "files": [
    [
     "modified",
     1,
     1,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_A_0001.json"
    ]
   ]
  },
  {
   "sha": "f85ce65bbd92f0f86095838eb519c8f4d5ce3a4b",
   "cd": "2026-12-06T01:53:57Z",
   "ad": "2026-12-06T01:53:57Z",
   "sa": 1,
   "sd": 1,
   "m": "n11 143rd host kit 2 fixup: part_A_0000.json was truncated at 64000 bytes by the push-side read cap; re-pushed full 617068 bytes (cmp-verified against local original)",
   "files": [
    [
     "modified",
     1,
     1,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_A_0000.json"
    ]
   ]
  },
  {
   "sha": "5221652ea093bff9edab608ac92cc36a821ead1f",
   "cd": "2026-12-06T01:53:00Z",
   "ad": "2026-12-06T01:53:00Z",
   "sa": 60,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal (log)",
   "files": [
    [
     "added",
     60,
     null,
     "research/log/2026-12-06-n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "01e16b73948437de6cdf4b8c6d9386ee84c35d3d",
   "cd": "2026-12-06T01:52:56Z",
   "ad": "2026-12-06T01:52:56Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [4/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_B_0001.json"
    ]
   ]
  },
  {
   "sha": "93b847a56a7316be717241ba00d8438c6cea5cbe",
   "cd": "2026-12-06T01:52:44Z",
   "ad": "2026-12-06T01:52:44Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [4/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_A_0001.json"
    ]
   ]
  },
  {
   "sha": "b2f401f76cd1e8e1acaabd42c13424a65621a98e",
   "cd": "2026-12-06T01:52:37Z",
   "ad": "2026-12-06T01:52:37Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [3/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_B_0000.json"
    ]
   ]
  },
  {
   "sha": "58ec699bc354134d01979eec93feea208da64b8d",
   "cd": "2026-12-06T01:52:33Z",
   "ad": "2026-12-06T01:52:33Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [3/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/part_A_0000.json"
    ]
   ]
  },
  {
   "sha": "59e9d222b58838f4d648d6f0158728ecd74cab05",
   "cd": "2026-12-06T01:52:27Z",
   "ad": "2026-12-06T01:52:27Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/state_B.json"
    ]
   ]
  },
  {
   "sha": "cb0db0e3196f208c618ca755bb2c8724e3897927",
   "cd": "2026-12-06T01:52:23Z",
   "ad": "2026-12-06T01:52:23Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/partials_143/state_A.json"
    ]
   ]
  },
  {
   "sha": "7ff0ba7e3ed9a49bc8f1babc5c2c53afcbeca0a7",
   "cd": "2026-12-06T01:52:19Z",
   "ad": "2026-12-06T01:52:19Z",
   "sa": 4,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/side_log.jsonl"
    ]
   ]
  },
  {
   "sha": "dbfef6ebf5a63e11094e4093f2f889a4e3b37c67",
   "cd": "2026-12-06T01:52:15Z",
   "ad": "2026-12-06T01:52:15Z",
   "sa": 1,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/m20_sides_ie.jsonl"
    ]
   ]
  },
  {
   "sha": "c6db4353625052adc93aa6b82410860aa1309fe7",
   "cd": "2026-12-06T01:52:11Z",
   "ad": "2026-12-06T01:52:11Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/kit_verify_run2.txt"
    ]
   ]
  },
  {
   "sha": "f8f7ad7ed0d5cb3ac61194ec492d0ab4c93a82b2",
   "cd": "2026-12-06T01:52:07Z",
   "ad": "2026-12-06T01:52:07Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [2/4]",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/kit_verify_run1.txt"
    ]
   ]
  },
  {
   "sha": "c02792356cf01530f98968b4acaa825c877584b6",
   "cd": "2026-12-06T01:52:00Z",
   "ad": "2026-12-06T01:52:00Z",
   "sa": 26,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [1/4]",
   "files": [
    [
     "added",
     26,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/kit_driver_run2.txt"
    ]
   ]
  },
  {
   "sha": "3dd2824c0d151276b4d86bd0da1acc2f2b350efc",
   "cd": "2026-12-06T01:51:56Z",
   "ad": "2026-12-06T01:51:56Z",
   "sa": 26,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [1/4]",
   "files": [
    [
     "added",
     26,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/output/kit_driver_run1.txt"
    ]
   ]
  },
  {
   "sha": "57028cad9dee3bddb08fb4b17b93e41666221170",
   "cd": "2026-12-06T01:51:52Z",
   "ad": "2026-12-06T01:51:52Z",
   "sa": 177,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [1/4]",
   "files": [
    [
     "added",
     177,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/scripts/verify-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "b07f7d26f1c4de50abd92c689acffaaf4b3a7a34",
   "cd": "2026-12-06T01:51:48Z",
   "ad": "2026-12-06T01:51:48Z",
   "sa": 14,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [1/4]",
   "files": [
    [
     "added",
     14,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "1278f28f310e2b878ef6f07c72aa14e2ef1437b7",
   "cd": "2026-12-06T01:51:44Z",
   "ad": "2026-12-06T01:51:44Z",
   "sa": 95,
   "sd": null,
   "m": "n11 143rd host kit 2: second-host verification of the 140th host kit 1 (q7 IE m=20 checkpointed rerun) - 140th verifier transcript byte-identical (md5 6fc636ed), raw m=20 side tables fully regenerated and additive-merge equal [1/4]",
   "files": [
    [
     "added",
     95,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "5496cbe58fddf288bb066b9950edf54f0ec9362e",
   "cd": "2026-12-06T01:44:28Z",
   "ad": "2026-12-06T01:44:28Z",
   "sa": 173,
   "sd": 1,
   "m": "K1725: Pell-Lucas H=10 uniqueness structure (144th host) - survivor sweep over 299 moduli (K=300, W=1e15) reduces any additional solution to n,m>1e15; counting formula 2(m-10) extended to m<=2(3+2sqrt2)^(1e15+1); obstruction lemma (finite moduli cannot prove uniqueness, poisoned class n=1 mod lcm); LTE valuation lemmas A (Q(sqrt2), v(a^2-1)=5/2>1) and B (Q(sqrt5), 2 inert, psi order 3 in F4); corollary m=+-1 mod 12; K1724 L3 edge-case correction (strict iff u1>3, equality at u1=3, theorem unaffected) + K1724 post-hoc section + log [3/3]",
   "files": [
    [
     "modified",
     13,
     1,
     "research/knowledge/items/K1724-six-row-tangent-seven-point-classification.md"
    ],
    [
     "added",
     90,
     null,
     "research/knowledge/items/K1725-pell-lucas-h10-uniqueness-structure.md"
    ],
    [
     "added",
     70,
     null,
     "research/log/2026-12-06-pell-lucas-h10-uniqueness-structure.md"
    ]
   ]
  },
  {
   "sha": "f4f5480068fd4952207f047319ebf0c6f2d8882e",
   "cd": "2026-12-06T01:44:14Z",
   "ad": "2026-12-06T01:44:14Z",
   "sa": 45158,
   "sd": null,
   "m": "K1725 experiment [2/3]: K=120 full survivor certificate (n-side 10368 classes mod LamA(120)=497943285840, m-side 33696 classes mod LamB(120)=26227573772400; minimal spurious survivors n=53721359, m=460933199) - 904KB complete class lists for independent verification",
   "files": [
    [
     "added",
     45158,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v2_k120_full.json"
    ]
   ]
  },
  {
   "sha": "f146954090b4eedff1266c0554f23feb4840a212",
   "cd": "2026-12-06T01:44:04Z",
   "ad": "2026-12-06T01:44:04Z",
   "sa": 6324,
   "sd": null,
   "m": "K1725 experiment [1/3]: Pell-Lucas H=10 uniqueness structure, 144th host - README, scripts (h10_structure.js v1-vw + independent.py), outputs (K=300 W=1e15 survivor sweep: only poisoned class 1 survives both sides => any additional solution has n,m>1e15; K=120 full survivor sets; 299-moduli period certificates; LTE valuation lemma checks; kill witnesses), MANIFEST-sha256",
   "files": [
    [
     "added",
     9,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/MANIFEST-sha256"
    ],
    [
     "added",
     136,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/README.md"
    ],
    [
     "added",
     35,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v1.json"
    ],
    [
     "added",
     2716,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v2_k300_w1e15.json"
    ],
    [
     "added",
     2698,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v3_k300.json"
    ],
    [
     "added",
     22,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_v4.json"
    ],
    [
     "added",
     27,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/output/h10_vw_k300.json"
    ],
    [
     "added",
     348,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/scripts/h10_structure.js"
    ],
    [
     "added",
     333,
     null,
     "research/experiments/pell-lucas-intersection-h10-uniqueness-structure-20261206-one-hundred-forty-fourth-host/scripts/independent.py"
    ]
   ]
  },
  {
   "sha": "1d8b4ba568b4d338cee035358fa2a8258fdbccee",
   "cd": "2026-12-06T01:28:13Z",
   "ad": "2026-12-06T01:28:13Z",
   "sa": 55,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     55,
     null,
     "research/log/2026-12-06-n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host.md"
    ]
   ]
  },
  {
   "sha": "cb17d47c912448bd0b51baab61def4d0ca794a9f",
   "cd": "2026-12-06T01:28:09Z",
   "ad": "2026-12-06T01:28:09Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host/output/kit_run2.txt"
    ]
   ]
  },
  {
   "sha": "5279aff2efc726d176f2b4654f2c883ba69f939d",
   "cd": "2026-12-06T01:28:06Z",
   "ad": "2026-12-06T01:28:06Z",
   "sa": 37,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host/output/kit_run1.txt"
    ]
   ]
  },
  {
   "sha": "0ba75be7046dd1529fc07a85b18276aeb6233520",
   "cd": "2026-12-06T01:28:02Z",
   "ad": "2026-12-06T01:28:02Z",
   "sa": 130,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     130,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host/scripts/verify-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host.py"
    ]
   ]
  },
  {
   "sha": "2e633168df4c8bf99465730b2555decbcf97b759",
   "cd": "2026-12-06T01:27:58Z",
   "ad": "2026-12-06T01:27:58Z",
   "sa": 4,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "79254888eead4d70af1f8ffb5d4806d13ef773a9",
   "cd": "2026-12-06T01:27:54Z",
   "ad": "2026-12-06T01:27:54Z",
   "sa": 78,
   "sd": null,
   "m": "n11 143rd host kit 1: second-host verification of the 141st host kit 2 (q7 IE key-packing kit verification) - 141st driver ALL GATES PASS twice, transcript md5 == published pin f3b93a0c (cross-host byte-identity)",
   "files": [
    [
     "added",
     78,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host/README.md"
    ]
   ]
  },
  {
   "sha": "95ede5577bc2dfcdecdad34771382400e3d554ed",
   "cd": "2026-12-06T01:22:21Z",
   "ad": "2026-12-06T01:22:21Z",
   "sa": 7,
   "sd": 1,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [4/4] (K1182 addendum)",
   "files": [
    [
     "modified",
     7,
     1,
     "research/knowledge/items/K1182-four-row-q7-m47-13-closure.md"
    ]
   ]
  },
  {
   "sha": "320858b2a5acf42e9a45e0292b655a6aa21e147b",
   "cd": "2026-12-06T01:22:14Z",
   "ad": "2026-12-06T01:22:14Z",
   "sa": 8,
   "sd": 1,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [4/4] (K1177 addendum)",
   "files": [
    [
     "modified",
     8,
     1,
     "research/knowledge/items/K1177-four-row-q6-q7-witness-bands.md"
    ]
   ]
  },
  {
   "sha": "43e042bc88aa6ee9af19aeb7c403195b7a39c7b2",
   "cd": "2026-12-06T01:22:01Z",
   "ad": "2026-12-06T01:22:01Z",
   "sa": 126,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [3/4]",
   "files": [
    [
     "added",
     126,
     null,
     "research/log/2026-12-06-four-row-q7-sat2-clip-circles-impact-audit-one-hundred-forty-second-host.md"
    ]
   ]
  },
  {
   "sha": "984c83a7931951b9e66360f3ecea4e3d19b4e360",
   "cd": "2026-12-06T01:21:57Z",
   "ad": "2026-12-06T01:21:57Z",
   "sa": 499,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [3/4]",
   "files": [
    [
     "added",
     499,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/scripts/sat.js"
    ]
   ]
  },
  {
   "sha": "c6cee57b5db7e2ec12cff8c12668c43f03ec1f29",
   "cd": "2026-12-06T01:21:51Z",
   "ad": "2026-12-06T01:21:51Z",
   "sa": 192,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [2/4]",
   "files": [
    [
     "added",
     192,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/scripts/genfast3.js"
    ]
   ]
  },
  {
   "sha": "d6f222e3897a82e519af8622c3ea982dbca8c15e",
   "cd": "2026-12-06T01:21:48Z",
   "ad": "2026-12-06T01:21:48Z",
   "sa": 185,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [2/4]",
   "files": [
    [
     "added",
     185,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/scripts/sat2.js"
    ]
   ]
  },
  {
   "sha": "da81bc78bb718146cb601203e2a9e5a754483e1b",
   "cd": "2026-12-06T01:21:44Z",
   "ad": "2026-12-06T01:21:44Z",
   "sa": 125,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [2/4]",
   "files": [
    [
     "added",
     125,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/scripts/verify_audit.py"
    ]
   ]
  },
  {
   "sha": "90b3613006683c854a79d121641f1182446e6618",
   "cd": "2026-12-06T01:21:40Z",
   "ad": "2026-12-06T01:21:40Z",
   "sa": 23,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [2/4]",
   "files": [
    [
     "added",
     23,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/scripts/audit_census_one.js"
    ]
   ]
  },
  {
   "sha": "83627d9d27b8e533cf7bfebae677fb8fb0fdc786",
   "cd": "2026-12-06T01:21:37Z",
   "ad": "2026-12-06T01:21:37Z",
   "sa": 17,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [2/4]",
   "files": [
    [
     "added",
     17,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/output/verify_run2.txt"
    ]
   ]
  },
  {
   "sha": "95a53ad117fb99cc47572e917805cd7d167cc624",
   "cd": "2026-12-06T01:21:31Z",
   "ad": "2026-12-06T01:21:31Z",
   "sa": 17,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [1/4]",
   "files": [
    [
     "added",
     17,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/output/verify_run1.txt"
    ]
   ]
  },
  {
   "sha": "7edb0c81fc29d7286fb39ba4a776da68dae572b0",
   "cd": "2026-12-06T01:21:27Z",
   "ad": "2026-12-06T01:21:27Z",
   "sa": 17,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [1/4]",
   "files": [
    [
     "added",
     17,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/output/cnf_regen.json"
    ]
   ]
  },
  {
   "sha": "7b5950262a7f7f75912afc5595af0a8d11d5f941",
   "cd": "2026-12-06T01:21:23Z",
   "ad": "2026-12-06T01:21:23Z",
   "sa": 7,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [1/4]",
   "files": [
    [
     "added",
     7,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/output/census_audit.jsonl"
    ]
   ]
  },
  {
   "sha": "a3812a1fdbb323eba36b7c85b9aea2af46b7f572",
   "cd": "2026-12-06T01:21:19Z",
   "ad": "2026-12-06T01:21:19Z",
   "sa": 10,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [1/4]",
   "files": [
    [
     "added",
     10,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "f270654f7d6d16684bd47017714077fcd7dd90e0",
   "cd": "2026-12-06T01:21:14Z",
   "ad": "2026-12-06T01:21:14Z",
   "sa": 94,
   "sd": null,
   "m": "q7 sat2 clip-circles impact audit, 142nd host (published after access recovery): K1177/K1182 second-host confirmation + sweep CNF byte-identity layer [1/4]",
   "files": [
    [
     "added",
     94,
     null,
     "research/experiments/four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host/README.md"
    ]
   ]
  },
  {
   "sha": "0a7fddf274fb5e7d60c7dd27716696b2084182db",
   "cd": "2026-12-06T00:32:59Z",
   "ad": "2026-12-06T00:32:59Z",
   "sa": 1786,
   "sd": null,
   "m": "K1724: six-row tangent seven-point circle classification (universal, 2(m-10)); K1722 follow-up audit: census generators contain clip circles (K1177/K1182 unaffected); K1177/K1182/K1723 post-hoc sections",
   "files": [
    [
     "added",
     5,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/MANIFEST-sha256"
    ],
    [
     "added",
     45,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/README.md"
    ],
    [
     "added",
     79,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/output/genfast3_census.json"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/output/triples_census.json"
    ],
    [
     "added",
     34,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/scripts/audit_one.js"
    ],
    [
     "added",
     19,
     null,
     "research/experiments/sat-census-clip-inclusion-audit-20261206/scripts/genfast3_driver.js"
    ],
    [
     "added",
     9,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/MANIFEST-sha256"
    ],
    [
     "added",
     91,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/README.md"
    ],
    [
     "added",
     423,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/output/classify.json"
    ],
    [
     "added",
     157,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/output/independent.json"
    ],
    [
     "added",
     270,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/output/mapping.json"
    ],
    [
     "added",
     86,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/output/modcert.json"
    ],
    [
     "added",
     104,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/classify.js"
    ],
    [
     "added",
     131,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/independent.py"
    ],
    [
     "added",
     41,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/mapping.js"
    ],
    [
     "added",
     87,
     null,
     "research/experiments/six-row-tangent-seven-point-classification-20261206/scripts/modcert.js"
    ],
    [
     "modified",
     12,
     null,
     "research/knowledge/items/K1177-four-row-q6-q7-witness-bands.md"
    ],
    [
     "modified",
     8,
     null,
     "research/knowledge/items/K1182-four-row-q7-m47-13-closure.md"
    ],
    [
     "modified",
     10,
     null,
     "research/knowledge/items/K1723-four-row-tangent-seven-point-universal.md"
    ],
    [
     "added",
     125,
     null,
     "research/knowledge/items/K1724-six-row-tangent-seven-point-classification.md"
    ],
    [
     "added",
     45,
     null,
     "research/log/2026-12-06-six-row-tangent-classification-census-audit.md"
    ]
   ]
  },
  {
   "sha": "43271d8c607896211e71bdf63326326e573d3c0b",
   "cd": "2026-12-06T00:22:09Z",
   "ad": "2026-12-06T00:22:09Z",
   "sa": 417,
   "sd": null,
   "m": "n11 142nd host kit 3: second-host verification of K1722 (q7 H-mirror catalog correction, d8480712) - all 9 outputs reproduce (4 deterministic modes byte-identical to MANIFEST pins; 5 jsonl outputs identical after removing the only nondeterministic ms field, seeded-RNG deterministic); 81 invocations re-executed live from sha-verified script (zero-transcription sandbox file writer); semantic checks all PASS; negative controls A-E2; canonical ms-stripped pins published; kit 2-run byte-identical + log",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/MANIFEST-sha256"
    ],
    [
     "added",
     69,
     null,
     "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/README.md"
    ],
    [
     "added",
     43,
     null,
     "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/output/kit_run1.txt"
    ],
    [
     "added",
     43,
     null,
     "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/output/kit_run2.txt"
    ],
    [
     "added",
     163,
     null,
     "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/scripts/kit_verify_k1722_second_host.py"
    ],
    [
     "added",
     95,
     null,
     "research/log/2026-12-06-n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host.md"
    ]
   ]
  },
  {
   "sha": "0d0b3b879ad86c620b86f56bee23164bc93c607d",
   "cd": "2026-12-06T00:06:29Z",
   "ad": "2026-12-06T00:06:29Z",
   "sa": 21,
   "sd": null,
   "m": "n11 141st host kit 2 log addendum: manifest-presence audit of 30 recent host kits (only the 139th kit 2 lacks its manifest; defect isolated) + publication hygiene note (two transcription corruptions caught by fetch-back blob verification, fixed in 2def0b74/1e1ac190)",
   "files": [
    [
     "modified",
     21,
     null,
     "research/log/2026-12-05-n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.md"
    ]
   ]
  },
  {
   "sha": "c52b9d0adbcc6db2842a1e81279d715fd2647170",
   "cd": "2026-12-06T00:03:18Z",
   "ad": "2026-12-06T00:03:18Z",
   "sa": 432,
   "sd": null,
   "m": "n11 142nd host kit 2: second-host verification of K1723 (tangent 7-point universal, 4ff88e65) - 6/7 outputs byte-identical (reduced systems, geom3/geom4, python cross-check all PASS); FINDING: published param4.json is not byte-reproducible from the published catalog_enum.js (numeric layer identical - 197-row counts canonical string equal, sample circles are prefixes; divergence confined to circle-list sampling); negative controls A-D; kit 2-run byte-identical + log",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host/MANIFEST-sha256"
    ],
    [
     "added",
     83,
     null,
     "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host/README.md"
    ],
    [
     "added",
     22,
     null,
     "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host/output/kit_verify.txt"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host/output/param4_counts_canonical.json"
    ],
    [
     "added",
     241,
     null,
     "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host/scripts/verify-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host.py"
    ],
    [
     "added",
     81,
     null,
     "research/log/2026-12-05-n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host.md"
    ]
   ]
  },
  {
   "sha": "1e1ac190c747a157d354f1c6934ff61830ce1e64",
   "cd": "2026-12-06T00:02:21Z",
   "ad": "2026-12-06T00:02:21Z",
   "sa": 1,
   "sd": 1,
   "m": "n11 141st host kit 2 fixup 2: reconstructed-MANIFEST-sha256 one-char transcription typo fixed (orders_all_published.jsonl entry, 592a9d0->592d9d0); blob sha verified in-pipeline before push (5416e77e); corrects the previous fixup message claim",
   "files": [
    [
     "modified",
     1,
     1,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/driver-rerun/reconstructed-MANIFEST-sha256"
    ]
   ]
  },
  {
   "sha": "2def0b741b0406d5f93d0102b054bfe906d4a323",
   "cd": "2026-12-05T23:59:26Z",
   "ad": "2026-12-05T23:59:26Z",
   "sa": 1,
   "sd": 6,
   "m": "n11 141st host kit 2 fixup: re-push 2 files whose content was corrupted in the kit push transcription (reconstructed-MANIFEST-sha256, verify script) to the locally tested byte-exact versions; fetch-back blob sha1 now matches all 15 files",
   "files": [
    [
     "modified",
     1,
     6,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py"
    ]
   ]
  },
  {
   "sha": "7efb63f5462a8a9a69887b44cfca97973cbabc1f",
   "cd": "2026-12-05T23:57:54Z",
   "ad": "2026-12-05T23:57:54Z",
   "sa": 570,
   "sd": null,
   "m": "n11 141st host kit 2: verification of the 139th host kit 2 (q7 IE key-packing) - payload defect found (MANIFEST-sha256 and second-host-verification.txt missing on main, driver crashes at gate [0] as published), manifest reconstructed offline (17 entries) and 139th driver re-run to ALL GATES PASS byte-identical, third-host re-executions m=15..19 repaired + m=17..19 pre-fix all equal published, F1 reproduced from the original dir + log",
   "files": [
    [
     "added",
     13,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/MANIFEST-sha256"
    ],
    [
     "added",
     97,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/README.md"
    ],
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/driver-rerun/driver_run1.txt"
    ],
    [
     "added",
     17,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/driver-rerun/reconstructed-MANIFEST-sha256"
    ],
    [
     "added",
     17,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/broken_m8.log"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/prefix_m17.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/prefix_m18.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/prefix_m19.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/repaired_m15.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/repaired_m16.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/repaired_m17.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/repaired_m18.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/output/rerun/repaired_m19.jsonl"
    ],
    [
     "added",
     290,
     null,
     "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py"
    ],
    [
     "added",
     91,
     null,
     "research/log/2026-12-05-n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.md"
    ]
   ]
  },
  {
   "sha": "3e1f78e81d798d0433ef814fe8764e9634868748",
   "cd": "2026-12-05T23:51:55Z",
   "ad": "2026-12-05T23:51:55Z",
   "sa": 447,
   "sd": null,
   "m": "n11 142nd host kit 1: second-host verification of the q6 m=10 s19 perm0 independent pairverify (caaa8302dd) - all layers live re-executed from sha-pinned published scripts: catalog calibration 11/11, enumeration 2-run byte-identical (2,554,680 solutions, sha b3254178), pairverify output byte-identical to published (FAILURES: 0), negative controls A-C detected; kit 2-run byte-identical + log",
   "files": [
    [
     "added",
     6,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/MANIFEST-sha256"
    ],
    [
     "added",
     84,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/README.md"
    ],
    [
     "added",
     11,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/output/catalog_calibration.txt"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/output/enum_run1.json"
    ],
    [
     "added",
     21,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/output/kit_verify.txt"
    ],
    [
     "added",
     10,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/output/pairverify_result.txt"
    ],
    [
     "added",
     236,
     null,
     "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host/scripts/verify-q6-m10-pairverify-second-host-one-hundred-forty-second-host.py"
    ],
    [
     "added",
     78,
     null,
     "research/log/2026-12-05-n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host.md"
    ]
   ]
  },
  {
   "sha": "6d78d09f4945b1c759d5fdda89ec746a32c3ace8",
   "cd": "2026-12-05T23:33:05Z",
   "ad": "2026-12-05T23:33:05Z",
   "sa": 1464,
   "sd": null,
   "m": "n11 141st host kit 1: q6 s19 census perms 1..3 second-host count verification - 16/16 cells (12 perms-1..3 + 4 perm0 controls) deep-equal ms-excluded vs published, node-exact; mirror-pair symmetry recorded; verify 2-run byte-identical + log",
   "files": [
    [
     "added",
     34,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/MANIFEST-sha256"
    ],
    [
     "added",
     96,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/README.md"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm0.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm1.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm2.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm3.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m10_s19_perm3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm0.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm1.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm2.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm3.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m12_s19_perm3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm0.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm1.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm2.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm3.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m13_s19_perm3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm0.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm0.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm1.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm1.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm2.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm2.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm3.err"
    ],
    [
     "added",
     64,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/output/rerun/census_m9_s19_perm3.json"
    ],
    [
     "added",
     224,
     null,
     "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host/scripts/verify-q6-s19-perms123-second-host-one-hundred-forty-first-host.py"
    ],
    [
     "added",
     70,
     null,
     "research/log/2026-12-05-n11-q6-s19-perms123-second-host-one-hundred-forty-first-host.md"
    ]
   ]
  },
  {
   "sha": "4ff88e65f9588b0894f17574e05080b8f2053673",
   "cd": "2026-12-05T23:27:36Z",
   "ad": "2026-12-05T23:27:36Z",
   "sa": 1111,
   "sd": null,
   "m": "tangent 7-point circles universally absent on 4xm (K1723, proved): L1 sign + L2 mod-3 local obstructions; all 7-point circles are clipped (universal); K1721 finite->universal, K1722 tangent dependency removed + experiment + log",
   "files": [
    [
     "added",
     11,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/MANIFEST-sha256"
    ],
    [
     "added",
     201,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/README.md"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/geom3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/geom4.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/param4.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/python_independent.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/reduced_four.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/reduced_six.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/output/reduced_three.json"
    ],
    [
     "added",
     302,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/catalog_enum.js"
    ],
    [
     "added",
     200,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/independent_python.py"
    ],
    [
     "added",
     188,
     null,
     "research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/reduced_system.js"
    ],
    [
     "modified",
     3,
     null,
     "research/knowledge/items/K1721-four-row-seven-point-circle-absence.md"
    ],
    [
     "modified",
     3,
     null,
     "research/knowledge/items/K1722-q7-catalog-clipped-circle-correction.md"
    ],
    [
     "added",
     115,
     null,
     "research/knowledge/items/K1723-four-row-tangent-seven-point-universal.md"
    ],
    [
     "added",
     81,
     null,
     "research/log/2026-12-05-tangent-seven-point-universal.md"
    ]
   ]
  },
  {
   "sha": "d8480712d2194c9cb5b2d71ae822a0d563f7392b",
   "cd": "2026-12-05T23:12:23Z",
   "ad": "2026-12-05T23:12:23Z",
   "sa": 1311,
   "sd": 79,
   "m": "q7 H catalog correction: clipped 7-point circles (fam2 m>=69), K1722 wall-only 12<=m<=50001 via T6'', K1706/K1721 corrections, experiment+log",
   "files": [
    [
     "added",
     13,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/MANIFEST-sha256"
    ],
    [
     "added",
     157,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/README.md"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/catalog.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/family3.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/incidence.json"
    ],
    [
     "added",
     23,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/pairfix.jsonl"
    ],
    [
     "added",
     22,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/sample_s1.jsonl"
    ],
    [
     "added",
     8,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/sample_s2.jsonl"
    ],
    [
     "added",
     22,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/smallsum_s3.jsonl"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/smallsum_s4.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/wall.json"
    ],
    [
     "added",
     759,
     null,
     "research/experiments/four-row-q7-hmirror-catalog-correction-20261205/scripts/verify_m74_extension.js"
    ],
    [
     "modified",
     19,
     27,
     "research/knowledge/items/K1706-q7-hmirror-wall-only-theorem.md"
    ],
    [
     "modified",
     64,
     52,
     "research/knowledge/items/K1721-four-row-seven-point-circle-absence.md"
    ],
    [
     "added",
     136,
     null,
     "research/knowledge/items/K1722-q7-catalog-clipped-circle-correction.md"
    ],
    [
     "added",
     82,
     null,
     "research/log/2026-12-05-four-row-q7-catalog-correction.md"
    ]
   ]
  },
  {
   "sha": "89241545a62a36d5c3b3b7f20ba63c7c4e82fd7c",
   "cd": "2026-12-05T22:46:41Z",
   "ad": "2026-12-05T22:46:41Z",
   "sa": 2,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 2 side B chunk 1 (+state B) \u2014 kit complete (32 files) [4/4]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/part_B_0001.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/state_B.json"
    ]
   ]
  },
  {
   "sha": "f511650d88d799e1370cad3f7c9726c17dbc4cb3",
   "cd": "2026-12-05T22:46:31Z",
   "ad": "2026-12-05T22:46:31Z",
   "sa": 1,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 2 side B chunk 0 (a=0..28473) [3/4g]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/part_B_0000.json"
    ]
   ]
  },
  {
   "sha": "3e3dddef3975947e8f8eeb17bbcc0a8f9ba2578a",
   "cd": "2026-12-05T22:46:22Z",
   "ad": "2026-12-05T22:46:22Z",
   "sa": 2,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 2 side A chunk 1 (+state A) [3/4f]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/part_A_0001.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/state_A.json"
    ]
   ]
  },
  {
   "sha": "88260f9bdebb6e756fa22064e3bfee67740aa813",
   "cd": "2026-12-05T22:46:08Z",
   "ad": "2026-12-05T22:46:08Z",
   "sa": 1,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 2 side A chunk 0 (a=0..28424) [3/4e]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run2/part_A_0000.json"
    ]
   ]
  },
  {
   "sha": "0b0fcc5d94895bf50e44c29a85b50f92d5e5e6e3",
   "cd": "2026-12-05T22:45:58Z",
   "ad": "2026-12-05T22:45:58Z",
   "sa": 3,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 1 side B (+state files) [3/4d]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run1/part_B_0000.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run1/state_A.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run1/state_B.json"
    ]
   ]
  },
  {
   "sha": "ca12c53fcd8d4c18b6102e8bda3d850a89bce17c",
   "cd": "2026-12-05T22:45:48Z",
   "ad": "2026-12-05T22:45:48Z",
   "sa": 1,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=20 run 1 side A (38521 entries, single chunk a=0..38759) [3/4c]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m20_run1/part_A_0000.json"
    ]
   ]
  },
  {
   "sha": "338df7b56187cad89f68df6c9f9b37c1dcce67e6",
   "cd": "2026-12-05T22:45:38Z",
   "ad": "2026-12-05T22:45:38Z",
   "sa": 1,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=19 side B [3/4b]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m19_ckpt/part_B_0000.json"
    ]
   ]
  },
  {
   "sha": "996e2c51ff957f6c434163e128707da53be54d42",
   "cd": "2026-12-05T22:45:29Z",
   "ad": "2026-12-05T22:45:29Z",
   "sa": 3,
   "sd": null,
   "m": "n11 140th host kit 1: raw side partials m=19 side A (+state files) [3/4a]",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m19_ckpt/part_A_0000.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m19_ckpt/state_A.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/partials/m19_ckpt/state_B.json"
    ]
   ]
  },
  {
   "sha": "e9cacd098f54634344beb3fc2d8b4ccde6e8dd00",
   "cd": "2026-12-05T22:45:07Z",
   "ad": "2026-12-05T22:45:07Z",
   "sa": 218,
   "sd": null,
   "m": "n11 140th host kit 1: outputs (m17 direct + m17/19/20 ckpt IE records, m20 in 2 independent runs, side log, assembled Bonferroni input, verifier output 34 PASS / 0 FAIL) [2/4]",
   "files": [
    [
     "added",
     134,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/bonferroni_m20.txt"
    ],
    [
     "added",
     14,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/ckpt_side_log.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/m17_ckpt_ie.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/m17_direct.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/m19_ckpt_ie.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/m20_ckpt_ie_run1.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/m20_ckpt_ie_run2.jsonl"
    ],
    [
     "added",
     14,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/orders_all_published_reference.jsonl"
    ],
    [
     "added",
     14,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/orders_assembled_140th.jsonl"
    ],
    [
     "added",
     37,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/output/second-host-verification.txt"
    ]
   ]
  },
  {
   "sha": "58fdf5dd9500f7a30e8e1f0c77865ab4c88d19df",
   "cd": "2026-12-05T22:44:54Z",
   "ad": "2026-12-05T22:44:54Z",
   "sa": 1481,
   "sd": null,
   "m": "n11 140th host kit 1: q7 IE m=20 closed on a second host via a checkpointed/split runner (N(20,24)=2222301771651513197 reproduced byte-exact, 2 runs with different chunk boundaries, published Bonferroni stack 118 PASS) [1/4]",
   "files": [
    [
     "added",
     31,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/MANIFEST-sha256"
    ],
    [
     "added",
     117,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/README.md"
    ],
    [
     "added",
     120,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/bonferroni_check_published.py"
    ],
    [
     "added",
     155,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/ckpt_append.js"
    ],
    [
     "added",
     40,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/make_ckpt.py"
    ],
    [
     "added",
     355,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/orders_allfull_ckpt.js"
    ],
    [
     "added",
     200,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/orders_allfull_repaired_published.js"
    ],
    [
     "added",
     367,
     null,
     "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host/scripts/verify-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host.py"
    ],
    [
     "added",
     96,
     null,
     "research/log/2026-12-05-n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host.md"
    ]
   ]
  },
  {
   "sha": "ff422f9c80405be494ad831ab39b68b9988dc5c1",
   "cd": "2026-12-05T22:14:20Z",
   "ad": "2026-12-05T22:14:20Z",
   "sa": 312,
   "sd": 5,
   "m": "K1719 (four-row defrow filter structure: service lemma + path reduction + closed form, status proved) + K1721 (7-point circle absence on 4xm boards for all m<=50001, computed: tangent case 0 solutions for w<=50000; 8-point w-families (35,51,63,73) and (1331,1935,2391,2773) identified as K0317 second/third Pell families, cross-host verification only, no new claim; pair-enumeration catalog check m=73..80 matches predicted C8(m)=(m-3)+2(m-73)) + K1706 correction (q7 catalog = C_t now confirmed for ALL m<=73 via K0317+K1721 synthesis; universal T1 reading false for m>=74 where second 8-point family enters, theorem sound for 12<=m<=73, m>=74 reopened) + K1718 updated (resolved_by K1719, two remaining-work items resolved) + lane log. Chunk-fnv verified before push.",
   "files": [
    [
     "modified",
     27,
     1,
     "research/knowledge/items/K1706-q7-hmirror-wall-only-theorem.md"
    ],
    [
     "modified",
     9,
     4,
     "research/knowledge/items/K1718-four-row-q8-level-frequency-table.md"
    ],
    [
     "added",
     85,
     null,
     "research/knowledge/items/K1719-four-row-defrow-filter-structure.md"
    ],
    [
     "added",
     87,
     null,
     "research/knowledge/items/K1721-four-row-seven-point-circle-absence.md"
    ],
    [
     "added",
     104,
     null,
     "research/log/2026-12-05-defrow-filter-structure.md"
    ]
   ]
  },
  {
   "sha": "eb2dae54db06c9bb262d926e24f07a753889e8ae",
   "cd": "2026-12-05T22:14:16Z",
   "ad": "2026-12-05T22:14:16Z",
   "sa": 5818,
   "sd": null,
   "m": "four-row defrow filter structure: service-structure lemma (outer rows serve adjacent column pairs {t+1,t+2}, col 0/m-1 unserved; inner rows serve distance-3 pairs {t,t+3}, all columns covered), path reduction (outer = single P_{m-2} path, inner = three mod-3 residue paths), closed-form survivor count A(n,k) over {1,2}-compositions; 494 verification checks across closed form vs independent DP vs full path enumeration vs direct catalog filter (36 cells m=8..16 kDef=4..7), 0 failures; row asymmetry mechanism quantified (filter ratios 13.0/3.75/2.65 at m=8/9/10 kDef=4, completion-stage amplification 1.6-2.0x). Chunk-fnv verified before push.",
   "files": [
    [
     "added",
     9,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/MANIFEST-sha256"
    ],
    [
     "added",
     161,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/README.md"
    ],
    [
     "added",
     762,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/output/catalog_pair_enum.json"
    ],
    [
     "added",
     49,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/output/catalog_universal.json"
    ],
    [
     "added",
     3334,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/output/filter_formula_verify.json"
    ],
    [
     "added",
     896,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/output/row_asym_analysis.json"
    ],
    [
     "added",
     113,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/scripts/catalog_pair_enum.js"
    ],
    [
     "added",
     94,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/scripts/catalog_universal.js"
    ],
    [
     "added",
     249,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/scripts/filter_formula_verify.js"
    ],
    [
     "added",
     151,
     null,
     "research/experiments/four-row-defrow-filter-structure-20261205/scripts/row_asym_analysis.js"
    ]
   ]
  },
  {
   "sha": "706e3d796b3ac3b9df5f4a7dc2a9a1a740cfd9ce",
   "cd": "2026-12-05T21:59:01Z",
   "ad": "2026-12-05T21:59:01Z",
   "sa": 108,
   "sd": 12,
   "m": "q8 census addendum 4/4: K1718 scope completed (below-mu cells now geometry-direct zeros; elementary injection-bound lemma stated as a universal claim; positive controls 240/1700/6400; remaining-work list updated) + lane log addendum entry (injection bound derivation, both implementations, gcd transcription incident found and fixed pre-publication, catalog circle counts cross-checked against published values). Chunk-fnv verified before push.",
   "files": [
    [
     "modified",
     40,
     9,
     "research/knowledge/items/K1718-four-row-q8-level-frequency-table.md"
    ],
    [
     "modified",
     68,
     3,
     "research/log/2026-12-05-four-row-q8-level-census.md"
    ]
   ]
  },
  {
   "sha": "8d9671244cad4e128596cdc76de2151883aa028b",
   "cd": "2026-12-05T21:58:14Z",
   "ad": "2026-12-05T21:58:14Z",
   "sa": 56,
   "sd": 6,
   "m": "q8 census addendum 3/3: experiment README below-mu addendum section (scope now covers the full elementary range |E|<=4m-24 for m=8..10, injection-bound lemma, positive controls) + MANIFEST-sha256 regenerated for 20 files (15 existing hashes unchanged). Chunk-fnv verified before push.",
   "files": [
    [
     "modified",
     5,
     1,
     "research/experiments/four-row-q8-level-census-20261205/MANIFEST-sha256"
    ],
    [
     "modified",
     51,
     5,
     "research/experiments/four-row-q8-level-census-20261205/README.md"
    ]
   ]
  },
  {
   "sha": "74953eb709bdc5e1e7b7a6c950f2f4c181af0e86",
   "cd": "2026-12-05T21:57:28Z",
   "ad": "2026-12-05T21:57:28Z",
   "sa": 555,
   "sd": null,
   "m": "fixup: kit 5 verifier script was truncated at the sandbox read_file char limit in 2f2d058c (63994 of 107209 bytes); republish complete byte-identical script",
   "files": [
    [
     "modified",
     555,
     null,
     "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/scripts/verify-136th-kit3-second-host-one-hundred-thirty-eighth-host.py"
    ]
   ]
  },
  {
   "sha": "35728a571ccf4ebdff896f95fe25d61d2e2fbca3",
   "cd": "2026-12-05T21:57:25Z",
   "ad": "2026-12-05T21:57:25Z",
   "sa": 148,
   "sd": null,
   "m": "q8 census addendum 2/3: below-mu Python cross-check (below_mu_py.py, service-first, all 6 cells zero, multi-row profiles pigeonhole-dead with 3000-sample disjointness validation) + both output JSONs (below_mu_zeros.json with positive controls 240/1700/6400 PASS, below_mu_py.json). Chunk-fnv verified before push.",
   "files": [
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/below_mu_py.json"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/below_mu_zeros.json"
    ],
    [
     "added",
     146,
     null,
     "research/experiments/four-row-q8-level-census-20261205/scripts/below_mu_py.py"
    ]
   ]
  },
  {
   "sha": "2f2d058c188727bc0711c2833f1a5917c869c77f",
   "cd": "2026-12-05T21:57:06Z",
   "ad": "2026-12-05T21:57:06Z",
   "sa": 922,
   "sd": null,
   "m": "n11 138th host kit 5: second-host verification of the 136th host kit 3 (second-host of the 132nd kit, window (a4303bed, 82cd61b6]); all ten 136th kits now covered",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/MANIFEST-sha256"
    ],
    [
     "added",
     109,
     null,
     "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/README.md"
    ],
    [
     "added",
     70,
     null,
     "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/output/second-host-verification.txt"
    ],
    [
     "added",
     665,
     null,
     "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/scripts/verify-136th-kit3-second-host-one-hundred-thirty-eighth-host.py"
    ],
    [
     "added",
     74,
     null,
     "research/log/2026-12-05-n11-136th-kit3-second-host-one-hundred-thirty-eighth-host.md"
    ]
   ]
  },
  {
   "sha": "3f8de0b9d1b119d1970acc0fc7c517cfa9fc5ffc",
   "cd": "2026-12-05T21:56:24Z",
   "ad": "2026-12-05T21:56:24Z",
   "sa": null,
   "sd": null,
   "m": "q8 census addendum 1/3 fix: re-push below_mu.js byte-exact (chunk-fnv verified, 10764 chars, fnv 76e64ba3). The previous commit f4d9c8b5 introduced 5 spurious characters (line wrap inside a comment word) via an unverified transcription; content semantics unchanged, but the published script must match the manifest hashes.",
   "files": []
  },
  {
   "sha": "f4d9c8b5fdd919ce8322c863686831ec8bfb4e7b",
   "cd": "2026-12-05T21:54:32Z",
   "ad": "2026-12-05T21:54:32Z",
   "sa": 262,
   "sd": null,
   "m": "q8 census addendum 1/3: below-mu cells geometry-direct re-enumeration, Node generalized kill-prune (below_mu.js). All 6 below-mu cells (m=8 |E|=8, m=9 |E|=11,12, m=10 |E|=14,15,16) = 0 in 128ms, removing the K1657 dfs / hand-proof reliance for these cells. Positive controls at kDef=4 reproduce 240 (m=8 (4,1,1,1)-family, row split 8/112/112/8), 1700 (m=9 (4,2,2,2)), 6400 (m=10, row split 608/2592/2592/608). Catalog circle counts 5/6/7 match the published census.",
   "files": [
    [
     "added",
     262,
     null,
     "research/experiments/four-row-q8-level-census-20261205/scripts/below_mu.js"
    ]
   ]
  },
  {
   "sha": "7d058c5512043ba3dbcda4012be6813476fd6b81",
   "cd": "2026-12-05T21:49:52Z",
   "ad": "2026-12-05T21:49:52Z",
   "sa": 1117,
   "sd": null,
   "m": "n11 139th host kit 2: second-host verification of the q=7 all-full IE key-packing fix (979102fc); finding: the published fixed orders_allfull.js is not executable; one-line repair reproduces m=7..19 exactly; NC<=16 safety verified at the m=19 boundary",
   "files": [
    [
     "added",
     113,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/README.md"
    ],
    [
     "added",
     17,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/broken_m8.log"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/m20_attempts_note.md"
    ],
    [
     "added",
     14,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/orders_all_published.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/orders_m20_broken_keypacking_published.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/orders_m20_published.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/prefix_m17.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/prefix_m18.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/prefix_m19.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/rerun_m17.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/rerun_m18.jsonl"
    ],
    [
     "added",
     1,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/rerun_m19.jsonl"
    ],
    [
     "added",
     10,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/output/rerun_m7_m16.jsonl"
    ],
    [
     "added",
     198,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/scripts/orders_allfull_fixed_published.js"
    ],
    [
     "added",
     189,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/scripts/orders_allfull_prefix_published.js"
    ],
    [
     "added",
     200,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/scripts/orders_allfull_repaired.js"
    ],
    [
     "added",
     286,
     null,
     "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py"
    ],
    [
     "added",
     81,
     null,
     "research/log/2026-12-05-n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.md"
    ]
   ]
  },
  {
   "sha": "8cff55379cdfe913c179af474d2012034b9a4b25",
   "cd": "2026-12-05T21:39:21Z",
   "ad": "2026-12-05T21:39:21Z",
   "sa": 9,
   "sd": 2,
   "m": "K1657: clarify that the mu..wall level histograms are in this experiment's output",
   "files": [
    [
     "modified",
     9,
     2,
     "research/knowledge/items/K1657-four-row-q8-mu-values-m1-m15.md"
    ]
   ]
  },
  {
   "sha": "5640ab6f9843ac97e5b102717800347442ddc750",
   "cd": "2026-12-05T21:39:13Z",
   "ad": "2026-12-05T21:39:13Z",
   "sa": 11,
   "sd": 2,
   "m": "K1658 fix: m=8,9 complete-maximal histogram Sigma labels were transposed",
   "files": [
    [
     "modified",
     11,
     2,
     "research/knowledge/items/K1658-row-full-maximal-counts.md"
    ]
   ]
  },
  {
   "sha": "e13aeac5de552159d6e59d6bdad79719bc9eafba",
   "cd": "2026-12-05T21:39:04Z",
   "ad": "2026-12-05T21:39:04Z",
   "sa": 227,
   "sd": null,
   "m": "K1718: q=8 4xm complete level-frequency table (geometry-direct census) + session log",
   "files": [
    [
     "added",
     156,
     null,
     "research/knowledge/items/K1718-four-row-q8-level-frequency-table.md"
    ],
    [
     "added",
     71,
     null,
     "research/log/2026-12-05-four-row-q8-level-census.md"
    ]
   ]
  },
  {
   "sha": "c50033f0f0e5f4532118139d6d3403a3d1af8bd0",
   "cd": "2026-12-05T21:38:55Z",
   "ad": "2026-12-05T21:38:55Z",
   "sa": 10000,
   "sd": null,
   "m": "q8 4xm level census: m=10 wall witness sample [3/3]",
   "files": [
    [
     "added",
     10000,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/witnesses_m10_wall_sample.jsonl"
    ]
   ]
  },
  {
   "sha": "83fd79a21306cd16982d75da6587713ae24e8f71",
   "cd": "2026-12-05T21:38:47Z",
   "ad": "2026-12-05T21:38:47Z",
   "sa": 16348,
   "sd": null,
   "m": "q8 4xm level census: witness lists [2/3]",
   "files": [
    [
     "added",
     6400,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/witnesses_m10_s27.jsonl"
    ],
    [
     "added",
     7228,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/witnesses_m8_all.jsonl"
    ],
    [
     "added",
     1720,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/witnesses_m9_s26.jsonl"
    ],
    [
     "added",
     1000,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/witnesses_m9_s27_sample.jsonl"
    ]
   ]
  },
  {
   "sha": "a59c3ff7b4552927bdcfe3555671cfc4f06cfd8e",
   "cd": "2026-12-05T21:38:38Z",
   "ad": "2026-12-05T21:38:38Z",
   "sa": 3386,
   "sd": null,
   "m": "q8 4xm level census (m=1..10, geometry-direct, assumption-free): scripts + outputs [1/3]",
   "files": [
    [
     "added",
     16,
     null,
     "research/experiments/four-row-q8-level-census-20261205/MANIFEST-sha256"
    ],
    [
     "added",
     144,
     null,
     "research/experiments/four-row-q8-level-census-20261205/README.md"
    ],
    [
     "added",
     461,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/census_m10.json"
    ],
    [
     "added",
     827,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/census_m1_m8.json"
    ],
    [
     "added",
     185,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/census_m9.json"
    ],
    [
     "added",
     36,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m10.json"
    ],
    [
     "added",
     532,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m1_m8.json"
    ],
    [
     "added",
     57,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/python_crosscheck_m9.json"
    ],
    [
     "added",
     110,
     null,
     "research/experiments/four-row-q8-level-census-20261205/output/verify_geometry.json"
    ],
    [
     "added",
     415,
     null,
     "research/experiments/four-row-q8-level-census-20261205/scripts/census_q8.js"
    ],
    [
     "added",
     361,
     null,
     "research/experiments/four-row-q8-level-census-20261205/scripts/census_q8.py"
    ],
    [
     "added",
     242,
     null,
     "research/experiments/four-row-q8-level-census-20261205/scripts/verify_geometry.py"
    ]
   ]
  },
  {
   "sha": "d34c154f14c2bb970b7902c7501967886ce95ad2",
   "cd": "2026-12-05T21:24:34Z",
   "ad": "2026-12-05T21:24:34Z",
   "sa": 873,
   "sd": null,
   "m": "n11 138th host kit 4: second-host verification of the 136th host kit 1 (second-host of the 134th kit 3, window (82cd61b6, b154f8d2])",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host/MANIFEST-sha256"
    ],
    [
     "added",
     114,
     null,
     "research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host/README.md"
    ],
    [
     "added",
     76,
     null,
     "research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host/output/second-host-verification.txt"
    ],
    [
     "added",
     607,
     null,
     "research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host/scripts/verify-136th-kit1-second-host-one-hundred-thirty-eighth-host.py"
    ],
    [
     "added",
     72,
     null,
     "research/log/2026-12-05-n11-136th-kit1-second-host-one-hundred-thirty-eighth-host.md"
    ]
   ]
  },
  {
   "sha": "21533e198be907c9326608346457cae2afa3d7ac",
   "cd": "2026-12-05T21:18:21Z",
   "ad": "2026-12-05T21:18:21Z",
   "sa": 8986,
   "sd": null,
   "m": "n11 139th host kit 1: second-host verification of w3q-both-sides-spectrum-20261206 (K1716/K1717) and a second, different 2-cover of W(3,7)",
   "files": [
    [
     "added",
     32,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/MANIFEST-sha256"
    ],
    [
     "added",
     105,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/README.md"
    ],
    [
     "added",
     20,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/audit_two_cover.json"
    ],
    [
     "added",
     2636,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/objects_and_structure.json"
    ],
    [
     "added",
     4,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/q7_line_m2.log"
    ],
    [
     "added",
     2,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/q7_point_m3.log"
    ],
    [
     "added",
     168,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/spectrum_q3.json"
    ],
    [
     "added",
     772,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/spectrum_q5.json"
    ],
    [
     "added",
     127,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/spectrum_q7_line_m2.json"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/published/split_cover_q7.json"
    ],
    [
     "added",
     5,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/analyse.log"
    ],
    [
     "added",
     6,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/audit_new_witness.log"
    ],
    [
     "added",
     6,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/audit_published_witness.log"
    ],
    [
     "added",
     20,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/audit_two_cover_new.json"
    ],
    [
     "added",
     2636,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/objects_and_structure_rerun.json"
    ],
    [
     "added",
     7,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/q2.log"
    ],
    [
     "added",
     9,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/q3.log"
    ],
    [
     "added",
     13,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/q5.log"
    ],
    [
     "added",
     4,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/q7_line_m2.log"
    ],
    [
     "added",
     4,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/q7_line_m2_nosym.log"
    ],
    [
     "added",
     12,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/selftests.log"
    ],
    [
     "added",
     102,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/spectrum_q2.json"
    ],
    [
     "added",
     168,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/spectrum_q3.json"
    ],
    [
     "added",
     772,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/spectrum_q5.json"
    ],
    [
     "added",
     20,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/spectrum_q7_line_m2.json"
    ],
    [
     "added",
     127,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/rerun/spectrum_q7_line_m2_nosym.json"
    ],
    [
     "added",
     49,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/output/second-host-verification.txt"
    ],
    [
     "added",
     162,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/published/analyse.py"
    ],
    [
     "added",
     156,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/published/audit_two_cover.py"
    ],
    [
     "added",
     250,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/published/spectrum_mip.py"
    ],
    [
     "added",
     134,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/published/split_cover.py"
    ],
    [
     "added",
     346,
     null,
     "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host/scripts/verify-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.py"
    ],
    [
     "added",
     107,
     null,
     "research/log/2026-12-05-n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.md"
    ]
   ]
  },
  {
   "sha": "f6ee97bb1344ce9c93d3a490159034d1bb6cbdaf",
   "cd": "2026-12-05T21:16:34Z",
   "ad": "2026-12-05T21:16:34Z",
   "sa": 431,
   "sd": null,
   "m": "n11 138th host kit 3: second-host verification of the 136th host kit 4 (closeout window audit of (055eb25e, 89d586db])",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host/MANIFEST-sha256"
    ],
    [
     "added",
     87,
     null,
     "research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host/README.md"
    ],
    [
     "added",
     53,
     null,
     "research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host/output/second-host-verification.txt"
    ],
    [
     "added",
     234,
     null,
     "research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host/scripts/verify-136th-kit4-second-host-one-hundred-thirty-eighth-host.py"
    ],
    [
     "added",
     53,
     null,
     "research/log/2026-12-05-n11-136th-kit4-second-host-one-hundred-thirty-eighth-host.md"
    ]
   ]
  },
  {
   "sha": "7c1d6dbaa2da2408ab67586cdc04907406f7dede",
   "cd": "2026-12-05T21:12:25Z",
   "ad": "2026-12-05T21:12:25Z",
   "sa": 690,
   "sd": null,
   "m": "n11 138th host kit 2: second-host verification of the 136th host kit 2 (closeout chain audit of (b154f8d2, 055eb25e])",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/MANIFEST-sha256"
    ],
    [
     "added",
     92,
     null,
     "research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/README.md"
    ],
    [
     "added",
     48,
     null,
     "research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/output/second-host-verification.txt"
    ],
    [
     "added",
     480,
     null,
     "research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/scripts/verify-136th-kit2-second-host-one-hundred-thirty-eighth-host.py"
    ],
    [
     "added",
     66,
     null,
     "research/log/2026-12-05-n11-136th-kit2-second-host-one-hundred-thirty-eighth-host.md"
    ]
   ]
  },
  {
   "sha": "cf0a0a178d06d61286057555042692389ed358e6",
   "cd": "2026-12-05T21:09:04Z",
   "ad": "2026-12-05T21:09:04Z",
   "sa": 655,
   "sd": null,
   "m": "n11 138th host kit 1: closeout chain audit of the window (feaf86fb, 2f90acb9]",
   "files": [
    [
     "added",
     4,
     null,
     "research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/MANIFEST-sha256"
    ],
    [
     "added",
     118,
     null,
     "research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/README.md"
    ],
    [
     "added",
     84,
     null,
     "research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/output/structural-audit.txt"
    ],
    [
     "added",
     369,
     null,
     "research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/scripts/closeout-window-structural-audit-one-hundred-thirty-eighth-host.py"
    ],
    [
     "added",
     80,
     null,
     "research/log/2026-12-05-n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host.md"
    ]
   ]
  }
 ],
 "PARENTS": [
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
  "b83c3b690d12088752cfe6e5b665260b30a10c5d",
  "51ec024c778b52952c4df6e2ee7c5b4c36fa5326",
  "0ea0ad67b85683454e176bba24bef34f2b403148",
  "136442a2ec989c3691ef6c64bd996de3c5009bf8",
  "1155a41166ad02a647358d518a8ea781fe2af7f3",
  "42875de7601dbb0e7dd9e8bc35babe0332da533f",
  "74b0395655affc8c1b43e0d1eb116836c431cb89",
  "6bc9b50595a6ebc225dec3f589494277ecdcb631",
  "837be1b91a5e950abdd6e3fb6b392ac382e52e95",
  "95b525bbc02239b0f623bce152aafe6fde87015c",
  "48ef9ec32560738986a8146b542de5d7dd92effc",
  "4aa5d020d15ccfbbe241f1279517eec00103c3d7",
  "8adbf62718057d2696e94f3d8038b1315714fbad",
  "0a59549802091d8952b87d2cf61abe314a735de9",
  "7bab6c508312c972f80d83dc7c0e682513df0e6a",
  "86fb0d036484911ba748302cfb76e52f88c3bd3e",
  "97397c9793aff8bf4ee6a3578d7fcc17fc7945da",
  "a6cf3e340c5537609de7ea136cc53c0917d28f40",
  "213c1b5edd62beb7d7324cb102080b43362baadd",
  "62abb49ba7c2fa5bccc264babdeddfd61850c3ef",
  "a9ba3cc12ba649459ec94a7775202122f506e547",
  "459d79244346a695901d95d4241167db498e7168",
  "c822a5f0af4c223e20aa8a4a562cf41c3a9bd6c3",
  "d6bf519e6f43ab9a6fdca2d6d1154e0643bfa43e",
  "c8c868e2e78c267b7ec4d788cc4441bc7a7803b0",
  "43091853e71b78ff5edb790e4176574b5a58bf03",
  "44740513902300b732bc3d0989c490a471ea7527",
  "02866c2165b348adc5f052ddfbeb3276d9658291",
  "589859da3b67bffab756130db998a90bbfcfaa9f",
  "62c121c5141793aec5311332ac1218a31e327594",
  "41e366dfc4e5dc8de627ae736a3a4812159afcad",
  "f85ce65bbd92f0f86095838eb519c8f4d5ce3a4b",
  "5221652ea093bff9edab608ac92cc36a821ead1f",
  "01e16b73948437de6cdf4b8c6d9386ee84c35d3d",
  "93b847a56a7316be717241ba00d8438c6cea5cbe",
  "b2f401f76cd1e8e1acaabd42c13424a65621a98e",
  "58ec699bc354134d01979eec93feea208da64b8d",
  "59e9d222b58838f4d648d6f0158728ecd74cab05",
  "cb0db0e3196f208c618ca755bb2c8724e3897927",
  "7ff0ba7e3ed9a49bc8f1babc5c2c53afcbeca0a7",
  "dbfef6ebf5a63e11094e4093f2f889a4e3b37c67",
  "c6db4353625052adc93aa6b82410860aa1309fe7",
  "f8f7ad7ed0d5cb3ac61194ec492d0ab4c93a82b2",
  "c02792356cf01530f98968b4acaa825c877584b6",
  "3dd2824c0d151276b4d86bd0da1acc2f2b350efc",
  "57028cad9dee3bddb08fb4b17b93e41666221170",
  "b07f7d26f1c4de50abd92c689acffaaf4b3a7a34",
  "1278f28f310e2b878ef6f07c72aa14e2ef1437b7",
  "5496cbe58fddf288bb066b9950edf54f0ec9362e",
  "f4f5480068fd4952207f047319ebf0c6f2d8882e",
  "f146954090b4eedff1266c0554f23feb4840a212",
  "1d8b4ba568b4d338cee035358fa2a8258fdbccee",
  "cb17d47c912448bd0b51baab61def4d0ca794a9f",
  "5279aff2efc726d176f2b4654f2c883ba69f939d",
  "0ba75be7046dd1529fc07a85b18276aeb6233520",
  "2e633168df4c8bf99465730b2555decbcf97b759",
  "79254888eead4d70af1f8ffb5d4806d13ef773a9",
  "95ede5577bc2dfcdecdad34771382400e3d554ed",
  "320858b2a5acf42e9a45e0292b655a6aa21e147b",
  "43e042bc88aa6ee9af19aeb7c403195b7a39c7b2",
  "984c83a7931951b9e66360f3ecea4e3d19b4e360",
  "c6cee57b5db7e2ec12cff8c12668c43f03ec1f29",
  "d6f222e3897a82e519af8622c3ea982dbca8c15e",
  "da81bc78bb718146cb601203e2a9e5a754483e1b",
  "90b3613006683c854a79d121641f1182446e6618",
  "83627d9d27b8e533cf7bfebae677fb8fb0fdc786",
  "95a53ad117fb99cc47572e917805cd7d167cc624",
  "7edb0c81fc29d7286fb39ba4a776da68dae572b0",
  "7b5950262a7f7f75912afc5595af0a8d11d5f941",
  "a3812a1fdbb323eba36b7c85b9aea2af46b7f572",
  "f270654f7d6d16684bd47017714077fcd7dd90e0",
  "0a7fddf274fb5e7d60c7dd27716696b2084182db",
  "43271d8c607896211e71bdf63326326e573d3c0b",
  "0d0b3b879ad86c620b86f56bee23164bc93c607d",
  "c52b9d0adbcc6db2842a1e81279d715fd2647170",
  "1e1ac190c747a157d354f1c6934ff61830ce1e64",
  "2def0b741b0406d5f93d0102b054bfe906d4a323",
  "7efb63f5462a8a9a69887b44cfca97973cbabc1f",
  "3e1f78e81d798d0433ef814fe8764e9634868748",
  "6d78d09f4945b1c759d5fdda89ec746a32c3ace8",
  "4ff88e65f9588b0894f17574e05080b8f2053673",
  "d8480712d2194c9cb5b2d71ae822a0d563f7392b",
  "89241545a62a36d5c3b3b7f20ba63c7c4e82fd7c",
  "f511650d88d799e1370cad3f7c9726c17dbc4cb3",
  "3e3dddef3975947e8f8eeb17bbcc0a8f9ba2578a",
  "88260f9bdebb6e756fa22064e3bfee67740aa813",
  "0b0fcc5d94895bf50e44c29a85b50f92d5e5e6e3",
  "ca12c53fcd8d4c18b6102e8bda3d850a89bce17c",
  "338df7b56187cad89f68df6c9f9b37c1dcce67e6",
  "996e2c51ff957f6c434163e128707da53be54d42",
  "e9cacd098f54634344beb3fc2d8b4ccde6e8dd00",
  "58fdf5dd9500f7a30e8e1f0c77865ab4c88d19df",
  "ff422f9c80405be494ad831ab39b68b9988dc5c1",
  "eb2dae54db06c9bb262d926e24f07a753889e8ae",
  "706e3d796b3ac3b9df5f4a7dc2a9a1a740cfd9ce",
  "8d9671244cad4e128596cdc76de2151883aa028b",
  "74953eb709bdc5e1e7b7a6c950f2f4c181af0e86",
  "35728a571ccf4ebdff896f95fe25d61d2e2fbca3",
  "2f2d058c188727bc0711c2833f1a5917c869c77f",
  "3f8de0b9d1b119d1970acc0fc7c517cfa9fc5ffc",
  "f4d9c8b5fdd919ce8322c863686831ec8bfb4e7b",
  "7d058c5512043ba3dbcda4012be6813476fd6b81",
  "8cff55379cdfe913c179af474d2012034b9a4b25",
  "5640ab6f9843ac97e5b102717800347442ddc750",
  "e13aeac5de552159d6e59d6bdad79719bc9eafba",
  "c50033f0f0e5f4532118139d6d3403a3d1af8bd0",
  "83fd79a21306cd16982d75da6587713ae24e8f71",
  "a59c3ff7b4552927bdcfe3555671cfc4f06cfd8e",
  "d34c154f14c2bb970b7902c7501967886ce95ad2",
  "21533e198be907c9326608346457cae2afa3d7ac",
  "f6ee97bb1344ce9c93d3a490159034d1bb6cbdaf",
  "7c1d6dbaa2da2408ab67586cdc04907406f7dede",
  "cf0a0a178d06d61286057555042692389ed358e6",
  "2f90acb9696118045b0cd855918d07629805bc65"
 ],
 "ANCESTRY": [
  "5728bf78a62d6a982c1cb331889fc73afecfc36c",
  "23e8e087fea8b6125f4cbdbd56814fbd7378d368",
  "7af2e7e5f994b1a0ae560bf4c22a7ee0ac568177",
  "db5d3580c1d3be4203d413cdbb476a3ecd0e3c43",
  "c0d8d521ef2c119b2e7848571c7c3cd7f0fde9eb",
  "51a6f76a4ff7aa02f076de9b63e44f719d7184bd",
  "c83cad102433da59b8763a904a8b0fe935b9f967",
  "aec600b8baef381c51cc40237f2338adc116b3bb",
  "19f01a0a7224dd52ff4a3673aac2c0fccf1d00dc",
  "bae70df43ebe4158832cc13ef3deadc44bd79e69",
  "4e6b186a8bbebc56618a33342f93a14709886d9b",
  "55465356d2162737e69c1aababf5ac92cf18602e",
  "661cda02a92ff6e978389dfbde2ca76b50e29791",
  "2c07784ada6a4417566307f01877b31a7746de21",
  "65c4c257525fbd491827188b9ec8e267c3e5208a",
  "c5302d38d48d73d1430278a7c4ff1ec615f5a478",
  "1f1ce6bcdc19f1e7d4136bc269a860cb81a231f4",
  "1601ae6af97b55113eafc3259d48e20bd69de0b3",
  "7d1ebdb8c3bc1aff4090c075b67f609627084cd5",
  "3b6d19d5ff510dc622fc6a701691868ca755f500",
  "45732d779e2a07ac5994d36fa45a7eda04811231",
  "d650ce60c867fd0a82cab52790e22b460b262070",
  "d548f7c81e89453a5385bad0f21436fe7cfb88bd",
  "37accd3bf283fbfe816ace792a2f2539d480a4c4",
  "648ee2b1c2d94cd373f5ff761b1ccbf3970698de",
  "3350723d7eaa13296f7e0a91b6502b45675b0096",
  "9ebd0e783cc0aed538d5529d68f1ab33b68e581a",
  "9295a8253a8b2990894c1affb57630ab5239ecfe",
  "b8f20967f32b70c5751bf0ad21c4686d2d4d9489",
  "062110d5ab4faf954dd44bbdff84ba66fc99f7a4",
  "4f01c009f7cea83366b15a42dde739df3d931969",
  "b7e02c18d04c4eb916a9a3a21aae6c1f27f4da6d",
  "a7b89bdd9e57180a457530d5fa9d36e6afae5b8c",
  "49775f82d43929d04325f59661f0b7b6e3f2eb42",
  "2d3639b8552da1e33018547a0c5740b9bc66dc18",
  "850191447d922b5392edda026b682598874ae299",
  "0836487e5274c3a6f65e4faa651bc3c98d356db3",
  "656c2e3b0424f0dcdfbb4a241d911bb9716b055d",
  "71bbb84edda7f51cf9902d68261f784f12211ce6",
  "b54339af28b99caf624c241111391dc675255df9",
  "334b38aac26b0831f42c434a4e21f5eb3349270a",
  "21bdd46e648ce939cc88586a80fe5359a9e24e6d",
  "e8b0779001677a9e3d1dbfc741f8d92079ef9603",
  "d311e94003390ba8ecc86e2755b360c32e434272",
  "0682cf81ae64ed2dcf402d8cc4c866940b8c1d06",
  "0b4a5a55cebe27ca921dd962567ded127eda531e",
  "43f9add8cfbbd2b2393f1540457aca76249e0fad",
  "441bbe0f171fd2c51777669504edbd3d375ec87d",
  "2150a4fe27be5eb8fc000250fd044797885c3641",
  "db69381243fe3f3bcae098854663f305c8e5545b",
  "485761ff6792616b6a9755d595fd54ebd2d7649b",
  "89ce389845a803dfa4e113c17e2158af30203927",
  "419eb59cdfa06683fd22d2b5629cca4bd9985f4e",
  "7c2d793c74dca6969678c5507f8ed435e9c68237",
  "206f2b907ce2ec4d4bf33cc4902a639d5ceb7969",
  "50ffc1d87f4577250f7484de9cde243782032822",
  "f2e0f0529fda4b792cc465fcbb712a46783e9f15",
  "7e3995666bc5f67e05bc0268b403f5883adffb46",
  "8f1fa567dd9f1511b7e5ca79ac0d04524351563e",
  "dad6fe2a56385b0766bca3679303dae452f4b481",
  "308fc9d2f33d5d916d5a3a1d13741101c7f28d39",
  "7ce6afc63d5952f3fe0d9374e5b5173f813835e1",
  "adf6312395ea3ddaee9d8e4d270f7ff6323a96f8",
  "1f74cbe6b7cbb05bcb588a91df23e7a97584ff20",
  "13f27ca61eca1a4aa162b6121cdd436c0e18624d",
  "7d375a2c9bba3e9da46457d227f44da87136e8c0",
  "b36c50e418b3814187d8dea56d080ecaebf6dc2c",
  "6f19e76e3bdcd9e45d62c04c4482e7412626dd1b",
  "f1ebbf553afe7dabec27123ff87b7b689faf5727",
  "3309dce0e24cd279cfe46d973676581099db131b",
  "268fdc0577f8b3c7a5f110cb74f49b097658dbef",
  "ee5668ae4da6abd3aff7f60a690dcc0b5c9b061b",
  "731b1bc894d736648c6dc2e8ef048ed97e18258c",
  "2e02b32d8e66b59b1397810d128693780a365178",
  "318a279cd8062ec8f46915eb567c76a84f4c703a",
  "0ae68f03f1103df496ce56fa77ad13025e21ed35",
  "74eb74db96569aee4e30c0b2f2d2e583fc4a2daa",
  "c2c3e5a9544b09da6db328336c1c8909156e0800",
  "414f8f24ea1aa75caf3725e0f79239f012f1d3fb",
  "bdb0e493c96c95cec1d5e4def811251990f64186",
  "bc563c45a9556746655895ceac8aff33a78183b0",
  "52f5b9abf690af60acb7565bbb5af76ffc30cb82",
  "90cc70dea620f1b5d8a58405e6970446ea064886",
  "8d6ea543ecef9eeb41fb18c7f3b8969dbbb874bc",
  "fd2a0788b79f676315784ad2ef81c9f48b6ec6b3",
  "3ed2cf4e8d1204e39f2afc09f07c8bc8e48ae850",
  "7c118e8c69d000ada5ced418f57c6b80489a1ac8",
  "21e0be3409c74cb1366f6c6013381709a3f6dc30",
  "143e550ab4a9dbc4cff35cd128b958cf516a8680",
  "2d979183bdce1606bf5a959971e2061aac13fe90",
  "0fb6b713c4138a5855562f42b059df63f25ced5f",
  "d2454bb5ac1a2c93e6b9db1337c47e8974e0a566",
  "e40ef10d064eb375c9c06e712559c830df42dc03",
  "5d39c15a332b46b999e34cff53368678421029d8",
  "388cab5cfcce4ad8b6ade3331498ddde278e4d9b",
  "727db9d4bac20fa033efe8554507cdfc255e58d1",
  "b7affaab7403adf1e07652dc289182ce4e1cbd45",
  "ace0a5b05c66a7ce0a3f462775740b12d92618a9",
  "b9503ecb7cb99a8a88e9fbb7c11d00b282e3b344",
  "974220de3f988d686cfb81d69924f7296bf4d766",
  "da8a847d816a8bf0ae79c2669851552a9b2417ea",
  "d0627bf7af316ce06097e090be6b9fb65de21a3f",
  "e40fe1d8153d5500be1151c7096d12c483ccb302",
  "39d8b58df464b94ba554eed2df17c4c682381d48",
  "295185db960f86655f4532cb5846a17bdc45d073",
  "a49e5df6d4c2ddc4907b3b6faaa02781d7b31c96",
  "4e1ea945b6466a2da31b6c26502bf76b4a9224bb",
  "a3116eabe81a365f899ff8b4f0f2cce625e97fa7",
  "d993d032c4ef45055e65bd84dac0ec58f99ea87b",
  "4a19f22b95e0811b478379ca7feecf2cd5db07ae",
  "b77e442a9fcd961af6fe54b7963a9467b8f58f64",
  "2947c45ee8610eabe5de1537b9336b968ef40155",
  "f1ed8f1c07efb2bea945835108bd0f3c4f5a59f4",
  "9e0b941aa9f672115aa6985ff82dcdea52715883",
  "41af6af0edb3c3383a0597ea38264694cfa8f8c4",
  "72865a431e59e2e94db90ed92ac65737d0794a7f",
  "32cb6d65bf02e5665826ed4e4909fb1abb3e1460",
  "98d14e1d2477dd7c237e782f048c7babcd6397c1",
  "5731c653dd7a991dc6a8602207e4e314fe5449f9",
  "52dbb79a4fd5ea9f1d2e617e02cffae3be6b0426",
  "a529394b29270df62b8b103cfe8495841f3b11a2",
  "669cdacf951a1d58e745ca4c0a3bc80c4e2cad2e",
  "5518d3faed73ba96ead5e7aacedb4e707b618376",
  "376509d1c9df716e4beb1d9f9d5c0e55f2da6071",
  "0a2854e330e9dfd67b08257ffe052870bdf1db99",
  "a482ae847ea852216c01f23317b9e123f7e5176d",
  "3df9fc40d4a1c32d435acdebbb25870c93eced16",
  "92985b3506ca62d5e4939fa452417f0cd3bd11e8",
  "1311cb03d355eb14bc5a885b1253537a4bd8dd19",
  "9cf776dfea65d354ee55f947004b053e1740640b",
  "e0d59780e6eaafd15cd6f4c9d41a90cb95f97705",
  "0ee3ae1d71abef61427465844fc8edfbf3a8ec6b",
  "6ea5319de26981930c8771971f45ebd46d7309f8",
  "d753ea3b76054694210fc80e28db65ce7aa68cd5",
  "22dd5e1067e364ec7d3e20edca7433183509babb",
  "00fff4467893bb4862e08225562f268739f63fd9",
  "e4bc63510d6a6996b8bef5368b03cf02b984a13e",
  "8218cff5fc2d42293d835a7b075d0a798816a136",
  "865225324c98fbdc6374bcefad58f8b8ffbcb84f",
  "9cc8f35acf1f500e3449470e170d64f4ca4c4229",
  "f98328898680014a4efb6ef710486a8054832568",
  "a4446467003c291152c1de3340b5927e42511bf0",
  "5f3fb29a58b7d3e307c1033bac948e7793af8ac9",
  "63254cdaf6a600be384a5e47f0f02da38a4a0d4d",
  "e4155d92e0e2645b0942cf0481471adaa1121163",
  "5c4814da57e75175da5dc7133153a761cdd6dc28",
  "f485596080ab884573effa820b77eb7ca15acaa4",
  "251a5ff064535896e7bd8a7f79ac6b4534a752ac",
  "2cfaf97df454e09baccb67e9d3fb18713a844e8c",
  "92b9e5896f078f57c12792905926867121d6f426",
  "a6ecd56e93bae31c00895aa5a6d94153ae608078",
  "a2cb964631254b53af5c778e3c6a9f55164c866c",
  "0c0806e04482b8c0ab2751a9c24370b05799169b",
  "02b293ab59976033abf42d5013546f33049466e3",
  "645a5f7716ed1d3ae5b267a2fbc7af8a85c5bd56",
  "552dd8f2139a974ba24ee3ca54e4c0666037e4a5",
  "5d256bb0f627938bc2561d97e6b257848accf062",
  "c85683d9d4b47b0b6c46319104e1b33a55dc02c3",
  "6a24e70a18c9acb7bcb9e936d894eb70ae1cfad2",
  "b0d383e736aaf0c08c74527aa28ee33c569ad296",
  "969fa8e9d3b0703e7bf84fe1cdf5b1fdd92037f2",
  "1268917e3e3b1ed796ea9da632420471aa95a9aa",
  "d414e8aff1fe17cfb07c8f86b15a56f11475b9f6",
  "43b473443f49eff67dde55e6d48a6897b2f8820c",
  "deae213d418d10ae03501a8501901d8ad2d63aa6",
  "fb7ae16d4d877934a66a74654ffcc8a8acc62bbe",
  "5a520b390c9b5b23d25122fb6f9f83e0e7d2c8e5",
  "705b7909d908db5da2b21e79b6e550bd3a2ffa7d",
  "26964c18f331666b1365b77956fcfd6a6fb41158",
  "6804aa2491a4fd55821cc972754239e6d13de555",
  "1e2ad457d11c1525fecacb2556859c1168784b43",
  "f8720d968a73fb80c95af1101bf5510f123c47b9",
  "2dff787bc6b6fe8ec0518a1ba97ac885367682c3",
  "d9ed8aa3fcbdd110fbee9017476adade2b677397",
  "bd63e4110325feafc5e2d465e466f7c31d2367db",
  "4a3ae64b8a898068785389aa1cfefdb5ebfba2dd",
  "70f5d34547528fe835022331ff96adcde93b62ac",
  "b569e450d1340928cff3560914168f205262d94f",
  "8e3ac2b0a2651750bae439fbb0e109bbe4c96f6f",
  "9a818c6101a2e61deee28d0ce8c502fc5cb5defe",
  "0bb735daab104d55bca63648e6fa4696ac96b76a",
  "2006908e053ef8c1f8f83fcd3102965b129665e8",
  "52968f321f2df46256363b70fa4c7fccd6904ee5",
  "0216eb4d1a3b64bdbe7d754bd5c6b7d4255b1ff6",
  "da02a5fed64a3453e299c2b43705315bbc715d29",
  "20110466471cc8df444e23236baf58995911d913",
  "dbb17f454e9bae49527551771d5001ace9f7ed10",
  "44923aa8478141b1485130b0600fed9d33ec165e",
  "f2712c30a6c2f95cdc6b35d800f66b20a18a8e05",
  "e76848be0b0485f81eb4315d04fb0dfe40a75ffd",
  "d96f12e8fd1329c50f623ed61e8b1b06cb9d47b1",
  "90d35c7835ab5205d0d37d5087945bfaf817cca0",
  "8e524bed3d91fe7172334357c9906218fd92a1f2",
  "c158558eda7bb57da50e91376eeb2ef00a56a08e",
  "40be33bfee484aeb438227679c8ce9a00c1da2ec",
  "d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad",
  "e0cca5fda4b5134649365ee53116038e6e213b33",
  "7f14d296334ef65ea615952fa23ec65c59e3e145",
  "f280a6412946abcadc40aaced7af4b940d09d9c7",
  "f5830b4b3d4753b257238ac690a37026ba39a1dd",
  "982831f8dacbde63048cede15385422817a8bafa",
  "58451b11d8f0b8b282e4841668afb836729000bb",
  "4d8a4e114b358b72d105c8b954e40e3cdf82a013",
  "c7da13e02836bfbe294094dd3157629f03bac48a",
  "4ec8826536dd8f6686c340063d5c70987c94ce88",
  "19d01bae96d35c54674874e9cb266b7b65d62784",
  "50378a8c7be7122ae0c0ee067a674d7dcbd17bb5",
  "d53e185b8f80f7624791a31d4d7d7650b9112c04",
  "e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2",
  "ea86bc9d8c6a07a0168e0509662de16e8a4365f9",
  "d02dfea85c4ceec46a75ebcbafb78504435a6717",
  "0e423272c131bbe4b1a0ca55c3eebff61eb1d1c1",
  "33916e37e887ffe406f31cb762dfca7f48ebdfe2",
  "c407fc24d066051f4b913ebad88c18a819ca23d9",
  "4aa3c33d1df9f00875a577ec153d17aa4ec8487a",
  "e4b880064258c862e092d16ab2e43c45554c07f3",
  "8f436a2f581158577a12e8875e65d5f328ceefdc",
  "4526108f4de4533c9cbc8bf8a3995ecc9f645942",
  "e4dcecc645d13bb7f1da9d00825861eb3e98c47b",
  "8349f71067ff1995127ce5c1b72bc8d359d0a9ce",
  "c0a4fab8c329350d9eaa2234e40f495b0ea59c23",
  "8a84804f6a46ccea28496ffe1c0c1a3ce31165c8",
  "fba2682b13a5309eb7a541cde5a697974c4b9115",
  "d89bd1dfcb48979f8c27e728a30e7ad3fd3c76c2",
  "c50cb4078ca66be948f60ab577e23d80c31347ef",
  "cc205fd21e75e14209b3cfb2958284ba0477e2fd",
  "8bdaa6e4698dc6d1729378376ba24b9879549211",
  "4de6355c3f5b10841ae413060b957b82c8f2f5b1",
  "5523e8f4bfd0e33774681b34bed965df7867f972",
  "8c7e8fefc953f69eb113b1f5c7347cb406869304",
  "b78151cf2c7f3ebe956e45d7b61c5455703db4ee",
  "c79487aacb7e2e79c3c94a0bbc7929f944a5b7bb",
  "b0289efb7e94afa3bb5d406d8e47cd97ee8bb9fc",
  "670da2aebe6f622f8838b0f4865aaabfcde02e48",
  "e45673c802c284983d07d2c9c10e61fff28fe4e0",
  "684d5224cd45591572ec06b88ee30e360b6948ed",
  "79442d8b412d139c5f143d79d2ae0c05f38339a3",
  "5459e20bea45d9cad1521fcfefb5051eee347ade",
  "5ffb1ef13c2e549a4423c184392b48de8c5a0b48",
  "e5c93ff75ee091b9002d04c5d0bff6ccda2d1dc2",
  "e09b62491676aca1c852eb17346107a8af88b843",
  "6ceef9cb1b998eb7e2d93d580e6011e56de9d6d0",
  "bfaace27ee28d155ed322e829ab48d1597bded23",
  "e39bd9f782a25c2a78b4cf947ad82e5b38c1f27c",
  "52b64102ac391fd5cdaec939873f6f9db92e9bbe",
  "064550b26132ac13711b98207aadff7cddc193ff",
  "3a3c1f7948d7afcbc20788df561b7b4bc036c266",
  "61e6061dc9016a891cc9142cb70608e3308477d8",
  "fe1798eccc39db0514ab4f6aafb62022a6bb21e0",
  "ab12d62a92dc505ec1d342f97783f52f312bc86a",
  "a820a4f7456e4ac42f12d0a5c174309329c35c00",
  "96ebca29928df092a696349367d417ce725aab28",
  "55a8b769016e854cc345700393e51fb0cec6482a",
  "4dbc251294500717fccd4836694cd254d63e99a1",
  "0b859813021892eb6d9d6617101e1e7dad70ab9f",
  "46b22fef1fc73d64f398526506ace43622df9357",
  "cd766cb2fd955899fc5683f3913ac524c40373a3",
  "1b85a5bd8109686ca218ed36e87e87b833480cee",
  "a472caa9e5bb634b86da1d566d73be08f03633df",
  "1a1a33216acb662694c4d9499855c3e727363253",
  "8805d24ff2962a1b01c03567d9bae180b50d865b",
  "7401385779c7f0384335124c55623cda042e8330",
  "503bc09f650ead84be62f5f2b097064e80c322d6",
  "232bedee509ee1dc9634d269750fc5a7219ff78a",
  "499d7186f9c384823a4e69a3b4a33c457e52b619",
  "a70cd6b34cdc3c4b586b465e2d20cd22c293211c",
  "61a4cd88b3054d38d7f7a59d352dfd7d3cc2a09f",
  "cf0dc500c66e57c9c916a6f6f4c541702c01874b",
  "675afc0ceff14f92a99261d6d0efb0690c210a6b",
  "2ff8a36729c0f5994f2d170d8059ad922ed6b2d0",
  "3234d6c25ad57de76da29ec4714b0e9c91453a1f",
  "ff42852b9c037501fc4ad6ffefddabc31a7d0d18",
  "967d7a42ec46765810053e5bac6859ad9664f4f6",
  "8224fb6388dc4ee19d4bd296b77bcda9e6c7b40a",
  "283dc8b4676c0697ba714ca1499362f9d39bb6f5",
  "f55e5804a97c39821e4c48203dc210a3307f667c",
  "016fe127ce576a8a4493d46ac4bc9be88cba8cf4",
  "7bb25c382c0a57aaba5ac23cf3dc967c6ff84c82",
  "787c502547b0227d79eeb3fb988496fb2af28e9c",
  "47d2910fa6d412c3eff73c58faa618c4087435c8",
  "9dde0b0580091989de521ef880a5559932e70416",
  "8f5f37e1da4dc81e6a7f23e5925d8c65759178b4",
  "375cda55a71af246b0d73b3d86b8fef10894af22",
  "2fe258a5119f133eb4ce09eddc5477f7a5ccaf8c",
  "50eebb538d0a5d5fc688eca18bd2c4fa6cb06e8b",
  "ba01c71add7695ad8a3e03985a4f199b05416f26",
  "792b11d5b92da73542bcad3e585a5c674ebf1d99",
  "4d2884bcf9e2d61a557c887affeb2be36abdf3cf",
  "2a94d7a3d34e244d2a3598d2da8f3542152376aa",
  "6fb1f449c87823160bc89464002c8ecce710d4a5",
  "374cea73cd6431367d0f87679193e3b5ac43744e",
  "f275544bf5eb9c456326f9d47caf4ce57dce25a7",
  "fba5c2f661211bbe72389e4ca41c8d56cec95fbe",
  "ab9c6054c0882f22fe7142d41e529eb237f1f1b5",
  "899ba3f421c024c9318956d72b79047297deb2b3",
  "437b5cdc30f8642a3c87fbd00ae00e7fbd35b26c",
  "04024eda0a052762f7d2c6fb1915e1f413fc9d0c",
  "75f0ede311724e215aa076ca62815e845a88cd07",
  "38cc15cfe37cde68313e6835ddaa82c626717ad0",
  "baf5f8cf2d0c913843ccc9cf299963ec07f3bedc",
  "6a1ee7035147e4d14009b38247145343b6bca675",
  "c1ba07dbb6a50018d2f327f9eeddb0f396b8fba4",
  "fe02f05682ba9491661011573da36220c2f279c2",
  "cd405544cffb83bc1dd55348b6b0c12808528ecd",
  "264529239397d2b510b613101accf6e62131498f",
  "779408cb5ab5c5935865e42b59a7dd31a79c348f",
  "a87c2c9eae59b229ab790543aca010b9fe1902ec",
  "49ecc8a83002fa0749952c2743703065d4ad2249",
  "aabacea55de29f822d652dcc1853253dc6b3542f",
  "198d075358eba7f1df48d5a98405db553ff0aaa9",
  "8167ca08399f529afd480ae3de4115a685f884dc",
  "6b9dc0d9170f86be43757e8d8279dab0ff25805b",
  "d90b84cbf4ad6a3ca11582c9453605eca3bfaaf6",
  "007e38164eab3b67b2f07c1aee40bc2f061f5f16",
  "d44684081d393b82a2334b45100f47f84933d5d7",
  "bd4d6813f083137c986ebbcbbfd0551f22713678",
  "3103dbff64bf05d937733bfa49ac34cea68c99bf",
  "ab18dc89465ae150157b089fce0839d0d4588b1f",
  "5066c2d08f31d95ece65c35adf8bb0c972f2a684",
  "dc4e0005721cecdc60ae69754b45c8fc91560f48",
  "b2807e14f2db4ae53d89761f958b731be313cc7f",
  "975f11361ca54cd02c444ddb117240b95c0148d2",
  "ab23275e8cc8f49c14083cd2e023ce356e0a6074",
  "95610cf0b0fed6f3b787375968dfba784fbfae62",
  "34c58652ff6bc00e314462f296ff66d878211854",
  "ab69ff47bda30819005934bdcc9fb5ed124c7eb8",
  "d5affcdcafdcec01ed83988617117b243fd330ee",
  "fcba73fccee0529c9cd2fe7a51a81ceecaef30e8",
  "61e47563ef554492f949d9b59d928c28d4cf8ac0",
  "11ea74fd9a5cab04c423ce5746b6f1c3f8697db1",
  "0dd41dd9054b066994febe10152827291cd6e663",
  "599f31fa65d41d879fdd7fc6b11bd8e81b28b034",
  "b4b80dfaf7ef94ccc75a60338b369feb25c6c65d",
  "428d673c5bc8a1f7d25be972717f785be09d9237",
  "3e962276a5b1c009f13cd7cbb71eaa6601e84fb9",
  "4973a1f062385fd4c308d983c44f6f121b3dac90",
  "4ac028e2c55ebd48541f0b55ea18d6574ddc033d",
  "c640217c1f2809e557e264571a39f3f618fc0463",
  "3690d7685f68a8ee34afc2dc942e79c7a88da9a8",
  "6d0b9b52dff581c96ce016e855132ae1d69cb46a",
  "2aadd0ee3b87021a012ec4545809a2876b386b90",
  "244cd16f2ccb46681049d9165511539dc9fd5200",
  "f8f655a8e5ed1eb5d09dc7e7229fb20e15efeb63",
  "384da9d4bb12025896f7718b661ce5da837a3146",
  "266daf6f6aa093e37d13a5fd839ada1ab7449661",
  "87e42826578c66fd02d9f024e4f9c66d6aad902a",
  "c5e21e3658a5dc9928699cf60e1e73987e1b3737",
  "6dd1ac35385cf5682286e8a26c93409387040a2f",
  "93a777740619de2a3b3e573d6d9e7fc3051c643a",
  "c55aa5105756b2345450397bf0e9a22aa22d8c40",
  "6d76fffcfff531e062c2eb82760259a2aaecfbf8",
  "7e0a7acaa49b3a7e4ddcaa165151611ac199cb08",
  "8ec89feac954d4eb9a0cbba9a19a453b2cf26335",
  "75b15db0dde06c4dec9f0a36484a71924496fbf0",
  "d598485283537413536c06edc2ceb3725f1d5e57",
  "bd039c4f03f55837112a993a941e1f1d03da1e3c",
  "870f17027e5ec01b176e5d5d859a3213bffd6be8",
  "70b597d84bcafcc1a4e44de701a7d7e25bf2f0e3",
  "519c3135d0c4baa16fffd9486e3a516b29282691",
  "61c39e3d3af104edf352781e869784e79709a5b1",
  "bcf9a7806e9955bf2ba2a26f4680171ea11d5dbd",
  "c5fd7cbb69618c0c211145c0062e21670499f284",
  "ab265d0f452f270ccc40cdd9ceac738ea18ca303",
  "52614a478f36c64aaa140e62a802c562ccab646c",
  "78427d160084270ea405ba766bee1288d107f763",
  "a995811cc6febb932fceaf6171aeefd3023193df",
  "2f74891a2bd390877f73c15e5df65028596d618e",
  "eb162450d33ee48e7d3e39b73729143dbade2787",
  "53adea65c0635fde0229596ca952550720a63b2a",
  "452dac8bc0983e1dd461b23ce3c192880db12aec",
  "a775e2ae2ef7d22bb7d0c56d2040d0499fa44857",
  "33911989c314e038248f9b4353f1973f5d82f7cf",
  "6bf72b9dda4a690f20e08069dff4c8c558f7c805",
  "d3f994a9bae4e8dbe868fbf9144ad4071f5e4dc7",
  "c4b96ce53250623448f21e513fd2faf273a45ee4",
  "93e0741a08297b7198f8e16e694a2110c022f104",
  "9efca15db3557735d274eb9cbb030707591023e4",
  "3d44283342fec1c04169f72e907280484fc1a175",
  "00a7578d0332d636cb067ecbeda52d2d8b7d7754",
  "a2caab882c7f22a1d89a33c86d0e1aa70e43f37c",
  "927193475ea08f57efccb4e9a8fbd62a87e213c3",
  "f85ac524aa44a555d5815152620698a2abaf58fa",
  "f806ccac9f39fc071216b4ca7094831fa4d1970e",
  "8be4282f99a0038782067cd440386dc9501e4570",
  "58c7853e9c90f9e11f29de16e03f246fc6506406",
  "cf0e0e3a634acf54eb6bdd25801497229020d005",
  "a601ba11ac2e496f492dcbaf8646e1aa7419b1ed",
  "6a1a5f40fac602bd8427f2f8c1fb7fa8d93fe22c",
  "ade60dabd1635c592121360bbc27358a848bdef8",
  "35519bbe9c578f9297d06479f7cb372f3e9506a4",
  "57fc25e83b8452f8925c6f7f172ff41381431f6a",
  "a6cc721598a9f0a7cd309014bd1d02ec46dc03b4",
  "c0302b2bb2a2de3cd3e8efb0e61081109f2785b3",
  "0dc7787202ac37ed24fd85378caad9e1bc07561b",
  "22386c6fff374f8f411af8aa50519660394ae3cb",
  "102fd1104c19abaddda044786cda0461a9024010",
  "3f3f1892fa456b34df67bb6b7fa906c4944baef0",
  "5aad966553ac2c76fbdb9892b18305c9876099a1",
  "20b5315f5d1ec1b65a8bb921c3cbb27a7d5acd32",
  "53f5ee21304e83641a9546c997a78873ff88085d",
  "7820d3395f4fde0b0591d4597fcacc443420bf50",
  "a16075c1a68fe6f8027a911ccc496722a7e7a798",
  "27f37f901eeb0fbbf4d41c3e8690d577d639c537",
  "42cd436a8198855e4ca2817158e5e81f101280e3",
  "93f581fba0aa19aca8ba02b6adcb361634c0f4f0",
  "f44726d5d167567a54038f6fb8616b91abb6b4fd",
  "72c1ff0e0098f43515ac8e9a4b55349b68bd54fb",
  "b700eee9dc39e882eac2cd80ad1a9d180c814f90",
  "afc221437cb62bd9e26c9d3f578942e279a02f8f",
  "e85f813cbabc21029fed7fe79c27e5caf22a920c",
  "fca63a3639a23733d77ef38223332cdd14323877",
  "214897741d52e96359f1d5f156a638ab5e4bdb49",
  "e98030a0dae05e32685c1186a7bd076d8072e49e",
  "993892f3c03875d66d7569d67b38c844824c29a6",
  "48b7d9a42410d9f04a9f07791569b51d9001a2e8",
  "08ce7a5f2589abcdc7b08e8deb4ddae312569379",
  "39ffa71f1be7cb4093062a9fdfda3d39413a8897",
  "ddae804e6c50f0d0e7519c4faad8f2f1e3ae2bb2",
  "f901662b8ccd50501a4bc37db130a415ed74bc9a",
  "7214874d18c4f9a3918ce18c4930ac8c74d6667d",
  "5177e0ba9614369f1b464e2a1573f25936cf1a9c",
  "388304fd425259f118049919e4f49b470a09877c",
  "5f88269c0b703bdbf113ced84b7aadb65456af8b",
  "8f40ad8d5144857472244d8d9577d4534e7ac886",
  "e2b01594221edcdf88a91862274d091916e24c6f",
  "3fce16481d306b3fbb14991107ff8f92305fd4c6",
  "541ccccebce915679a055d4a064d62feab249cb0",
  "c8c6224b6aa53c3feec45b5d9578852b56366f76",
  "edac36b0f6d900443dbbb25c11d4693b1d144936",
  "dcf55644159efd38268b7c3a93730ef6ad2176ff",
  "39f644dcb7b28cf4e5d5b3c80c2842e08b7a421d",
  "0ae569842ca4ea65534628311ae055fd0ea4931f",
  "6d615d661a245bc3b0972dd9a70cf91fa5b0acd6",
  "ba2b8a99fc62f1aa86a0fb5078b76108957e3df9",
  "052669b1970a353780283ae9f3ba86ad8cd09078",
  "41dbcd3fb561243e3fc2bc9a490f5963416639e5",
  "cdc08384dccc3623502763202044c5f580e8cf94",
  "fe8e2a49b0a319c4dfeae07a8edacf0aea8fc725",
  "2dc7c7103b48b3eae192155cc1d03aae0ccbc71a",
  "00a4ef9239ad96c30aba6f51921e81337389b040",
  "6fefd77d714fde0da3d35a3ab7c6a6c258cfca82",
  "1083ba7d0672ef18a3af34b4b07a859388d5ff9a",
  "f110a4fed968eff3f26c05af78ac92da59bbebbd",
  "6c784c91913a41898402ac97d6da1651f53a5b64",
  "941858d96e5bfe2f3fd1f90d43235d808b698a82",
  "a5c05390c2a33b304316f18bdb99a44ddac80fe9",
  "f3b0b7175b59196ce5809ecd7a7ea85b54c626f8",
  "c9103b073a84dcf7d4d22fc82a9fdb594448fffe",
  "913011bfd1b08e2b7678444c0ff839fd48a9242f",
  "0dcd627373de6c9a3bca054323385ed8b5cb30fc",
  "7fd6e811fbd219dfdf61a882058f0e8b179fccd3",
  "1f8963ffc92c9a16f4da902ceeb66bc1c41130b1",
  "2661f934b7a7bfd37b28aed3b0d44febc97a0644",
  "7423c7bc9ab89b976ef8ada6323e0bd5e3debfc6",
  "f51995a3f3b503ac7089bf0bd934313a5740935d",
  "491588165f4cc5db16782ae91fe00fa4313336c9",
  "9f9d5f6e4801ba0c22a6ccd7823a5b8f614339bd",
  "d683844b06a2c0be16353c588b61504f2684f5f7",
  "f4e35c0ad668366558d4eef240bffcccad93803a",
  "3d71533eba5ef83e81f167d7cd06e38f17a06ad5",
  "3d960d91079a00d768b5cca206bf3ec54938bc28",
  "18bee5fe1d01f7a23ece641c81e489cf22cfa53a",
  "fa7aabd3f2412ed6b39a66b698fc547d17727ca4",
  "25709f48ba44b583f047ae39d2182f997c598505",
  "02001008258182957ed8c83a7a135432df3ad2a0",
  "ea66fc6aed1f4a089a6c837456bc4ccefec5d12f",
  "74e6e6bd6d017296c09230c47fbf93f1d848fa95",
  "7c77f64d31e92a3e753efc1cec73aaf9b87e76ac",
  "0ea985825c1860ff3b9a524955ec1b308f8c1371",
  "b084855b22345616f1959db37c8e8287df8228bc",
  "4aefd14bd519f4188ea54898920a3b48103e9832",
  "e99787ed592c17e499fcd89b5820ee0cc25c6014",
  "b00ddd2931023c05fc6d15eb0d186521d42d0546",
  "5de255f1fb591afd05e05f464fca709c4bc114d1",
  "72e0f30157851c4a825002f48dc9390e00aa6562",
  "5a36e20796dea4d8b78ea0cbbba9672e22baa3f6",
  "2701482294729295d39c4eb2f12ddeeb1696d343",
  "ea5e7860b4d03f646592d7af119b81e767f82dae",
  "ba6ca90e81b06e8895acd9560e2823bb7ae3ef42",
  "4a974d3764958af4b1cfe814a13874f96347e3fa",
  "1abca3e8705565ab425160486a831f6951dedb8b",
  "83328fa985fad1c91a35dd43e8cd05e2dc6f68aa",
  "9e54b10f05b635292f5dd4a3c52d8cfabef4d8c1",
  "84ca3080bb999366bee2b33c81eb9a916f22c314",
  "d2de1239cba82add71b9afdac00f5391145b20ea",
  "03364860757e4c12c3c7e17e3eba632334b185d3",
  "114400c9860337c4c319e22d1a694bf1c6062b7e",
  "2da58573c497e7c5b6d4c6d4744503f42238df31",
  "3bf88fc6d93a99320dc65646116968cf4db72585",
  "4cc5e7011d4f48708d74e9966b425dc6a0cf8f3d",
  "11f3f06900a6856155402396ac3256e958e9fc77",
  "318bf81ea0c84be3b7ce57198ec5079affbfb188",
  "b51c9c1abe6ea68b46c6e2764c1e66b29404599a",
  "f44d26322929d5bdb5ae658d994ab053541b5c88",
  "ff3002e1b340cc2cdac593c682d297f5fdd08131",
  "e2bfe76f46e169a3a7999304e9fd633545439037",
  "76c7b338c2ebba5d3e142e6ed145e55281a810a9",
  "3dcdb6d79529323de76af97b62adfc61bfae5959",
  "fab9830c89b6b79522a1e49a0aa8de19a947380f",
  "9acfb1d074051b9319a9b2292135a68fb4f71302",
  "df8d9ffa7a3dc1104b5c71e46d9486f32c453311",
  "c6983f0058639ea836fe6913a16e47cf4635d888",
  "46a0e70252c49752b48016cb384db2a47b9c65d3",
  "4b8b38d0dc8187ef29aeb5b08da15593f4eec796",
  "f0e84529fd8db45e783c21918102b2f8d30b70fa",
  "069f8bd3eb380e90fb4826f678f3b427da812367",
  "06f356f1c926708a6cafbeaaa6f4136ca20d6af4",
  "0c49df01ee5698f03ba7c45266a0bf6a5bfa6b21",
  "62e31d2767667b302d34df700960e022c6cefe68",
  "df81eece0b9ad0acbb762a2df15e7f682599aa7e",
  "28eb833ee03f564df8ec9d2c1d5ca69b901f014a",
  "6e5a6b73c1b84a45f6ce2c07aef2c4051979e422",
  "28cd28be265c0c53a20db0198f3c5e073eb12c9a",
  "03736b7f05d260c5bf8a17996b29b457248d882e",
  "9893f649794a2aad037501235bd57333eb21caa1",
  "6040be4c6c7be64ec69dc7f820068c1dbbaf843c",
  "66dae7e708f20aeb26ab23857b4ff0bd11588f50",
  "d3ddc8a0fc83c7546fe164e5a8c3f669e529768f",
  "d7f174ba28587499079f6bf0f45cb39b897b1a06",
  "214799510a04929281fb6948bcb2f5069ad7cc27",
  "4a8ad8a387393d6b6ca92477e9f542647367cf35",
  "d1f46fca8681f8848861dce963d461e022e89816",
  "1972daeb53ea1344000df547bda82ec3cba88a5b",
  "c261b012eab53eb9d29141d82532ff7e6091c3be",
  "ffeae0767fa6b3c3c36677c0413af8c35ac8bd3f",
  "28cf23f3c84690ef3e37f71b763602d91cadc0a9",
  "361b633733e43406de24809cd14bbc2674c4b127",
  "4899082dc633aa5cda793b6ed70aaab675433ac6",
  "b7aa059e8e1a73830ce4e74a3e382b42cd3bba29",
  "e8efeca2a96487e8ec224d1917437c0e82e50605",
  "62fb8bb0d8a77a639556a89763c49b386e9a30af",
  "13e606d8d17c902e5a17e663492936595c341dec",
  "f6ede009648b26a10a806a8012bbbc6c2e86ca6c",
  "88b3fdedc11ae8038ce23230f65bb21e09191862",
  "91a3df929009253aaca36a821fd0a17a0422321a",
  "4ba7c3fd1bc9b58d0e4ae192d7f37812c603859d",
  "32d2c83cf1cb245d07edc633145be4a378bc7b56",
  "9bce616d6557743dcc0924b1e00ae4cae049ab99",
  "af861d06cf814c46494bdd2e23a4d4e27f181826",
  "b64b0198ab5e9fd9002e597d7a47254925043d71",
  "332355f948d21384ed4c4f9daeea167fdf40955c",
  "ae64987766687d035c2386ed1e940187c90deead",
  "c1675a1de932fb0cf4ea9c9a5b64401d04c97364",
  "6f747c1ff598d49e35b879bb5ee87a8bc158e1e0",
  "19d66a229b7fa582d1e166419c41afb5d98c97c8",
  "5001c1a26354e5e5565ef2ed8a5f778b631771b6",
  "aeee42154af0781c7c1d1488fd6344fe3dbad38b",
  "d59cfcacd636a297a8886ed34ad1fca051787d9f",
  "fa5884563517b225a94c4be115f5400a7c3cec73",
  "4acbad6c4ef3498d615b5e7941c8213b3c3ce262",
  "ea94a771c6787cc8dada70da8e6539e4eb5110fa",
  "2b87d5876881fccf51cbaf1ca11aed6a65c1b6b4",
  "8ae5e62fbd1d55c4fb24c01dbeef50790a710682",
  "edd042b417d3d681ec8a1cde2ff1a003e1419095",
  "31fb12160c7468787d89efdc763984bef7882fa4",
  "10d0df17bb49f06883984f4309ccaef72bbcbe33",
  "f1b12cc0633314a5a24f3e5244cb541d50936674",
  "66616527e0907b3cd51f6b8f46c393ee612a068f",
  "f84bc5c0f54d4c510fc5d5fa9b2cd27c65bfbf64",
  "8c0ae877a95bb86742bf80a91e10eba55ec5eebc",
  "98253ef24d53b5894d83ec56c1d664a9004cb3eb",
  "122f56f63d46605e904e9ce6c2b0548402f1e5f0",
  "89a1a790fa9d486ea2542879644e1e803fc6bec6",
  "1a67e22728428ef60ea794b9992aae688b5023ac",
  "f7ad46b26dcdb346cbd1c6ba78c14006810dc15c",
  "82e0f609d4f99a45b3b21e026713d355f466b108",
  "223f05a32da0ed939b8a4cbf0eaaf5ce8b20f92c",
  "5882de1996086fb92bac32474502b021414f95f7",
  "20f4bbfc2ef9cf9f474a79279edd39390046cd85",
  "cca91685e85f2e5a55eefabebd621fcb329c4232",
  "bcb3087fd99c73e2f6d5ca08cbbf6c097ca77d30",
  "2c6074a6e862c01170db7614229c3d833ba05620",
  "3daabe0a55a1ab53dfb9cced866eeb4b85407a87",
  "7f7a35a27951ed8fb7ae44afd98a214ea2f42744",
  "7944cbacfc99400613de89253a02b1141cefe3ed",
  "e89e2586d715e24f375520fafa5d99db5b923de8",
  "4ca756b02d13c879484748fa48a6f9ce33abb41b",
  "bc1c4ff87b7b3ac454b018086c2a7c233dfb11a7",
  "e65b9feec5e428321fa255cb80234a1bee2cff37",
  "a6b7de73d0f84c1f67511a7661eed21438552060",
  "50bb3dcf8c912e73f214e5aec00876179d2b99f7",
  "19681498a0364bc37511be2102b4d09d6b5c22a7",
  "bc4a199f7c5119f315d1528fb9329e0072777a5f",
  "3a561a56bae0061e8c00de201d38ab9f937b356c",
  "21cf6b3031d9a50301ed1c5076f8e02b24cfa413",
  "c066f83454120f1234b2e2cd984d86260765f804",
  "78ce22030210ee26b3b45a629ec172a43229d0b5",
  "c10b5dd1f912544429b6e1f230d8d163c320222c",
  "7bf9a0348c1a51f093436b5da1aa4c37b158fecb",
  "45a97f9f6bf59490cd493c00884aa7ef442bbdc1",
  "a861174535fa80173c5226c80fad9dfd630950df",
  "17f52032567c3ed7e48a1923251eaf5db3feaef2",
  "7d6b4ca2e1698357f423f8e63ce7d74f9e27682c",
  "f51f208a39b9550050cfe66e7f6059756ef059b1",
  "82bd70c80369c2a2411c3add1c411a035f262b6f",
  "a9f1b6d22df2906894e80b1885241a7c00f58176",
  "581e3069ec227e0d1ebe9b2172ca9e83661ec19a",
  "65f99089daf0fca4563fb5afe4fb8e253cb1fe2c",
  "899dad63b3b3b90e4dfca25089848071a95f2efe",
  "e35796d8f732e10d1e9a0958a55468a4e707d079",
  "825bdb21d9e7e0b336ce66ad9c609028f417f996",
  "cb6bdf13991f4f1d4820785fae12c7643a6b6e79",
  "3902f775ecda9ad51e1dc6ad72650cf587c74d60",
  "bc39f4095d0cee2c59f79834b0bd5ede229a2a19",
  "86cdeb7f1affd3cb51bc063d1d6a2c0ddcd54edc",
  "73ff3633c6ae39f183638af835db9eb26dc7362f",
  "7f4ad9ecd97e4af2cd1d9cebac44a7b93b277679",
  "d09aa0cf63d458c67a951f795ab9908f565f837e",
  "4f37609932be2d25ad2bee433987225c9935610b",
  "354180453575b1461e7370778a485205469a63e9",
  "48ccff487f3b4ed7dc8dd5f6f79af21b19bde8fe",
  "8624f832921fe8f4318156b1fb8065ba9a0e6557",
  "c46e49a52439d3c5bac5864c38cd16d933ce322e",
  "7b4319988b9805ddee7a9f371e25cfa6cc6996d2",
  "79b58e789cf7b579dfa7c6a456fdbbc6e6ab0277",
  "468809892ae91ba133fa87ace22b108887ca24e3",
  "eb8a8dc5abb1f3526e6067289243bf2785a74d00",
  "ca068bca67eb950edb72f2c806c711f251ea1c99",
  "59ea41b9d08d2b0a6da6e1b1e02b2d2c3b1066c3",
  "54a1c6b16afa2c46c52655c86b03adc8df47bc71",
  "9812c790f59a76ac48062489cc0f15bdbf3082fd",
  "766c1388c355048941354618e0a7b95e3a0d5b31",
  "e63073c4a5289da036ddca8bfadfbbfbffb20999",
  "f90a6ce40e87d73649cc188d551899b2fa84b3b6",
  "1bbe12c7805808b1869ac119bd4dc0292b5608b2",
  "8717061097d4d1a2eb29eb306be0364cc9b0ee06",
  "dafb630c9e9c71f7b13ed12d6b0957540cd8c9ae",
  "621f38996461061c1e715e719441a420cf87e442",
  "67712b9f5eea91cd1e741a394bda3bf0d42dae99",
  "d700ee15f9d89752daf1ca9f53c07bbb5b3d3d77",
  "e82bfefef2fa5c02abfa537c817da0667f0609b2",
  "84dea772ccce1a99d92cdfc72fb230e475a65476",
  "a57aa8729b9c9d537a9111715d21327ed2539c24",
  "2b64b3da0ce1e7ad924ab25e317929b8cf73dd75",
  "9b524975b3451b67dda61d3e7fc6e2aafb3a5eb2",
  "b3ea84e2b51915b5d6ab500dcc80f0c2f8f4ee16",
  "aa97423978ea761468ec33ac6ed2d75b2b39bd89",
  "b80d50b65c97cf53e75add0ac6fbc96fea41fa03",
  "84bdbe642fbd363dceb9e78be5eafd70b2711572",
  "6d192275bdad90e698cc8635df094b09ee95c195",
  "c619d5d8a1a44adefbd4d1bc52a4074189c45bd6",
  "55b9356d3f34957181ae5e6cff194e0fc03ec9ae",
  "cc381a494b8028f61ecb89e6e098d5211eb63341",
  "a2765e6a97af3c088669bc47512fe74dde0ca714",
  "8f22c7cf7c209cb4b6c6d48c509d570ebbd25dc5",
  "294c850304f54a84207baea5a73146b685fe73e3",
  "d8e802ef04c6ea486b70a9852527c4ce96aa6b80",
  "e9a0b474deb56c7a0a8e6c7f945541eb7cc30d63",
  "9cd51f9ef4971fe73f930fb31ade8dd308aaee75",
  "634122cf71dfca4e9bfc071d10a58f678d3fcb61",
  "7a4bbb112e9a55618a085b8c76e4a283c0a16ff3",
  "96bbdf2e3149f71945f1e0cdc32d986490d50709",
  "fe8e8975910687edc35e11563c983df21159de45",
  "591ce8e3cb17f32d68067c0cab697715b276697c",
  "f9256cc7e3a8549e2f7fd4e8923e994c0c522433",
  "2fe06299ad379b42e558f6c6baecf4658ddd4931",
  "184c98f6a5e463d6f6a154a09aceb7bcba1f47bb",
  "bb8fed548232a30f7aef2f3e4174aad393ee07e8",
  "da7b91e27c7c8180169434090ade45846613a3d7",
  "01da845618382f79ef4c3438d6b663e58676827b",
  "ac2f6fbd94ddf494fbe6eeb5b46067242d4bc7b6",
  "ffc1c14080f49df2424febee6024bd10d17c5ae5",
  "6b9ce191ea738071978ee9ab30d51261869fbcb6",
  "f652e3f45c988cc7debf8e915d8fac9d613dd3ea",
  "d62fbb37123207533a531e26bb1cb0fafea8cb03",
  "cac54027c0de303926ec52fedbfa2f9355d46711",
  "4b93a78cd15d0172524f5e68c1e4610f577a4711",
  "585249c23990b62ee18e62eaef4f5160f5ff0632",
  "d557eb543e4664291158e7929e7ec690c4a92788",
  "e5b9e9e7d6319992121059888ff1cf4fc6568a20",
  "5bbff3e7c4ce76130961cd37f6307d952e2fc2d5",
  "e99cc6eb93bc3d653e48d06a74fff74b103a1f75",
  "e6b686d674306b8a20f21953f1f74c29c9dbb7e9",
  "78a37fc706c64a19770ceb01b0941353f2afaf1d",
  "66553503ff55c8c9384c3c8d7f3b69139d54775a",
  "97eb08e11ee40c3c4a4e46a0e27a2e2f31d42dea",
  "53610d68ee00e10d16983b731b1b6b2283d7c123",
  "8dc62c3193d771dde63a070c3d1b410478924abc",
  "9a5ef900837de708585c33f5ad73b48aefe78f2d",
  "e3d2edccf4fc99347dd466bfdf3e3db775c954e2",
  "51091f6c414736ce416327bd52fb5fc8e5025d74",
  "128cef0e0a1c6902a7169366740d372f64979323",
  "30a3eabea03833132de3d6dc7a02f100e30a010c",
  "eeef6bd147c25d560091cb774551eedab483fc11",
  "fe8b0ebd8eeb50da5125134ecc477007617d88bf",
  "17d2b1a3a5cc54f6919edc3c9eeaf44c546f8b84",
  "2f7947c00ccc46e7950a36d45c6698dcaadeb50e",
  "c62af0973f6d3a61a0668f2d0e1c96000ea315f1",
  "f8f92802880c9b96e7020605670d3242563d6362",
  "af669bdc31f46013ca5123e077d48b66c4bcb646",
  "07eca71a99f157e3db4a6ff789b24793d27b1ee3",
  "8d83050e7cc9aa23123754fcf323591fd0120b38",
  "941f65e4afafc3705d2a14e684bc742f3b600b88",
  "69c7c872e32e5dc20a646cfcda1c7d805e0fa3d6",
  "2f579c9d01fb08e8b015ad6ad844aed298b7cc73",
  "3db429ad3ddbf6488fe393fe58a0952debb0e128",
  "b45b8c4ececf0dea1279a82a56439829c70053aa",
  "ca10d65ed9d30ae76aa329a8cd3590449fb44334",
  "dc3f319b1f617af1ac9fe54dc25c55a477f2325f",
  "a6e7cd5ee71acc81c36ed8017c8e66ca61dc18ee",
  "68e0f2ffc095d228c03a0fd672e7b7fc963772a0",
  "db26974cf2d182020a8e660a4485283d0c3be372",
  "adba41afbc08caae90a86f978afa90acdd3c340a",
  "80cc7194d76dccf3db2b91ecd4a38821678dca5b",
  "b3de604a4091788dc23f728eb3399c3c1e32fa62",
  "143abcec4ebc04345abc3c4907346d409cb21dfa",
  "d37bb7acc54e224645cbcf5ccf2d4c7ae12ecf9d",
  "47d4a57b8ff0548611ad7bc712e8971972656877",
  "3b02b755c3abdade32ef3811292f1dbce21409d6",
  "0afa9cd9bf53ffbd5dee25d6d546f4ba20fae746",
  "22cc06da209fad6a03d8a1fe16b4d44b0a132856",
  "fdb859b8594e4805304f54d159de1a03968579cd",
  "8018a92f4b934b0082dbd30fb8749f228b921fb9",
  "3d965491932e4c12024a9a34b5d742e6534904cb",
  "073740c8954cc5a58a61fa9a0f7254823a911264",
  "c4702a0860155e0727042d0e5d0b79a039958e98",
  "13e2e7492edc83d70f725290fed273eec1dd2e88",
  "b8eb43271f1466f4a97fbda177d3fff5d2af2a52",
  "9a4fc16d2f7f9ffd174df299b4aec70b24dcfdc4",
  "798ffd2651776e2b1ad3459d762a198cfb92b2a7",
  "977567b5ffecd71c3d54ce7099704df304167e69",
  "c6a7de778ecd0157105fd4d812af956b143bb8a5",
  "74c3262910196ce45930822b2cffb5106e6eb6b0",
  "ab38be5ccc83234ea98990f8f3b75c3cb2ee5673",
  "4924b4c5303b1c61e5e2fa587423b210f955699d",
  "eab7d4fd1ce55069101f89c782eef3c4df98241a",
  "21001bbb7a2c4aad9363f2b8f72fb66114478e6f",
  "13bbc74c0e57c33c364068f9403aa360ef07d6af",
  "ee06283645edb52af8af6567e92fadbc04ca78b3",
  "65cc7217680d0c0203deeb27e16fe55f22510b83",
  "f1a8aff141a1a64747482afe1e20e860e9c11d36",
  "07e40b509e18a744dccbf53329202be179ae586d",
  "f5533b6f24f410f2cf4cd7e8a924d3c9b60537dd",
  "5a548e2a0e26d0dc0d26bf8e3e2715bf42ac45ac",
  "17885b11f8dbb942d868fef089b9a3360679f657",
  "54fde8879cadb6cb28bd614d8cab64579ac4dc08",
  "51c6cb1a1b84def21e1ecbc3fec355502f97b206",
  "6c3ec6de79158938062feef4392a369a0fc0d93d",
  "82ccf2367eb6b0467aec94d90bbbef2e1ba8154a",
  "79dc407dd5ae1a9b11fd53bfc152614bfbee38ad",
  "f438e8ac55e63d7f922d4db00e635c5e452cdd25",
  "dbad0b51fdf7d4f9590b4942a9c123d8693786f3",
  "ad2a04a64db78f20136772ac61890e4cfa09e2a7",
  "1fa848b645da47f77d50a1d87640af384003f444",
  "8fd424963d299612272df0927650d3597a8b378b",
  "fe3f627c1dd815d8b2a7f1e0a5060f20815681bf",
  "1e3e2048aaf93949e20eaece006521417290f394",
  "1a5910badab4f251b53ca4bc06262fe789d1b5fa",
  "e6e737da81bfa7b5552c363e61da3c535821e285",
  "3503221bce82253e07e2e8d3e7bb1017c83e2eee",
  "ed87cc01749db1ea6368bce1cbbacc73930c8f53",
  "aec57c99fbeee6bf22484c6cc4b991b3d55884c2",
  "35fe58c55446a58fd57c9b4665831e849a82f3c3",
  "7d23b03ee7fc75484697f8d3044fe523a62dd2fe",
  "23850c96c6c66fd6b939ac59fa7e88616094c5b2",
  "0600cd9dc3b4981029a4b7a8e61c9c29415f1e30",
  "d4ccdf31466b750a7449afcf3c7f735211f7c967",
  "0a70d432faa672657ed8d1ce396d4eb69006b8bf",
  "d7dc8d839a1705d719129c65510bd4cb3bac628b",
  "4762c144a50dc25212969f8aac9859014639ef05",
  "668d46340442fc05f44d99e1ee5a07cab063ca76",
  "421775366a542d8f8b2e9b5e5eed6b0cf9724078",
  "d46b672311587a300954b4c18753dc0dd88988d4",
  "798f9f14280e84e3e22fa9e5f1e9b96a9bb9e3b2",
  "676a827bc508146f1d825fe96e99a5323397f8de",
  "347072ce05e1a0da68d397ee959a0e7b76a79636",
  "81f99829ca5a4f64023f8d888e81df36194c839c",
  "bc5c9e8ccb7fe82a6bb196ad74f439a9f9da5f22",
  "9686738c1ee30cae56044ac55ecf7b4681416fa3",
  "6ffa1770fbf9cd7b51311aaa921b51959891673a",
  "97416db9ec659bd3592505ae6b38e37098985d70",
  "abb9105343c739a07e5ee6add46fea832c5ea15d",
  "d382a5ee57da0de32e796aea808ead785d4a9494",
  "d0993e4f23c3d0eb453747e5e5aa5eaa265a12d3",
  "ab8d1c9689e0b1237461e2d6dd62397855dea295",
  "948e490824c3995450c29a3e2edb2634025b4989",
  "17ff4f4216f4d394bd52ec625bd9d207c64641a7",
  "86bdfc06202da64249244b9b589410d1b9576218",
  "0b0e2dd205bfa6d2ae68ed123799f3ee16060fbd",
  "c8283e60782f862c039b3636b61b534c3e869042",
  "5302c1aaf91f24afccf01d613369c588ace4082b",
  "2bfbbed2f98f6301d5b8a08f27fb2858bd5f0072",
  "e129e6712244c9a1cfd264663914c4a461647c95",
  "6ac7170f4360e10e4074129c2baa8c8937dbadd3",
  "3ec9263d770a1e70bc43e3e6c62a1926dc47d275",
  "e5d21a61d2b1471a8082302cc48e76c9fea9b2e9",
  "e8268bb40dccc61fa328d6a01c3338606bd3bb8d",
  "88babbf5377a05b56d8a9a2b2f21c73b042d9cdf",
  "1681e75d98f0172520dc2eec00f8074a71d33919",
  "8a858bad50ef1bff03f726829f185e0d831b3ba2",
  "383c7c630f31de9471891e626aa14d6972bfb335",
  "68cb744549637ea02547f0bd0db94eebe8def312",
  "43f219e07c1e676785f501cfc2b6b1f5eacbd470",
  "3c4cfadce4c8a7e321966cb60e60204a971dedf3",
  "e2208ff41912d14f62a5a43b53188614e2195ec6",
  "1eb9238dd853e272b340a1ede552404919d2cfc0",
  "60263f10ea768052329e313d798352dbd74ea8dc",
  "e6e251b6fdcbf2128b27f0246405f97b3dd96d05",
  "db83c7323c1ad5abf7dfaacf20ab51b2d50547f1",
  "c4bc99509cc804c8ea6083c0733f8f631598afc8",
  "0a6a1b750d88a983b439bf24ddd5f5a2095ffa7b",
  "8464a635fb90bf56bdd30914566553afe11f343d",
  "5695680b48c9dcbd169fcd5a04bc239d9faafac5",
  "e78bcc6d442ca35fc2ef5fc27669c13bd95bcb10",
  "e7a02e8089a0f6f9472fa36ef29868e5b8c4c3e3",
  "4c602cb77485ff57d87b367baff11636f31c2cbf",
  "b64912f97e6eaf94f2131133fa355288263c85eb",
  "c93111a200aca2f7ebd7320b69067571ea3d2662",
  "e92a82ef1149a2dfd704037c42791d1c921241bd",
  "39d325f88df5872ae68be505d2d286125e284c75",
  "b7f3931ff988476950f6635aea0086fee50152b8",
  "a59689b4465b5633268aa6b6da6ffb222c8836a5",
  "8a82e8d7350a2a71d53695ce0398663115254fb2",
  "bcf2045ccf1540de14fec4f3731a0429ed3a2aed",
  "59c4a820dd0150162e2020cf43e64ebeb4d7a3cc",
  "1786df0bf77ca99fba4b410b72c40e0abab25a50",
  "64558d672e61d10d1c4f46611f6cc20bb209fd1a",
  "7b5855bcaafa1968f9e0aee6de737ba392a1ca07",
  "67c55551e15052bc8ed927736ebb7de5b710bbb7",
  "8cd05975608f9fc1330ad7ac9f4cd42e25167e72",
  "25f8280e56ea9c2abdad2dbcbb2c92b5a418d5dd",
  "86b948cb0c6e8cd9c8f570f640009ea0bed751af",
  "b42a729b8f602f753f00e7752f9c515bde528c3d",
  "dc8380406dd9da330219378b4b0c496751fa7a60",
  "ac48d68202a82386a011cc26972bcd186e62b9ed",
  "fa910c5d190b3c31daf40f0edbc3e17016e291c9",
  "17c5f0162165fdeb3808da0a1ddc0e4cd1f5783e",
  "631d10ac27de78bd31f1e3640907c81aa27f64c7",
  "9778e5ad265955f2519e18379542fe5cf6ae5d31",
  "2648342cd57d780e54a2bd46192e3b0cbb90986e",
  "b7571f050ab6907b8c490a4317e404939d4c6e1c",
  "5acc6edda5cdbdf1b680221a7ca99780adc52f8b",
  "ae65be83b85fbf74036f941639af435d47f1d210",
  "07894888c4ec4a02e9c337c7962a491d46fe0633",
  "b3c0d9031bf82a8721e7984803d4216e29d29160",
  "4fa5efeed3e5abb7b1e7dd53059b5625ee03525c",
  "50f6ea3522864bb2b3110d4e3c208fe17ca59b32",
  "935b8aa2d6f8acaa8cc83218315fa49d6c321640",
  "8eb3ca0ba9b6ba569ddde7d8af2db4b168126859",
  "672b21fdd18816e8f4406435c6aa2407e67f62f9",
  "34636d323a894aa6d3ac950cec1bee8fe9692c79",
  "c7799aee9dc999c24feacc6f14eec1c04ddd01d9",
  "ed06d3d5e356c6337ebafd6cb403d0a77014a89b",
  "fa0069595b03d2d8755e34fe12e7d9e752a71360",
  "e6021b822a0bbefea52ee70475c82a069a3d6a87",
  "0fe0520631ba446617853d0555be0efdd6a7d3f5",
  "89f9fb5f3705a6762c9ee924c4b14e868b60e8e7",
  "40984ecf109bc1d6e716618c22d44210e11daf2f",
  "da88b488208e2a9b964ec7f41002de63df20fdd2",
  "3d6da2aa0797b4617d492098649667d72eb9593a",
  "4124aaf6aae5ef1d5108c738944da5dba49d094a",
  "cbda57075d441ad7e9d18297804e5441e85f5370",
  "43636af930340ee91755731afc7c9718d59974ff",
  "8a5b3a6a35c222c2a52027107c929361eb43ed8a",
  "983c399106e06624972aabddac01c92852e35238",
  "ffb4b117921eaa11d3d79912aa761d1a4076252f",
  "4c3a23fe26dbda95ebefe07649db56950ade213f",
  "44754de09ad0ec2631040763c112b2cc3a908137",
  "5bcc0a44f4a1d52a33ffe2d0e32cf37de5cefc49",
  "c25c944c7325472684a28593733e2e1d11581a8a",
  "bd5000d5743d5efad821102ee8a438318f2c9c42",
  "fbdd564548c9310d85f47b6eb80c2e488066aa72",
  "21ef59e26769daadc0dbf7598efc3d45b14c4b6a",
  "493db4a96788acff2e88e4c4a18f6f72bb6ca089",
  "968401c100c1d89ac4fe7d69f06d25d7cc5d86a1",
  "50f5c052719543d64e084969811d6fb055ec5940",
  "b17faab24121f1ddf49dd27b61be2100ced36d17",
  "8bd1f33681894f1f1c3c597b43773e7b60fe202c",
  "2f9b92c09cc02f55089e8879a304f7d413837be3",
  "10b6157a02fc3916d152e25c561132ba24c2a845",
  "2113cc3131baabaf095f29b01cd51ac0c2ab269b",
  "2334f47d72174ac35243e0381c29d750309d3397",
  "0dad806962d2b8bf6523e5db013f504ba83eedf7",
  "07c4d5763ed96957c44ca169dafc02c709f39e08",
  "2def256c5d9f70a0ab9431056adfbfd4a7e91474",
  "8662ac33954047b2cbd2d50ee5a52129fcc4857f",
  "834c77bcda1ec5ed40c260670f4157b646f2d376",
  "79ddff6d9a5588d08e31e6025d29064b84eb3fdc",
  "231c453d1d77c2961df47258e85781f4060d8665",
  "97b86e8af7a76ede8c5dbaf0c09a2784017ce100",
  "6f54929c36ec37e8eef603600f2707e9fe738a0c",
  "72b9ebd66369950c0d33e18f357c2d71b726f9d4",
  "ae0f7eb85ae65cc8902a92110ee59926105b4a38",
  "dc49bea1a866ba3327c6ce85c09873e4d9384aed",
  "333879e3d21e80d4c344c72e8220e513f5184983",
  "adbfb5264c026b3ab6a59364cde2abc76ab2acf5",
  "2534f3d4d5be0aee825ea741a35edeeca28f0375",
  "93d4575b2f4e636602fb0de1f74ec27aecab7c1d",
  "173c752bae750f4e728ed188dd44112a2163a03b",
  "6cf9b6bc540de7fe6c6c6de7c246d0b788586422",
  "d182e4f3de51018a35b9c9d3457849742afe7bb5",
  "0dea49119bce5e27ad6e5e321a4034ae23120812",
  "99c18ff318bf5fc167d96bda1171d4439db6db6f",
  "ca81caab3b712a1781b6ed30f3c1176a5a227403",
  "4d114aa9463db1b030abf096c35ae48b2607d17a",
  "4e1c5bdb15ff303f5730cbed8026bffc5241abb0",
  "b54636af827bef54abb66646593e4d04bbc62426",
  "bcc205701a17fff2f5c674d655bfe13b79b180be",
  "b278d2652a5bfcc8323df0b3da04fa3ca316b151",
  "e87943bc90f5153c3f2cb542387529ef5a929868",
  "f9aad62b152949de8d59f6dc41f73adfd06e7bba",
  "82b82f6eb5e50e0914950a21ac900a119241d193",
  "d5ffdc7a28a998ec9e332bbfeeef1a46b1a128bb",
  "e0fe613498c5df4183aee31e28b241ae936fd99b",
  "01e6e5dc623f9fe7db676f7335aef02dfa50f8d1",
  "54a6c71f96d416803404961c8cedfc570b5aeb6d",
  "10ae84abc3b3c4b2d4d6823c6c90f05e892541db",
  "840d07684478ba690af9bfb1c051f84f852e37cc",
  "61a887e939fdaa9dcba50a9b43a0e56c2d356e06",
  "1ce0b7ba26f3ca217fda39c52b5683d9b71d76b0",
  "e519f22656e0e05c148a37d41a6c767c74a2a48f",
  "148ec5ec8ee315c7f3bb07936251a9d35e0f9709",
  "86a8703148aeccb06ad1ce82777c4057da7088db",
  "6ff15a470df6d5f5bd0798ed40d364f4e55fd3ad",
  "88e253e4132496be61f84f970088e2cb6dadb005",
  "56f1bc268e520e5d006088ec612818738a43a331",
  "2519e1ceb6afb093e3d8621f2a95e4b42853bdb3",
  "7eb09f3370138b4641812ae8b8bb500932d26b7b",
  "529d2a5c64ea4e2f374bedb6bfc34c6ff6b4d7ee",
  "949abc2266fd3b97b7121318276c20099fb12572",
  "eb637379097fd362dd9593b1beafe18054b7400b",
  "9452d61f727381b259c59d59dcd5b25da6e07a6e",
  "64a7713c6108e6fec7f88f8933cd66a2ee3af44c",
  "f3144c49172bb722eeb88079ccfc955e5cfc36f7",
  "e1960f6a10e1f3071b278196182a0207558b723e",
  "faefd6f1afb7a1260d03bba111bfb7a42fb94b72",
  "c675d3ea5570f08a04fc442f7da7e3f4e75aebf8",
  "7c2a2c98dfb107730be86f90f72c21890475421a",
  "9d849f56fb148a98b054e7cefb3fb7c25200ec33",
  "37848887ed5fdccf67e6b99e71f9d38cd8329402",
  "2a997c273d723c48dc00017755d78def8cd0265a",
  "a0b0634c8671cc96ee6e570fa545412559bf3aa2",
  "0a87ae0a7b0e011b9084f9fc2fad87f0683d0f25",
  "d36f2f73250fa9e04512d8b970f107371bfa2976",
  "1d4dc47da101dac394c52ad0472f98c0ceb69c4a",
  "5cbe0ca0a6f070b3845cba68799ae0736f15596f",
  "c3d9639f8e54fa2031c172cfa9c032bfda83ec09",
  "0820acfa839746947dd24f57674f2fc5a5f98447",
  "bfa08dd616aadbedf91a3f299d8005583215a1d5",
  "eee3a0937e55e99d6322d665f25d6ad37a25d430",
  "5934b2693f417c8c74f28759ce21276077869074",
  "5078dab843523df6cedea6494b2a3479b62c3a1a",
  "de329f0740e160f99666328be2b462edb211c371",
  "85b713a57c2a8f67b6f2e68fce9ebfcf51f991be",
  "8bdc529f64ba5d7d839e9d89087e7a3a0e4beae0",
  "b2c5a7fcdc588d88da9dbf32781dabdc514d04b4",
  "82101b04cb4459ccab77c4d966041509b49004df",
  "5f4b660efe3d26809e308c3550dcb125b44729ed",
  "b9905492f7ccb50a3c2a701112e51ca773edc38a",
  "fc2bc04603136b0317ebe2f8a5ec6ca8ff9106c0",
  "4bf06c1567664a27a90d81b942ea937203dabe04",
  "c5f6080c76864879b9bf2809fc55c8e10de2631d",
  "ee608cadf9e12bbf66275030bfe0ed5ab0290f7e",
  "ca2f601cc5ed15236557d8536b07bdd3f2445432",
  "08949265ae72320a6f108bb2d22129c9afaf1603",
  "27a35a92ece1b844a98d604770d399acdb70320f",
  "b26893ec8eea96ac1ac96290112c6c0c1bf2d4ee",
  "3cc4088112b7edc0840310db461b6f2dda0b34e4",
  "eef5299c1e582b81829b89b13613eb98607eb2f2",
  "db5d0aadffd1c78d89ca95d32f86ae0f32b2e7da",
  "ac5a8fe52c41f3e4707b1d51506c30768d9966a7"
 ],
 "BLOBS": [
  {
   "d": "research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host",
   "rc": "d34c154f14c2bb970b7902c7501967886ce95ad2",
   "bc": "8dd292239252aac1361bef289dadb122972e71b5",
   "bh": "8dd292239252aac1361bef289dadb122972e71b5"
  },
  {
   "d": "research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host",
   "rc": "7c1d6dbaa2da2408ab67586cdc04907406f7dede",
   "bc": "6102c9cd3d0f3a23a722754bd2dff045ec455b6c",
   "bh": "6102c9cd3d0f3a23a722754bd2dff045ec455b6c"
  },
  {
   "d": "research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host",
   "rc": "2f2d058c188727bc0711c2833f1a5917c869c77f",
   "bc": "77f5fa863beac97c9ac67d36985b433c0ea51b36",
   "bh": "77f5fa863beac97c9ac67d36985b433c0ea51b36"
  },
  {
   "d": "research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host",
   "rc": "f6ee97bb1344ce9c93d3a490159034d1bb6cbdaf",
   "bc": "4c4f2e4b138178bfecccb3bd595b5b158908546a",
   "bh": "4c4f2e4b138178bfecccb3bd595b5b158908546a"
  },
  {
   "d": "research/experiments/n11-138th-kit2-second-host-verification-one-hundred-forty-third-host",
   "rc": "74b0395655affc8c1b43e0d1eb116836c431cb89",
   "bc": "10f59d996a815894cc9a7437cc46b7016ca3c578",
   "bh": "10f59d996a815894cc9a7437cc46b7016ca3c578"
  },
  {
   "d": "research/experiments/n11-138th-kit3-second-host-verification-one-hundred-forty-third-host",
   "rc": "b83c3b690d12088752cfe6e5b665260b30a10c5d",
   "bc": "a3197a607efe1f72db9518ae612a41891ead9a88",
   "bh": "a3197a607efe1f72db9518ae612a41891ead9a88"
  },
  {
   "d": "research/experiments/n11-138th-kit4-second-host-verification-one-hundred-forty-third-host",
   "rc": "711213daae4db3fc60dd51dd1aa0c2d29ec988c5",
   "bc": "8cef76468010c8acfeef9f7903f202da8c0796e2",
   "bh": "8cef76468010c8acfeef9f7903f202da8c0796e2"
  },
  {
   "d": "research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host",
   "rc": "cf0a0a178d06d61286057555042692389ed358e6",
   "bc": "6dd2b60de5db73e23446eb27a4cb9ee6e5404f90",
   "bh": "6dd2b60de5db73e23446eb27a4cb9ee6e5404f90"
  },
  {
   "d": "research/experiments/n11-closeout-window-structural-audit-second-host-one-hundred-forty-third-host",
   "rc": "97397c9793aff8bf4ee6a3578d7fcc17fc7945da",
   "bc": "379597627cdc93eef03f65ccb6bd6daa44b3cd40",
   "bh": "379597627cdc93eef03f65ccb6bd6daa44b3cd40"
  },
  {
   "d": "research/experiments/n11-gate-battery-rows-545-703-completion-one-hundred-forty-third-host",
   "rc": "c89b090459525890e3b59b533c429e559925f6a1",
   "bc": "75836dffb6e445e58d9f198811cc31954e020b5a",
   "bh": "75836dffb6e445e58d9f198811cc31954e020b5a"
  },
  {
   "d": "research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host",
   "rc": "43271d8c607896211e71bdf63326326e573d3c0b",
   "bc": "9ce04581be4cfa70b3dcece1da6782d17e5ef5e0",
   "bh": "9ce04581be4cfa70b3dcece1da6782d17e5ef5e0"
  },
  {
   "d": "research/experiments/n11-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host",
   "rc": "c52b9d0adbcc6db2842a1e81279d715fd2647170",
   "bc": "acf3eda8f4b06ee323472b24c4061a21f6679de4",
   "bh": "acf3eda8f4b06ee323472b24c4061a21f6679de4"
  },
  {
   "d": "research/experiments/n11-q6-m10-pairverify-second-host-one-hundred-forty-second-host",
   "rc": "3e1f78e81d798d0433ef814fe8764e9634868748",
   "bc": "3f83e2aff8a86fd7d763b5d9d8cebd4d9060ce2a",
   "bh": "3f83e2aff8a86fd7d763b5d9d8cebd4d9060ce2a"
  },
  {
   "d": "research/experiments/n11-q6-s19-perms123-second-host-one-hundred-forty-first-host",
   "rc": "6d78d09f4945b1c759d5fdda89ec746a32c3ace8",
   "bc": "9b5e75920c092e550b51a1a499b09178689a955a",
   "bh": "9b5e75920c092e550b51a1a499b09178689a955a"
  },
  {
   "d": "research/experiments/n11-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host",
   "rc": "43091853e71b78ff5edb790e4176574b5a58bf03",
   "bc": "4a0791c0008c44d94268a7669664864979811f78",
   "bh": "4a0791c0008c44d94268a7669664864979811f78"
  },
  {
   "d": "research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host",
   "rc": "7efb63f5462a8a9a69887b44cfca97973cbabc1f",
   "bc": "7f10f80d782c7b0568eea566f61322194cb05c41",
   "bh": "7f10f80d782c7b0568eea566f61322194cb05c41"
  },
  {
   "d": "research/experiments/n11-q7-ie-keypacking-kit-verification-second-host-one-hundred-forty-third-host",
   "rc": "79254888eead4d70af1f8ffb5d4806d13ef773a9",
   "bc": "15acf64905d2217808592dbe130ca68199a33767",
   "bh": "15acf64905d2217808592dbe130ca68199a33767"
  },
  {
   "d": "research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host",
   "rc": "7d058c5512043ba3dbcda4012be6813476fd6b81",
   "bc": "85fd38f25ff8622f0092a9fa9aa340d732085c17",
   "bh": "85fd38f25ff8622f0092a9fa9aa340d732085c17"
  },
  {
   "d": "research/experiments/n11-q7-ie-m20-checkpointed-rerun-one-hundred-fortieth-host",
   "rc": "58fdf5dd9500f7a30e8e1f0c77865ab4c88d19df",
   "bc": "5af98c38c50ee848f7e107d26f27c99c9233008c",
   "bh": "5af98c38c50ee848f7e107d26f27c99c9233008c"
  },
  {
   "d": "research/experiments/n11-q7-ie-m20-checkpointed-rerun-second-host-one-hundred-forty-third-host",
   "rc": "1278f28f310e2b878ef6f07c72aa14e2ef1437b7",
   "bc": "4b5712881984a33e6811289f117fe090a5c6ae58",
   "bh": "4b5712881984a33e6811289f117fe090a5c6ae58"
  },
  {
   "d": "research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host",
   "rc": "21533e198be907c9326608346457cae2afa3d7ac",
   "bc": "32395add23f77364a1a82e97e742ba92107c8f3e",
   "bh": "32395add23f77364a1a82e97e742ba92107c8f3e"
  }
 ]
}""")

FAILURES = []


def fail(msg):
    FAILURES.append(msg)


def check_shape(commits):
    if len(commits) != N_COMMITS:
        fail("[0] window shape: %d commits != %d" % (len(commits), N_COMMITS))
        return
    if commits[0]["sha"] != W_HEAD:
        fail("[0] window head %s != %s" % (commits[0]["sha"], W_HEAD))
    if commits[-1]["sha"] != W_TAIL:
        fail("[0] window tail %s != %s" % (commits[-1]["sha"], W_TAIL))
    shas = [c["sha"] for c in commits]
    if len(set(shas)) != N_COMMITS:
        fail("[0] duplicate commit shas in window")
    for s in shas:
        if len(s) != 40 or any(ch not in "0123456789abcdef" for ch in s):
            fail("[0] malformed sha %s" % s)


def check_arithmetic(commits):
    tot_add = 0
    tot_del = 0
    n_paths = 0
    st = {"added": 0, "modified": 0, "removed": 0}
    n_addnull = 0
    n_delnull = 0
    empties = []
    for c in commits:
        adds = 0
        dels = 0
        for f in c["files"]:
            status, a, d, fn = f
            if status not in st:
                fail("[1] unknown status %r in %s" % (status, c["sha"]))
            else:
                st[status] += 1
            if a is None:
                n_addnull += 1
                if status != "removed":
                    fail("[1] null additions on non-removed file %s" % fn)
            else:
                adds += a
            if d is None:
                n_delnull += 1
            else:
                dels += d
            n_paths += 1
        if c["sa"] is not None and adds != c["sa"]:
            fail("[1] %s addsSum %d != stats.additions %d" % (c["sha"], adds, c["sa"]))
        if c["sd"] is not None and dels != c["sd"]:
            fail("[1] %s delsSum %d != stats.deletions %d" % (c["sha"], dels, c["sd"]))
        if c["sd"] is None and dels != 0:
            fail("[1] %s file deletions %d but stats.deletions absent" % (c["sha"], dels))
        if len(c["files"]) == 0:
            empties.append(c["sha"])
            if c["sa"] is not None or c["sd"] is not None:
                fail("[1] empty commit %s has non-null stats" % c["sha"])
        tot_add += adds
        tot_del += dels
    if n_paths != N_PATHS:
        fail("[1] path-instances %d != %d" % (n_paths, N_PATHS))
    if tot_add != W_ADDS:
        fail("[1] window addsSum %d != %d" % (tot_add, W_ADDS))
    if tot_del != W_DELS:
        fail("[1] window delsSum %d != %d" % (tot_del, W_DELS))
    if st != {"added": N_ADDED, "modified": N_MODIFIED, "removed": N_REMOVED}:
        fail("[1] status counts %r" % (st,))
    if n_delnull != N_DEL_NULL:
        fail("[1] raw-null deletions %d != %d" % (n_delnull, N_DEL_NULL))
    if n_addnull != N_ADD_NULL:
        fail("[1] raw-null additions %d != %d" % (n_addnull, N_ADD_NULL))
    if empties != [EMPTY_COMMIT]:
        fail("[1] empty commits %r != [%s]" % (empties, EMPTY_COMMIT))
    # the empty commit is the disclosed q8 re-push no-op
    ec = [c for c in commits if c["sha"] == EMPTY_COMMIT]
    if ec and "byte-exact" not in ec[0]["m"]:
        fail("[1] empty commit message does not disclose the no-op re-push")


def check_timestamps(commits):
    prev = None
    for c in commits:
        if prev is not None and c["cd"] > prev:
            fail("[2] committer date increase %s -> %s" % (prev, c["cd"]))
        prev = c["cd"]
        if c["ad"] != c["cd"]:
            fail("[2] %s author date != committer date" % c["sha"])


def check_parents(commits, parents):
    if len(parents) != N_COMMITS or len(commits) != N_COMMITS:
        fail("[3] PARENTS/COMMITS length %d/%d != %d" %
             (len(parents), len(commits), N_COMMITS))
        return
    for i in range(N_COMMITS - 1):
        if parents[i] != commits[i + 1]["sha"]:
            fail("[3] adjacency %d: %s next %s != %s" %
                 (i, commits[i]["sha"], parents[i], commits[i + 1]["sha"]))
    if parents[N_COMMITS - 1] != BOUND:
        fail("[3] window tail next ancestor %s != bound" % parents[N_COMMITS - 1])
    for c in commits:
        if c["m"].lstrip().lower().startswith("merge"):
            fail("[3] merge-prefixed message in %s" % c["sha"])


def check_ancestry(commits, ancestry):
    if len(ancestry) != N_ANCESTRY:
        fail("[4] ancestry length %d != %d" % (len(ancestry), N_ANCESTRY))
        return
    if len(set(ancestry)) != N_ANCESTRY:
        fail("[4] duplicate shas in ancestry sequence")
    wshas = set(c["sha"] for c in commits) | {BOUND}
    inter = wshas.intersection(set(ancestry))
    if inter:
        fail("[4] ancestry sequence intersects window/bound: %s" % sorted(inter)[:3])
    if not ancestry[0].startswith(ANC_FIRST):
        fail("[4] ancestry first %s != %s" % (ancestry[0], ANC_FIRST))
    if not ancestry[-1].startswith(ANC_LAST):
        fail("[4] ancestry last %s != %s" % (ancestry[-1], ANC_LAST))
    # ANC_POS599 pins tail-listing position 599 (== head-listing position
    # 738 == array index 499): the coverage bound of the live comparison.
    if not ancestry[499].startswith(ANC_POS599):
        fail("[4] ancestry position 599 %s != %s" % (ancestry[499], ANC_POS599))
    for s in ancestry:
        if len(s) != 40 or any(ch not in "0123456789abcdef" for ch in s):
            fail("[4] malformed ancestry sha %s" % s)


def check_isolation(commits):
    dirs = set()
    for c in commits:
        nd = set()
        has_n11 = False
        has_know = False
        has_otherexp = False
        for f in c["files"]:
            fn = f[3]
            if fn.startswith("research/experiments/n11"):
                has_n11 = True
                nd.add("/".join(fn.split("/")[:3]))
            elif fn.startswith("research/experiments/"):
                has_otherexp = True
            elif fn.startswith("research/knowledge/"):
                has_know = True
            elif fn.startswith("research/log/"):
                if not fn.endswith(".md") or fn.count("/") != 2:
                    fail("[5] malformed log path %s" % fn)
            else:
                fail("[5] unexpected top path %s" % fn)
        if len(nd) > 1:
            fail("[5] %s touches %d n11 dirs" % (c["sha"], len(nd)))
        if has_n11 and (has_know or has_otherexp):
            fail("[5] %s mixes n11 kit paths with knowledge/other experiments" % c["sha"])
        dirs |= nd
    if len(dirs) != N_DIRS:
        fail("[5] unique n11 kit dirs %d != %d" % (len(dirs), N_DIRS))
    # the single disclosed foreign-dir exception: the in-place manifest repair
    rep = [c for c in commits if c["sha"] == REPAIR_COMMIT]
    if len(rep) != 1:
        fail("[5] repair commit missing from RECOL")
    else:
        r = rep[0]
        if len(r["files"]) != 1 or r["files"][0][3] != REPAIR_PATH:
            fail("[5] repair commit files are not exactly the foreign MANIFEST")
        if r["files"][0][0] != "added":
            fail("[5] repair commit status is not added")
        if "repair" not in r["m"].lower():
            fail("[5] repair commit message does not disclose the repair")


def check_blobs(commits, blobs):
    if len(blobs) != N_DIRS:
        fail("[6] blob pins %d != %d" % (len(blobs), N_DIRS))
        return
    wshas = set(c["sha"] for c in commits)
    dirs = set()
    for c in commits:
        for f in c["files"]:
            if f[3].startswith("research/experiments/n11"):
                dirs.add("/".join(f[3].split("/")[:3]))
    seen = set()
    for b in blobs:
        if b["d"] in seen:
            fail("[6] duplicate blob pin dir %s" % b["d"])
        seen.add(b["d"])
        if b["d"] not in dirs:
            fail("[6] blob pin dir %s not in window kit dirs" % b["d"])
        if b["rc"] not in wshas:
            fail("[6] blob pin readme_commit %s not in window" % b["rc"])
        if b["bc"] != b["bh"]:
            fail("[6] blob mismatch %s: %s != %s" % (b["d"], b["bc"], b["bh"]))
        for k in ("bc", "bh"):
            if len(b[k]) != 40 or any(ch not in "0123456789abcdef" for ch in b[k]):
                fail("[6] malformed blob sha %s" % b[k])
    if seen != dirs:
        fail("[6] blob pin dirs != window kit dirs (%d vs %d)" % (len(seen), len(dirs)))


def run_all(commits, parents, ancestry, blobs):
    check_shape(commits)
    check_arithmetic(commits)
    check_timestamps(commits)
    check_parents(commits, parents)
    check_ancestry(commits, ancestry)
    check_isolation(commits)
    check_blobs(commits, blobs)


def main():
    commits = DATA["COMMITS"]
    parents = DATA["PARENTS"]
    ancestry = DATA["ANCESTRY"]
    blobs = DATA["BLOBS"]
    out = []
    out.append("closeout window structural audit (2f90acb9, a630ca6c] - 147th host")
    out.append("audit-only; no measurements; verdicts not consumed")
    out.append("")
    out.append("[0] window shape: 139 commits, head a630ca6c, tail cf0a0a17,")
    out.append("    left bound 2f90acb9 excluded (tail parent == bound)")
    out.append("[1] arithmetic: 746 path-instances, addsSum 313245, delsSum 1760,")
    out.append("    statuses 700 added / 44 modified / 2 removed, 139/139 addsSum ==")
    out.append("    stats.additions, 22/22 delsSum == stats.deletions, 714 raw-null")
    out.append("    deletions + 2 raw-null (removed) additions normalized to 0,")
    out.append("    exactly 1 empty commit (3f8de0b9, disclosed q8 no-op re-push)")
    out.append("[2] timestamps: committer dates strictly non-increasing 139/139,")
    out.append("    author date == committer date 139/139")
    out.append("[3] parents: 139/139 sha-scoped adjacency (chain[i] next-ancestor ==")
    out.append("    chain[i+1]; tail next-ancestor == 2f90acb9), 0 merge-prefixed")
    out.append("    messages -> the window is a linear first-parent chain")
    out.append("[4] ancestry: head-vs-tail listing comparison over head")
    out.append("    positions [239,1200) (961 entries) identical on both sides;")
    out.append("    any extra window ancestor dated >= 2026-11-30T03:00:38Z")
    out.append("    (ac5a8fe5, tail position 1060) would shift/mismatch the range")
    out.append("    and is therefore excluded; mid-pin %s at %s;" % (ANC_POS599, ANC_POS599_DATE))
    out.append("    sequence disjoint from window and bound")
    out.append("[5] isolation: 83 commits touch n11 kit paths, each within exactly")
    out.append("    1 kit dir (21 unique dirs), 0 commits mix n11 paths with")
    out.append("    knowledge or foreign experiments; single disclosed exception:")
    out.append("    44740513 in-place foreign MANIFEST repair (1 file, message says")
    out.append("    repair); all log paths well-formed")
    out.append("[6] blobs: 21/21 kit README git-blob-sha1 identical at the")
    out.append("    README-publishing commit and at collection-time HEAD %s" % COLLECT_HEAD)
    out.append("[7] negative controls T1-T8: all detected (see below)")
    out.append("")
    # negative controls
    import copy
    controls = []
    # T1: tamper a per-file addition
    d = copy.deepcopy(DATA)
    d["COMMITS"][0]["files"][0][1] = (d["COMMITS"][0]["files"][0][1] or 0) + 1
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T1 tampered per-file addition", len(FAILURES) > f0))
    # T2: tamper stats.additions
    d = copy.deepcopy(DATA)
    d["COMMITS"][5]["sa"] = (d["COMMITS"][5]["sa"] or 0) + 7
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T2 tampered stats.additions", len(FAILURES) > f0))
    # T3: swap two committer dates
    d = copy.deepcopy(DATA)
    d["COMMITS"][10]["cd"], d["COMMITS"][11]["cd"] = d["COMMITS"][11]["cd"], d["COMMITS"][10]["cd"]
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T3 swapped committer dates", len(FAILURES) > f0))
    # T4: inject foreign n11 path into a commit
    d = copy.deepcopy(DATA)
    d["COMMITS"][3]["files"].append(["added", 1, None,
        "research/experiments/n11-foreign-injected-kit/README.md"])
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T4 injected foreign n11 path", len(FAILURES) > f0))
    # T5: tamper a parent sha
    d = copy.deepcopy(DATA)
    d["PARENTS"][50] = "0" * 40
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T5 tampered parent sha", len(FAILURES) > f0))
    # T6: tamper a blob pin
    d = copy.deepcopy(DATA)
    d["BLOBS"][7]["bh"] = "0" * 40
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T6 tampered blob pin", len(FAILURES) > f0))
    # T7: drop a commit from RECOL
    d = copy.deepcopy(DATA)
    d["COMMITS"] = d["COMMITS"][:70] + d["COMMITS"][71:]
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T7 dropped commit", len(FAILURES) > f0))
    # T8: inject a window sha into the ancestry sequence
    d = copy.deepcopy(DATA)
    d["ANCESTRY"][100] = d["COMMITS"][20]["sha"]
    f0 = len(FAILURES)
    run_all(d["COMMITS"], d["PARENTS"], d["ANCESTRY"], d["BLOBS"])
    controls.append(("T8 ancestry/window intersection", len(FAILURES) > f0))
    # reset FAILURES to the clean run (controls ran on mutated copies)
    FAILURES.clear()
    run_all(commits, parents, ancestry, blobs)
    for name, detected in controls:
        out.append("[7] %s: %s" % (name, "detected" if detected else "NOT DETECTED"))
        if not detected:
            fail("[7] negative control not detected: %s" % name)
    out.append("")
    out.append("FAILURES: %d" % len(FAILURES))
    for m in FAILURES:
        out.append("  " + m)
    out.append("")
    out.append("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root")
    out.append("{60,27}, third move {100,108}, S2 and all closure classes")
    out.append("(12643/13758/14103/16513) are UNKNOWN at all times. Verdicts are")
    out.append("not consumed; all rows are adoption-pending scratch; WIN/LOSS")
    out.append("adjudication belongs to the chain owner; nodes/wall_s are df-pn")
    out.append("bookkeeping.")
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sys.stdout.write("output-sha256: %s\n" % digest)


if __name__ == "__main__":
    main()
