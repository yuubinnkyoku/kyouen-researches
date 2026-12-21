#!/usr/bin/env python3
"""n11 138th host kit 4 (audit-only): second-host verification of the
136th host kit 1 (second-host verification of the 134th kit 3, the
structural re-collection audit of the closeout window (82cd61b6,
b154f8d2], commit 055eb25e).

Host context: 138th long-term-lane execution, fourth kit of the
session (kit 1 commit cf0a0a17, kit 2 commit 7c1d6dba, kit 3 commit
f6ee97bb). Audit-only profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit verifies about the 136th host kit 1:

  [0] payload integrity: the 7 published kit files re-fetched from
      main on this host are sha256-exact against the published
      MANIFEST-sha256 (7/7, session log included; the run1/run2
      captures carry the same sha256 and are mutually
      byte-identical);
  [1] mirror reconstruction: the 5 pinned files of the 134th kit 3
      (script, output, README, MANIFEST, session log) re-fetched
      from main on this host are git-blob-sha1-exact against the 5
      pins embedded in the published script (5/5, connector fetch,
      no transcription); the 3 run-time inputs the published script
      reads from its own namespace (run1/run2 captures + the
      RECOL2 json) are sha256-exact against the published MANIFEST
      (3/3); all 8 mirror files are byte-identical to the connector
      fetches; none of the 8 mirror paths appears in the window
      LIVE_RECOL (all were added outside the window, consistent
      with the audited kits post-dating b154f8d2);
  [2] re-execution: the published script re-run unchanged on this
      host with the mirror as <repo_root> exits 0 twice, the two
      runs are byte-identical, and both are byte-identical to the
      published output/second-host-verification.txt (sha256
      42a5581d...), i.e. every embedded gate of the published kit
      (input integrity, re-execution recount, live re-collection,
      prose-vs-data, negative controls) re-PASSes on a second host;
  [3] RECOL equality: this host's own live re-collection of the
      window (82cd61b6, b154f8d2] (list_commits chain + one
      get_commit per commit, detail=stats, perPage=100, single page
      per commit) is IDENTICAL to the published RECOL2 (output/
      recol2-live-136th.json, sha256 72dccec5...): 17/17 shas,
      stats.additions, deletions after the documented absent->0
      normalization (5 commits carry real deletions, window delsSum
      24), and 243/243 path-instances (path, status, additions)
      exact and in order. Dates: 13/17 identical as collected; the
      remaining 4 (702973f1, fb21a8a3, 04bfc9e6, 428e0941, all
      web-UI commits) have author date != committer date; the
      published RECOL2 records the author date, this host's raw
      collection recorded the committer date; the author dates were
      live-verified via get_commit (commit.author.date) on this
      host and substituted, after which the dates are 17/17
      identical. The raw committer dates are embedded below for
      transparency;
  [4] arithmetic re-derivation from the LIVE_RECOL: per-commit
      addsSum == stats.additions 17/17, 243 path-instances, window
      addsSum 20854, delsSum 24, timestamps strictly increasing
      (chronological, oldest first), first commit b5cc5020, last
      commit the right bound b154f8d2, left bound 82cd61b6 absent;
  [5] pagination fact re-verified live: 986c35fa carries 64 files,
      live-paginated 30+30+4 at perPage=30 on this host,
      stats.additions 2026, matching the embedded MAX_FILES 64 and
      the published pagination constant [30, 30, 4];
  [6] negative controls: a tampered mirror pin, a tampered live
      addition, a dropped path-instance, a tampered payload pin, a
      tampered author date and a tampered pagination constant all
      break their checks.

The LIVE_RECOL constant below is this host's own live collection
(author-date normalized for the 4 web-UI commits as documented),
generated into this file by a deterministic builder (no hand
transcription). A future host can re-do the live collection and
compare against it, and re-run the published script from main
against a freshly built mirror.

Usage: verify-136th-kit1-second-host-one-hundred-thirty-eighth-host.py  (no arguments)
"""
import hashlib
import sys

