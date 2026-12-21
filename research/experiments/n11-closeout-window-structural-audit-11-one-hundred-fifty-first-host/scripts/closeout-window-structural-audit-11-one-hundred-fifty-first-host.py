"""Structural closeout chain audit of the window (63976e47, 337bffb8]
on main of yuubinnkyoku/kyouen-researches, performed by the 151st host
(first kit of the session).

Audit-only. No game-theoretic measurement is made or claimed.

LINEAR WINDOW - the first since the 149th host kit 7 (audit-6): the
2-commit first-parent chain of the head (337bffb8 -> 01d3d992) reaches
the bound 63976e47 directly. No merges, no side arms, no bound bypass.

CREATE-THEN-REPAIR PAIR (series first in one namespace on a linear
chain): 01d3d992 published the 150th host kit 2 payload (the audit-10
window audit of (3db2b139, 63976e47]) with a TRUNCATED driver blob -
63,982 bytes, 1,593 of 2,101 lines; the sandbox file-read helper
silently truncated the 83,710-byte file at 63,838 chars, cutting
inside a comment line within the anomaly_ok function body. The
truncated blob is syntactically valid Python (the cut landed inside a
comment) but functionally incomplete: it lacks the remaining checks,
main() and the __main__ entry point. 337bffb8 repaired it by appending
exactly the missing 508 lines (19,728 bytes, byte-prefix preserved)
plus an 18-line post-push repair note appended to the session log
(byte-prefix preserved, 1,018 bytes).

The shipped MANIFEST-sha256 was already computed from the COMPLETE
local driver at 01d3d992, so the truncated push was internally
inconsistent (sha256 of the truncated blob 375eea73... != the manifest
pin 59f1e10d...); the repair restored exactly the manifest-pinned
content (sha256 of the head driver blob == the pin). The other four
payload blobs (README, dataset, capture, MANIFEST) are byte-identical
at both commits (API listing sha1s equal; local recomputation from
downloads byte-exact, 8/8 pins including both driver versions and
both log versions).

Continuity with the previous kit: the bound 63976e47 was the HEAD of
the audit-10 window (150th host kit 2), and its commit record
collected fresh for this kit matches the audit-10 shipped dataset's
head record field-for-field (pinned below as KIT2_HEAD_RECORD); the
audit-10 dataset sha256 at the head is recorded in the dataset.

API zero-value omission convention (established live in earlier
kits): the connector omits falsy numeric fields; absent per-file
deletions and absent stats deletions mean 0. No stats anomaly arises
in this window: every per-file sum equals its commit stats, and the
per-file additions of the driver/log files equal the measured line
counts of the shipped blobs exactly (1593 == the truncated blob's line
count; 508 == the appended lines; 86 and 18 likewise for the log).

Checks:
  [0] this kit's own payload integrity (MANIFEST-sha256 recompute;
      shipped data JSON sha256 == pinned constant; shipped == embedded)
  [1] window shape: 2 commits, linear, chain reaches the bound
      directly (no bypass); continuity: bound record == audit-10 head
      record and audit-10 dataset sha256 pinned
  [2] arithmetic: per-file sums equal the recorded stats (3/3 records
      including the bound); window aggregates re-derived (8 / 3710 / 0)
  [3] dates: chain committer dates strictly decreasing; author ==
      committer on all 3; all 3 dates distinct
  [4] adjacency: chain walk-next links; the chain reaches the bound
  [5] merge-free determination: empty merges list; linear signature
      (for each window commit M, walk(M, perPage=3)[2] equals the next
      entry's own walk-next, the grandparent); each window commit's
      diff is its own payload
  [6] ancestry (prefix shape): hw[0:2] == the window, hw[2] == the
      bound, hw[3:17] == bound walk entries [1:15]; deepest 11f63d62
  [7] namespace hygiene: every path under research/; the kit publishing
      commits confined to the audit-10 namespace plus one log file
  [8] blob pins: 6 git blob sha1s at the head, API sha == local
      recomputation
  [9] repair pair: prefix preservation and byte/line deltas; per-file
      additions equal measured line deltas; manifest consistency (the
      head driver == the manifest pin, the truncated blob != the pin -
      the historical mismatch); the other four payload blobs unchanged
  [10] negative controls N1-N14 (each must break its check)
  [11] summary and epistemic statement

Usage:
  python3 scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py
"""

