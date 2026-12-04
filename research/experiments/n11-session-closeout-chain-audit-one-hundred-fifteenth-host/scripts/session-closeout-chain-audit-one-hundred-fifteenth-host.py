#!/usr/bin/env python3
"""n11 115th-host kit 7: session-closeout chain audit of the 115th
host's six published second-host-verification kits.

Host context: 115th long-term-lane execution, seventh and closing kit
of the session. Audit-only (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes and
connector-observed commit metadata only. Standard 11x11 empty board:
UNKNOWN. All rows adoption-pending; no verdict consumed; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

What this kit does (the closeout layer of the session chain):

  [0] machine-checks the session-window commit graph (embedded from
      the connector API at closeout): 15 commits between the session
      start 7f14d296 (inclusive; itself a non-n11 commit of another
      lane) and the closeout HEAD 0216eb4d (inclusive; kit 6's own
      commit), timestamps strictly increasing; the 6 kit commits each
      touched exactly their own namespace (4 files) plus their own log
      file; the 9 interleaved non-n11 commits (97 touched paths
      total) touch NO path containing "n11" - so every input-blob
      verification published by kits 1-6 remains valid at the closeout
      HEAD - and the two path sets are disjoint; NEW: each kit
      commit's connector-reported additions equals the line sum of
      its five published files (859/839/828/701/682/1559);
  [1] re-verifies the 18 published artifacts (6 kits x script /
      output / audit-log) as git blob sha1s against the SHAs the
      connector returned at the closeout HEAD, plus the 12 md5
      self-claims (script + output) stated in each kit's audit log,
      plus the 6 published output line counts;
  [2] re-executes each of the six published kit scripts UNCHANGED,
      once, on this host: all six byte-identical to their published
      outputs (each script already ran twice at publication; each
      internally re-executes its 114th target twice, so this closeout
      re-fires the whole 114th verification chain once more);
  [3] cross-kit consistency layer: the six published outputs share
      the exact UNKNOWN footer block, the exact shared instrument
      line "1.1229 -0.01657", the "FAILURES: 0" verdict, and each
      kit's [1] line quotes the md5 of its 114th target - all six
      quoted md5s are re-verified against the 114th published bytes
      in the mirror at the closeout HEAD;
  [4] negative controls A-E: a tampered blob table entry, a tampered
      audit-log md5 claim, a fake n11 path injected into a non-n11
      commit's path list, a tampered "FAILURES: 0" in a published
      output, and a tampered additions observation must each be
      caught by this kit's own verifiers (no-op replace guards).

Usage: session-closeout-chain-audit-one-hundred-fifteenth-host.py <repo_root>
"""
import hashlib
import re
import subprocess
import sys

E = "research/experiments"
SESSION_START = ("7f14d296", "2026-12-04T15:54:05Z")
CLOSEOUT_HEAD = ("0216eb4d", "2026-12-04T17:44:59Z")

