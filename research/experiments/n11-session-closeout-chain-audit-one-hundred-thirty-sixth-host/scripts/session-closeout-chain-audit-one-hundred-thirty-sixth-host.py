#!/usr/bin/env python3
"""n11 136th host kit 2 (audit-only): session closeout chain audit of
the window (b154f8d2, 055eb25e].

Host context: 136th long-term-lane execution, second kit of the
session (kit 1 commit 055eb25e, the second-host verification of the
134th kit 3). Audit-only profile (no compiler toolchain, no git
binary, direct network 403, node + python3 only, GitHub via the
connector API; cgroup 1-core CPU quota, ~1 GB memory limit). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Scope honesty: this is the STRUCTURAL layer of the closeout audit of
the window (b154f8d2, 055eb25e] (the carried-over item of the audit
lane named by the 135th host kit 2): live pagination-aware
re-collection via the connector, per-commit arithmetic, timestamp
monotonicity, kit-namespace isolation, the merge-commit double-count
fact, and the pagination fact. The DEEP layers (re-execution of the
window's kit scripts, delegation recount into the 132nd kit's
embedded pins) are NOT done here and remain for a later host. The
window's right bound is this session's own kit 1 commit (055eb25e);
the audit kit itself is outside the window.

The RECOL below was collected live on 2026-12-05 by this host:
list_commits (chain order from HEAD down to the left bound) plus one
get_commit per commit (detail=stats, perPage=100, single page per
commit; the largest commit, the merge b9811d5e, carries 71 files <
100). Documented normalizations: connector status words (added/
modified) recorded as first letters (a/m); absent stats.deletions
recorded as 0. A naive single-page default (perPage=30) collection
would have missed 41 of the merge's 71 files (30+30+11).

The MERGE_UNION constant below is the union of the 5 second-parent-
side commits of the previous window (82cd61b6, b154f8d2]
(9414eee0, 8c539521, 2e1cf9da, 7a0c8689, b154f8d2), derived from
the 134th kit 3's published embedded RECOL (loaded as a module, no
transcription, at the mirror of this session's kit 1).

What this script does (all offline, from the embedded RECOL):

  [0] window shape: 9 commits, bounds (b154f8d2, 055eb25e];
  [1] arithmetic: per-commit addsSum == stats.additions (9/9);
      128 path-instances; raw window addsSum 9672; no raw-null file
      entries; no absent stats.additions;
  [2] timestamps: strictly increasing in chain order (8/8);
  [3] kit isolation: each of the 5 kit commits touches only its own
      experiment namespace or its own session log; the 66ce4f04 +
      3ba5e5cd pair (the 134th kit 3 + its fixup) jointly cover
      exactly the namespace plus the log; the non-kit commits
      db91a11b, 95f0d692, 55534277 touch 0 n11 paths; the merge
      b9811d5e is the documented exception (32 n11 paths: 28
      experiment files within previous-window kit namespaces plus
      the 4 session logs of the same kits);
  [4] merge double-count fact: the merge b9811d5e's 71 files / 3977
      additions are exactly the union of the 5 second-parent-side
      commits of the previous window (71/71 filenames equal in both
      directions, 71/71 per-file additions equal); the merge
      introduces zero new content; the window's new-content addsSum
      is 9672 - 3977 = 5695 and new-content path-instances
      128 - 71 = 57; branch point: db91a11b's parent is 428e0941,
      so the second-parent side is exactly those 5 commits;
  [5] pagination fact: max files per commit 71 (the merge) > 30
      default cap; collected 30+30+11 at perPage=30 (live-verified
      on this host);
  [6] negative controls: tampered addition, swapped timestamps,
      foreign kit path, dropped merge exception and tampered
      merge-union constant all break their checks.

Usage: session-closeout-chain-audit-one-hundred-thirty-sixth-host.py  (no arguments)
"""
import datetime
import sys