import copy
import hashlib
import json
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent

DATA_SHA256 = "bc3c05c8ea594dd650b9b5455c2dcdacc47e54b6f4c13a4bb569a625e2ad39e8"

DATA = json.loads(r"""
{
 "collected_at_utc": "2026-12-06",
 "collection_note": "All facts collected live from main via the connector API on 2026-12-06, sha-pinned at the 150th host kit 2 repair push 337bffb8 (the window head). The main HEAD observed at final collection was the head itself (no parallel-lane commits outside the window at collection time). Window fixed as (63976e47, 337bffb8]: 2 commits, fully LINEAR - no merges, no side arms, and no bound bypass: the 2-commit first-parent chain of the head (337bffb8 -> 01d3d992) reaches the bound 63976e47 directly. This is the first linear window since the 149th host kit 7 (audit-6) and the first window of the series whose two members form a CREATE-THEN-REPAIR pair in the same namespace: 01d3d992 published the 150th host kit 2 payload (the audit-10 window audit) with a TRUNCATED driver blob (63,982 bytes, 1,593 of 2,101 lines - the sandbox file-read helper silently truncated the 83,710-byte file at 63,838 chars, cutting inside a comment line within the anomaly_ok function body; the truncated blob is syntactically valid Python but lacks the remaining checks, main() and the entry point), and 337bffb8 repaired it by appending exactly the missing 508 lines (19,728 bytes; byte-prefix preserved) plus an 18-line post-push repair note appended to the session log (byte-prefix preserved). The shipped MANIFEST-sha256 was already computed from the COMPLETE local driver at 01d3d992, so the truncated push was internally inconsistent (sha256 of the truncated blob 375eea73... != manifest pin 59f1e10d...); the repair restored exactly the manifest-pinned content (sha256 of the head driver == the pin). The other four payload blobs (README, dataset, capture, MANIFEST) are byte-identical at both commits. Continuity: the bound 63976e47 was the HEAD of the audit-10 window; its commit record collected fresh for this kit equals the audit-10 shipped dataset's head record field-for-field (pinned in the driver as KIT2_HEAD_RECORD); the audit-10 dataset sha256 at the head is recorded. Ancestry is date-order prefix shaped: both window members are dated after the bound; hw[0:2] == window, hw[2] == bound, hw[3:17] == bw[1:15].",
 "window": {
  "commits": 2,
  "chain": 2,
  "side": 0,
  "path_instances": 8,
  "adds_sum": 3710,
  "dels_sum": 0
 },
 "head": "337bffb87f474a502573844c4ae2ec8107ee5f0b",
 "bound": "63976e47eedde881907d67dfd0462d11ae56ac12",
 "chain_head_first": [
  "337bffb87f474a502573844c4ae2ec8107ee5f0b",
  "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2"
 ],
 "side_arms": [],
 "commit_records": [
  {
   "sha": "337bffb87f474a502573844c4ae2ec8107ee5f0b",
   "msg_head": "n11 150th host kit 2 repair: push the COMPLETE driver (the 01d3d992 push carried a silently truncated 63,838-char read of the 83,710-byte file; caught by local git blob sha1 recompute vs API, manifest mismatch) plus a post-push repair note in the session log; no other payload file affected (dataset/capture/README/manifest blobs verified byte-exact at 01d3d992); audit-only; standard 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T10:27:09Z",
   "committer_date": "2026-12-06T10:27:09Z",
   "stats": {
    "additions": 526,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py",
     "status": "modified",
     "additions": 508,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host.md",
     "status": "modified",
     "additions": 18,
     "deletions": 0
    }
   ]
  },
  {
   "sha": "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2",
   "msg_head": "n11 150th host kit 2: structural closeout chain audit of the window (3db2b139, 63976e47] - 12 commits (7 chain + 5 side arms), 2 merges (series firsts), fifth bound-bypass window with a new variant (chain exit e505fa2f IS the bound's parent); new walk phenomenon (ae00b2f1 second parent at walk4 position 3, date-ordered) and new stats phenomenon (b53564a6 API stats +6950/-12 irreproducible from per-file +6130/-0; 31-blob measurement gives true +6189/-0, inflation +761/-12); audit-only, 28 gates ALL PASS, 17/17 negative controls detected, 3 runs byte-identical; standard 11x11 empty board UNKNOWN",
   "author_date": "2026-12-06T10:25:47Z",
   "committer_date": "2026-12-06T10:25:47Z",
   "stats": {
    "additions": 3184,
    "deletions": 0
   },
   "files": [
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/MANIFEST-sha256",
     "status": "added",
     "additions": 3,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/README.md",
     "status": "added",
     "additions": 173,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/structural-audit.txt",
     "status": "added",
     "additions": 64,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/window-audit-data-150-kit2.json",
     "status": "added",
     "additions": 1265,
     "deletions": 0
    },
    {
     "filename": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py",
     "status": "added",
     "additions": 1593,
     "deletions": 0
    },
    {
     "filename": "research/log/2026-12-06-n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host.md",
     "status": "added",
     "additions": 86,
     "deletions": 0
    }
   ]
  }
 ],
 "bound_commit_record": {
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
 "merge_second_side_records": [],
 "merges": [],
 "walks_perPage3": {
  "337bffb87f474a502573844c4ae2ec8107ee5f0b": [
   "337bffb87f474a502573844c4ae2ec8107ee5f0b",
   "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2",
   "63976e47eedde881907d67dfd0462d11ae56ac12"
  ],
  "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2": [
   "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2",
   "63976e47eedde881907d67dfd0462d11ae56ac12",
   "ae00b2f1445228be4d12a256c91d769bfee3c18d"
  ],
  "63976e47eedde881907d67dfd0462d11ae56ac12": [
   "63976e47eedde881907d67dfd0462d11ae56ac12",
   "ae00b2f1445228be4d12a256c91d769bfee3c18d",
   "b53564a6bb7f4f4c3dbca184a3d956dda36fff3b"
  ]
 },
 "head_walk_perPage25": [
  "337bffb87f474a502573844c4ae2ec8107ee5f0b",
  "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2",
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
  "29cfd28defd9138d31491a000debd284696c5f5e"
 ],
 "bound_walk_perPage15": [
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
  "11f63d6216fc64f370037c3a0ffb6743e8df78ab"
 ],
 "probes": [],
 "repair_pair": {
  "created_commit": "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2",
  "repair_commit": "337bffb87f474a502573844c4ae2ec8107ee5f0b",
  "driver_path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py",
  "driver_blob_at_created": {
   "api_blob_sha1": "cef7a6400647ce1dea3791ccfb7757946ca93c72",
   "bytes": 63982,
   "nl": 1593,
   "trailing": true,
   "sha256": "375eea73f846fdfb5925ea7f3cc7b33772c537668f790765a30ef77f68531a95"
  },
  "driver_blob_at_head": {
   "api_blob_sha1": "d79d801d83cbc948f4b8f041bde3e1b5ba59bc30",
   "bytes": 83710,
   "nl": 2101,
   "trailing": true,
   "sha256": "59f1e10df9278fd8342e62d2fe821fc738e1e3df374871df955cfad577142814"
  },
  "driver_prefix_preserved": true,
  "driver_bytes_appended": 19728,
  "driver_lines_appended": 508,
  "log_path": "research/log/2026-12-06-n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host.md",
  "log_blob_at_created": {
   "api_blob_sha1": "1af5b7b6cc33674335f855cc81c5b0aa47694177",
   "bytes": 4476,
   "nl": 86,
   "trailing": true
  },
  "log_blob_at_head": {
   "api_blob_sha1": "209f2aeadf85cf323c3677a4ff24b76ed562de47",
   "bytes": 5494,
   "nl": 104,
   "trailing": true
  },
  "log_prefix_preserved": true,
  "log_bytes_appended": 1018,
  "log_lines_appended": 18,
  "manifest_path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/MANIFEST-sha256",
  "manifest_blob_sha1_at_created": "b28527515f5ea4bb7f777bf6ea0445f207b2c28d",
  "manifest_blob_sha1_at_head": "b28527515f5ea4bb7f777bf6ea0445f207b2c28d",
  "manifest_entries": {
   "README.md": "1e565bcce73472cd8aaf68eaf87e3712efc4da8b1251ee5d74c25a640aac7a3c",
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py": "59f1e10df9278fd8342e62d2fe821fc738e1e3df374871df955cfad577142814",
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/window-audit-data-150-kit2.json": "0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8"
  },
  "manifest_pins_complete_driver_already_at_created": true,
  "historical_manifest_mismatch_at_created": true,
  "truncated_driver_syntactically_valid": true,
  "truncated_driver_cut_location": "inside a comment line within the anomaly_ok function body; main() and the __main__ entry point are absent from the truncated blob",
  "other_payload_blobs_unchanged": {
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/README.md": "c4571872d0c14da6ed60c1040fe6d1e07a64bb79",
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/structural-audit.txt": "7637c02eaa97a61e222ff4353ac68964e597f75c",
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/window-audit-data-150-kit2.json": "1403f6b59ef77c418c824d699bba639d6d156b0a",
   "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/MANIFEST-sha256": "b28527515f5ea4bb7f777bf6ea0445f207b2c28d"
  }
 },
 "blob_pins_at_head": [
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/README.md",
   "api_blob_sha1": "c4571872d0c14da6ed60c1040fe6d1e07a64bb79",
   "local_git_blob_sha1": "c4571872d0c14da6ed60c1040fe6d1e07a64bb79",
   "first_text": "# n11 150th host kit 2: structural closeout chain audit of"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/MANIFEST-sha256",
   "api_blob_sha1": "b28527515f5ea4bb7f777bf6ea0445f207b2c28d",
   "local_git_blob_sha1": "b28527515f5ea4bb7f777bf6ea0445f207b2c28d",
   "first_text": "1e565bcce73472cd8aaf68eaf87e3712efc4da8b1251ee5d74c25a640aac7a3c"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/scripts/closeout-window-structural-audit-10-one-hundred-fiftieth-host.py",
   "api_blob_sha1": "d79d801d83cbc948f4b8f041bde3e1b5ba59bc30",
   "local_git_blob_sha1": "d79d801d83cbc948f4b8f041bde3e1b5ba59bc30",
   "first_text": "\"\"\"Structural closeout chain audit of the window (3db2b139, 63976e47]"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/structural-audit.txt",
   "api_blob_sha1": "7637c02eaa97a61e222ff4353ac68964e597f75c",
   "local_git_blob_sha1": "7637c02eaa97a61e222ff4353ac68964e597f75c",
   "first_text": "n11 150th host kit 2: structural closeout chain audit of"
  },
  {
   "path": "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host/output/window-audit-data-150-kit2.json",
   "api_blob_sha1": "1403f6b59ef77c418c824d699bba639d6d156b0a",
   "local_git_blob_sha1": "1403f6b59ef77c418c824d699bba639d6d156b0a",
   "first_text": "{\n \"collected_at_utc\": \"2026-12-06\","
  },
  {
   "path": "research/log/2026-12-06-n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host.md",
   "api_blob_sha1": "209f2aeadf85cf323c3677a4ff24b76ed562de47",
   "local_git_blob_sha1": "209f2aeadf85cf323c3677a4ff24b76ed562de47",
   "first_text": "# n11 session log: 150th host kit 2 - structural closeout chain audit"
  }
 ],
 "kit2_dataset_sha256_at_head": "0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8",
 "main_head_at_collection": "337bffb87f474a502573844c4ae2ec8107ee5f0b"
}""")