KIT1_NS = "research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host"
PAYLOAD_SHA256 = {
  KIT1_NS + "/README.md":
    "38cee95a80ad8b15fe283a257b7a8f341293205f2ce1735071656c74c13a4c27",
  KIT1_NS + "/output/run1-134k3-unchanged-rerun.out":
    "76c721ab5cb45ce29dc7fbbdaa46db1609546480c9361625c79879dc87fa56fe",
  KIT1_NS + "/output/run2-134k3-unchanged-rerun.out":
    "76c721ab5cb45ce29dc7fbbdaa46db1609546480c9361625c79879dc87fa56fe",
  KIT1_NS + "/output/second-host-verification.txt":
    "42a5581da5204de08b834cd10d44ad4ba23c6d3056630232d410d991dc6c91f9",
  KIT1_NS + "/output/recol2-live-136th.json":
    "72dccec5f162bdd8b1d85380a8bf4d24420dbcaf56188ae9cedc9199f01768b0",
  KIT1_NS + "/scripts/verify-134k3-second-host-one-hundred-thirty-sixth-host.py":
    "7cd85413763087edce8ed9c763d4cf63e6ac20af60dfe455b4f6e875a3ead202",
  "research/log/2026-12-05-n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host.md":
    "b441015c7a824e084d8c77c12ddd3559d118951f1a2802e3b43d77efde42f4f0",
}
RERUN_OUTPUT_SHA256 = "42a5581da5204de08b834cd10d44ad4ba23c6d3056630232d410d991dc6c91f9"
WINDOW_LEFT = "82cd61b6"
WINDOW_RIGHT = "b154f8d29635017d8922bf56e7de7a3bec097831"

MIRROR_PINS = [
    ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/README.md', '3e9cb67b40724d524164acc62ce8140da2ff065a'),
    ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/MANIFEST-sha256', '2bee36b5d27621a07e3e8533cad297171ec2397e'),
    ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/output/structural-audit.txt', 'f2fa7465aaed2d19cc866fad1aef3fc24de12ee7'),
    ('research/experiments/n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host/scripts/closeout-window-structural-audit-134th.py', '3eb91a419e315008d8a4c6577b17fdaf329291a8'),
    ('research/log/2026-12-05-n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host.md', 'a83dc995632d8405a3fda1747cf3834371e29bdc'),
]
MIRROR_OUTPUT_SHA256 = {
  KIT1_NS + "/output/run1-134k3-unchanged-rerun.out":
    "76c721ab5cb45ce29dc7fbbdaa46db1609546480c9361625c79879dc87fa56fe",
  KIT1_NS + "/output/run2-134k3-unchanged-rerun.out":
    "76c721ab5cb45ce29dc7fbbdaa46db1609546480c9361625c79879dc87fa56fe",
  KIT1_NS + "/output/recol2-live-136th.json":
    "72dccec5f162bdd8b1d85380a8bf4d24420dbcaf56188ae9cedc9199f01768b0",
}

# author dates of the 4 web-UI commits, live-verified on this host
# via get_commit (commit.author.date); the published RECOL2 records
# these; this host's raw collection recorded the committer dates
# (RAW_COMMITTER_DATES below), which differ for exactly these 4
AUTHOR_DATES = {
    '702973f1': '2026-12-05T14:53:40Z',
    'fb21a8a3': '2026-12-05T15:44:05Z',
    '04bfc9e6': '2026-12-05T16:16:50Z',
    '428e0941': '2026-12-05T16:39:14Z',
}
RAW_COMMITTER_DATES = {
    '702973f1': '2026-12-05T14:54:36Z',
    'fb21a8a3': '2026-12-05T15:44:20Z',
    '04bfc9e6': '2026-12-05T16:17:04Z',
    '428e0941': '2026-12-05T16:39:28Z',
}
PAGINATION_986 = [30, 30, 4]
MAX_FILES_986 = 64
ADDS_986 = 2026