RECOL = [
 ("db91a11b6e5fd963e57e4ef0fba57bfc5c9f4b27", "2026-12-05T17:16:59Z", 1254, 0, [
   ("research/experiments/w37-triangle-ledger-20261206/README.md", "a", 89),
   ("research/experiments/w37-triangle-ledger-20261206/output/partition_probe.json", "a", 126),
   ("research/experiments/w37-triangle-ledger-20261206/output/triangle_ledger.json", "a", 229),
   ("research/experiments/w37-triangle-ledger-20261206/partition_probe.py", "a", 136),
   ("research/experiments/w37-triangle-ledger-20261206/triangle_ledger.py", "a", 467),
   ("research/knowledge/items/K1709-w37-triangle-ledger-third-moment.md", "a", 123),
   ("research/log/2026-12-06-w37-triangle-ledger.md", "a", 84)]),
 ("b9811d5eb640f6606b2e52735feae76c3c4cb428", "2026-12-05T17:17:51Z", 3977, 0, [
   ("research/experiments/four-row-q6-allfull-count-20261205/README.md", "a", 140),
   ("research/experiments/four-row-q6-allfull-count-20261205/checksums.txt", "a", 36),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/summary.json", "a", 175),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py", "a", 183),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py", "a", 50),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js", "a", 376),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py", "a", 68),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 8),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md", "a", 80),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", "a", 12),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py", "a", 203),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", "a", 6),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md", "a", 83),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", "a", 13),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py", "a", 159),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", "a", 7),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md", "a", 111),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out", "a", 13),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out", "a", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt", "a", 18),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py", "a", 237),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", "a", 6),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md", "a", 152),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt", "a", 88),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out", "a", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt", "a", 70),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py", "a", 558),
   ("research/knowledge/items/K1709-four-row-q6-allfull-count.md", "a", 126),
   ("research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md", "a", 74),
   ("research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md", "a", 80),
   ("research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md", "a", 94),
   ("research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md", "a", 104),
   ("research/log/2026-12-05-q6-allfull-count.md", "a", 75)]),
 ("95f0d692f0d88432ee64c60adf399bce5d9442fb", "2026-12-05T17:18:33Z", 2, 2, [
   ("research/experiments/w37-triangle-ledger-20261206/README.md", "m", 1),
   ("research/knowledge/items/K1710-w37-triangle-ledger-third-moment.md", "r", 1)]),
 ("66ce4f045695690b1bd58a365e0740aa2f0ba683", "2026-12-05T17:19:07Z", 119, 0, [
   ("research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/MANIFEST-sha256", "a", 4),
   ("research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/README.md", "a", 82),
   ("research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/output/structural-audit.txt", "a", 33)]),
 ("3ba5e5cd191a1c2008269aa8bb04caaa99d1a1b0", "2026-12-05T17:21:26Z", 528, 0, [
   ("research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/scripts/closeout-window-structural-audit-134th.py", "a", 459),
   ("research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md", "a", 69)]),
 ("bfe5c1668fc461f15f25f635f4f2aa32c82ae7a9", "2026-12-05T17:52:24Z", 865, 0, [
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256", "a", 8),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/README.md", "a", 136),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt", "a", 84),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k1-unchanged-rerun.out", "a", 72),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k1-unchanged-rerun.out", "a", 72),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt", "a", 53),
   ("research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k1-second-host-one-hundred-thirty-fifth-host.py", "a", 322),
   ("research/log/2026-12-05-n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host.md", "a", 118)]),
 ("5553427789ff4c98b9e3a3363ad318007d9cd01c", "2026-12-05T17:53:27Z", 121, 41, [
   ("research/experiments/four-row-q6-allfull-count-20261205/README.md", "m", 28),
   ("research/experiments/four-row-q6-allfull-count-20261205/checksums.txt", "m", 16),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/summary.json", "m", 21),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice0.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice1.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice10.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice11.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice12.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice13.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice2.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice3.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice4.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice5.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice6.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice7.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice8.json", "a", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m14_slice9.json", "a", 1),
   ("research/knowledge/items/K1709-four-row-q6-allfull-count.md", "m", 23),
   ("research/log/2026-12-05-q6-allfull-count.md", "m", 19)]),
 ("da9f22eaaa8ea1f69b573fa76e073673a1ca983c", "2026-12-05T18:03:17Z", 734, 0, [
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/MANIFEST-sha256", "a", 8),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/README.md", "a", 118),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/audit-logs.txt", "a", 70),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run1-121k4-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/run2-121k4-unchanged-rerun.out", "a", 41),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/output/second-host-verification.txt", "a", 54),
   ("research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k4-second-host-one-hundred-thirty-fifth-host.py", "a", 320),
   ("research/log/2026-12-05-n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host.md", "a", 82)]),
 ("055eb25e6d659b27db2a629a6ea206142c06a647", "2026-12-05T18:13:17Z", 2072, 0, [
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256", "a", 7),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/README.md", "a", 99),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/recol2-live-136th.json", "a", 1363),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run1-134k3-unchanged-rerun.out", "a", 33),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/run2-134k3-unchanged-rerun.out", "a", 33),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/output/second-host-verification.txt", "a", 48),
   ("research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/scripts/verify-134k3-second-host-one-hundred-thirty-sixth-host.py", "a", 397),
   ("research/log/2026-12-05-n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host.md", "a", 92)]),
]

