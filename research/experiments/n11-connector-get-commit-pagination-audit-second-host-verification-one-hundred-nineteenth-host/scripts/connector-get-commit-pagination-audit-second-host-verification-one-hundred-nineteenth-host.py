#!/usr/bin/env python3
"""n11 119th-host kit 1: second-host verification of the 118th kit 1
(connector get_commit pagination audit).

Host context: 119th long-term-lane execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] input integrity: the 118th kit 1's five published files and the
      three closeout outputs it reads are git-blob-sha1-exact at the
      repo root (8 blob pins, collected via the connector at the
      verification HEAD);
  [1] unchanged re-execution: the published 118th kit 1 script is
      re-run twice from the repo root; both runs exit 0 and are
      byte-identical to the published output and to each other
      (determinism, second host);
  [2] prose-vs-data audit: the audited set embedded in the published
      script is machine-counted here at 34 commits / 469 paths with
      addsSum == stats.additions for every one of the 34; the
      published prose (output: 'all 24 audited commits (537 paths
      total)', audit-logs: 'all 24 audited commits (537 paths)',
      README: '(24 commits, 537 paths)', all line-wrapped in the
      published bytes and matched here on whitespace-normalized
      text) undercounts the machine-checked set; no machine check
      in the published script references 24 or 537 (both numbers
      occur only in static print prose), so no checked claim
      changes; the correction is recorded;
  [3] live re-collection cross-check: six commits - the three
      multi-page commits 70f5d345 (7 pages), 0bb735da (2 pages),
      d297d74d (2 pages) and three single-page controls 4a3ae64b,
      e76848be, c158558e - were re-collected pagination-aware from
      the connector at the current HEAD; the observed page sizes,
      stats.additions and complete file lists match the published
      script's embedded data exactly (6/6);
  [4] negative controls A-D: a tampered live-data entry, a tampered
      script byte, an injected 'n11' path, and a tampered stats value
      are all detected; no-op replace guards.

Usage: connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py <repo_root>
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

FAIL = []

ORIG_NS = "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host"
ORIG_SCRIPT = ORIG_NS + "/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py"
ORIG_OUT = ORIG_NS + "/output/second-host-verification.txt"
ORIG_LOG = ORIG_NS + "/output/audit-logs.txt"
ORIG_README = ORIG_NS + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md"

# git blob sha1 pins (collected via connector get_file_contents at the
# verification HEAD; byte-exact fetch confirmed on this host)
PINS = [
    (ORIG_README, "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"),
    (ORIG_LOG, "b1c1341459ff0140bccbfdbcf68693f3510ce79a"),
    (ORIG_OUT, "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"),
    (ORIG_SCRIPT, "75c08bfdca153d081ff9547efe43e0b591af159b"),
    (ORIG_SESSIONLOG, "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt",
     "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt",
     "cfbafcb48d1804344b26c9854d3769aa7258a212"),
    ("research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt",
     "7d0326b783378e6785a3b299b17df5b97dab208d"),
]

PUB_OUT_MD5 = "fdfe014dd332a53af8c82ad66fc0e41d"
PUB_OUT_LINES = 40
PUB_SCR_MD5 = "b71fd4d19193ceb846758eeb9e097615"
PUB_SCR_LINES = 327

# live re-collection (connector get_commit, pagination-aware, at the
# verification HEAD; [sha, pages, stats_additions, [[file, additions], ...]])
LIVE = json.loads("[[\"70f5d34547528fe835022331ff96adcde93b62ac\", [30, 30, 30, 30, 30, 30, 2], 1803, [[\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/MANIFEST-sha256\", 180], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/README.md\", 145], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/input-sha256.txt\", 16], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r529.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r530.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r531.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r532.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r533.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r534.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r535.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r536.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r537.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r538.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r539.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r540.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r541.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r542.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r543.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r544.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/gate-raws-529-544.txt\", 68], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp5.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp6.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp7.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp8.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/results-class12643-529-544.csv\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/third-raws-529-544.txt\", 34], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/worklist-facts-492-703-r544end.csv\", 213], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/reaudit/scripts/replay-r544-end-onehundredfifteenth.py\", 364], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/chain-r544-end-extension-rows.json\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/extension-pins.json\", 87], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/batch16.sh\", 11], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/extpin.awk\", 12], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate4.sh\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate530-30m.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gen-results.py\", 100], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-a.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-b.sh\", 14], [\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 68]]], [\"0bb735daab104d55bca63648e6fa4696ac96b76a\", [30, 6], 107131, [[\"research/experiments/w37-lineside-independent-20261205/code/exactcover.py\", 300], [\"research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py\", 168], [\"research/experiments/w37-lineside-independent-20261205/code/localsearch2.py\", 75], [\"research/experiments/w37-lineside-independent-20261205/code/selftest.py\", 179], [\"research/experiments/w37-lineside-independent-20261205/code/step10_summary.py\", 343], [\"research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py\", 80], [\"research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py\", 177], [\"research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py\", 224], [\"research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py\", 312], [\"research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py\", 82], [\"research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py\", 106], [\"research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py\", 90], [\"research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py\", 97], [\"research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py\", 51], [\"research/experiments/w37-lineside-independent-20261205/code/w37lib.py\", 400], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json\", 104], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json\", 7112], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json\", 3698], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json\", 1972], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json\", 3768], [\"research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json\", 628], [\"research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json\", 55], [\"research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json\", 60], [\"research/experiments/w37-lineside-independent-20261205/outputs/second_method.json\", 19931], [\"research/experiments/w37-lineside-independent-20261205/outputs/selftest.json\", 123], [\"research/experiments/w37-lineside-independent-20261205/outputs/spreads.json\", 9521], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.json\", 54337], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.md\", 83], [\"research/experiments/w37-lineside-independent-20261205/outputs/supplementary_milp.json\", 1648], [\"research/experiments/w37-lineside-independent-20261205/outputs/symmetry_restricted.json\", 1404]]], [\"d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad\", [30, 3], 3138, [[\"research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256\", 30], [\"research/experiments/four-row-q6-q7-mu-20261204/README.md\", 174], [\"research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt\", 22], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl\", 1155], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json\", 104], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt\", 40], [\"research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt\", 11], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl\", 12], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl\", 52], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl\", 16], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl\", 144], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl\", 6], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl\", 28], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js\", 128], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py\", 89], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py\", 99], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js\", 445], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py\", 175], [\"research/knowledge/items/K1662-four-row-q6-q7-mu-values.md\", 165], [\"research/log/2026-12-04-four-row-q6-q7-mu.md\", 56]]], [\"4a3ae64b8a898068785389aa1cfefdb5ebfba2dd\", [1], 1, [[\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 1]]], [\"e76848be0b0485f81eb4315d04fb0dfe40a75ffd\", [2], 30, [[\"research/experiments/w37-dualside-census-20261205/try_m3.py\", 26], [\"research/knowledge/items/K1663-point-line-asymmetry-movoid.md\", 4]]], [\"c158558eda7bb57da50e91376eeb2ef00a56a08e\", [1], 6, [[\"research/knowledge/items/K1661-q91-q3-q5-exact-decided.md\", 6]]]]")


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


def load_orig_module(root):
    """Execute the published script (module scope only; it has a
    __main__ guard) and return its module object with the embedded
    commit data."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("orig_kit1", j(root, ORIG_SCRIPT))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def orig_commit_table(m):
    table = {}
    for c in [m.RECOVERY, m.W37, m.TYPO] + m.WIN115 + m.WIN116_SMALL + m.WIN117 + m.KIT116:
        table[c[0]] = (c[1], c[2], [(f, a) for f, a in c[3]])
    return table


