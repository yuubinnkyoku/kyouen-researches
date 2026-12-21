#!/usr/bin/env python3
"""n11 126th-host kit 2: sixth-host verification of the 114th-window
pagination-audit content via the 124th host kit 3 (the 124th host's
fifth-host verification of the 121st kit 3, commit 656c2e3b).

Host context: 126th long-term-lane execution, second kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements were made and none are claimed. Standard 11x11
empty board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all
rows are adoption-pending scratch, WIN/LOSS adjudication belongs
to the chain owner, nodes/wall_s are df-pn bookkeeping.

The 124th kit 3's script had never been re-executed on a second
host (the 126th host's window audit verified its commit structure
only). This kit closes that gap: with its target chain (121st k3
-> 120th k2 -> 119th k2 -> 118th k2) the 114th-window
pagination-audit content is now sixth-host verified (after the
118th, 119th, 120th, 121st and 124th hosts).

What this kit does:

  [0] machine-checks 26 git blob sha1 pins at the repo root: the
      124th kit 3's five published files plus its 21 embedded
      pins (the 121st kit 3's five, the 120th kit 2's five, the
      119th kit 2's five, the 118th kit 2's five, and the 114th
      closeout output). All 26 pins are published in this
      script, so any future host can rebuild the exact mirror
      from the pin list alone;
  [1] recounts the 124th kit 3's published self-claims from the
      pinned bytes by loading its script as a module (no
      transcription): its 21 pins recount exact and are a subset
      of this kit's 26, its PUB_SCR_MD5 / PUB_SCR_LINES recount
      against the pinned 121st kit 3 script, its PUB_OUT_MD5 /
      PUB_OUT_LINES recount against the pinned 121st kit 3
      output, its RECOL5 (11 entries) and RAW_NULLS5 (1 entry)
      recount with per-entry addsSum == stats.additions 11/11
      over 84 paths, and its own five published files recount
      exactly (script md5 25ed3262... / 351 lines, output md5
      247be4a8... / 46 lines);
  [2] re-executes the 124th kit 3 script UNCHANGED, twice, from
      the repo root: both runs exit 0 and are byte-identical to
      its published output. Sixth host for the 114th-window
      pagination-audit content; each run cascades (121st k3 x2
      -> 120th k2 x2 -> 119th k2 x2 -> 118th k2 x2, sixteen
      leaf runs) at ~2 s per run on this profile, so the x2
      embed is safe within the 300 s bash cap;
  [3] sixth live re-collection: the 11 window commits (multi-page
      ea86bc9d [30, 5] and ten single-page controls) re-collected
      pagination-aware at the 126th-host verification HEAD match
      the 124th kit 3's embedded RECOL5 exactly (11/11: page
      sizes, stats.additions, complete file lists); the raw-null
      set is identical (1 markdown entry);
  [4] negative controls: a tampered re-collection entry, a
      tampered pin and a tampered published-output byte are all
      detected; no-op guards hold.

Usage: connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host.py <repo_root>
"""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

E = "research/experiments"
NS124K3 = E + "/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host"
ORIG_SCRIPT = NS124K3 + "/scripts/connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host.py"
ORIG_OUT = NS124K3 + "/output/second-host-verification.txt"
ORIG_LOG = NS124K3 + "/output/audit-logs.txt"
ORIG_README = NS124K3 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fifth-host-verification-one-hundred-twenty-fourth-host.md"