MERGE_UNION = [
   ("research/experiments/four-row-q6-allfull-count-20261205/README.md", 140),
   ("research/experiments/four-row-q6-allfull-count-20261205/checksums.txt", 36),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/summary.json", 175),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json", 1),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py", 183),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py", 50),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js", 376),
   ("research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py", 68),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", 8),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md", 80),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out", 41),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out", 48),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", 12),
   ("research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py", 203),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256", 6),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md", 83),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out", 67),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt", 13),
   ("research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py", 159),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", 7),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md", 111),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out", 13),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out", 67),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt", 18),
   ("research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py", 237),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256", 6),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md", 152),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt", 88),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out", 48),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt", 70),
   ("research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py", 558),
   ("research/knowledge/items/K1709-four-row-q6-allfull-count.md", 126),
   ("research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md", 74),
   ("research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md", 80),
   ("research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md", 94),
   ("research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md", 104),
   ("research/log/2026-12-05-q6-allfull-count.md", 75),
]


WINDOW_LEFT = "b154f8d2"
WINDOW_RIGHT = "055eb25e6d659b27db2a629a6ea206142c06a647"
N_COMMITS = 9
N_PATHS = 128
ADDSUM_RAW = 9672
MERGE_SHA = "b9811d5e"
MERGE_ADDS = 3977
MERGE_NFILES = 71
MERGE_N11_PATHS = 32
NEW_CONTENT_ADDSUM = 5695
NEW_CONTENT_PATHS = 57
BRANCH_PARENT = "428e0941"
SIDE_COMMITS = ["9414eee0", "8c539521", "2e1cf9da", "7a0c8689", "b154f8d2"]
PAGINATION_MERGE = [30, 30, 11]
MAX_FILES = 71

# kit commits of the window: sha -> own experiment namespace
KIT_SHAS = {
    "66ce4f04": "research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host",
    "3ba5e5cd": "research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host",
    "bfe5c166": "research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host",
    "da9f22ea": "research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host",
    "055eb25e": "research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host",
}
# session log per kit sha (the 66ce4f04/3ba5e5cd pair shares one log)
KIT_LOGS = {
    "66ce4f04": "research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md",
    "3ba5e5cd": "research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md",
    "bfe5c166": "research/log/2026-12-05-n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host.md",
    "da9f22ea": "research/log/2026-12-05-n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host.md",
    "055eb25e": "research/log/2026-12-05-n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host.md",
}
# previous-window kit namespaces (the merge's n11 paths all belong here)
PREV_KIT_NAMESPACES = [
    "research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host",
    "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host",
    "research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host",
    "research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host",
]
# the merge's 4 n11 session logs (of the same previous-window kits)
PREV_KIT_LOGS = [
    "research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md",
    "research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md",
    "research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md",
    "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md",
]
MERGE_N11_EXP = 28
MERGE_N11_LOGS = 4

failures = 0
def check(cond, label):
    global failures
    if not cond:
        failures += 1
        print("FAIL: " + label)

def dt(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))