def compare_live(entry, table):
    sha, pages, stats, files = entry
    if sha not in table:
        return False
    p2, st2, f2 = table[sha]
    return (pages == p2 and stats == st2
            and sorted((f, a) for f, a in files) == sorted(f2))


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."

    # [0] input integrity: 8 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "blob pin exact: %s" % path[-70:])
    print("[0] input integrity: the 118th kit 1's five published files")
    print("    and the three closeout outputs it reads are git-blob-")
    print("    sha1-exact at the repo root (8/8 pins)")

    # [1] unchanged re-execution, twice, byte-identical
    pub = open(j(root, ORIG_OUT), "rb").read()
    check(md5(j(root, ORIG_OUT)) == PUB_OUT_MD5, "published output md5")
    check(pub.count(b"\n") == PUB_OUT_LINES, "published output 40 lines")
    check(md5(j(root, ORIG_SCRIPT)) == PUB_SCR_MD5, "published script md5")
    check(open(j(root, ORIG_SCRIPT), "rb").read().count(b"\n") == PUB_SCR_LINES,
          "published script 327 lines")
    outs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, j(root, ORIG_SCRIPT), root],
                           capture_output=True)
        check(r.returncode == 0, "re-execution run %d rc=0" % i)
        outs.append(r.stdout)
    check(outs[0] == pub and outs[1] == pub,
          "both re-executions byte-identical to the published output")
    check(outs[0] == outs[1], "re-executions mutually byte-identical")
    print("[1] unchanged re-execution: the published script re-run twice")
    print("    from the repo root exits 0 and both runs are byte-")
    print("    identical to the published output (second host)")

    # [2] prose-vs-data audit
    m = load_orig_module(root)
    table = orig_commit_table(m)
    n_commits = len(table)
    n_paths = sum(len(f) for _, _, f in table.values())
    adds_ok = sum(1 for _, (p, st, f) in table.items()
                  if sum(a for _, a in f) == st)
    check(n_commits == 34, "embedded audited set is 34 commits (got %d)" % n_commits)
    check(n_paths == 469, "embedded audited set is 469 paths (got %d)" % n_paths)
    check(adds_ok == 34, "addsSum == stats.additions for all 34 embedded commits")
    shv = open(j(root, ORIG_OUT)).read()
    alog = open(j(root, ORIG_LOG)).read()
    readme = open(j(root, ORIG_README)).read()

    def norm(t):
        return " ".join(t.split())

    # the published prose wraps mid-phrase across print lines, so the
    # undercount claim is matched on whitespace-normalized text with the
    # exact per-file phrasing observed in the published bytes
    check("all 24 audited commits (537 paths total)" in norm(shv),
          "published output says 'all 24 audited commits (537 paths total)'")
    check("all 24 audited commits (537 paths)" in norm(alog),
          "published audit-logs say 'all 24 audited commits (537 paths)'")
    check("(24 commits, 537 paths)" in norm(readme),
          "published README says '(24 commits, 537 paths)'")
    src = open(j(root, ORIG_SCRIPT)).read()
    check(src.count('holds for all 24') == 1
          and src.count("audited commits (537 paths total)") == 1,
          "in the published script 24/537 occur only in the static [0] prints")
    check("== 24" not in src and "== 537" not in src,
          "no machine check in the published script references 24 or 537")
    print("[2] prose-vs-data: the embedded audited set machine-counts at")
    print("    34 commits / 469 paths with addsSum == stats.additions")
    print("    34/34; the published prose '24 audited commits (537 paths")
    print("    total)' (output, audit-logs, README) undercounts the")
    print("    machine-checked set; both numbers occur only in static")
    print("    print prose, so no checked claim changes - correction")
    print("    recorded: audited set = 34 commits / 469 paths")

    # [3] live re-collection cross-check
    ok = 0
    for entry in LIVE:
        sha = entry[0]
        check(compare_live(entry, table),
              "live re-collection matches embedded data: %s" % sha[:8])
        ok += 1
    check(ok == 6, "six live re-collected commits checked")
    rec_pages = {e[0][:8]: e[1] for e in LIVE}
    check(rec_pages["70f5d345"] == [30, 30, 30, 30, 30, 30, 2],
          "recovery commit still spans 7 pages [30x6, 2]")
    print("[3] live re-collection: 70f5d345 / 0bb735da / d297d74d (the")
    print("    three multi-page commits) and 4a3ae64b / e76848be /")
    print("    c158558e (single-page controls) re-collected pagination-")
    print("    aware at the current HEAD match the published embedded")
    print("    data exactly (6/6: page sizes, stats.additions, complete")
    print("    file lists)")

    # [4] negative controls
    # A: tampered live entry (one addition bumped) must be detected
    bad_entry = [LIVE[0][0], LIVE[0][1], LIVE[0][2],
                 [[f, a + 1 if i == 0 else a] for i, (f, a) in enumerate(LIVE[0][3])]]
    check(not compare_live(bad_entry, table),
          "control A: tampered live additions detected")
    check(bad_entry[3] != LIVE[0][3], "control A mutated its input (no-op guard)")
    # B: tampered script byte must break the blob pin
    scr_bytes = open(j(root, ORIG_SCRIPT), "rb").read()
    tampered = scr_bytes.replace(b"PAGE = 30", b"PAGE = 31", 1)
    check(tampered != scr_bytes, "control B mutated its input (no-op guard)")
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(tampered)
        tp = fh.name
    check(git_blob_sha1(tp) != PINS[3][1], "control B: tampered script detected")
    os.unlink(tp)
    # C: injected 'n11' path into the 117th non-n11 union must be detected
    u117 = sorted(set(f for c in m.WIN117 for f, _ in c[3]))
    check(not any("n11" in f for f in u117), "117th union clean before injection")
    u117_bad = u117 + ["research/experiments/n11-injected-control.txt"]
    check(any("n11" in f for f in u117_bad),
          "control C: injected n11 path detected")
    # D: tampered stats value must be detected
    st_bad = {s: (p, st + 1, f) for s, (p, st, f) in table.items()}
    check(any(sum(a for _, a in f) != st for (p, st, f) in st_bad.values()),
          "control D: tampered stats detected")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 118th kit 1's published bytes are blob-exact,")
    print("its script re-executes byte-identically on a second host, its")
    print("embedded observations match a fresh pagination-aware live")
    print("re-collection, and its machine-checked audited set is 34 commits")
    print("/ 469 paths - the published prose count '24 commits / 537 paths'")
    print("is corrected to the machine-checked 34 / 469 (prose-only")
    print("correction; no checked claim or verdict is affected).")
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