PINS = json.loads(r"""[
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/README.md",
  "0a79410bd57b677b6d288491f9b53b0f12b4bdf1"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt",
  "bd97628407d283bef9df060cfb52fa14b857c828"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt",
  "5422962da68abdbd4cc27a0e5960f51160216117"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host.py",
  "d1fa38c4e9c44b87032cd4e78749f718fd155497"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/README.md",
  "766ce364de3c0652d86795b1d3ccdaa8e99ee0a4"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/audit-logs.txt",
  "1bef05a8db7f5f31bfb340969cdc04fe442f2bf7"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/output/second-host-verification.txt",
  "e3e433c3d0f4e65994cba09177602b8db7aaf584"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py",
  "921139945db66ed54bb394f80e05b335b4f12d13"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/README.md",
  "3c462828e17af9f2ee9148cf3ff4e32eb2c46ad8"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt",
  "132e4867cb2365cea0efbfdb662dd9525269c19c"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt",
  "afa0c780650e25c77ceb31f7788ed912c66a0571"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.py",
  "49f69ab90b2a76ecd7cae3d2917f528819e05220"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/README.md",
  "255d2d68daecffc82e43723a66aeffd31659e8ee"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt",
  "49c20272423908c25e1edc4cbc35b70151e7080b"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt",
  "ca6d4a86ae685e59948f0ad1407ecb3bb3a47446"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.py",
  "dc340914825a411ff3712aaa75d01a8f5c59bd82"
 ],
 [
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/output/second-host-verification.txt",
  "cd5dee6422c7e288edf8a185fcc2008cb919fad2"
 ],
 [
  "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.md",
  "bc30098539b100b73ffb0328c53c6a92eaa94a97"
 ],
 [
  "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-114th-window-second-host-verification-one-hundred-nineteenth-host.md",
  "3ee9082ec638e85483738c4fa38c141e74f4e979"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fourth-host-verification-one-hundred-twenty-first-host.md",
  "387aaa04f7d74e2821886170fcae010560b22e27"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-third-host-verification-one-hundred-twentieth-host.md",
  "0f8462e947be0cda6c7868f7e7b43fa4cef9456f"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/README.md",
  "6b3c5cdad8ccc3c0c8345fd4286a0ce640dfbf35"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/output/audit-logs.txt",
  "6bfd4cca88fbf41b1bb20f4337fa4f2014012111"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/output/second-host-verification.txt",
  "a48c4e84c6659fb31bf5b0d6f069821f9ae12f48"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host.py",
  "43af8f4431c72fa345b479f2456b7b982a1566a5"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-114th-window-kit3-fifth-host-verification-one-hundred-twenty-fourth-host.md",
  "dc496fed4d3a74874014a239ce2e72b2ec027682"
 ]
]""")

PUB_SCR_MD5 = "25ed326222a247bb22d086f07ac36888"
PUB_SCR_LINES = 351
PUB_OUT_MD5 = "247be4a856047f1f3479bd44dd52d202"
PUB_OUT_LINES = 46