KIT2_HEAD_RECORD = json.loads(r"""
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
}""")

KIT2_DATASET_SHA256 = "0f7bac57651f2a0289d5f19e9d7a8e97842513486c2f32697a8a002acc0cbcd8"

HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")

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
    for c in all_records(data):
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
    chain = data["chain_head_first"]
    for i, s in enumerate(chain):
        nxt = chain[i + 1] if i + 1 < len(chain) else data["bound"]
        if w[s][1] != nxt:
            return False
    # linear window: the chain reaches the bound directly (no bypass)
    if w[chain[-1]][1] != data["bound"]:
        return False
    # no side arms
    if data["side_arms"]:
        return False
    return True


def linear_signature_ok(data):
    """Merge-free determination: the merges list is empty, and for
    each window commit M, walk(M, perPage=3)[2] equals the next
    entry's own walk-next (the grandparent) - a merge with a second
    parent would not satisfy this. Each window commit's diff is its
    own payload (no second-side composition)."""
    if data["merges"]:
        return False
    if data["merge_second_side_records"]:
        return False
    w = data["walks_perPage3"]
    chain = data["chain_head_first"]
    seq = chain + [data["bound"]]
    for i, s in enumerate(chain):
        nxt = seq[i + 1]
        if w[s][2] != w[nxt][1]:
            return False
    # each window commit's diff is its own payload: no file appears in
    # both window commits except the driver and the log (the repair
    # pair), and the repair commit touches exactly those two paths
    by = recs_by_sha(data)
    created = [c for c in data["commit_records"]
               if c["sha"] == data["repair_pair"]["created_commit"]][0]
    repair = [c for c in data["commit_records"]
              if c["sha"] == data["repair_pair"]["repair_commit"]][0]
    cpaths = {f["filename"] for f in created["files"]}
    rpaths = {f["filename"] for f in repair["files"]}
    if rpaths != {data["repair_pair"]["driver_path"],
                  data["repair_pair"]["log_path"]}:
        return False
    if not rpaths <= cpaths:
        return False
    return True