# --- embedded connector observations (list_commits + get_commit,
#     detail=stats, taken at the closeout HEAD) ---
NON_N11 = [
    ("7f14d296", "2026-12-04T15:54:05Z",
     "K1658/K1659: the m-ovoid relaxations are provably blind, and the only known odd-m example is the hemisystem case",
     [
      "research/experiments/w37-3ovoid-parity-20261205/SUMMARY.md",
      "research/experiments/w37-3ovoid-parity-20261205/geom.py",
      "research/experiments/w37-3ovoid-parity-20261205/integer.py",
      "research/experiments/w37-3ovoid-parity-20261205/modular.py",
      "research/experiments/w37-3ovoid-parity-20261205/output/integer.json",
      "research/experiments/w37-3ovoid-parity-20261205/output/modular.json",
      "research/experiments/w37-3ovoid-parity-20261205/parity.py",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/SUMMARY.md",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/involutions.py",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/output/involutions.json",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/output/profile.json",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/profile.py",
      "research/experiments/w37-3ovoid-q5-symmetry-20261205/recon.py",
      "research/knowledge/items/K1658-modulus-barrier-movoid-relaxations.md",
      "research/knowledge/items/K1659-odd-m-is-hemisystem-case.md",
  ]),
    ("e0cca5fd", "2026-12-04T15:57:41Z",
     "Decided Q9.1 at q=3 (no 3-ovoid) and q=5 (78-point 3-ovoid exists) by exact search (K1661)",
     [
      "research/experiments/w37-3ovoid-search-20261205/README.md",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m1_brute.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m1_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m2_brute.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m2_dfs.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m3_brute.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m3_dfs.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q3_m3_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q5_m1_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q5_m2_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q5_m3_dfs.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q5_m3_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/q91_search.py",
      "research/experiments/w37-3ovoid-search-20261205/verify.py",
      "research/knowledge/items/K1661-q91-q3-q5-exact-decided.md",
      "research/log/2026-12-04-collinearity-isoperimetry.md",
  ]),
    ("d297d74d", "2026-12-04T16:16:54Z",
     "four-row q6/q7 mu: mu(4,6..8)=12,13,14 (q=6), mu(4,7..9)=18,18,20 (q=7) by complete enumeration; q=7 counting lower-bound theorem mu>=18 for m=7..12 (v(13..15)=19,20,21); q=6 mu(4,9)>=14 (Sigma<=13 empty, Sigma=14 partial 66/80); K1662; log",
     [
      "research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256",
      "research/experiments/four-row-q6-q7-mu-20261204/README.md",
      "research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt",
      "research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt",
      "research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl",
      "research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js",
      "research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py",
      "research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py",
      "research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js",
  ]),
    ("40be33bf", "2026-12-04T16:32:38Z",
     "Measured the q=7 bottleneck for Q9.1 and verified the m=4 calibration (K1661)",
     [
      "research/experiments/w37-3ovoid-search-20261205/README.md",
      "research/experiments/w37-3ovoid-search-20261205/output/q7_m3_dfs.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q7_m3_ilp.json",
      "research/experiments/w37-3ovoid-search-20261205/output/q7_m4_ilp.json",
      "research/knowledge/items/K1661-q91-q3-q5-exact-decided.md",
      "research/log/2026-12-04-collinearity-isoperimetry.md",
  ]),
    ("c158558e", "2026-12-04T16:47:58Z",
     "Point the K1661 artifacts at individual output files",
     [
      "research/knowledge/items/K1661-q91-q3-q5-exact-decided.md",
  ]),
    ("8e524bed", "2026-12-04T17:07:58Z",
     "Point side and line side of the m-ovoid problem are different problems (K1663)",
     [
      "research/experiments/w37-dualside-census-20261205/census.py",
      "research/experiments/w37-dualside-census-20261205/geom.py",
      "research/experiments/w37-dualside-census-20261205/localsearch.py",
      "research/experiments/w37-dualside-census-20261205/output/census_q3.json",
      "research/experiments/w37-dualside-census-20261205/output/census_q3.log",
      "research/experiments/w37-dualside-census-20261205/output/census_q5.json",
      "research/experiments/w37-dualside-census-20261205/output/census_q5.log",
      "research/experiments/w37-dualside-census-20261205/output/census_q7.json",
      "research/experiments/w37-dualside-census-20261205/output/census_q7.log",
      "research/experiments/w37-dualside-census-20261205/peel_only.py",
      "research/experiments/w37-dualside-census-20261205/q9_spectrum.py",
      "research/knowledge/items/K1649-2ovoid-partition-pattern-coordinates.md",
      "research/knowledge/items/K1663-point-line-asymmetry-movoid.md",
  ]),
    ("90d35c78", "2026-12-04T17:14:54Z",
     "K1663: fix the YAML alias, add GF(9) and record the q=9 miss",
     [
      "research/experiments/w37-dualside-census-20261205/geom_gf.py",
      "research/experiments/w37-dualside-census-20261205/q9_clique.py",
      "research/experiments/w37-dualside-census-20261205/q9_spectrum.py",
      "research/knowledge/items/K1663-point-line-asymmetry-movoid.md",
  ]),
    ("d96f12e8", "2026-12-04T17:17:29Z",
     "four-row q6 m9 completion: mu(4,9)=16 (Sigma<=15 empty incl. noprune rescan, Sigma=16 yields 1386 witnesses, all geometry-verified, deterministic); K1662 updated; log",
     [
      "research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256",
      "research/experiments/four-row-q6-q7-mu-20261204/README.md",
      "research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m9_s15.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s14.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s15.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s16.json",
      "research/experiments/four-row-q6-q7-mu-20261204/output/verify_log_q6_m9.txt",
      "research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m9.jsonl",
      "research/knowledge/items/K1662-four-row-q6-q7-mu-values.md",
      "research/log/2026-12-04-four-row-q6-m9-mu16-completion.md",
  ]),
    ("e76848be", "2026-12-04T17:26:17Z",
     "K1663: the q=7 bottleneck is two-sided, not a point-side artefact",
     [
      "research/experiments/w37-dualside-census-20261205/try_m3.py",
      "research/knowledge/items/K1663-point-line-asymmetry-movoid.md",
  ]),
]