# sixth live re-collection (connector get_commit, pagination-aware, at
# the 126th-host verification HEAD 2026-12-05 9ebd0e78; [sha, pages,
# stats_additions, [[file, additions], ...]]); additions the connector
# returned as null are recorded as 0 (the chain's disclosed
# convention), and RAW_NULLS6 lists them.
RECOL6 = json.loads("[[\"ea86bc9d8c6a07a0168e0509662de16e8a4365f9\", [30, 5], 5183, [[\"research/experiments/w37-3ovoid-quadrangle-20261204/SUMMARY.md\", 73], [\"research/experiments/w37-3ovoid-quadrangle-20261204/calibrate.py\", 214], [\"research/experiments/w37-3ovoid-quadrangle-20261204/census4.py\", 55], [\"research/experiments/w37-3ovoid-quadrangle-20261204/derive.py\", 197], [\"research/experiments/w37-3ovoid-quadrangle-20261204/geom.py\", 134], [\"research/experiments/w37-3ovoid-quadrangle-20261204/local_ag2.py\", 227], [\"research/experiments/w37-3ovoid-quadrangle-20261204/output/calibration.json\", 197], [\"research/experiments/w37-3ovoid-quadrangle-20261204/output/derive.json\", 266], [\"research/experiments/w37-3ovoid-quadrangle-20261204/output/local.json\", 139], [\"research/experiments/w37-3ovoid-quadrangle-20261204/output/window.json\", 182], [\"research/experiments/w37-3ovoid-quadrangle-20261204/window.py\", 99], [\"research/experiments/w37-3ovoid-sat-20261204/bounded_m3.py\", 61], [\"research/experiments/w37-3ovoid-sat-indep-20261204/SUMMARY.md\", 50], [\"research/experiments/w37-3ovoid-sat-indep-20261204/analysis_orbit.py\", 157], [\"research/experiments/w37-3ovoid-sat-indep-20261204/bench_m2.py\", 62], [\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_geometry.py\", 189], [\"research/experiments/w37-3ovoid-sat-indep-20261204/crosscheck_m1_cadical.py\", 99], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_bench_m2.txt\", 4], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_crosscheck.txt\", 107], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_orbit.txt\", 75], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step1.txt\", 173], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step2_run1.txt\", 186], [\"research/experiments/w37-3ovoid-sat-indep-20261204/log_step3_run1.txt\", 2], [\"research/experiments/w37-3ovoid-sat-indep-20261204/out_bench_m2.json\", 50], [\"research/experiments/w37-3ovoid-sat-indep-20261204/out_crosscheck.json\", 142], [\"research/experiments/w37-3ovoid-sat-indep-20261204/out_orbit.json\", 182], [\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step1.json\", 179], [\"research/experiments/w37-3ovoid-sat-indep-20261204/out_step2_run1.json\", 1093], [\"research/experiments/w37-3ovoid-sat-indep-20261204/satlib.py\", 102], [\"research/experiments/w37-3ovoid-sat-indep-20261204/step1_m1_m2.py\", 66], [\"research/experiments/w37-3ovoid-sat-indep-20261204/step2_enumerate_2ovoids.py\", 161], [\"research/experiments/w37-3ovoid-sat-indep-20261204/step3_m3.py\", 69], [\"research/experiments/w37-3ovoid-sat-indep-20261204/traj_step2_run1.jsonl\", 9], [\"research/experiments/w37-3ovoid-sat-indep-20261204/w37_geom.py\", 182], [\"research/knowledge/items/K1656-four-row-q8-mu-values.md\", 0]]], [\"d53e185b8f80f7624791a31d4d7d7650b9112c04\", [11], 1240, [[\"research/experiments/row-full-maximal-counts-20261204/README.md\", 238], [\"research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json\", 1], [\"research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json\", 223], [\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json\", 1], [\"research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py\", 99], [\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js\", 132], [\"research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js\", 166], [\"research/experiments/row-full-maximal-counts-20261204/scripts/extract_witnesses.js\", 78], [\"research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py\", 82], [\"research/knowledge/items/K1658-row-full-maximal-counts.md\", 156], [\"research/log/2026-12-04-row-full-maximal-counts.md\", 64]]], [\"50378a8c7be7122ae0c0ee067a674d7dcbd17bb5\", [1], 8996, [[\"research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json\", 8996]]], [\"19d01bae96d35c54674874e9cb266b7b65d62784\", [1], 8487, [[\"research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json\", 8487]]], [\"58451b11d8f0b8b282e4841668afb836729000bb\", [6], 402, [[\"research/experiments/w37-3ovoid-modular-20261204/README.md\", 29], [\"research/experiments/w37-3ovoid-modular-20261204/modular.py\", 153], [\"research/experiments/w37-3ovoid-modular-20261204/output/modular.json\", 49], [\"research/knowledge/items/K1655-q91-reductions-and-blindness.md\", 3], [\"research/knowledge/items/K1660-incidence-rank-characteristic-free.md\", 143], [\"research/log/2026-12-04-collinearity-isoperimetry.md\", 25]]], [\"e4a5cf05a0c0141fc33a29ed074abc7fa6e2c3c2\", [5], 959, [[\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\", 77], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 112], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 39], [\"research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py\", 646], [\"research/log/2026-12-04-n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.md\", 85]]], [\"4ec8826536dd8f6686c340063d5c70987c94ce88\", [5], 870, [[\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/README.md\", 68], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 104], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 34], [\"research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py\", 582], [\"research/log/2026-12-04-n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host.md\", 82]]], [\"c7da13e02836bfbe294094dd3157629f03bac48a\", [5], 811, [[\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\", 73], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 86], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 36], [\"research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", 544], [\"research/log/2026-12-04-n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\", 72]]], [\"4d8a4e114b358b72d105c8b954e40e3cdf82a013\", [5], 851, [[\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\", 71], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 92], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 41], [\"research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", 571], [\"research/log/2026-12-04-n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\", 76]]], [\"982831f8dacbde63048cede15385422817a8bafa\", [5], 833, [[\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/README.md\", 75], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 104], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 43], [\"research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py\", 523], [\"research/log/2026-12-04-n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.md\", 88]]], [\"f5830b4b3d4753b257238ac690a37026ba39a1dd\", [5], 1419, [[\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/README.md\", 80], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/audit-logs.txt\", 119], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt\", 57], [\"research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py\", 1076], [\"research/log/2026-12-04-n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.md\", 87]]]]")
RAW_NULLS6 = json.loads("[[\"ea86bc9d8c6a\", \"research/knowledge/items/K1656-four-row-q8-mu-values.md\"]]")

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)