def ancestry_ok(data):
    hw = data["head_walk_perPage25"]
    bw = data["bound_walk_perPage15"]
    winset = {c["sha"] for c in data["commit_records"]}
    if len(winset) != 2:
        return False
    if set(hw[0:2]) != winset:
        return False
    if hw[2] != data["bound"]:
        return False
    if hw[3:17] != bw[1:15]:
        return False
    # prefix shape: window members dated after the bound
    by = recs_by_sha(data)
    dates = [by[s]["committer_date"] for s in hw[0:3]]
    if not all(dates[i] > dates[i + 1] for i in range(len(dates) - 1)):
        return False
    return True


def separation_ok(data):
    ns = ("research/experiments/n11-closeout-window-structural-"
          "audit-10-one-hundred-fiftieth-host")
    # every record (window, bound, merge sides) must stay under research/
    for c in all_records(data):
        paths = [f["filename"] for f in c["files"]]
        if not all(p.startswith("research/") for p in paths):
            return False
    # but the audit-10 namespace confinement applies to the WINDOW
    # commits only: the bound 63976e47 is the 148th-kit6 second-host
    # verification push, a different (earlier) experiment namespace
    for c in data["commit_records"]:
        for p in (f["filename"] for f in c["files"]):
            if not (p.startswith(ns + "/")
                    or p.startswith("research/log/")):
                return False
    return True


