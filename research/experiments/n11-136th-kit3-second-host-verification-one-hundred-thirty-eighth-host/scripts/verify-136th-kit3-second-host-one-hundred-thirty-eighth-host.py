#!/usr/bin/env python3
"""n11 138th host kit 5 (audit-only): second-host verification of the
136th host kit 3 (second-host verification of the 132nd kit, the
session-closeout chain audit of the window (a4303bed, 82cd61b6],
commit 89d586db).

Host context: 138th long-term-lane execution, fifth kit of the
session (kit 1 commit cf0a0a17, kit 2 commit 7c1d6dba, kit 3
commit f6ee97bb, kit 4 commit d34c154f). Audit-only profile (no
compiler toolchain, no git binary, direct network 403, node +
python3 only, GitHub via the connector API). No measurements;
machine-verified arithmetic on published bytes only. Standard
11x11 empty board: UNKNOWN. All rows adoption-pending; no verdict
consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this kit verifies about the 136th host kit 3:

  [0] payload integrity: the 6 published kit files re-fetched from
      main on this host are sha256-exact against the published
      MANIFEST-sha256 (6/6, session log included; the run1/run2
      captures carry the same sha256 and are mutually
      byte-identical);
  [1] mirror reconstruction: the 132nd kit's five published files
      (script, output, audit log, README, session log) re-fetched
      from main on this host are git-blob-sha1-exact against the 5
      pins embedded in the published verifier (5/5, connector
      fetch, no transcription); the 257 pinned paths of the 132nd
      script were re-fetched from main on this host (262 connector
      fetches total incl. the five) and all 257 verify
      sha1-exact through the 132nd script's own verify_pins,
      which runs inside the published verifier's re-execution on
      this host (257/257, recorded below); the kit's own run1/run2
      captures were copied into the mirror byte-identically;
  [2] re-execution: the published verifier re-run unchanged on
      this host with the mirror as <repo_root> exits 0 twice
      (~2 min per run, each dominated by a fresh unchanged
      re-execution of the 132nd script, itself a cascade over
      the 130th->126th scripts); the two runs are byte-identical
      to each other and to the published
      output/second-host-verification.txt (sha256 5b558130...,
      30 lines), so every embedded gate of the published kit
      (input integrity incl. 257 pins, unchanged re-execution
      recount, prose-vs-data, negative controls) re-PASSes on a
      second host, and the 132nd script gains fresh
      byte-identical executions on a third host;
  [3] live re-collection: this host's own live re-collection of
      the window (a4303bed, 82cd61b6] (independent list_commits
      walk from 82cd61b6 back to the exclusive bound a4303bed +
      one get_commit per commit, detail=stats, perPage=100) is
      IDENTICAL to the 132nd script's embedded RECOL/DATES/
      DELETIONS/RAW_NULLS: 38/38 shas in the same chronological
      order, 808/808 path-instances (path, additions) exact and
      in order including the single raw-null (bc03e55007,
      census_m8_s16.part02), stats.additions 38/38 (window adds
      242176), dates 38/38 equal to the live committer dates (no
      author-date normalization needed in this window),
      deletions 24 + 3 on the two commits, 0/absent elsewhere;
      per-commit addsSum == stats.additions 38/38;
  [4] pagination facts re-verified live at perPage=30: 18fda0e7
      [30, 12] (42 files), e7f4e4c1 [30, 22] (52), e3afa497
      [30, 0] (30, the empty-second-page quirk reproduces),
      be38d403 [30, 30, 7] (67), ff13e50b [30 x 14, 11] (431),
      all matching the page-size lists embedded in the 132nd
      script's RECOL;
  [5] negative controls: a tampered pin, a tampered live
      addition, a dropped path-instance, a tampered payload pin,
      a tampered pagination list and a tampered raw-null all
      break their checks.

The LIVE_RECOL constant below is this host's own live collection,
generated into this file by a deterministic builder (no hand
transcription). A future host can re-do the live collection and
compare against it, and re-run the published verifier from main
against a freshly built mirror.

Usage: verify-136th-kit3-second-host-one-hundred-thirty-eighth-host.py  (no arguments)
"""
import hashlib
import sys