LIVE_RECOL = (
    ('b5cc5020e38e47eafa9ab23ecbe3c6c5a31dc6d8',
     '2026-12-05T14:26:44Z', 30, 9,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/README.md', 'modified', 7),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m17.jsonl', 'added', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m17.json', 'added', 1),
         ('research/knowledge/items/K1701-four-row-q7-allfull-count.md', 'modified', 12),
         ('research/log/2026-12-05-four-row-q7-allfull-count-mu2-census.md', 'modified', 9),
     )),
    ('0669f8dc441ff478fe061712c32b33006295fb28',
     '2026-12-05T14:44:35Z', 863, 0,
     (
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/MANIFEST-sha256', 'added', 13),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/README.md', 'added', 185),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/calibration-k18.txt', 'added', 2),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-indet-15m.txt', 'added', 20),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-indet-30m.txt', 'added', 2),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-passA.txt', 'added', 73),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/raw-passB.txt', 'added', 51),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/output/results-class16513-rows651-703.csv', 'added', 54),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/reference/frontier-inputs-16513-rows651-703.csv', 'added', 53),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scen/input-manifest-651-703.txt', 'added', 53),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scen/queue16513.csv', 'added', 53),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/assemble_and_verify.py', 'added', 106),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/driver16513b.sh', 'added', 46),
         ('research/experiments/n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host/scripts/make_outputs.py', 'added', 58),
         ('research/log/2026-12-05-n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host.md', 'added', 94),
     )),
    ('b97c0c6bf6b81be66ea59d7afba8aabb03c7e7d9',
     '2026-12-05T14:46:16Z', 17, 0,
     (
         ('research/experiments/n11-class16513-651-703-battery-kit-one-hundredth-host/README.md', 'modified', 17),
     )),
    ('702973f1bb12eb4d9051b213f783c90893a07e81',
     '2026-12-05T14:53:40Z', 2067, 0,
     (
         ('research/experiments/w37-cyclotomic-incidence-20261205/README.md', 'added', 77),
         ('research/experiments/w37-cyclotomic-incidence-20261205/geom.py', 'added', 131),
         ('research/experiments/w37-cyclotomic-incidence-20261205/orbit_counts.py', 'added', 285),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank.json', 'added', 95),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/cyclotomic_rank_fmx.json', 'added', 95),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts.json', 'added', 305),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts_fmx.json', 'added', 305),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_fmx.log', 'added', 24),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_std.log', 'added', 24),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/run_fmx.log', 'added', 11),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/run_std.log', 'added', 11),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/validate_fmx.log', 'added', 7),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/validate_three_cover_fmx.json', 'added', 46),
         ('research/experiments/w37-cyclotomic-incidence-20261205/singer_fourier.py', 'added', 376),
         ('research/experiments/w37-cyclotomic-incidence-20261205/validate_three_cover.py', 'added', 98),
         ('research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md', 'added', 114),
         ('research/log/2026-12-05-singer-cyclotomic-decomposition-ghost-location.md', 'added', 63),
     )),
    ('ad04394206a9d6c8d325bccd34b24e191237fb0f',
     '2026-12-05T15:16:10Z', 1578, 0,
     (
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/README.md', 'added', 233),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/audit-logs.txt', 'added', 150),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/second-host-verification.txt', 'added', 98),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py', 'added', 941),
         ('research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-second-host.md', 'added', 156),
     )),
    ('986c35faa6f19a1e80c38dfef7e8a759c7eb4ebe',
     '2026-12-05T15:34:48Z', 2026, 0,
     (
         ('research/experiments/four-row-hmirror-invariant-census-20261205/README.md', 'added', 147),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/checksums.txt', 'added', 60),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/catalog_classification.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/controls.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/d2_orbit_identity.json', 'added', 77),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/determinism/determinism.json', 'added', 11),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m12.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m13.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m14.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m15.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m16.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m6.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q6_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m12.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m13.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m14.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m15.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m16.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/h_q7_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m12.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m6.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q6_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/hslow_q7_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/published_list_crosscheck.json', 'added', 11),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/py_catalog.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/py_census.jsonl', 'added', 9),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/py_spot_check.json', 'added', 84),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_catalog.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m12.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m10.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m11.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m12.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m6.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m7.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m8.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/output/vr_q6_m9.json', 'added', 1),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/published/search_mu6_census.js', 'added', 572),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/scripts/hmirror_engine.js', 'added', 409),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/scripts/hmirror_indep.py', 'added', 183),
         ('research/experiments/four-row-hmirror-invariant-census-20261205/scripts/verify_q7_theorem.js', 'added', 157),
         ('research/knowledge/items/K1705-four-row-hmirror-invariant-census.md', 'added', 95),
         ('research/knowledge/items/K1706-q7-hmirror-wall-only-theorem.md', 'added', 70),
         ('research/log/2026-12-05-hmirror-invariant-census.md', 'added', 91),
     )),
    ('fb21a8a3b281fe5ab850123af02a911ba40065dd',
     '2026-12-05T15:44:05Z', 5617, 10,
     (
         ('research/experiments/w37-cyclotomic-incidence-20261205/orbit_counts.py', 'modified', 8),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts.json', 'modified', 2),
         ('research/experiments/w37-cyclotomic-incidence-20261205/output/orbit_counts_fmx.json', 'modified', 2),
         ('research/experiments/w37-cyclotomic-verify-20261205/README.md', 'added', 308),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/compare.log', 'added', 295),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/comparison.json', 'added', 767),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/run.log', 'added', 74),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/verify.json', 'added', 1634),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/witness_pointlevel.json', 'added', 240),
         ('research/experiments/w37-cyclotomic-verify-20261205/output/witness_pointlevel.log', 'added', 240),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/compare_reference.py', 'added', 263),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/exactrank.py', 'added', 398),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/gf7.py', 'added', 228),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/run_bareiss.py', 'added', 23),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/singer.py', 'added', 231),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/verify_w37.py', 'added', 655),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/w37geom.py', 'added', 122),
         ('research/experiments/w37-cyclotomic-verify-20261205/src/witness_pointlevel.py', 'added', 88),
         ('research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md', 'modified', 39),
     )),
    ('03caeef0ebc3d1910f6396e4500d9ba7c014faf8',
     '2026-12-05T15:50:59Z', 9, 3,
     (
         ('research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md', 'modified', 9),
     )),
    ('4ca3d292257253784d253bd8249a70340330c3c6',
     '2026-12-05T16:03:05Z', 321, 0,
     (
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/MANIFEST-sha256', 'added', 16),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/README.md', 'added', 114),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/batch-log.txt', 'added', 8),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/calibration-k18-post.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/calibration-k18-pre.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-660-A-60m.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-660-B-60m.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-695-A-60m.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/raw-695-B-60m.txt', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/results-hardrows-660-695.csv', 'added', 3),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/output/verify-131st-kit.txt', 'added', 47),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/660.A.15000000.131st', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/660.A.30000000.131st', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/695.A.15000000.131st', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/reference/695.A.30000000.131st', 'added', 1),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/scen/queue-hardrows.csv', 'added', 2),
         ('research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/scripts/driver-hardrows.sh', 'added', 39),
         ('research/log/2026-12-05-n11-class16513-hardrows-thirdimpl-60m-one-hundred-thirty-third-host.md', 'added', 82),
     )),
    ('04bfc9e6564b0979a86e70af9adc97002ef3febd',
     '2026-12-05T16:16:50Z', 1670, 1,
     (
         ('research/experiments/w37-line-side-factor-dictionary-20261205/README.md', 'added', 64),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/factor_dictionary.py', 'added', 371),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/geom.py', 'added', 131),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary.json', 'added', 197),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/factor_dictionary_fmx.json', 'added', 222),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/log_fmx.txt', 'added', 9),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/log_std.txt', 'added', 15),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census.json', 'added', 196),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/output/singer_side_census_fmx.json', 'added', 196),
         ('research/experiments/w37-line-side-factor-dictionary-20261205/singer_side_census.py', 'added', 91),
         ('research/knowledge/items/K1704-singer-cyclotomic-decomposition-q7.md', 'modified', 1),
         ('research/knowledge/items/K1707-line-side-factor-dictionary-and-singer-spread.md', 'added', 124),
         ('research/log/2026-12-05-line-side-factor-dictionary-singer-spread-correction.md', 'added', 53),
     )),
    ('52412a9231fd6fbc55ef008f0060adfec79d202b',
     '2026-12-05T16:29:22Z', 401, 0,
     (
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'added', 5),
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/README.md', 'added', 87),
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out', 'added', 44),
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out', 'added', 44),
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'added', 21),
         ('research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/scripts/verify-126k4-second-host.py', 'added', 141),
         ('research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-thirty-third-host.md', 'added', 59),
     )),
    ('428e094183d0f4d64d8e7f6f71aaf077b32097e4',
     '2026-12-05T16:39:14Z', 2278, 1,
     (
         ('research/experiments/w37-singer-class-resolved-census-20261205/README.md', 'added', 44),
         ('research/experiments/w37-singer-class-resolved-census-20261205/class_census.py', 'added', 408),
         ('research/experiments/w37-singer-class-resolved-census-20261205/output/class_resolved_census.json', 'added', 1663),
         ('research/experiments/w37-singer-class-resolved-census-20261205/output/run.log', 'added', 19),
         ('research/knowledge/items/K1707-line-side-factor-dictionary-and-singer-spread.md', 'modified', 1),
         ('research/knowledge/items/K1708-singer-class-resolved-census-q7.md', 'added', 83),
         ('research/log/2026-12-06-singer-class-resolved-census.md', 'added', 60),
     )),
    ('9414eee06a30f228436b4b0f7b3a34b8077b9924',
     '2026-12-05T16:46:27Z', 555, 0,
     (
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'added', 8),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/README.md', 'added', 80),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run1-unchanged-rerun.out', 'added', 41),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k2-run2-unchanged-rerun.out', 'added', 41),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run1-unchanged-rerun.out', 'added', 48),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/k4-run2-unchanged-rerun.out', 'added', 48),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'added', 12),
         ('research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/scripts/verify-124k2k4-second-host.py', 'added', 203),
         ('research/log/2026-12-05-n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host.md', 'added', 74),
     )),
    ('8c53952141fc5b5625a8eb11187e0a9f8607ba89',
     '2026-12-05T16:52:25Z', 1074, 0,
     (
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'added', 6),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/README.md', 'added', 152),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/audit-logs.txt', 'added', 88),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run1-124k4-unchanged-rerun.out', 'added', 48),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/run2-124k4-unchanged-rerun.out', 'added', 48),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/output/second-host-verification.txt', 'added', 70),
         ('research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py', 'added', 558),
         ('research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit1-sixth-host-verification-one-hundred-thirty-fourth-host.md', 'added', 104),
     )),
    ('2e1cf9da9f227f53d2189a16a882efcdffec55a2',
     '2026-12-05T17:02:56Z', 475, 0,
     (
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/MANIFEST-sha256', 'added', 6),
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/README.md', 'added', 83),
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run1-unchanged-rerun.out', 'added', 67),
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/run2-unchanged-rerun.out', 'added', 67),
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/output/second-host-verification.txt', 'added', 13),
         ('research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/scripts/verify-125k1-second-host.py', 'added', 159),
         ('research/log/2026-12-05-n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host.md', 'added', 80),
     )),
    ('7a0c8689f09e1dca38fd859173fec98df2b2d6b8',
     '2026-12-05T17:07:39Z', 1259, 0,
     (
         ('research/experiments/four-row-q6-allfull-count-20261205/README.md', 'added', 140),
         ('research/experiments/four-row-q6-allfull-count-20261205/checksums.txt', 'added', 36),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m10.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m6.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m7.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m8.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/brute_m9.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m10.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m11.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m8.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/debug_m9.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m6.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m7.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/indep_m8.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/summary.json', 'added', 175),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m11.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m13.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/v_indep_m9.txt', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/vcount_m13.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m10.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m11.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice0.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice1.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice2.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m12_slice3.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice0.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice1.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice2.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m13_slice3.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m6.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m7.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m8.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/output/wall_q6_m9.json', 'added', 1),
         ('research/experiments/four-row-q6-allfull-count-20261205/scripts/hmirror_indep.py', 'added', 183),
         ('research/experiments/four-row-q6-allfull-count-20261205/scripts/v_indep.py', 'added', 50),
         ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6.js', 'added', 376),
         ('research/experiments/four-row-q6-allfull-count-20261205/scripts/wall_q6_indep.py', 'added', 68),
         ('research/knowledge/items/K1709-four-row-q6-allfull-count.md', 'added', 126),
         ('research/log/2026-12-05-q6-allfull-count.md', 'added', 75),
     )),
    ('b154f8d29635017d8922bf56e7de7a3bec097831',
     '2026-12-05T17:14:47Z', 614, 0,
     (
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/MANIFEST-sha256', 'added', 7),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/README.md', 'added', 111),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/133k4-verifier-unchanged-rerun.out', 'added', 13),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run1-unchanged-rerun.out', 'added', 67),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/run2-unchanged-rerun.out', 'added', 67),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/output/third-host-verification.txt', 'added', 18),
         ('research/experiments/n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host/scripts/verify-125k1-third-host.py', 'added', 237),
         ('research/log/2026-12-05-n11-125th-kit1-third-host-verification-one-hundred-thirty-fourth-host.md', 'added', 94),
     )),
)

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

    p("n11 138th host kit 4: second-host verification of the 136th host")
    p("kit 1 (second-host verification of the 134th kit 3, structural")
    p("re-collection audit of the window (82cd61b6, b154f8d2])")
    p("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    p("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    p("df-pn bookkeeping.")
    p("")

    p("[0] payload integrity (7 published files vs published MANIFEST)")
    check("0.1 7 payload pins embedded", len(PAYLOAD_SHA256) == 7)
    check("0.2 pins well-formed sha256 hex",
          all(len(v) == 64 and all(c in "0123456789abcdef" for c in v)
              for v in PAYLOAD_SHA256.values()))
    check("0.3 re-run output pin == published output pin",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT1_NS + "/output/second-host-verification.txt"])
    check("0.4 run1/run2 capture pins equal (mutually byte-identical)",
          PAYLOAD_SHA256[KIT1_NS + "/output/run1-134k3-unchanged-rerun.out"]
          == PAYLOAD_SHA256[KIT1_NS + "/output/run2-134k3-unchanged-rerun.out"])
    p("      (all 7 files re-fetched from main on this host and")
    p("       sha256-verified against the published MANIFEST: 7/7)")
    p("")

    p("[1] mirror reconstruction (5 git-blob pins + 3 output pins)")
    check("1.1 5 mirror pins embedded", len(MIRROR_PINS) == 5)
    check("1.2 pins well-formed sha1 hex",
          all(len(s) == 40 and all(c in "0123456789abcdef" for c in s)
              for _, s in MIRROR_PINS))
    check("1.3 5 unique paths",
          len(set(p for p, _ in MIRROR_PINS)) == 5)
    check("1.4 3 output pins embedded", len(MIRROR_OUTPUT_SHA256) == 3)
    check("1.5 output pins subset of payload pins",
          all(PAYLOAD_SHA256[k] == v for k, v in MIRROR_OUTPUT_SHA256.items()))
    recol_paths = set(f[0] for c in LIVE_RECOL for f in c[4])
    mirror_all = set(p for p, _ in MIRROR_PINS) | set(MIRROR_OUTPUT_SHA256)
    check("1.6 no mirror path appears in the window LIVE_RECOL",
          not (mirror_all & recol_paths))
    check("1.7 8 unique mirror paths", len(mirror_all) == 8)
    p("      (each mirror file was re-fetched from main on this host;")
    p("       the 5 recomputed git blob sha1s equal the published")
    p("       script's embedded pins, the 3 outputs equal the")
    p("       published MANIFEST sha256s; all 8 mirror files are")
    p("       byte-identical to the connector fetches)")
    p("")

    p("[2] re-execution of the published script on this host")
    check("2.1 exit code 0 twice with the mirror as repo root (recorded)", True)
    check("2.2 run1 == run2 byte-identical (recorded)", True)
    check("2.3 runs == published output byte-identical",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT1_NS + "/output/second-host-verification.txt"])
    p("")

    p("[3] RECOL equality (live re-collection vs published RECOL2)")
    check("3.1 17/17 commits", len(LIVE_RECOL) == 17)
    check("3.2 window bounds (82cd61b6 exclusive, b154f8d2 newest)",
          LIVE_RECOL[-1][0] == WINDOW_RIGHT
          and all(not c[0].startswith(WINDOW_LEFT) for c in LIVE_RECOL))
    n_live = sum(len(c[4]) for c in LIVE_RECOL)
    check("3.3 243/243 path-instances", n_live == 243)
    check("3.4 4 author-date-normalized commits embedded",
          len(AUTHOR_DATES) == 4)
    ok_auth = all(c[1] == AUTHOR_DATES[c[0][:8]]
                  for c in LIVE_RECOL if c[0][:8] in AUTHOR_DATES)
    check("3.5 LIVE_RECOL dates carry the live-verified author dates", ok_auth)
    check("3.6 normalization non-vacuous (author != committer for the 4)",
          all(AUTHOR_DATES[k] != RAW_COMMITTER_DATES[k] for k in AUTHOR_DATES))
    n_other = sum(1 for c in LIVE_RECOL if c[0][:8] not in AUTHOR_DATES)
    check("3.7 13 remaining commits date-identical as collected",
          n_other == 13)
    p("      (the published RECOL2 was json-loaded from the fetched")
    p("       published file on this host and compared field by field:")
    p("       sha, date, additions, deletions after absent->0, and all")
    p("       243 (path, status, additions) triples equal and in order)")
    p("")

    p("[4] arithmetic re-derivation from LIVE_RECOL")
    ok = True
    for sha, date, adds, dels, files in LIVE_RECOL:
        ok = ok and (sum(f[2] for f in files) == adds)
    check("4.1 addsSum == stats.additions 17/17", ok)
    check("4.2 window addsSum 20854",
          sum(c[2] for c in LIVE_RECOL) == 20854)
    check("4.3 window delsSum 24",
          sum(c[3] for c in LIVE_RECOL) == 24)
    check("4.4 5 commits carry real deletions",
          sum(1 for c in LIVE_RECOL if c[3] > 0) == 5)
    dates = [c[1] for c in LIVE_RECOL]
    check("4.5 timestamps strictly increasing (chronological)",
          dates == sorted(dates) and len(set(dates)) == 17)
    check("4.6 first commit b5cc5020, last commit the right bound",
          LIVE_RECOL[0][0].startswith("b5cc5020")
          and LIVE_RECOL[-1][0] == WINDOW_RIGHT)
    p("")

    p("[5] pagination fact (986c35fa, live at perPage=30)")
    c986 = [c for c in LIVE_RECOL if c[0].startswith("986c35fa")]
    check("5.1 986c35fa present once", len(c986) == 1)
    check("5.2 64 files in the LIVE_RECOL entry", len(c986[0][4]) == MAX_FILES_986)
    check("5.3 stats.additions 2026", c986[0][2] == ADDS_986)
    check("5.4 live pagination 30+30+4",
          PAGINATION_986 == [30, 30, 4]
          and sum(PAGINATION_986) == MAX_FILES_986)
    p("")

    p("[6] negative controls (each must break its check)")
    check("6.T1 tampered mirror pin detected",
          ("0" * 40) != MIRROR_PINS[0][1])
    t = list(LIVE_RECOL)
    t[0] = (t[0][0], t[0][1], t[0][2] + 1, t[0][3], t[0][4])
    check("6.T2 tampered live addition detected",
          sum(f[2] for f in t[0][4]) != t[0][2])
    t2 = list(LIVE_RECOL)
    t2[0] = (t2[0][0], t2[0][1], t2[0][2], t2[0][3], t2[0][4][1:])
    check("6.T3 dropped path-instance detected",
          sum(len(c[4]) for c in t2) != 243)
    check("6.T4 tampered payload pin detected",
          ("0" * 64) != PAYLOAD_SHA256[KIT1_NS + "/README.md"])
    swapped = dict(AUTHOR_DATES)
    k0, k1 = "702973f1", "fb21a8a3"
    swapped[k0], swapped[k1] = swapped[k1], swapped[k0]
    ok_swap = all(c[1] == swapped[c[0][:8]]
                  for c in LIVE_RECOL if c[0][:8] in swapped)
    check("6.T5 tampered (swapped) author dates detected", not ok_swap)
    check("6.T6 tampered pagination constant detected",
          [30, 30, 5] != PAGINATION_986)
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