def pins_ok(data):
    for p in data["blob_pins_at_head"]:
        if not HEX40.match(p["api_blob_sha1"]):
            return False
        if p["api_blob_sha1"] != p["local_git_blob_sha1"]:
            return False
    return len(data["blob_pins_at_head"]) == 6


def repair_prefix_deltas_ok(data):
    rp = data["repair_pair"]
    if not rp["driver_prefix_preserved"] or not rp["log_prefix_preserved"]:
        return False
    dc, dh = rp["driver_blob_at_created"], rp["driver_blob_at_head"]
    lc, lh = rp["log_blob_at_created"], rp["log_blob_at_head"]
    if rp["driver_bytes_appended"] != dh["bytes"] - dc["bytes"]:
        return False
    if rp["driver_lines_appended"] != dh["nl"] - dc["nl"]:
        return False
    if rp["log_bytes_appended"] != lh["bytes"] - lc["bytes"]:
        return False
    if rp["log_lines_appended"] != lh["nl"] - lc["nl"]:
        return False
    if not (dc["trailing"] and dh["trailing"]
            and lc["trailing"] and lh["trailing"]):
        return False
    # the appended byte counts are strictly positive
    if rp["driver_bytes_appended"] <= 0 or rp["log_bytes_appended"] <= 0:
        return False
    return True