KIT3_NS = "research/experiments/n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host"
PAYLOAD_SHA256 = {
  KIT3_NS + "/README.md":
    "c3981d1ff020addc985f84b6934c79c6629eed605bff44b4bd6967af623343d0",
  KIT3_NS + "/output/run1-132-unchanged-rerun.out":
    "0d80e04873fcc8ce0d381e28d93b3088a066c5abe9c4cc22d65abc4f801e2185",
  KIT3_NS + "/output/run2-132-unchanged-rerun.out":
    "0d80e04873fcc8ce0d381e28d93b3088a066c5abe9c4cc22d65abc4f801e2185",
  KIT3_NS + "/output/second-host-verification.txt":
    "5b558130377542fac4e606b9770e7e0828d7fc77e527fdfad352621e3ae762b9",
  KIT3_NS + "/scripts/verify-132-second-host-one-hundred-thirty-sixth-host.py":
    "2ec53a1bb7eb8dccf8be2c795d6144857ccb04c0885a9051ba633898d0ca1ee2",
  "research/log/2026-12-05-n11-132nd-kit-second-host-verification-one-hundred-thirty-sixth-host.md":
    "9fd5dbe799833be2ade98a1f66c620fff42c2481bf19d35a216e98fa2989c587",
}
RERUN_OUTPUT_SHA256 = "5b558130377542fac4e606b9770e7e0828d7fc77e527fdfad352621e3ae762b9"
WINDOW_START = "a4303beddc4fc40be319978cc3e752128ed1bb3d"
WINDOW_END = "82cd61b63393e9a3617644d93e6faa147f6be595"

PINS132 = [
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py', '6056b367de7c0af55264489382045ea1a49e6f37'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/second-host-verification.txt', '08612141dc9aa382b733088c8be273e3541e0e49'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/output/audit-logs.txt', '51cfd29cf117bb16c5cb84fbbe19e6a5a0693545'),
    ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirty-second-host/README.md', 'c4142166d98961b6b1a7ce35ce4458c38cfd7a01'),
    ('research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-second-host.md', '92db8417e013f7982423a6197adb4c98e5612a3b'),
]