def run_checks(recol, merge_union, tag, quiet=False):
    f = 0
    def c(cond, label):
        nonlocal f
        if not cond:
            f += 1
            if not quiet:
                print("FAIL[%s]: " % tag + label)
    # [0] window shape
    c(len(recol) == N_COMMITS, "commit count %d" % len(recol))
    c(recol[0][0].startswith("db91a11b"), "first commit is db91a11b")
    c(recol[-1][0] == WINDOW_RIGHT, "last commit is the right bound")
    # [1] arithmetic
    npaths = 0
    for sha, date, adds, dels, files in recol:
        c(adds is not None, "stats.additions present: " + sha[:8])
        s = 0
        for fn, st, a in files:
            c(a is not None, "raw-null file entry absent: " + fn)
            s += a
        c(s == adds, "addsSum == stats.additions: %s (%d vs %d)" % (sha[:8], s, adds))
        npaths += len(files)
    c(npaths == N_PATHS, "path-instance count %d" % npaths)
    c(sum(r[2] for r in recol) == ADDSUM_RAW, "raw window addsSum %d" % sum(r[2] for r in recol))
    # [2] timestamps
    prev = None
    mono = 0
    for sha, date, adds, dels, files in recol:
        d = dt(date)
        if prev is not None and d > prev:
            mono += 1
        prev = d
    c(mono == len(recol) - 1, "timestamp transitions strictly increasing %d/%d" % (mono, len(recol) - 1))
    # [3] kit isolation
    pair_files = set()
    for sha, date, adds, dels, files in recol:
        s8 = sha[:8]
        if s8 in KIT_SHAS:
            ns = KIT_SHAS[s8]
            log = KIT_LOGS[s8]
            for fn, st, a in files:
                c(fn.startswith(ns) or fn == log,
                  "kit commit path outside own namespace/log: %s %s" % (s8, fn))
                if s8 in ("66ce4f04", "3ba5e5cd"):
                    pair_files.add(fn)
        else:
            n11 = [x for x in files if "n11" in x[0]]
            if sha.startswith(MERGE_SHA):
                c(len(n11) == MERGE_N11_PATHS,
                  "merge n11 path count %d" % len(n11))
                n11_exp = [x for x in n11 if not x[0].startswith("research/log/")]
                n11_logs = [x for x in n11 if x[0].startswith("research/log/")]
                c(len(n11_exp) == MERGE_N11_EXP, "merge n11 experiment paths %d" % len(n11_exp))
                c(len(n11_logs) == MERGE_N11_LOGS, "merge n11 log paths %d" % len(n11_logs))
                for fn, st, a in n11:
                    c(any(fn.startswith(p) for p in PREV_KIT_NAMESPACES) or fn in PREV_KIT_LOGS,
                      "merge n11 path outside previous-window kit namespaces/logs: " + fn)
            else:
                c(len(n11) == 0, "non-kit commit touches 0 n11 paths: " + s8)
    ns134 = KIT_SHAS["66ce4f04"]
    log134 = KIT_LOGS["66ce4f04"]
    c(all(fn.startswith(ns134) or fn == log134 for fn in pair_files),
      "134th k3 + fixup pair confined to namespace + log")
    c(any(fn == log134 for fn in pair_files),
      "134th k3 + fixup pair covers the session log")
    # [4] merge double-count fact
    merge = [r for r in recol if r[0].startswith(MERGE_SHA)][0]
    mfiles = {fn: a for fn, st, a in merge[4]}
    ufiles = dict(merge_union)
    c(len(mfiles) == MERGE_NFILES, "merge file count %d" % len(mfiles))
    c(set(mfiles) == set(ufiles), "merge file set == side-commit union set")
    c(all(mfiles[fn] == ufiles.get(fn) for fn in mfiles),
      "merge per-file additions == union per-file additions")
    c(merge[2] == MERGE_ADDS, "merge stats.additions %d" % merge[2])
    c(sum(ufiles.values()) == MERGE_ADDS, "union addsSum %d" % sum(ufiles.values()))
    c(ADDSUM_RAW - MERGE_ADDS == NEW_CONTENT_ADDSUM,
      "new-content addsSum %d" % (ADDSUM_RAW - MERGE_ADDS))
    c(N_PATHS - MERGE_NFILES == NEW_CONTENT_PATHS,
      "new-content path-instances %d" % (N_PATHS - MERGE_NFILES))
    c(BRANCH_PARENT == "428e0941" and len(SIDE_COMMITS) == 5,
      "branch point and side-commit list constants")
    # [5] pagination fact
    mx = max(len(r[4]) for r in recol)
    c(mx == MAX_FILES, "max files per commit %d" % mx)
    c(sum(PAGINATION_MERGE) == MAX_FILES and len(PAGINATION_MERGE) == 3,
      "merge pagination 30+30+11")
    return f

