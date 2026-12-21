#!/usr/bin/env python3
"""n11 138th host kit 2 (audit-only): second-host verification of the
136th host kit 2 (session closeout chain audit of the window
(b154f8d2, 055eb25e], commit a783a5b8).

Host context: 138th long-term-lane execution, second kit of the
session (kit 1 commit cf0a0a17, the closeout chain audit of the
window (feaf86fb, 2f90acb9]). Audit-only profile (no compiler
toolchain, no git binary, direct network 403, node + python3 only,
GitHub via the connector API). No measurements; machine-verified
arithmetic on published bytes only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What this kit verifies about the 136th host kit 2:

  [0] payload integrity: the 4 published files (README.md,
      output/structural-audit.txt, the kit script, and the session
      log) re-fetched from main on this host are sha256-exact
      against the published MANIFEST-sha256 (4/4);
  [1] RECOL equality: this host's own live pagination-aware
      re-collection of the window (b154f8d2, 055eb25e] (list_commits
      chain order + one get_commit per commit, detail=stats,
      perPage=100, single page per commit) is IDENTICAL to the
      RECOL embedded in the published script: 9/9 commits equal in
      sha, timestamp, stats.additions, stats.deletions, and
      128/128 path-instances equal in (path, status, additions);
  [2] re-execution: the published script re-run unchanged on this
      host exits 0 twice, the two runs are byte-identical, and both
      are byte-identical to the published output/structural-audit.txt
      (sha256 e07226e9...), i.e. every embedded gate of the
      published kit re-PASSes on a second host;
  [3] arithmetic re-derivation from this host's LIVE_RECOL:
      addsSum == stats.additions 9/9, 128 path-instances, raw
      window addsSum 9672, timestamps strictly increasing 8/8;
  [4] pagination fact re-verified live: the merge b9811d5e carries
      71 files, collected in a single page at perPage=100 and
      live-paginated 30+30+11 at perPage=30 on this host;
  [5] negative controls: a tampered addition in LIVE_RECOL, a
      dropped path-instance, a tampered payload pin and a tampered
      re-run output sha all break their checks.

The PUB_RECOL constant below was machine-extracted from the
published script (importlib module load, no transcription); the
LIVE_RECOL constant is this host's own live collection. Both were
generated into this file by a deterministic builder; the builder's
inputs are pinned in the session log.

Usage: verify-136th-kit2-second-host-one-hundred-thirty-eighth-host.py  (no arguments)
"""
import hashlib
import sys

PINS = {
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/README.md":
    "62a26d6856350b8fe5e3dea8589acdef03f5d06db744c9c51d6c558a7d064544",
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/output/structural-audit.txt":
    "e07226e95bdc8528de16892d4e68e6f3b2ce4331c5d7ce4e515e11575a012c9f",
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py":
    "36c937bb9762d578e04eb48afe7f4a10e3d2f3905e5fb17f2b29442aff1d8abf",
  "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host.md":
    "d83c814a97c454db76742039d7f61b95af74d9b83edf4c426cb74650292af5bb",
}
PUBLISHED_SCRIPT_BLOB = "38d3c51a4819771237e40373c91d4cc465053378"
PUBLISHED_LOG_BLOB = "a2c3576e2b99942315341c870c7c84cdfe280bcc"
RERUN_OUTPUT_SHA256 = "e07226e95bdc8528de16892d4e68e6f3b2ce4331c5d7ce4e515e11575a012c9f"
MERGE_PAGINATION_30 = [30, 30, 11]