def repair_stats_ok(data):
    """The repair commit's per-file additions equal the measured line
    deltas, and the created commit's per-file additions for the driver
    and log equal the created blobs' measured line counts."""
    rp = data["repair_pair"]
    by = recs_by_sha(data)
    repair = by[rp["repair_commit"]]
    created = by[rp["created_commit"]]
    dadd = [f["additions"] for f in repair["files"]
            if f["filename"] == rp["driver_path"]][0]
    ladd = [f["additions"] for f in repair["files"]
            if f["filename"] == rp["log_path"]][0]
    if dadd != rp["driver_lines_appended"]:
        return False
    if ladd != rp["log_lines_appended"]:
        return False
    if repair["stats"]["deletions"] != 0:
        return False
    c_dadd = [f["additions"] for f in created["files"]
              if f["filename"] == rp["driver_path"]][0]
    c_ladd = [f["additions"] for f in created["files"]
              if f["filename"] == rp["log_path"]][0]
    if c_dadd != rp["driver_blob_at_created"]["nl"]:
        return False
    if c_ladd != rp["log_blob_at_created"]["nl"]:
        return False
    return True


def repair_manifest_ok(data):
    rp = data["repair_pair"]
    # manifest entries: exactly the 3 payload files with the recorded
    # sha256 pins (hex64)
    if set(rp["manifest_entries"]) != {
            "README.md",
            rp["driver_path"],
            "research/experiments/n11-closeout-window-structural-"
            "audit-10-one-hundred-fiftieth-host/output/"
            "window-audit-data-150-kit2.json"}:
        return False
    for h in rp["manifest_entries"].values():
        if not HEX64.match(h):
            return False
    # the manifest blob is byte-identical at created and head
    if rp["manifest_blob_sha1_at_created"] != rp["manifest_blob_sha1_at_head"]:
        return False
    if not rp["manifest_pins_complete_driver_already_at_created"]:
        return False
    # the head driver blob's sha256 == the manifest pin (the repair
    # restored exactly the intended content)
    if rp["driver_blob_at_head"]["sha256"] != rp["manifest_entries"][rp["driver_path"]]:
        return False
    # the truncated blob's sha256 != the pin: the historical mismatch
    # that the repair fixed (honest record, must hold)
    if not rp["historical_manifest_mismatch_at_created"]:
        return False
    if rp["driver_blob_at_created"]["sha256"] == rp["manifest_entries"][rp["driver_path"]]:
        return False
    # the other four payload blobs are unchanged: their recorded blob
    # sha1s equal the head blob pins for the same paths
    pins = {p["path"]: p["api_blob_sha1"] for p in data["blob_pins_at_head"]}
    for path, sha1 in rp["other_payload_blobs_unchanged"].items():
        if not HEX40.match(sha1):
            return False
        if pins.get(path) != sha1:
            return False
    if len(rp["other_payload_blobs_unchanged"]) != 4:
        return False
    return True


def continuity_ok(data):
    return (data["bound_commit_record"] == KIT2_HEAD_RECORD
            and data["kit2_dataset_sha256_at_head"] == KIT2_DATASET_SHA256)