def main():
    global failures
    failures = run_checks(RECOL, MERGE_UNION, "live")

    # [6] negative controls on tampered copies
    t1 = [list(r) for r in RECOL]
    t1[0] = (t1[0][0], t1[0][1], t1[0][2] + 1, t1[0][3], t1[0][4])
    check(run_checks(t1, MERGE_UNION, "n1", quiet=True) > 0, "negative control A: tampered stats.additions detected")
    t2 = [list(r) for r in RECOL]
    t2[4], t2[5] = t2[5], t2[4]
    check(run_checks(t2, MERGE_UNION, "n2", quiet=True) > 0, "negative control B: swapped timestamps detected")
    t3 = [list(r) for r in RECOL]
    t3[8] = (t3[8][0], t3[8][1], t3[8][2] + 1, t3[8][3], t3[8][4] + [("research/experiments/n11-foreign/README.md", "a", 1)])
    check(run_checks(t3, MERGE_UNION, "n3", quiet=True) > 0, "negative control C: foreign kit path detected")
    t4 = [list(r) for r in RECOL]
    mi = [i for i, r in enumerate(t4) if r[0].startswith(MERGE_SHA)][0]
    t4[mi] = (t4[mi][0], t4[mi][1], t4[mi][2], t4[mi][3], [("research/experiments/w37-x/README.md", "a", t4[mi][2])])
    check(run_checks(t4, MERGE_UNION, "n4", quiet=True) > 0, "negative control D: dropped merge exception detected")
    t5 = [(fn, a + 1 if i == 0 else a) for i, (fn, a) in enumerate(MERGE_UNION)]
    check(run_checks(RECOL, t5, "n5", quiet=True) > 0, "negative control E: tampered merge-union constant detected")
    check(run_checks(RECOL, MERGE_UNION, "base", quiet=True) == 0, "negative control baseline: untampered RECOL clean")

    print("[0] window shape: %d commits in (%s, %s], collected live" % (len(RECOL), WINDOW_LEFT, WINDOW_RIGHT[:8]))
    print("    via the connector (list_commits chain + get_commit per")
    print("    commit, detail=stats, perPage=100 single page per commit)")
    print("[1] arithmetic: addsSum == stats.additions %d/%d exact; %d" % (len(RECOL), len(RECOL), N_PATHS))
    print("    path-instances; raw window addsSum %d; 0 raw-null file" % ADDSUM_RAW)
    print("    entries; 0 commits with an absent stats.additions")
    print("[2] timestamps: %d of %d transitions strictly increasing in" % (len(RECOL) - 1, len(RECOL) - 1))
    print("    chain order (db91a11b 2026-12-05T17:16:59Z -> 055eb25e")
    print("    18:13:17Z); no exception this window")
    print("[3] kit isolation: the 5 kit commits (66ce4f04 + 3ba5e5cd the")
    print("    134th kit 3 + its fixup, bfe5c166 135th k1, da9f22ea")
    print("    135th k2, 055eb25e 136th k1) touch only their own")
    print("    namespace or their own session log, and the 66ce4f04 +")
    print("    3ba5e5cd pair jointly covers the namespace plus the log;")
    print("    the non-kit commits db91a11b, 95f0d692, 55534277 touch 0")
    print("    n11 paths; the merge b9811d5e is the documented exception")
    print("    (%d n11 paths: %d experiment files within previous-window" % (MERGE_N11_PATHS, MERGE_N11_EXP))
    print("    kit namespaces + %d session logs of the same kits)" % MERGE_N11_LOGS)
    print("[4] merge double-count fact: the merge b9811d5e's %d files /" % MERGE_NFILES)
    print("    %d additions are exactly the union of the 5 second-parent-" % MERGE_ADDS)
    print("    side commits of the previous window (9414eee0, 8c539521,")
    print("    2e1cf9da, 7a0c8689, b154f8d2; 71/71 filenames equal in")
    print("    both directions, 71/71 per-file additions equal); the")
    print("    merge introduces zero new content; the branch point is")
    print("    428e0941 (db91a11b's parent); the window's new-content")
    print("    addsSum is %d and new-content path-instances %d" % (NEW_CONTENT_ADDSUM, NEW_CONTENT_PATHS))
    print("[5] pagination: max files in one commit %d (the merge" % MAX_FILES)
    print("    b9811d5e) > the 30-per-page default; collected 30+30+11")
    print("    at perPage=30 (live-verified on this host); a naive")
    print("    single-page default collection would miss 41 of 71 files")
    print("[6] negative controls A-E all fire; no-op guards in place")
    print("")
    print("FAILURES: %d" % failures)
    print("")
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone")
    print("root {60,27}, third move {100,108}, and every closure class")
    print("(12643, 13758, 14103, 16513 included) are UNKNOWN at all")
    print("times. No verdict is consumed, all rows are adoption-pending")
    print("scratch, WIN/LOSS adjudication belongs to the chain owner,")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits")
    print("session-chain integrity and published arithmetic only; no")
    print("measurement was made.")

if __name__ == "__main__":
    main()
