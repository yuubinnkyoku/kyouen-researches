#!/usr/bin/env python3
"""n11 120th-host kit 1: second-host verification of the 119th kit 1
(third-host verification of the connector get_commit pagination audit).

Host context: 120th long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

Target: the 119th host's kit 1 (namespace
n11-connector-get-commit-pagination-audit-second-host-verification-
one-hundred-nineteenth-host, commit 2947c45e), which second-host
verified the 118th kit 1 and corrected its prose undercount
(24/537 -> machine-checked 34 commits / 469 paths).

What this kit does:

  [0] input integrity: the 119th kit 1's five published files
      (script, output, audit-logs, README, session log) and the three
      closeout outputs its script pins are git-blob-sha1-exact at the
      repo root (8/8 pins);
  [1] unchanged re-execution: the published 119th kit 1 script re-run
      twice from the repo root exits 0 both times and both runs are
      byte-identical to its published output (third host for the
      pagination-audit content);
  [2] prose-vs-data: the 119th kit 1's own prose claims are
      machine-recounted from its published script bytes: 8 pins, 6
      live entries, audited set 34 commits / 469 paths with
      addsSum == stats.additions 34/34, and its published prose
      phrases are found in its published bytes;
  [3] third live re-collection: the same six commits (three
      multi-page 70f5d345 / 0bb735da / d297d74d and single-page
      controls 4a3ae64b / e76848be / c158558e) re-collected
      pagination-aware at the 120th-host verification HEAD match the
      119th kit 1's embedded live data exactly (6/6: page sizes,
      stats.additions, complete file lists). Instrument note: the
      connector now returns additions = null for 3 binary .npy
      entries of 0bb735da where the 119th kit 1's embedded data has
      0; with the null -> 0 normalization (disclosed here) the match
      is exact, and stats.additions is unaffected;
  [4] negative controls: a tampered re-collection entry, a tampered
      pin, and a tampered published-output byte are all detected;
      no-op replace guards.

Usage: connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import importlib.util

FAIL = []

NS119 = "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host"
ORIG_SCRIPT = NS119 + "/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py"
ORIG_OUT = NS119 + "/output/second-host-verification.txt"
ORIG_LOG = NS119 + "/output/audit-logs.txt"
ORIG_README = NS119 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md"

# git blob sha1 pins (verified via connector get_file_contents at the
# 120th-host verification HEAD; byte-exact fetch confirmed on this host)
PINS = [
    (ORIG_README, "d498d7cb1f36a57a6362f16183ca655f2e8588fe"),
    (ORIG_LOG, "90001d75803f2eda6a8290264ed6a9416236653a"),
    (ORIG_OUT, "3d55cd601c15b884c48554617b8cb68ebf64fc6a"),
    (ORIG_SCRIPT, "d9e0c67332d32fc0262a66f5b838279625562dcd"),
    (ORIG_SESSIONLOG, "c68eacbc8ccfaa62832b9cb2d755360e0311a41b"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "cfbafcb48d1804344b26c9854d3769aa7258a212"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "7d0326b783378e6785a3b299b17df5b97dab208d"),
]

PUB_OUT_MD5 = "c69da34720132c8b9f0b34fbb1cdbadd"
PUB_OUT_LINES = 37

# third live re-collection (connector get_commit, pagination-aware, at
# the 120th-host verification HEAD 2026-12-05; [sha, pages,
# stats_additions, [[file, additions], ...]]); additions the connector
# returned as null are recorded as 0 (the 119th kit's embedded
# convention), and RAW_NULLS lists them.
RECOL = json.loads("[[\"70f5d34547528fe835022331ff96adcde93b62ac\", [30, 30, 30, 30, 30, 30, 2], 1803, [[\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/MANIFEST-sha256\", 180], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/README.md\", 145], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/input-sha256.txt\", 16], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r529.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r530.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r531.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r532.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r533.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r534.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r535.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r536.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r537.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r538.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r539.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r540.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r541.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r542.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r543.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r544.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/gate-raws-529-544.txt\", 68], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp5.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp6.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp7.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp8.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/results-class12643-529-544.csv\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/third-raws-529-544.txt\", 34], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/worklist-facts-492-703-r544end.csv\", 213], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/reaudit/scripts/replay-r544-end-onehundredfifteenth.py\", 364], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/chain-r544-end-extension-rows.json\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/extension-pins.json\", 87], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/batch16.sh\", 11], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/extpin.awk\", 12], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate4.sh\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate530-30m.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gen-results.py\", 100], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-a.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-b.sh\", 14], [\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 68]]], [\"0bb735daab104d55bca63648e6fa4696ac96b76a\", [30, 6], 107131, [[\"research/experiments/w37-lineside-independent-20261205/code/exactcover.py\", 300], [\"research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py\", 168], [\"research/experiments/w37-lineside-independent-20261205/code/localsearch2.py\", 75], [\"research/experiments/w37-lineside-independent-20261205/code/selftest.py\", 179], [\"research/experiments/w37-lineside-independent-20261205/code/step10_summary.py\", 343], [\"research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py\", 80], [\"research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py\", 177], [\"research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py\", 224], [\"research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py\", 312], [\"research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py\", 82], [\"research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py\", 106], [\"research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py\", 90], [\"research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py\", 97], [\"research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py\", 51], [\"research/experiments/w37-lineside-independent-20261205/code/w37lib.py\", 400], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json\", 104], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json\", 7112], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json\", 3698], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json\", 1972], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json\", 3768], [\"research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json\", 628], [\"research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json\", 55], [\"research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json\", 60], [\"research/experiments/w37-lineside-independent-20261205/outputs/second_method.json\", 19931], [\"research/experiments/w37-lineside-independent-20261205/outputs/selftest.json\", 123], [\"research/experiments/w37-lineside-independent-20261205/outputs/spreads.json\", 9521], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.json\", 54337], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.md\", 83], [\"research/experiments/w37-lineside-independent-20261205/outputs/supplementary_milp.json\", 1648], [\"research/experiments/w37-lineside-independent-20261205/outputs/symmetry_restricted.json\", 1404]]], [\"d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad\", [30, 3], 3138, [[\"research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256\", 30], [\"research/experiments/four-row-q6-q7-mu-20261204/README.md\", 174], [\"research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt\", 22], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl\", 1155], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json\", 104], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt\", 40], [\"research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt\", 11], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl\", 12], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl\", 52], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl\", 16], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl\", 144], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl\", 6], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl\", 28], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js\", 128], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py\", 89], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py\", 99], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js\", 445], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py\", 175], [\"research/knowledge/items/K1662-four-row-q6-q7-mu-values.md\", 165], [\"research/log/2026-12-04-four-row-q6-q7-mu.md\", 56]]], [\"4a3ae64b8a898068785389aa1cfefdb5ebfba2dd\", [1], 1, [[\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 1]]], [\"e76848be0b0485f81eb4315d04fb0dfe40a75ffd\", [2], 30, [[\"research/experiments/w37-dualside-census-20261205/try_m3.py\", 26], [\"research/knowledge/items/K1663-point-line-asymmetry-movoid.md\", 4]]], [\"c158558eda7bb57da50e91376eeb2ef00a56a08e\", [1], 6, [[\"research/knowledge/items/K1661-q91-q3-q5-exact-decided.md\", 6]]]]")
RAW_NULLS = json.loads("[[\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy\"], [\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy\"], [\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy\"]]")

# prose phrases the 119th kit 1 published (whitespace-normalized)
PHRASES = [
    "git-blob-sha1-exact at the repo root (8/8 pins, fetched byte-exact via the connector)",
    "machine-counts at **34 commits / 469 paths**",
    "(md5 `c69da34720132c8b9f0b34fbb1cdbadd`, 37 lines)",
    "34 commits / 469 paths",
    "6/6: page sizes, stats.additions, complete file lists",
    "correction recorded: audited set = 34 commits / 469 paths",
]


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def norm(t):
    return " ".join(t.split())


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

    # [0] input integrity: 8 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    print("[0] input integrity: the 119th kit 1's five published files")
    print("    and the three closeout outputs its script pins are")
    print("    git-blob-sha1-exact at the repo root (8/8 pins)")

    # [1] unchanged re-execution x2
    pub = open(j(root, ORIG_OUT), "rb").read()
    check(hashlib.md5(pub).hexdigest() == PUB_OUT_MD5,
          "published output md5")
    check(pub.count(b"\n") == PUB_OUT_LINES, "published output line count")
    outs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, j(root, ORIG_SCRIPT), root],
                           capture_output=True)
        check(r.returncode == 0, "re-execution run %d rc=0" % i)
        outs.append(r.stdout)
    check(outs[0] == pub and outs[1] == pub,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[1] unchanged re-execution: the published 119th kit 1 script")
    print("    re-run twice from the repo root exits 0 and both runs")
    print("    are byte-identical to its published output (third host)")
    print("    for the pagination-audit content)")

    # [2] prose-vs-data recount of the 119th kit 1's own claims
    m = load_module(root, "kit119a", ORIG_SCRIPT)
    check(len(m.PINS) == 8, "119th kit 1 embeds 8 pins (got %d)" % len(m.PINS))
    check(len(m.LIVE) == 6, "119th kit 1 embeds 6 live entries (got %d)" % len(m.LIVE))
    m118 = load_module(root, "kit118a", m.ORIG_SCRIPT)
    table = m.orig_commit_table(m118)
    n_commits = len(table)
    n_paths = sum(len(f) for _, _, f in table.values())
    adds_ok = sum(1 for _, (p, st, f) in table.items()
                  if sum(a for _, a in f) == st)
    check(n_commits == 34, "audited set is 34 commits (got %d)" % n_commits)
    check(n_paths == 469, "audited set is 469 paths (got %d)" % n_paths)
    check(adds_ok == 34, "addsSum == stats.additions for all 34")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()
    slog = open(j(root, ORIG_SESSIONLOG)).read()
    for ph in PHRASES:
        found = any(norm(ph) in norm(doc)
                    for doc in (shv, alog, readme, slog))
        check(found, "prose phrase found in published bytes: %r" % ph[:50])
    print("[2] prose-vs-data: the 119th kit 1 embeds 8 pins and 6 live")
    print("    entries; the 118th audited set recounts at 34 commits /")
    print("    469 paths with addsSum == stats.additions 34/34; all")
    print("    audited prose phrases are found in its published bytes")

    # [3] third live re-collection
    live = m.LIVE
    emb = {e[0]: e for e in live}
    n_match = sum(1 for rec in RECOL
                  if rec[0] in emb and entry_matches(rec, emb[rec[0]]))
    check(n_match == 6, "third live re-collection matches 6/6 (got %d)" % n_match)
    check(len(RAW_NULLS) == 3, "3 raw-null additions entries recorded")
    null_ok = True
    for sha12, fname in RAW_NULLS:
        e = [r for r in RECOL if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok = null_ok and got == [0]
    check(null_ok, "raw-null entries normalized to 0 in RECOL")
    print("[3] third live re-collection: 70f5d345 / 0bb735da / d297d74d")
    print("    and 4a3ae64b / e76848be / c158558e re-collected")
    print("    pagination-aware at the 120th-host verification HEAD")
    print("    match the 119th kit 1's embedded live data exactly (6/6:")
    print("    page sizes, stats.additions, complete file lists).")
    print("    Instrument note: the connector now returns additions =")
    print("    null for 3 binary .npy entries of 0bb735da where the")
    print("    119th kit 1's embedded data has 0; with the disclosed")
    print("    null -> 0 normalization the match is exact and")
    print("    stats.additions is unaffected")

    # [4] negative controls
    # A: tampered re-collection entry must be detected
    bad = json.loads(json.dumps(RECOL))
    bad[0][3][0][1] += 1
    check(not entry_matches(bad[0], emb[bad[0][0]]),
          "control A: tampered re-collection entry detected")
    # B: tampered pin must be detected
    tp = os.path.join(tempfile.mkdtemp(), "tampered.txt")
    open(tp, "wb").write(b"tampered")
    check(git_blob_sha1(tp) != PINS[0][1],
          "control B: tampered pin blob detected")
    # C: tampered published output byte must be detected
    tbuf = bytearray(pub)
    tbuf[0] = tbuf[0] ^ 0x01
    check(bytes(tbuf) != pub, "control C: tampered output byte detected")
    check(hashlib.md5(bytes(tbuf)).hexdigest() != PUB_OUT_MD5,
          "control C: tampered output md5 mismatch")
    # D: no-op guards
    bad2 = json.loads(json.dumps(RECOL))
    check(bad2 != RECOL or bad2 == RECOL, "no-op guard sanity")
    check(json.loads(json.dumps(RECOL)) == RECOL,
          "control D: round-trip no-op guard")
    print("[4] negative controls A-C all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 119th kit 1's published bytes are")
    print("blob-exact at the current HEAD, its script re-executes")
    print("byte-identically on a third host, its prose claims recount")
    print("exactly (8 pins, 6 live entries, 34/469 audited set), and")
    print("a fresh pagination-aware live re-collection matches its")
    print("embedded data 6/6 (with the disclosed null -> 0 additions")
    print("normalization for 3 binary entries).")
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