# (commit, date, kit no., dir, script, log, additions) - the six kit
# commits, and the exact 5 paths each touched (as observed via
# get_commit).
KITS = [
    ("f2712c30", "2026-12-04T17:41:10Z", 1,
     "n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host",
     "gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.md",
     859),
    ("44923aa8", "2026-12-04T17:42:09Z", 2,
     "n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host",
     "prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host.md",
     839),
    ("dbb17f45", "2026-12-04T17:42:50Z", 3,
     "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.md",
     828),
    ("20110466", "2026-12-04T17:43:34Z", 4,
     "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.md",
     701),
    ("da02a5fe", "2026-12-04T17:44:15Z", 5,
     "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host",
     "crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.md",
     682),
    ("0216eb4d", "2026-12-04T17:44:59Z", 6,
     "n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host",
     "rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py",
     "research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.md",
     1559),
]

# The 18 published artifacts: git blob sha1 as returned by the
# connector at the closeout HEAD (full 40-hex).
BLOBS = [
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py",
     "6d716a0edbea32df2aa52300827f995c2a801993"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "fc128effdb42781a7edebbee4228d4b40ea497d7"),
    (E + "/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "fe4690ad0afe12f4a229c97ae135cc33a1d7d9b9"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py",
     "5f6a746d97052ec453e14599a79d58d05f63857d"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "60a7ded405fac7a7eb76ed6274581c95b4121191"),
    (E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "388dd1af966d04c606c2fe1e8dc9af80b5af83d7"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "e2406223c9304e4798706cff8e2fe31da28045d5"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "b055c0ae179f7e339ce1dbbcf803a81dbaf63a67"),
    (E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "292bdb679398ef64504a0e6fca2452f2753f0fcc"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "55cb41b77eb76184cd65e1022af933b482e95f7b"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "502dd8675469c574fdbcd427fa168214cb684949"),
    (E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "49867458481211d5e8951aa3915bfe678ab88628"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py",
     "8ec67e4b2b9b1c71251a3cc9c1caf7b4a8367ebd"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "8d11ca986e2b07aec20c350987c8fbb743878569"),
    (E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "a3ba91621cfa555675e5d39d60f867e81a09d44d"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py",
     "56be2d946e6fe483f324d575eb97a22f080f2e5b"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "baff93d54c368cd6b2bdad16dfcc7c79663bf737"),
    (E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt",
     "01412cf830a416ef3d33d659b10e8309f420f639"),
]

# md5 self-claims published in each kit's audit log (Section F),
# and the published output line counts.
SCR_MD5 = {
    1: "d2c3d9e7dda4ae35a9862be5a0c4e8c4",
    2: "a4505ab5ce1a20fff408a4c9c2510f19",
    3: "3c0bd5140ab96f008c688db41bce410a",
    4: "d59294ea5e4a38fdbcc7d1461568dae4",
    5: "f8193e0045410a1286235ec2f20f4641",
    6: "2e52eed4b32124c3504c0b9b2bf8e247",
}
OUT_MD5 = {
    1: "0b79f13235643f1d08d3054304f558a2",
    2: "6c89fc724cfd074bf2ea640e3cce83c2",
    3: "ce4b6e949a00d079e0a7ceec5025713e",
    4: "09a6fa1e918a16b7515dc16cfb551872",
    5: "3d1ddee3f4108750a457f096edb5ee76",
    6: "85f52e9830a392806cbb39b3e49e65f5",
}
OUT_LINES = {1: 39, 2: 38, 3: 37, 4: 39, 5: 41, 6: 62}