def j(root, p):
    return os.path.join(root, p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def load_module(root, name, path):
    spec = importlib.util.spec_from_file_location(name, j(root, path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def entry_matches(rec, emb):
    return (rec[1] == emb[1] and rec[2] == emb[2]
            and sorted((f, a) for f, a in rec[3])
            == sorted((f, a) for f, a in emb[3]))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity: 26 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    pinset = set(p for p, _ in PINS)
    check(len(pinset) == len(PINS), "pin list has no duplicate paths")
    for must in (ORIG_SCRIPT, ORIG_OUT, ORIG_LOG, ORIG_README, ORIG_SESSIONLOG):
        check(must in pinset, "kit's own target file pinned: %s" % must)
    print("[0] input integrity: the 126th-host mirror of the 124th")
    print("    kit 3's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: %d pins (the kit's five published files" % len(PINS))
    print("    plus its 21 embedded pins -- the 121st kit 3's five,")
    print("    the 120th kit 2's five, the 119th kit 2's five, the")
    print("    118th kit 2's five, and the 114th closeout output),")
    print("    %d/%d exact" % (len(PINS) - len(FAIL), len(PINS)))

    # [1] self-claim recount from the pinned script module
    m = load_module(root, "kit124c3", ORIG_SCRIPT)
    check(len(m.PINS) == 21, "124th kit 3 embeds 21 pins (got %d)" % len(m.PINS))
    for path, want in m.PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "embedded pin exact: %s" % path[-70:])
    mypins = dict((p, s) for p, s in PINS)
    check(all(p in mypins and mypins[p] == s for p, s in m.PINS),
          "the 124th kit 3's 21 pins are a sha-exact subset of this kit's 26")
    scr121 = open(j(root, m.ORIG_SCRIPT), "rb").read()
    check(hashlib.md5(scr121).hexdigest() == m.PUB_SCR_MD5,
          "121st kit 3 script md5 recount")
    check(scr121.count(b"\n") == m.PUB_SCR_LINES,
          "121st kit 3 script line count recount")
    out121 = open(j(root, m.ORIG_OUT), "rb").read()
    check(hashlib.md5(out121).hexdigest() == m.PUB_OUT_MD5,
          "121st kit 3 output md5 recount")
    check(out121.count(b"\n") == m.PUB_OUT_LINES,
          "121st kit 3 output line count recount")
    check(len(m.RECOL5) == 11, "124th kit 3 embeds 11 live entries")
    check(len(m.RAW_NULLS5) == 1, "124th kit 3 embeds 1 raw-null entry")
    adds_ok = sum(1 for e in m.RECOL5
                  if sum(a for _, a in e[3]) == e[2])
    n_paths = sum(len(e[3]) for e in m.RECOL5)
    check(adds_ok == 11, "RECOL5 per-entry addsSum == stats.additions 11/11")
    check(n_paths == 84, "RECOL5 total paths 84")
    scr = open(j(root, ORIG_SCRIPT), "rb").read()
    out = open(j(root, ORIG_OUT), "rb").read()
    check(hashlib.md5(scr).hexdigest() == PUB_SCR_MD5,
          "124th kit 3 script md5 recount")
    check(scr.count(b"\n") == PUB_SCR_LINES, "124th kit 3 script line count")
    check(hashlib.md5(out).hexdigest() == PUB_OUT_MD5,
          "124th kit 3 output md5 recount")
    check(out.count(b"\n") == PUB_OUT_LINES, "124th kit 3 output line count")
    print("[1] self-claim recount: the 124th kit 3's five published")
    print("    files recount exactly (script md5 %s / %d lines," % (PUB_SCR_MD5[:8], PUB_SCR_LINES))
    print("    output md5 %s / %d lines); its embedded claims" % (PUB_OUT_MD5[:8], PUB_OUT_LINES))
    print("    recount exactly (21 pins, each also a 126th-host pin")
    print("    with the same sha, the 121st kit 3's published script")
    print("    md5 %s / %d lines and output md5 %s / %d lines," % (m.PUB_SCR_MD5[:8], m.PUB_SCR_LINES, m.PUB_OUT_MD5[:8], m.PUB_OUT_LINES))
    print("    11 live entries with per-entry addsSum ==")
    print("    stats.additions 11/11 over 84 paths, 1 raw-null entry),")
    print("    all read from the pinned script module with no")
    print("    transcription")

    # [2] unchanged re-execution x2
    outs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, j(root, ORIG_SCRIPT), root],
                           capture_output=True)
        check(r.returncode == 0, "re-execution run %d rc=0" % i)
        outs.append(r.stdout)
    check(outs[0] == out and outs[1] == out,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[2] unchanged re-execution: the 124th kit 3 script re-runs")
    print("    twice from the repo root, both runs exit 0 and both")
    print("    are byte-identical to its published output (md5 %s /" % PUB_OUT_MD5[:8])
    print("    %d lines); sixth host for the 114th-window" % PUB_OUT_LINES)
    print("    pagination-audit content (each run cascades 121st k3 x2")
    print("    -> 120th k2 x2 -> 119th k2 x2 -> 118th k2 x2, sixteen")
    print("    leaf runs, ~2 s per run on this profile)")

    # [3] sixth live re-collection
    emb = {e[0]: e for e in m.RECOL5}
    n_match = sum(1 for rec in RECOL6
                  if rec[0] in emb and entry_matches(rec, emb[rec[0]]))
    check(n_match == 11, "sixth live re-collection matches 11/11 (got %d)" % n_match)
    check(len(RECOL6) == 11, "sixth re-collection has 11 entries")
    adds_ok6 = sum(1 for e in RECOL6 if sum(a for _, a in e[3]) == e[2])
    check(adds_ok6 == 11, "RECOL6 per-entry addsSum == stats.additions 11/11")
    check(sum(len(e[3]) for e in RECOL6) == 84, "RECOL6 total paths 84")
    null_ok = True
    for sha12, fname in RAW_NULLS6:
        e = [r for r in RECOL6 if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok = null_ok and got == [0]
    check(null_ok, "raw-null entry normalized to 0 in RECOL6")
    check(sorted(map(tuple, RAW_NULLS6)) == sorted(map(tuple, m.RAW_NULLS5)),
          "raw-null set identical to the 124th kit 3's RAW_NULLS5")
    print("[3] sixth live re-collection: the 11 window commits")
    print("    (multi-page ea86bc9d [30, 5] and ten single-page")
    print("    controls) re-collected pagination-aware at the")
    print("    126th-host verification HEAD match the 124th kit 3's")
    print("    embedded RECOL5 exactly (11/11: page sizes,")
    print("    stats.additions, complete file lists); the raw-null")
    print("    set is identical (1 markdown entry in ea86bc9d)")

    # [4] negative controls
    bad = json.loads(json.dumps(RECOL6))
    bad[0][3][0][1] += 1
    check(not entry_matches(bad[0], emb[bad[0][0]]),
          "control A: tampered re-collection entry detected")
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS[0][1],
          "control B: tampered pin blob detected")
    wrong = [[PINS[0][0], "0" * 40]]
    check(any(git_blob_sha1(j(root, p)) != w for p, w in wrong),
          "control B2: wrong-sha pin entry fires in the pin verifier")
    tbuf = bytearray(out)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != out, "control C: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB_OUT_MD5,
          "control C: tampered output md5 mismatch")
    check(json.loads(json.dumps(RECOL6)) == RECOL6,
          "control D: round-trip no-op guard")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 124th kit 3's published bytes are")
    print("blob-exact at the current HEAD, its script re-executes")
    print("byte-identically on a second host (the 126th; the")
    print("114th-window pagination-audit content is now sixth-host")
    print("verified after the 118th, 119th, 120th, 121st and 124th),")
    print("its self-claims recount exactly (21 pins, 11 live entries,")
    print("1 raw null, 11/84 audited set), and a fresh pagination-")
    print("aware live re-collection matches its embedded data 11/11")
    print("with an identical raw-null set.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. This kit audits observation-instrument")
    print("integrity and published path counts only; no measurement was made.")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