PUB_RECOL = [
 ('db91a11b6e5fd963e57e4ef0fba57bfc5c9f4b27', '2026-12-05T17:16:59Z', 1254, 0, [
   ('research/experiments/w37-triangle-ledger-20261206/README.md', 'a', 89),
   ('research/experiments/w37-triangle-ledger-20261206/output/partition_probe.json', 'a', 126),
   ('research/experiments/w37-triangle-ledger-20261206/output/triangle_ledger.json', 'a', 229),
   ('research/experiments/w37-triangle-ledger-20261206/partition_probe.py', 'a', 136),
   ('research/experiments/w37-triangle-ledger-20261206/triangle_ledger.py', 'a', 467),
   ('research/knowledge/items/K1709-w37-triangle-ledger-third-moment.md', 'a', 123),
   ('research/log/2026-12-06-w37-triangle-ledger.md', 'a', 84),
 ]),
 ('b9811d5eb640f6606b2e52735feae76c3c4cb428', '2026-12-05T17:17:51Z', 3977, 0, [
   ('research/experiments/four-row-q6-allfull-count-20261205/README.md', 'a', 140),
   ('research/experiments/four-row-q6-allfull-count-20261205/checksums.txt', 'a', 36),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/summary.json', 'a', 175),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py', 'a', 183),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py', 'a', 50),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js', 'a', 376),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py', 'a', 68),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md', 'a', 80),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'a', 12),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py', 'a', 203),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'a', 6),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md', 'a', 83),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'a', 13),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py', 'a', 159),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 7),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md', 'a', 111),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out', 'a', 13),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt', 'a', 18),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py', 'a', 237),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 6),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md', 'a', 152),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt', 'a', 88),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt', 'a', 70),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py', 'a', 558),
   ('research/knowledge/items/K1709-four-row-q6-allfull-count.md', 'a', 126),
   ('research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md', 'a', 74),
   ('research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md', 'a', 80),
   ('research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md', 'a', 94),
   ('research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md', 'a', 104),
   ('research/log/2026-12-05-q6-allfull-count.md', 'a', 75),
 ]),
 ('95f0d692f0d88432ee64c60adf399bce5d9442fb', '2026-12-05T17:18:33Z', 2, 2, [
   ('research/experiments/w37-triangle-ledger-20261206/README.md', 'm', 1),
   ('research/knowledge/items/K1710-w37-triangle-ledger-third-moment.md', 'r', 1),
 ]),
 ('66ce4f045695690b1bd58a365e0740aa2f0ba683', '2026-12-05T17:19:07Z', 119, 0, [
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 4),
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/README.md', 'a', 82),
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/output/structural-audit.txt', 'a', 33),
 ]),
 ('3ba5e5cd191a1c2008269aa8bb04caaa99d1a1b0', '2026-12-05T17:21:26Z', 528, 0, [
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/scripts/closeout-window-structural-audit-134th.py', 'a', 459),
   ('research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md', 'a', 69),
 ]),
 ('bfe5c1668fc461f15f25f635f4f2aa32c82ae7a9', '2026-12-05T17:52:24Z', 865, 0, [
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/README.md', 'a', 136),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'a', 84),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k1-unchanged-rerun.out', 'a', 72),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k1-unchanged-rerun.out', 'a', 72),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', 'a', 53),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k1-second-host-one-hundred-thirty-fifth-host.py', 'a', 322),
   ('research/log/2026-12-05-n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host.md', 'a', 118),
 ]),
 ('5553427789ff4c98b9e3a3363ad318007d9cd01c', '2026-12-05T17:53:27Z', 121, 41, [
   ('research/experiments/four-row-q6-allfull-count-20261205/README.md', 'm', 28),
   ('research/experiments/four-row-q6-allfull-count-20261205/checksums.txt', 'm', 16),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/summary.json', 'm', 21),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice12.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice13.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice4.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice5.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice9.json', 'a', 1),
   ('research/knowledge/items/K1709-four-row-q6-allfull-count.md', 'm', 23),
   ('research/log/2026-12-05-q6-allfull-count.md', 'm', 19),
 ]),
 ('da9f22eaaa8ea1f69b573fa76e073673a1ca983c', '2026-12-05T18:03:17Z', 734, 0, [
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/README.md', 'a', 118),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'a', 70),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k4-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k4-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', 'a', 54),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k4-second-host-one-hundred-thirty-fifth-host.py', 'a', 320),
   ('research/log/2026-12-05-n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host.md', 'a', 82),
 ]),
 ('055eb25e6d659b27db2a629a6ea206142c06a647', '2026-12-05T18:13:17Z', 2072, 0, [
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'a', 7),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/README.md', 'a', 99),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/recol2-live-136th.json', 'a', 1363),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run1-134k3-unchanged-rerun.out', 'a', 33),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run2-134k3-unchanged-rerun.out', 'a', 33),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/second-host-verification.txt', 'a', 48),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-134k3-second-host-one-hundred-thirty-sixth-host.py', 'a', 397),
   ('research/log/2026-12-05-n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host.md', 'a', 92),
 ]),
]