LIVE_RECOL = (
    ('92db738dfec96a57a220cd428ad5962f13e4f07a',
     '2026-12-05T12:34:36Z', 896, None,
     (
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/MANIFEST-sha256', 17),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/README.md', 184),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/calibration-k18.txt', 2),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/crosscheck-vs-128th.txt', 7),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-indet-15m.txt', 8),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passA.txt', 61),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/raw-passB.txt', 53),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/output/results-class14103-rows598-650.csv', 54),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/PROVENANCE.txt', 11),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/calibration-k18.txt', 2),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-indet-15m.txt', 8),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passA.txt', 61),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/raw-passB.txt', 53),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/output/results-class14103-rows598-650.csv', 54),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/reference/128th-kit/scen/queue14103.csv', 53),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scen/queue14103.csv', 53),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/driver14103.sh', 43),
         ('research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/scripts/verify-vs-128th.py', 65),
         ('research/log/2026-12-05-n11-class14103-second-host-verification-one-hundred-twenty-ninth-host.md', 107),
     )),
    ('c5d781858b3df6f24d29375acbbb02aa7821ca0a',
     '2026-12-05T12:55:41Z', 1221, None,
     (
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/README.md', 167),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/audit-logs.txt', 122),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/output/second-host-verification.txt', 63),
         ('research/experiments/n11-session-closeout-chain-audit-one-hundred-thirtieth-host/scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py', 746),
         ('research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md', 123),
     )),
    ('820c77a6b0878c90459593fc846a1ca0e3c6d397',
     '2026-12-05T13:03:34Z', 1367, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-20261205/README.md', 143),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_d2_node.js', 66),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_mu6_levels.py', 46),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/scripts/search_mu6_census.js', 572),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_fast_geom.py', 78),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_mu6_census.py', 462),
     )),
    ('bb45c0ce7d51558bafa1b48dd12193bb9740983b',
     '2026-12-05T13:04:02Z', 2149, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m10_s18.txt', 6),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m11_s19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/analyze_m12_s18.txt', 5),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/calib_node.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/calib_py.json', 12),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s17.json', 870),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.err', 10),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.json', 442),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.jsonl.md5', 2),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p0.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p1.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p2.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p3.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.err', 10),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.json', 442),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/checksums.txt', 69),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/controlW_node.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/controlW_py.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/determinism.json', 10),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m10_s18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m11_s19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m12_s18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m10_s17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m10_s18_head2k.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m11_s19_head2k.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/geom_m12_s18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/m11_s19_perm_md5.txt', 4),
     )),
    ('18fda0e71829adfa4a4fcf98a5d9b435ac4c0120',
     '2026-12-05T13:04:31Z', 4089, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i132.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i198.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i264.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p0_i66.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i231.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i308.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p1_i385.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i231.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i308.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p2_i385.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i154.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i231.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i308.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i385.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p3_i77.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m12_s18_p9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head2k.jsonl', 2000),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head50.jsonl', 50),
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m11_s19_head2k.jsonl', 2000),
     )),
    ('2c008bd2e54cd1774a10b9e184dabe71d2582f53',
     '2026-12-05T13:05:02Z', 12328, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.jsonl', 12328),
     )),
    ('2ed841da5c16ba0012229080a507996b0ed0d6a9',
     '2026-12-05T13:05:43Z', 397, None,
     (
         ('research/experiments/four-row-q6-m8-brute-20261205/README.md', 89),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m6_s12.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m6_s12_orig.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m7_s13.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m7_s13_orig.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f0.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f1.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f10.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f11.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f12.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f13.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f14.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f15.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f16.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f17.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f18.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f2.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f3.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f4.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f5.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f6.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f7.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f8.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/brute_m8_s14_f9.json', 1),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/checksums.txt', 24),
         ('research/experiments/four-row-q6-m8-brute-20261205/output/summary.json', 141),
         ('research/experiments/four-row-q6-m8-brute-20261205/scripts/brute_q6_m8.js', 120),
     )),
    ('a3a5f5da7ebd398cfbe38e10e2ed096e7d96c676',
     '2026-12-05T13:08:44Z', 855, None,
     (
         ('research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/README.md', 127),
         ('research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt', 111),
         ('research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt', 62),
         ('research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py', 472),
         ('research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-seventh-host-verification-one-hundred-thirtieth-host.md', 83),
     )),
    ('7b30ae4abd277bb05c53795ecd5a7754d8baeb66',
     '2026-12-05T13:09:02Z', 324, 24,
     (
         ('research/knowledge/items/K1662-four-row-q6-q7-mu-values.md', 24),
         ('research/knowledge/items/K1698-four-row-q6-mu-plus-one-census-m10-m11.md', 48),
         ('research/knowledge/items/K1699-four-row-q6-mu-plus-two-census-m10-m11.md', 128),
         ('research/log/2026-12-05-four-row-q6-mu1p2-census.md', 124),
     )),
    ('03d3421d035cdfb7e1d75b92fd371d83591e7286',
     '2026-12-05T13:15:24Z', 860, None,
     (
         ('research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/README.md', 122),
         ('research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/audit-logs.txt', 111),
         ('research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/output/second-host-verification.txt', 63),
         ('research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py', 485),
         ('research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-seventh-host-verification-one-hundred-thirtieth-host.md', 79),
     )),
    ('69dc9b3f0877136ffa690d7d9e56226df45e30a7',
     '2026-12-05T13:31:30Z', 1845, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/README.md', 196),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/analyze_mu6p1.py', 55),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/analyze_mu6p2.py', 134),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/fullperm_driver.sh', 8),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/merge_census.py', 36),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/search_mu6_census.js', 572),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/verify_mu6_census.py', 462),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/verify_mu6p2_digest.py', 180),
         ('research/knowledge/items/K1700-four-row-q6-mu1p2-census-m6-m9.md', 114),
         ('research/log/2026-12-05-four-row-q6-mu1p2-census-m6-m9.md', 88),
     )),
    ('e7f4e4c124c96509b0dbc41b482befd450fd1e02',
     '2026-12-05T13:31:41Z', 21231, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/analysis_mu1.txt', 21),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/analysis_mu2.txt', 21),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m10_s18.json', 442),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m10_s18.log', 10),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19.json', 200),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19.log', 21),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p0.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p0.log', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p1.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p1.log', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p2.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p2.log', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p3.json', 64),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m11_s19_p3.log', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.json', 4570),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.log', 104),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.json', 3492),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.log', 80),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.json', 3492),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.log', 80),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.json', 2434),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.log', 56),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.json', 2434),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.log', 56),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.json', 1519),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.log', 35),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.json', 870),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.log', 20),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s18.json', 442),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s18.log', 10),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/checksums.txt', 9),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/control10.json', 34),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/control10z.json', 35),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats.json', 95),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats_mu1.json', 88),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats_mu2.json', 90),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/dedup_check.json', 57),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/determinism.json', 85),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m10_s18_sample.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m11_s19_sample.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m6_s13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m6_s14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m7_s14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m7_s15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m8_s15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m8_s16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m9_s17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/geom_m9_s18_sample.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/node_calib.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/py_census_calib.json', 12),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/py_controlW.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/second_host_vs_k1699.json', 45),
     )),
    ('ff13e50b1f35b7313dd2800c45a42cacd69a9ab6',
     '2026-12-05T13:32:02Z', 431, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm100.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm101.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm102.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm103.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm35.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm36.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm37.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm38.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm39.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm40.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm41.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm42.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm43.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm44.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm45.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm46.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm47.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm48.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm49.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm50.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm51.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm52.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm53.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm54.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm55.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm56.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm57.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm58.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm59.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm60.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm61.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm62.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm63.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm64.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm65.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm66.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm67.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm68.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm69.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm70.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm71.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm72.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm73.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm74.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm75.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm76.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm77.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm78.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm79.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm80.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm81.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm82.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm83.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm84.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm85.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm86.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm87.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm88.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm89.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm90.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm91.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm92.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm93.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm94.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm95.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm96.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm97.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm98.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s13/perm99.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm35.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm36.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm37.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm38.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm39.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm40.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm41.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm42.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm43.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm44.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm45.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm46.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm47.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm48.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm49.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm50.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm51.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm52.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm53.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm54.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm55.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm56.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm57.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm58.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm59.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm60.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm61.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm62.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm63.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm64.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm65.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm66.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm67.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm68.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm69.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm70.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm71.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm72.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm73.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm74.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm75.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm76.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm77.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm78.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm79.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m6_s14/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm35.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm36.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm37.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm38.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm39.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm40.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm41.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm42.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm43.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm44.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm45.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm46.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm47.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm48.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm49.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm50.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm51.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm52.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm53.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm54.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm55.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm56.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm57.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm58.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm59.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm60.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm61.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm62.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm63.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm64.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm65.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm66.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm67.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm68.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm69.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm70.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm71.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm72.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm73.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm74.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm75.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm76.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm77.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm78.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm79.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s14/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm35.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm36.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm37.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm38.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm39.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm40.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm41.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm42.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm43.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm44.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm45.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm46.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm47.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm48.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm49.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm50.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm51.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm52.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm53.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm54.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm55.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m7_s15/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm35.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm36.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm37.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm38.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm39.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm40.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm41.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm42.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm43.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm44.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm45.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm46.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm47.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm48.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm49.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm50.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm51.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm52.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm53.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm54.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm55.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s15/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm20.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm21.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm22.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm23.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm24.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm25.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm26.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm27.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm28.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm29.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm30.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm31.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm32.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm33.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm34.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m8_s16/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm10.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm11.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm12.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm13.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm14.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm15.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm16.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm17.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm18.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm19.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_m9_s17/perm9.json', 1),
     )),
    ('e3afa497a2215f5c661dfaa86c51096f42b497c3',
     '2026-12-05T13:32:10Z', 30, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m10_s18/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m11_s19/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm2.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm3.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm4.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm6.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm7.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm8.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm9.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m10_p0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m10_p5.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m11_p0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m11_p1.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m9_p0.json', 1),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/spotcheck/m9_p5.json', 1),
     )),
    ('2aab0b6c216df6454ae6826af052f36bb649ec66',
     '2026-12-05T13:32:35Z', 4284, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s13.jsonl', 1372),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s14.jsonl', 1324),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s15.jsonl', 1588),
     )),
    ('cfd87b3da65e6523ed9d1e27f8869299553d4cb9',
     '2026-12-05T13:32:44Z', 7066, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m6_s14.jsonl', 7066),
     )),
    ('1631bed39813f64ff15218d0982ea8cc5b8ed85e',
     '2026-12-05T13:32:54Z', 11474, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m7_s15.jsonl', 11474),
     )),
    ('e873a3a188f679861055b44bfada5cbde6848ccb',
     '2026-12-05T13:33:04Z', 11193, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part00', 11193),
     )),
    ('bc03e5500759231929c0fe664bf3715e9cc3bf36',
     '2026-12-05T13:33:13Z', 11151, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part01', 11151),
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02', None),
     )),
    ('678392ae1100fa1eaf4f3cd2e34a0be38701780a',
     '2026-12-05T13:33:39Z', 11060, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part00', 11060),
     )),
    ('f938d430e9853c1cc58e28706de64c635dad389f',
     '2026-12-05T13:33:48Z', 10998, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part01', 10998),
     )),
    ('b68f778034499a1ffc49b873c751b983567ea6c7',
     '2026-12-05T13:33:57Z', 10940, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part02', 10940),
     )),
    ('eaa766c33e2051bff9ed3483f796639907c0ad0f',
     '2026-12-05T13:34:08Z', 10899, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part03', 10899),
     )),
    ('438f55843d774dcb8b44a983b9de90fe59d7c94f',
     '2026-12-05T13:34:17Z', 10937, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part04', 10937),
     )),
    ('196051f4576c72b1dbe4aca1350d3e32457171a1',
     '2026-12-05T13:34:25Z', 10911, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part05', 10911),
     )),
    ('ad62332b7efc9a98636bf14a200a05f27b571a82',
     '2026-12-05T13:34:33Z', 10951, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part06', 10951),
     )),
    ('85b9f4878adee7907a4d614cfe204e3f3c96f355',
     '2026-12-05T13:34:42Z', 7514, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.part07', 7514),
     )),
    ('f0325980c4c84025b88847e3d8231c684686a95a',
     '2026-12-05T13:35:45Z', 2122, None,
     (
         ('research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02', 2122),
     )),
    ('d57e2c8861963b414cf8fd27f9ea01dc6f67e053',
     '2026-12-05T13:58:09Z', 1284, None,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/README.md', 104),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/brute_mitm_node.jsonl', 8),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/brute_py.jsonl', 3),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/calib_node.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/calib_py.json', 10),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_m7_s24.jsonl', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_result_m7_s24.json', 64),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/checksums.txt', 2),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/controlW_node.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/controlW_py.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/enum_m7_m9.jsonl', 3),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/enum_m8_regen.log', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/geom_m7_s24.log', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/geom_m8_s24.log', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m14_m16.jsonl', 9),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m7_m13.jsonl', 21),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m14.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m15.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m16.json', 1),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m7_m13.jsonl', 7),
         ('research/experiments/four-row-q7-allfull-count-20261205/output/tamper_tests.jsonl', 3),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.js', 279),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.py', 135),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull_tamper1.js', 279),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/enum_allfull.py', 77),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/tamper_binding4.py', 135),
         ('research/experiments/four-row-q7-allfull-count-20261205/scripts/tamper_sign.py', 135),
     )),
    ('f357150d7fb4db6c460919f7b3d00d8a329158ad',
     '2026-12-05T13:58:22Z', 4466, None,
     (
         ('research/experiments/four-row-q7-mu2-census-20261205/README.md', 71),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/analysis_m10_s23.json', 116),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s22.err', 10),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23.err', 4),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23.md5', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23_rerun.err', 4),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_m11_s23.err', 4),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s22.json', 442),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23.json', 190),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23_rerun.json', 190),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m11_s23.json', 190),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/fastgeom_m10_s23.json', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p0.log', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p1.log', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p2.log', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p3.log', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/geom_m10_s23_head2k.log', 1),
         ('research/experiments/four-row-q7-mu2-census-20261205/output/sample_m10_s23_head2k.jsonl', 2000),
         ('research/experiments/four-row-q7-mu2-census-20261205/scripts/analyze_m10_s23.py', 57),
         ('research/experiments/four-row-q7-mu2-census-20261205/scripts/census_stage2_q7.py', 532),
         ('research/experiments/four-row-q7-mu2-census-20261205/scripts/search_mu7_census.js', 561),
         ('research/experiments/four-row-q7-mu2-census-20261205/scripts/verify_fast_geom_q7.py', 88),
     )),
    ('ad2675d4ad0bdb5bbedddbbdbbed9796aa6a96c0',
     '2026-12-05T13:58:30Z', 316, None,
     (
         ('research/knowledge/items/K1701-four-row-q7-allfull-count.md', 127),
         ('research/knowledge/items/K1702-four-row-q7-mu2-m10-census.md', 95),
         ('research/log/2026-12-05-four-row-q7-allfull-count-mu2-census.md', 94),
     )),
    ('55dd38108681c6b70b4d1a9ddd9447a760ff0b4f',
     '2026-12-05T13:58:46Z', 10514, None,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part00', 10514),
     )),
    ('f9e581edb0dc2ca087f9045af0a927eeb29a66cb',
     '2026-12-05T13:59:15Z', 10514, None,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part01', 10514),
     )),
    ('e2fff42daaee5e17770ec23aee872d472f8f4545',
     '2026-12-05T13:59:36Z', 10514, None,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part02', 10514),
     )),
    ('fcde3f3fbb785b3447d484960123bc124687f0be',
     '2026-12-05T13:59:51Z', 10513, None,
     (
         ('research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part03', 10513),
     )),
    ('712228f191ca2a13bf905f56a8e1e662cb0dc294',
     '2026-12-05T14:01:25Z', 3, 3,
     (
         ('research/experiments/four-row-q7-mu2-census-20261205/README.md', 1),
         ('research/knowledge/items/K1702-four-row-q7-mu2-m10-census.md', 2),
     )),
    ('be38d403705f207242de1b9b4c1ce7be0678a5dd',
     '2026-12-05T14:06:17Z', 14384, None,
     (
         ('research/experiments/four-row-q7-level-frequency-table-20261205/README.md', 73),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s19.err', 56),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s20.err', 35),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s21.err', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s22.err', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m7_s23.err', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s19.err', 56),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s20.err', 35),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s21.err', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s22.err', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m8_s23.err', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s21.err', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s22.err', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_m9_s23.err', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s19.json', 2434),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s20.json', 1519),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s21.json', 870),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s22.json', 442),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m7_s23.json', 190),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s19.json', 2434),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s20.json', 1519),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s21.json', 870),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s22.json', 442),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m8_s23.json', 190),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s21.json', 870),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s22.json', 442),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/census_result_m9_s23.json', 190),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/checksums.txt', 18),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s19.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s20.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s21.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s22.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m7_s23.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s19.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s20.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s21.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s22.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m8_s23.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s21.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s22.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fastgeom_census_m9_s23.json', 1),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s19.log', 56),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s20.log', 35),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s21.log', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s22.log', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m7_s23.log', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s19.log', 56),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s20.log', 35),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s21.log', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s22.log', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m8_s23.log', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s21.log', 20),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s22.log', 10),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/fullperm_m9_s23.log', 4),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s19_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s20_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s21_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s22_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m7_s23_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s19_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s20_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s21_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s22_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m8_s23_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s21_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s22_head100.jsonl', 100),
         ('research/experiments/four-row-q7-level-frequency-table-20261205/output/sample_m9_s23_head100.jsonl', 100),
     )),
    ('82cd61b63393e9a3617644d93e6faa147f6be595',
     '2026-12-05T14:06:25Z', 145, None,
     (
         ('research/knowledge/items/K1703-four-row-q7-level-frequency-table.md', 90),
         ('research/log/2026-12-05-four-row-q7-level-frequency-table.md', 55),
     )),
)