def main():
    print("n11 151st host kit 1: structural closeout chain audit of")
    print("the window (63976e47, 337bffb8] - 2 commits, fully linear")
    print("(first linear window since the 149th host kit 7), a")
    print("create-then-repair pair in one namespace: 01d3d992 published")
    print("the audit-10 payload with a truncated driver blob (63,982")
    print("bytes / 1,593 of 2,101 lines, cut inside a comment line in")
    print("anomaly_ok; syntactically valid but lacking main() and the")
    print("entry point), and 337bffb8 appended exactly the missing 508")
    print("lines (byte-prefix preserved) plus an 18-line repair note")
    print("to the log (byte-prefix preserved). The shipped manifest")
    print("already pinned the COMPLETE driver sha256 at 01d3d992, so")
    print("the truncated push was internally inconsistent; the repair")
    print("restored exactly the manifest-pinned content. The other")
    print("four payload blobs are byte-identical at both commits.")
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
               "scripts/closeout-window-structural-audit-11"
               "-one-hundred-fifty-first-host.py",
               "output/window-audit-data-151-kit1.json"]
    check("0.1 own manifest covers exactly the payload files",
          set(man) == set(payload), f"{len(man)} entries")
    check("0.2 own manifest sha256 all match",
          all(sha256f(KIT / p) == man[p] for p in payload))
    dj = KIT / "output" / "window-audit-data-151-kit1.json"
    check("0.3 shipped data JSON sha256 == pinned constant",
          sha256f(dj) == DATA_SHA256)
    shipped = json.loads(dj.read_text())
    check("0.4 shipped data JSON == embedded DATA", shipped == DATA)

    w = DATA["window"]

    # [1] window shape
    shas = [c["sha"] for c in DATA["commit_records"]]
    check("1.1 window has 2 commits, all distinct",
          len(shas) == w["commits"] and len(set(shas)) == 2,
          str(len(shas)))
    check("1.2 chain (2) + side arms (0) partition the window",
          len(DATA["chain_head_first"]) == w["chain"]
          and len(DATA["side_arms"]) == w["side"]
          and set(DATA["chain_head_first"]) == set(shas))
    check("1.3 head/bound recorded; linear window, the chain reaches "
          "the bound directly (no bypass)",
          DATA["head"] == shas[0]
          and DATA["bound"]
          == "63976e47eedde881907d67dfd0462d11ae56ac12"
          and DATA["main_head_at_collection"] == DATA["head"])
    check("1.4 continuity: bound record == audit-10 (150th kit 2) head "
          "record; audit-10 dataset sha256 pinned",
          continuity_ok(DATA))

    # [2] arithmetic
    check("2.1 per-file sums equal recorded stats (3/3 records "
          "including the bound)",
          per_commit_sums_ok(DATA))
    pi, adds, dels = stats_aggregates(DATA)
    check("2.2 window aggregates re-derived from the 2 records",
          (pi, adds, dels) == (w["path_instances"], w["adds_sum"],
                               w["dels_sum"]),
          f"{pi} / {adds} / {dels}")

    # [3] dates
    check("3.1 chain committer dates strictly decreasing toward bound",
          chain_dates_ok(DATA))
    check("3.2 author == committer (3/3)", authors_ok(DATA))
    check("3.3 all 3 committer dates distinct", dates_distinct(DATA))

    # [4] adjacency
    check("4.1 chain links; the chain reaches the bound; no side arms",
          adjacency_ok(DATA))

    # [5] merge-free determination
    check("5.1 empty merges list; linear signature (walk(M,3)[2] == "
          "next entry's walk-next for both window commits); the repair "
          "touches exactly the driver and the log",
          linear_signature_ok(DATA))

    # [6] ancestry (prefix shape)
    check("6.1 hw[0:2] == window, hw[2] == bound, hw[3:17] == "
          "bw[1:15] (14 positions, deepest 11f63d62)",
          ancestry_ok(DATA), DATA["head_walk_perPage25"][16][:8])

    # [7] separation
    check("7.1 all paths in research namespaces; both window commits "
          "confined to the audit-10 namespace plus one log file",
          separation_ok(DATA))

    # [8] blob pins
    check("8.1 blob pins at head: API sha == local recompute (6/6)",
          pins_ok(DATA), str(len(DATA["blob_pins_at_head"])))

    # [9] repair pair
    check("9.1 repair pair prefix preservation and byte/line deltas "
          "(driver +508 lines / +19728 bytes; log +18 / +1018)",
          repair_prefix_deltas_ok(DATA))
    check("9.2 per-file additions equal the measured line deltas "
          "(repair 508/18; created 1593/86)",
          repair_stats_ok(DATA))
    check("9.3 manifest consistency: head driver sha256 == manifest "
          "pin (repair restored the intended content); truncated blob "
          "sha256 != pin (the historical mismatch); manifest blob "
          "identical at both commits; other 4 payload blobs unchanged",
          repair_manifest_ok(DATA))
    check("9.4 repair pair commit identity pins",
          DATA["repair_pair"]["created_commit"]
          == "01d3d99240d56eaea16bd4f36c65f9d02da9c1c2"
          and DATA["repair_pair"]["repair_commit"] == DATA["head"]
          and DATA["repair_pair"]["driver_blob_at_created"]
          ["api_blob_sha1"]
          == "cef7a6400647ce1dea3791ccfb7757946ca93c72"
          and DATA["repair_pair"]["driver_blob_at_head"]
          ["api_blob_sha1"]
          == "d79d801d83cbc948f4b8f041bde3e1b5ba59bc30")

    # [10] negative controls
    t = copy.deepcopy(DATA)
    t["commit_records"][1]["files"][0]["additions"] += 1
    check("10.N1 tampered per-file addition detected",
          not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    del t["commit_records"][1]["files"][0]
    pi2, _, _ = stats_aggregates(t)
    check("10.N2 removed path-instance detected",
          pi2 != w["path_instances"] or not per_commit_sums_ok(t))

    t = copy.deepcopy(DATA)
    t["commit_records"][1]["committer_date"] = "2026-12-06T10:28:00Z"
    check("10.N3 tampered chain date detected", not chain_dates_ok(t))

    t = copy.deepcopy(DATA)
    t["walks_perPage3"][
        "337bffb87f474a502573844c4ae2ec8107ee5f0b"][1] = "0" * 40
    check("10.N4 broken chain link detected", not adjacency_ok(t))

    t = copy.deepcopy(DATA)
    t["head_walk_perPage25"][3] = "1" * 40
    check("10.N5 tampered ancestry continuation position detected",
          not ancestry_ok(t))

    t = copy.deepcopy(DATA)
    t["blob_pins_at_head"][0]["local_git_blob_sha1"] = "2" * 40
    check("10.N6 wrong blob pin detected", not pins_ok(t))

    t = copy.deepcopy(DATA)
    t["window"]["adds_sum"] += 1
    _, adds2, _ = stats_aggregates(t)
    check("10.N7 tampered window aggregate detected",
          adds2 != t["window"]["adds_sum"])

    t = copy.deepcopy(DATA)
    t["merges"].append({"merge": DATA["head"], "first_parent": "a" * 40,
                         "second_parent": "b" * 40,
                         "common_ancestor": "c" * 40, "side_commits": []})
    check("10.N8 fake merge injection detected",
          not linear_signature_ok(t))

    t = copy.deepcopy(DATA)
    t["bound_commit_record"]["msg_head"] += "x"
    check("10.N9 broken audit-10 continuity pin detected",
          not continuity_ok(t))

    t = copy.deepcopy(DATA)
    t["repair_pair"]["driver_lines_appended"] = 509
    check("10.N10 tampered repair line delta detected",
          not repair_stats_ok(t))

    t = copy.deepcopy(DATA)
    t["repair_pair"]["driver_blob_at_created"]["sha256"] = \
        t["repair_pair"]["manifest_entries"][
            t["repair_pair"]["driver_path"]]
    check("10.N11 historical mismatch erased (truncated sha256 "
          "rewritten to the manifest pin) detected",
          not repair_manifest_ok(t))

    t = copy.deepcopy(DATA)
    t["repair_pair"]["manifest_entries"][
        t["repair_pair"]["driver_path"]] = "f" * 64
    check("10.N12 tampered manifest entry detected",
          not repair_manifest_ok(t))

    t = copy.deepcopy(DATA)
    t["repair_pair"]["driver_prefix_preserved"] = False
    check("10.N13 tampered prefix flag detected",
          not repair_prefix_deltas_ok(t))

    t = copy.deepcopy(DATA)
    t["repair_pair"]["other_payload_blobs_unchanged"][
        "research/experiments/n11-closeout-window-structural-audit-"
        "10-one-hundred-fiftieth-host/README.md"] = "3" * 40
    check("10.N14 tampered other-payload blob detected",
          not repair_manifest_ok(t))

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