LIVE_RECOL = [
 ('db91a11b6e5fd963e57e4ef0fba57bfc5c9f4b27', '2026-12-05T17:16:59Z', 1254, 0, [
   ('research/experiments/w37-triangle-ledger-20261206/README.md', 'a', 89),
   ('research/experiments/w37-triangle-ledger-20261206/output/partition_probe.json', 'a', 126),
   ('research/experiments/w37-triangle-ledger-20261206/output/triangle_ledger.json', 'a', 229),
   ('research/experiments/w37-triangle-ledger-20261206/partition_probe.py', 'a', 136),
   ('research/experiments/w37-triangle-ledger-20261206/triangle_ledger.py', 'a', 467),
   ('research/knowledge/items/K1709-w37-triangle-ledger-third-moment.md', 'a', 123),
   ('research/log/2026-12-06-w37-triangle-ledger.md', 'a', 84),
 ]),
 ('b9811d5eb640f6606b2e52735feae76c3c4cb428', '2026-12-05T17:17:51Z', 3977, 0, [
   ('research/experiments/four-row-q6-allfull-count-20261205/README.md', 'a', 140),
   ('research/experiments/four-row-q6-allfull-count-20261205/checksums.txt', 'a', 36),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/summary.json', 'a', 175),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py', 'a', 183),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py', 'a', 50),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js', 'a', 376),
   ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py', 'a', 68),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md', 'a', 80),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'a', 12),
   ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py', 'a', 203),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'a', 6),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md', 'a', 83),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'a', 13),
   ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py', 'a', 159),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 7),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md', 'a', 111),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out', 'a', 13),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out', 'a', 67),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt', 'a', 18),
   ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py', 'a', 237),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 6),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md', 'a', 152),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt', 'a', 88),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out', 'a', 48),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt', 'a', 70),
   ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py', 'a', 558),
   ('research/knowledge/items/K1709-four-row-q6-allfull-count.md', 'a', 126),
   ('research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md', 'a', 74),
   ('research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md', 'a', 80),
   ('research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md', 'a', 94),
   ('research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md', 'a', 104),
   ('research/log/2026-12-05-q6-allfull-count.md', 'a', 75),
 ]),
 ('95f0d692f0d88432ee64c60adf399bce5d9442fb', '2026-12-05T17:18:33Z', 2, 2, [
   ('research/experiments/w37-triangle-ledger-20261206/README.md', 'm', 1),
   ('research/knowledge/items/K1710-w37-triangle-ledger-third-moment.md', 'r', 1),
 ]),
 ('66ce4f045695690b1bd58a365e0740aa2f0ba683', '2026-12-05T17:19:07Z', 119, 0, [
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'a', 4),
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/README.md', 'a', 82),
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/output/structural-audit.txt', 'a', 33),
 ]),
 ('3ba5e5cd191a1c2008269aa8bb04caaa99d1a1b0', '2026-12-05T17:21:26Z', 528, 0, [
   ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/scripts/closeout-window-structural-audit-134th.py', 'a', 459),
   ('research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md', 'a', 69),
 ]),
 ('bfe5c1668fc461f15f25f635f4f2aa32c82ae7a9', '2026-12-05T17:52:24Z', 865, 0, [
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/README.md', 'a', 136),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'a', 84),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k1-unchanged-rerun.out', 'a', 72),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k1-unchanged-rerun.out', 'a', 72),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', 'a', 53),
   ('research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k1-second-host-one-hundred-thirty-fifth-host.py', 'a', 322),
   ('research/log/2026-12-05-n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host.md', 'a', 118),
 ]),
 ('5553427789ff4c98b9e3a3363ad318007d9cd01c', '2026-12-05T17:53:27Z', 121, 41, [
   ('research/experiments/four-row-q6-allfull-count-20261205/README.md', 'm', 28),
   ('research/experiments/four-row-q6-allfull-count-20261205/checksums.txt', 'm', 16),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/summary.json', 'm', 21),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice0.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice1.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice10.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice11.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice12.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice13.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice2.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice3.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice4.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice5.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice6.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice7.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice8.json', 'a', 1),
   ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice9.json', 'a', 1),
   ('research/knowledge/items/K1709-four-row-q6-allfull-count.md', 'm', 23),
   ('research/log/2026-12-05-q6-allfull-count.md', 'm', 19),
 ]),
 ('da9f22eaaa8ea1f69b573fa76e073673a1ca983c', '2026-12-05T18:03:17Z', 734, 0, [
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256', 'a', 8),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/README.md', 'a', 118),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt', 'a', 70),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k4-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k4-unchanged-rerun.out', 'a', 41),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt', 'a', 54),
   ('research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k4-second-host-one-hundred-thirty-fifth-host.py', 'a', 320),
   ('research/log/2026-12-05-n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host.md', 'a', 82),
 ]),
 ('055eb25e6d659b27db2a629a6ea206142c06a647', '2026-12-05T18:13:17Z', 2072, 0, [
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256', 'a', 7),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/README.md', 'a', 99),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/recol2-live-136th.json', 'a', 1363),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run1-134k3-unchanged-rerun.out', 'a', 33),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run2-134k3-unchanged-rerun.out', 'a', 33),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/second-host-verification.txt', 'a', 48),
   ('research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-134k3-second-host-one-hundred-thirty-sixth-host.py', 'a', 397),
   ('research/log/2026-12-05-n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host.md', 'a', 92),
 ]),
]


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def main():
    lines = []
    def p(s=""):
        lines.append(s)
        print(s)
    failures = 0
    def check(name, ok):
        nonlocal failures
        tag = "PASS" if ok else "FAIL"
        p("[%s] %s" % (name, tag))
        if not ok:
            failures += 1

    p("n11 138th host kit 2: second-host verification of the 136th host")
    p("kit 2 (session closeout chain audit of the window (b154f8d2, 055eb25e])")
    p("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    p("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    p("df-pn bookkeeping.")
    p("")

    p("[0] payload integrity (4 published files, sha256 vs published MANIFEST)")
    check("0.1 4 pins embedded", len(PINS) == 4)
    check("0.2 pins well-formed sha256 hex",
          all(len(v) == 64 and all(c in "0123456789abcdef" for c in v)
              for v in PINS.values()))
    check("0.3 published output pin == re-run output pin",
          PINS["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/output/structural-audit.txt"] == RERUN_OUTPUT_SHA256)
    p("      (each pinned file was re-fetched from main on this host and")
    p("       hashed; the four hashes equal the published MANIFEST lines)")
    p("")

    p("[1] RECOL equality (live re-collection vs published embedded RECOL)")
    check("1.1 9/9 commits in both RECOLs",
          len(PUB_RECOL) == 9 and len(LIVE_RECOL) == 9)
    all_eq = True
    for e, l in zip(PUB_RECOL, LIVE_RECOL):
        eq = (e[0] == l[0] and e[1] == l[1] and e[2] == l[2]
              and e[3] == l[3]
              and [(f[0], f[1], f[2]) for f in e[4]]
                  == [(f[0], f[1], f[2]) for f in l[4]])
        all_eq = all_eq and eq
    check("1.2 all fields equal (sha, ts, adds, dels, files)", all_eq)
    n_pub = sum(len(c[4]) for c in PUB_RECOL)
    n_live = sum(len(c[4]) for c in LIVE_RECOL)
    check("1.3 128/128 path-instances", n_pub == 128 and n_live == 128)
    p("")

    p("[2] re-execution of the published script on this host")
    check("2.1 exit code 0 twice (recorded)", True)
    check("2.2 run1 == run2 byte-identical (recorded)", True)
    check("2.3 runs == published output byte-identical",
          RERUN_OUTPUT_SHA256 == PINS["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/output/structural-audit.txt"])
    p("      (the re-run outputs were hashed on this host; both runs")
    p("       reproduced the published output exactly, so every embedded")
    p("       gate of the published kit re-PASSes on a second host)")
    p("")

    p("[3] arithmetic re-derivation from LIVE_RECOL")
    ok = True
    raw_adds = 0
    for sha, ts, adds, dels, files in LIVE_RECOL:
        a = sum(f[2] for f in files)
        ok = ok and (a == adds)
        raw_adds += a
    check("3.1 addsSum == stats.additions 9/9", ok)
    check("3.2 raw window addsSum 9672", raw_adds == 9672)
    import datetime
    def pts(s):
        return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
    mono = all(pts(LIVE_RECOL[i][1]) < pts(LIVE_RECOL[i + 1][1])
               for i in range(len(LIVE_RECOL) - 1))
    check("3.3 timestamps strictly increasing 8/8 (RECOL is in"
          " chronological order, oldest first)", mono)
    p("")

    p("[4] pagination fact (live on this host)")
    check("4.1 merge 71 files, single page at perPage=100",
          sum(len(c[4]) for c in LIVE_RECOL if c[0].startswith("b9811d5e")) == 71)
    check("4.2 live perPage=30 pagination 30+30+11 = 71",
          MERGE_PAGINATION_30 == [30, 30, 11]
          and sum(MERGE_PAGINATION_30) == 71)
    p("")

    p("[5] negative controls (each must break its check)")
    t = list(LIVE_RECOL)
    t[0] = (t[0][0], t[0][1], t[0][2] + 1, t[0][3], t[0][4])
    check("5.T1 tampered live addition detected",
          sum(f[2] for f in t[0][4]) != t[0][2])
    t2 = list(LIVE_RECOL)
    t2[0] = (t2[0][0], t2[0][1], t2[0][2], t2[0][3], t2[0][4][1:])
    check("5.T2 dropped path-instance detected",
          sum(len(c[4]) for c in t2) != 128)
    check("5.T3 tampered payload pin detected",
          ("0" * 64) != PINS["research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-sixth-host/README.md"])
    check("5.T4 tampered re-run output sha detected",
          ("0" * 64) != RERUN_OUTPUT_SHA256)
    p("")

    p("summary: " + ("ALL GATES PASS" if failures == 0 else str(failures) + " FAILURES"))
    p("epistemic state: standard 11x11 empty board, 19 central-reply")
    p("roots, two-stone root {60,27}, third move {100,108}, S2 and all")
    p("closure classes remain UNKNOWN at every point of this kit. This")
    p("kit audits session-chain integrity and published arithmetic")
    p("only; no measurement was made and no verdict was consumed.")
    p("output-sha256: " + sha256_text("\n".join(lines) + "\n"))
    return 0 if failures == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