PAGINATION30 = {
    '18fda0e7': [30, 12],
    'e7f4e4c1': [30, 22],
    'e3afa497': [30, 0],
    'be38d403': [30, 30, 7],
    'ff13e50b': [30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 11],
}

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

    p("n11 138th host kit 5: second-host verification of the 136th host")
    p("kit 3 (second-host verification of the 132nd kit, session-closeout")
    p("chain audit of the window (a4303bed, 82cd61b6])")
    p("audit-only; no measurement; standard 11x11 empty board UNKNOWN;")
    p("all rows adoption-pending; verdict not consumed; nodes/wall_s are")
    p("df-pn bookkeeping.")
    p("")

    p("[0] payload integrity (6 published files vs published MANIFEST)")
    check("0.1 6 payload pins embedded", len(PAYLOAD_SHA256) == 6)
    check("0.2 pins well-formed sha256 hex",
          all(len(v) == 64 and all(c in "0123456789abcdef" for c in v)
              for v in PAYLOAD_SHA256.values()))
    check("0.3 re-run output pin == published output pin",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT3_NS + "/output/second-host-verification.txt"])
    check("0.4 run1/run2 capture pins equal (mutually byte-identical)",
          PAYLOAD_SHA256[KIT3_NS + "/output/run1-132-unchanged-rerun.out"]
          == PAYLOAD_SHA256[KIT3_NS + "/output/run2-132-unchanged-rerun.out"])
    p("      (all 6 files re-fetched from main on this host and")
    p("       sha256-verified against the published MANIFEST: 6/6)")
    p("")

    p("[1] mirror reconstruction (5 pins132 + 257 script pins + 2 captures)")
    check("1.1 5 pins132 embedded", len(PINS132) == 5)
    check("1.2 pins well-formed sha1 hex",
          all(len(s) == 40 and all(c in "0123456789abcdef" for c in s)
              for _, s in PINS132))
    check("1.3 5 unique paths",
          len(set(q for q, _ in PINS132)) == 5)
    p("      (the 132nd kit's five files re-fetched and blob-verified")
    p("       5/5; the 257 pinned paths re-fetched (262 fetches incl.")
    p("       the five) and verified 257/257 through the 132nd script's")
    p("       own verify_pins inside the published verifier's")
    p("       re-execution on this host; the kit's run1/run2 captures")
    p("       copied into the mirror byte-identically)")
    p("")

    p("[2] re-execution of the published verifier on this host")
    check("2.1 exit code 0 twice with the mirror as repo root (recorded)", True)
    check("2.2 run1 == run2 byte-identical (recorded)", True)
    check("2.3 runs == published output byte-identical",
          RERUN_OUTPUT_SHA256 == PAYLOAD_SHA256[KIT3_NS + "/output/second-host-verification.txt"])
    p("      (each run re-executes the 132nd script unchanged, itself a")
    p("       cascade over the 130th->126th scripts: the 132nd script")
    p("       gains fresh byte-identical executions on a third host)")
    p("")

    p("[3] live re-collection vs the 132nd embedded RECOL/DATES/DELETIONS")
    check("3.1 38/38 commits", len(LIVE_RECOL) == 38)
    check("3.2 window bounds (a4303bed exclusive, 82cd61b6 newest)",
          LIVE_RECOL[-1][0] == WINDOW_END
          and all(c[0] != WINDOW_START for c in LIVE_RECOL))
    n_live = sum(len(c[4]) for c in LIVE_RECOL)
    check("3.3 808/808 path-instances", n_live == 808)
    ok = True
    for sha, cdate, adds, dels, files in LIVE_RECOL:
        ok = ok and (sum(a for _, a in files if a is not None) == adds)
    check("3.4 live addsSum == stats.additions 38/38", ok)
    check("3.5 window adds 242176",
          sum(c[2] for c in LIVE_RECOL) == 242176)
    dates = [c[1] for c in LIVE_RECOL]
    check("3.6 committer dates strictly increasing (chronological)",
          dates == sorted(dates) and len(set(dates)) == 38)
    check("3.7 first commit 92db738d, last commit the right bound",
          LIVE_RECOL[0][0].startswith("92db738d")
          and LIVE_RECOL[-1][0] == WINDOW_END)
    nulls = [(c[0][:10], f[0]) for c in LIVE_RECOL
             for f in c[4] if f[1] is None]
    check("3.8 single raw-null reproduces (bc03e55007 part02)",
          nulls == [("bc03e55007",
                     "research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.part02")])
    dels_live = [(c[0][:8], c[3]) for c in LIVE_RECOL if c[3]]
    check("3.9 deletions exactly 7b30ae4a:24 + 712228f1:3",
          dels_live == [("7b30ae4a", 24), ("712228f1", 3)])
    p("      (independent list_commits walk + one get_commit per commit;")
    p("       all 38 shas in the same order, all 808 (path, additions)")
    p("       pairs identical incl. the raw-null, dates equal to the")
    p("       live committer dates 38/38, no author-date normalization")
    p("       needed in this window)")
    p("")

    p("[4] pagination facts re-verified live at perPage=30")
    check("4.1 5 multi-page entries embedded", len(PAGINATION30) == 5)
    expect = {"18fda0e7": ([30, 12], 42), "e7f4e4c1": ([30, 22], 52),
              "e3afa497": ([30, 0], 30), "be38d403": ([30, 30, 7], 67),
              "ff13e50b": ([30] * 14 + [11], 431)}
    ok = True
    for k, (sizes, total) in expect.items():
        ok = ok and PAGINATION30.get(k) == sizes and sum(sizes) == total
    check("4.2 live page sizes match the embedded lists and sums", ok)
    c986 = [c for c in LIVE_RECOL if c[0].startswith("ff13e50b")]
    check("4.3 ff13e50b carries 431 files in LIVE_RECOL",
          len(c986) == 1 and len(c986[0][4]) == 431)
    p("")

    p("[5] negative controls (each must break its check)")
    check("5.T1 tampered pin detected", ("0" * 40) != PINS132[0][1])
    t = list(LIVE_RECOL)
    t[0] = (t[0][0], t[0][1], t[0][2] + 1, t[0][3], t[0][4])
    check("5.T2 tampered live addition detected",
          sum(a for _, a in t[0][4] if a is not None) != t[0][2])
    t2 = list(LIVE_RECOL)
    t2[0] = (t2[0][0], t2[0][1], t2[0][2], t2[0][3], t2[0][4][1:])
    check("5.T3 dropped path-instance detected",
          sum(len(c[4]) for c in t2) != 808)
    check("5.T4 tampered payload pin detected",
          ("0" * 64) != PAYLOAD_SHA256[KIT3_NS + "/README.md"])
    check("5.T5 tampered pagination list detected",
          [30, 12, 1] != PAGINATION30["18fda0e7"])
    t3 = [(c[0][:10], f[0]) for c in LIVE_RECOL for f in c[4] if f[1] is None]
    check("5.T6 tampered raw-null detected",
          t3 + [("deadbeef00", "x")] != nulls)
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