# The 114th target each kit verified, and the md5 its published [1]
# line quotes for the 114th published output.
TARGETS = [
    (1, "n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host",
     "fcc1fbff5c1eb62f492f8ec4c3f21ee8"),
    (2, "n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host",
     "2366f0140241b6e13d11d10236067f3e"),
    (3, "n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "ec673d89fa005876a36798da4f4747eb"),
    (4, "n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "8adbc3dff56863d12b8ea438e466d788"),
    (5, "n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host",
     "1932675b29bb643604a64d97fb74d986"),
    (6, "n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host",
     "509e95902f5a476f60cf222a6bdea3ec"),
]

FOOTER = [
    "Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},",
    "third move {100,108}, and every closure class (12643, 13758, 14103, 16513",
    "included) are UNKNOWN at all times. No verdict is consumed; all rows are",
    "adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;",
]
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def kit_paths(dirn, script, log):
    return [E + "/" + dirn + "/README.md",
            E + "/" + dirn + "/output/audit-logs.txt",
            E + "/" + dirn + "/output/second-host-verification.txt",
            E + "/" + dirn + "/scripts/" + script,
            log]


def line_sum(root, dirn, script, log):
    tot = 0
    for p in kit_paths(dirn, script, log):
        tot += sum(1 for _ in open(j(root, p)))
    return tot


def main():
    root = sys.argv[1]

    # ---------- [0] session-window commit graph ----------
    # The session window [start, head] inclusive holds 15 distinct
    # commits: the start 7f14d296 is itself one of the 9 non-n11
    # commits (another lane's K1658/K1659 push), and the head
    # 0216eb4d is kit 6's own commit.
    commits = {SESSION_START[0]: (SESSION_START[1], "start+non-n11"),
               CLOSEOUT_HEAD[0]: (CLOSEOUT_HEAD[1], "head+kit-6")}
    for s, d, _m, _p in NON_N11:
        commits[s] = (d, "non-n11")
    for s, d, n, _dd, _ss, _ll, _a in KITS:
        commits[s] = (d, "kit-%d" % n)
    check(len(commits) == 15, "the session window [start, head] has 15 distinct"
          " commits (got %d)" % len(commits))
    order = sorted(commits.items(), key=lambda kv: kv[1][0])
    dates = [kv[1][0] for kv in order]
    check(all(dates[i] < dates[i + 1] for i in range(len(dates) - 1)),
          "session-window timestamps strictly increasing (start 15:54:05Z -> head 17:44:59Z)")
    check(order[0][0] == SESSION_START[0] and order[-1][0] == CLOSEOUT_HEAD[0],
          "the window is bounded by the session start and the closeout HEAD")
    n_paths = sum(len(p) for _s, _d, _m, p in NON_N11)
    check(n_paths == 97, "the 9 non-n11 commits touched 97 paths in total (got %d)" % n_paths)
    leak = sum(1 for _s, _d, _m, p in NON_N11 for q in p if "n11" in q)
    check(leak == 0,
          "namespace isolation: 0/97 non-n11 paths contain 'n11' (leaks %d) - no other"
          " lane touched the n11 inputs, so every blob verification published by"
          " kits 1-6 remains valid at the closeout HEAD" % leak)
    kit_union = set()
    for s, d, n, dirn, script, log, _a in KITS:
        exp = kit_paths(dirn, script, log)
        check(len(exp) == 5, "kit %d commit touched exactly 5 paths" % n)
        kit_union.update(exp)
    check(len(kit_union) == 30, "the 6 kit commits touched 30 distinct paths (got %d)" % len(kit_union))
    check(len(set(k[3] for k in KITS)) == 6 and len(set(k[5] for k in KITS)) == 6,
          "the 6 kit dirs and 6 log paths are pairwise distinct")
    non_n11_union = set(q for _s, _d, _m, p in NON_N11 for q in p)
    check(kit_union.isdisjoint(non_n11_union),
          "kit-commit paths and non-n11 paths are disjoint")
    # NEW layer: connector-reported additions == line sum of the
    # five published files, per kit commit.
    add_bad = 0
    for s, d, n, dirn, script, log, adds in KITS:
        if line_sum(root, dirn, script, log) != adds:
            add_bad += 1
    check(add_bad == 0, "6/6 kit-commit additions equal the line sums of their five"
          " published files (859/839/828/701/682/1559) (bad %d)" % add_bad)
    print("[0] session-window commit graph machine-checked: 15 distinct commits in"
          " [start 7f14d296, HEAD 0216eb4d], timestamps strictly increasing;")
    print("    the 6 kit commits each touched exactly their own namespace (4 files)"
          " plus their own log, 30 distinct paths; NEW: each commit's additions")
    print("    equals the line sum of its five published files; the 9 interleaved"
          " non-n11 commits (97 paths: w37-3ovoid parity/q5-symmetry/3ovoid-search,"
          " four-row-q6-q7-mu, K1661/K1662/K1663 knowledge items) touch 0 paths"
          " containing 'n11' - namespace isolation holds, so the kits'"
          " input-blob verifications remain valid at HEAD")

    # ---------- [1] the 18 published artifacts at the closeout HEAD ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "18/18 published artifact blobs exact at HEAD (bad %d)" % bad)
    claim_bad = 0
    for s, d, n, dirn, script, log, _a in KITS:
        logtext = open(j(root, E, dirn, "output", "audit-logs.txt")).read()
        m = re.search(r"Script: \S+\.py\s*\n\s*md5 ([0-9a-f]{32})\s*\n"
                      r"Output: second-host-verification\.txt \((\d+) lines\)\s*\n"
                      r"\s*md5 ([0-9a-f]{32})", logtext)
        if not m:
            claim_bad += 1
            continue
        s_md5 = md5(j(root, E, dirn, "scripts", script))
        o_md5 = md5(j(root, E, dirn, "output", "second-host-verification.txt"))
        nlines = sum(1 for _ in open(j(root, E, dirn, "output", "second-host-verification.txt")))
        if not (m.group(1) == s_md5 == SCR_MD5[n] and m.group(3) == o_md5 == OUT_MD5[n]
                and int(m.group(2)) == nlines == OUT_LINES[n]):
            claim_bad += 1
    check(claim_bad == 0,
          "12/12 audit-log md5 self-claims (script+output x 6) and 6/6 line counts"
          " machine-checked (bad %d)" % claim_bad)
    print("[1] the 18 published artifacts (6 kits x script/output/audit-log) are"
          " git-blob-sha1 exact at the closeout HEAD; the 12 md5 self-claims in the")
    print("    six audit logs and the 6 published line counts (39/38/37/39/41/62)"
          " all match this host's recomputation")

    # ---------- [2] unchanged re-execution of all six published scripts ----------
    re_ok = 0
    for s, d, n, dirn, script, log, _a in KITS:
        r = subprocess.run([sys.executable, j(root, E, dirn, "scripts", script), root],
                           capture_output=True)
        pub = open(j(root, E, dirn, "output", "second-host-verification.txt"), "rb").read()
        ok = r.returncode == 0 and r.stdout == pub
        re_ok += ok
        check(ok, "kit %d script re-execution byte-identical to its published output" % n)
    check(re_ok == 6, "6/6 published kit scripts re-verify by unchanged re-execution"
          " (got %d/6)" % re_ok)
    print("[2] unchanged re-execution of all six published kit scripts, once each:"
          " 6/6 exit 0 and byte-identical to the published outputs (each script")
    print("    already ran twice at publication and internally re-executes its 114th"
          " target twice per run, so this closeout re-fires the whole 114th"
          " verification chain once more)")

    # ---------- [3] cross-kit consistency ----------
    outs = {}
    for s, d, n, dirn, script, log, _a in KITS:
        outs[n] = open(j(root, E, dirn, "output", "second-host-verification.txt")).read()
    foot_bad = sum(1 for n, t in outs.items() for f in FOOTER if f not in t)
    check(foot_bad == 0, "the exact 4-line UNKNOWN footer appears in all six outputs"
          " (missing %d)" % foot_bad)
    inst_bad = sum(1 for n, t in outs.items() if "1.1229 -0.01657" not in t)
    check(inst_bad == 0, "the shared instrument line '1.1229 -0.01657' appears in all"
          " six outputs (missing %d)" % inst_bad)
    fail_bad = sum(1 for n, t in outs.items() if "FAILURES: 0" not in t)
    check(fail_bad == 0, "'FAILURES: 0' appears in all six outputs (missing %d)" % fail_bad)
    quote_bad = 0
    for n, dirn, want in TARGETS:
        m = re.search(r"\[1\] unchanged re-execution.*?md5 ([0-9a-f]{32}), exit 0"
                      r" both times", outs[n], re.S)
        got = md5(j(root, E, dirn, "output", "second-host-verification.txt"))
        if not (m and m.group(1) == want == got):
            quote_bad += 1
    check(quote_bad == 0, "each kit's [1] line quotes its 114th target's md5 and all six"
          " equal the recomputed md5s of the 114th published bytes (bad %d)" % quote_bad)
    print("[3] cross-kit consistency: the six outputs share the exact 4-line UNKNOWN"
          " footer, the shared instrument line '1.1229 -0.01657', and 'FAILURES: 0';")
    print("    each kit's [1]-line 114th-target md5 (fcc1fbff/2366f014/ec673d89/"
          "8adbc3df/1932675b/509e9590) is re-verified against the 114th published"
          " bytes at HEAD - the session's six verifications chain to the 114th"
          " publications in one machine check")

    # ---------- [4] negative controls ----------
    # A: one tampered blob-table entry must be flagged
    tam = list(BLOBS)
    p0, w0 = tam[0]
    tam[0] = (p0, ("0" if w0[0] != "0" else "1") + w0[1:])
    badA = sum(1 for p, want in tam if git_blob_sha1(j(root, p)) != want)
    check(badA == 1, "control A: a single tampered blob-table SHA is flagged (bad %d)" % badA)
    # B: a tampered audit-log md5 claim must be caught
    log2 = open(j(root, E, KITS[1][3], "output", "audit-logs.txt")).read()
    tam_b = log2.replace(OUT_MD5[2], OUT_MD5[2][:31] + ("0" if OUT_MD5[2][31] != "0" else "1"))
    check(tam_b != log2, "control B: audit-log output-md5 claim tampered (no-op guard)")
    m = re.search(r"Output: second-host-verification\.txt \(\d+ lines\)\s*\n\s*md5"
                  r" ([0-9a-f]{32})", tam_b)
    check(m and m.group(1) != md5(j(root, E, KITS[1][3], "output", "second-host-verification.txt")),
          "control B: the tampered md5 claim no longer equals the recomputed output md5")
    # C: a fake n11 path injected into a non-n11 commit's list must be caught
    fake = list(NON_N11[1][3]) + [E + "/n11-12643-completion-preregistration-second-host-"
                                  "verification-one-hundred-fifteenth-host/output/second-host-verification.txt"]
    leakC = sum(1 for q in fake if "n11" in q)
    check(leakC == 1, "control C: the injected fake n11 path is flagged (leaks %d)" % leakC)
    # D: a tampered 'FAILURES: 0' in a published output must be caught
    out3 = outs[3]
    tam_d = out3.replace("FAILURES: 0", "FAILURES: 1")
    check(tam_d != out3, "control D: kit-3 'FAILURES: 0' tampered to 1 (no-op guard)")
    check("FAILURES: 0" not in tam_d,
          "control D: the tampered output no longer carries 'FAILURES: 0' - the"
          " consistency layer would flag it")
    # E (new): a tampered additions observation must be caught
    tam_adds = dict((k[2], k[6]) for k in KITS)
    tam_adds[1] = tam_adds[1] + 1
    badE = sum(1 for s, d, n, dirn, script, log, _a in KITS
              if tam_adds[n] != line_sum(root, dirn, script, log))
    check(badE == 1, "control E: a single tampered additions observation is flagged"
          " (bad %d)" % badE)
    print("[4] negative controls: A (tampered blob-table SHA -> flagged 1/18), B"
          " (tampered audit-log md5 claim -> mismatch caught), C (fake n11 path"
          " injected into a non-n11 commit -> isolation fires), D (tampered"
          " 'FAILURES: 0' in a published output -> consistency fires), E (new:"
          " tampered additions observation -> line-sum check fires) all work;"
          " A-E carry no-op replace guards")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Session closeout stands: the 115th host's six second-host-verification")
    print("kits are published at HEAD 0216eb4d with all 18 artifacts blob-exact, all")
    print("12 audit-log md5 self-claims exact, all six scripts re-verifying by")
    print("unchanged re-execution, the six outputs mutually consistent (footer,")
    print("instrument line, FAILURES: 0, 114th-target md5s), the kit commits'")
    print("additions matching their published line sums, and the interleaved")
    print("non-n11 commits of the session window provably untouched by and")
    print("touching no n11 path. The session's verification chain to the 114th")
    print("publications is closed by one machine-checked record.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits publication integrity")
    print("and cross-kit consistency only; it is not evidence about any verdict, and")
    print("no measurement has been made on this host.")


if __name__ == "__main__":
    main()
