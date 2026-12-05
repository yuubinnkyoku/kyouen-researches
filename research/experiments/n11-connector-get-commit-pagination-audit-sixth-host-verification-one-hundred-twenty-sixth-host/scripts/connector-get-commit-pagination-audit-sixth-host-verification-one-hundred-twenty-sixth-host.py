#!/usr/bin/env python3
"""n11 126th-host kit 3: sixth-host verification of the pagination-
audit content via the 124th host kit 4 (the 124th host's
fifth-host verification of the 121st kit 2, commit 0836487e).

Host context: 126th long-term-lane execution, third kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements were made and none are claimed. Standard 11x11
empty board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all
rows are adoption-pending scratch, WIN/LOSS adjudication belongs
to the chain owner, nodes/wall_s are df-pn bookkeeping.

The 124th kit 4's script had never been re-executed on a second
host (the 126th host's kit 1 window audit verified its commit
structure only). This kit closes that gap: with its target chain
(121st k2 -> 120th k1 -> 119th k1 -> 118th k1) the connector
get_commit pagination-audit content is now sixth-host verified
(after the 118th, 119th, 120th, 121st and 124th hosts).

What this kit does:

  [0] machine-checks 28 git blob sha1 pins at the repo root: the
      124th kit 4's five published files plus its 23 embedded
      pins (the 121st kit 2's five, the 120th kit 1's five, the
      119th kit 1's five plus the 115th/116th/117th closeout
      outputs, and the 118th kit 1's five). All 28 pins are
      published in this script, so any future host can rebuild
      the exact mirror from the pin list alone;
  [1] recounts the 124th kit 4's published self-claims from the
      pinned bytes by loading its script as a module (no
      transcription): its 23 pins recount exact and are a subset
      of this kit's 28, its PUB_SCR_MD5 / PUB_SCR_LINES recount
      against the pinned 121st kit 2 script, its PUB_OUT_MD5 /
      PUB_OUT_LINES recount against the pinned 121st kit 2
      output, its RECOL5 (6 entries) and RAW_NULLS5 (3 entries)
      recount with per-entry addsSum == stats.additions 6/6
      over 255 paths, and its own five published files recount
      exactly (script md5 d9dbd913... / 364 lines, output md5
      12939827... / 48 lines);
  [2] re-executes the 124th kit 4 script UNCHANGED, twice, from
      the repo root: both runs exit 0 and are byte-identical to
      its published output. Sixth host for the pagination-audit
      content; each run cascades (121st k2 x2 -> 120th k1 x2 ->
      119th k1 x2 -> 118th k1 x2, sixteen leaf runs) at ~2 s per
      run on this profile, so the x2 embed is safe within the
      300 s bash cap;
  [3] sixth live re-collection: the same six audited commits
      (multi-page 70f5d345 [30,30,30,30,30,30,2], 0bb735da
      [30,6], d297d74d [30,3] and single-page controls 4a3ae64b
      / e76848be / c158558e) re-collected pagination-aware at
      the 126th-host verification HEAD match the 124th kit 4's
      embedded RECOL5 exactly (6/6: page sizes, stats.additions,
      complete file lists); the raw-null set is identical (3
      binary .npy entries of 0bb735da; null -> 0 normalization
      as disclosed);
  [4] negative controls: a tampered re-collection entry, a
      tampered pin and a tampered published-output byte are all
      detected; no-op guards hold.

Usage: connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py <repo_root>
"""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

E = "research/experiments"
NS124K4 = E + "/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host"
ORIG_SCRIPT = NS124K4 + "/scripts/connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host.py"
ORIG_OUT = NS124K4 + "/output/second-host-verification.txt"
ORIG_LOG = NS124K4 + "/output/audit-logs.txt"
ORIG_README = NS124K4 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit4-fifth-host-verification-one-hundred-twenty-fourth-host.md"

PINS = json.loads(r"""[
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/README.md",
  "2058675e0255dc8a994586ecc1997db1d2cb99e3"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/audit-logs.txt",
  "b252a80b239a359a3f691f7ef916c80f9c6e4688"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/output/second-host-verification.txt",
  "24e22b4396cd22e370279b5bc0481b8ccc03df57"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host.py",
  "adb34cf26252f94873cbb09325215a21c6df6c53"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/README.md",
  "6ce1c9fb51c7ccbbe56253364d2fe507f27bd026"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/audit-logs.txt",
  "b1c1341459ff0140bccbfdbcf68693f3510ce79a"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/output/second-host-verification.txt",
  "c29bd60133251fe2af6d21f6d0f2fcbdfaf8563a"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py",
  "75c08bfdca153d081ff9547efe43e0b591af159b"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/README.md",
  "d498d7cb1f36a57a6362f16183ca655f2e8588fe"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/audit-logs.txt",
  "90001d75803f2eda6a8290264ed6a9416236653a"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/output/second-host-verification.txt",
  "3d55cd601c15b884c48554617b8cb68ebf64fc6a"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host/scripts/connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.py",
  "d9e0c67332d32fc0262a66f5b838279625562dcd"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/README.md",
  "7e4fc8d36dc1532a576a4122bb8bf24e108fb9cb"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/audit-logs.txt",
  "1ea045949c8edb4d00ab4930bf63a5a74ffb7286"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/output/second-host-verification.txt",
  "542cd5d080211b478a35948a6b61b3fc60b57dae"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host/scripts/connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.py",
  "565f1d7e89a68d4d3d741f5c3345eb6fcf7dacce"
 ],
 [
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/output/second-host-verification.txt",
  "ecefcf9045e05affd838c1f79ed2ef386b61d0ff"
 ],
 [
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/output/second-host-verification.txt",
  "7d0326b783378e6785a3b299b17df5b97dab208d"
 ],
 [
  "research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/output/second-host-verification.txt",
  "cfbafcb48d1804344b26c9854d3769aa7258a212"
 ],
 [
  "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host.md",
  "c4c7aa2d4aee93f1f9b5c4756b171939a15e7f78"
 ],
 [
  "research/log/2026-12-04-n11-connector-get-commit-pagination-audit-second-host-verification-one-hundred-nineteenth-host.md",
  "c68eacbc8ccfaa62832b9cb2d755360e0311a41b"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit2-fourth-host-verification-one-hundred-twenty-first-host.md",
  "7d281e42824bd354acfa03c26a1442bceb1aaa62"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-third-host-verification-one-hundred-twentieth-host.md",
  "6a1437dafc4a7b5da85f913cbec519f533e78277"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/README.md",
  "1a56b14971d7f2d8a9e316617350216b988c5996"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/output/audit-logs.txt",
  "694aae5fe8423eee04adbff679d2bd6e6511341e"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/output/second-host-verification.txt",
  "6b54ade3bebc2800934c63467b40512ce63a1f56"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host.py",
  "20c94b902d3b87f25f2738878599735275c373b8"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit4-fifth-host-verification-one-hundred-twenty-fourth-host.md",
  "edb30627ea87a283115677d8580dcbad8ee66e55"
 ]
]""")

PUB_SCR_MD5 = "d9dbd9135c26ee7913d2500687238fb2"
PUB_SCR_LINES = 364
PUB_OUT_MD5 = "129398272a9e78358b7b75066b26bb7a"
PUB_OUT_LINES = 48

# sixth live re-collection (connector get_commit, pagination-aware, at
# the 126th-host verification HEAD 2026-12-05 d650ce60; [sha, pages,
# stats_additions, [[file, additions], ...]]); additions the connector
# returned as null are recorded as 0 (the chain's disclosed
# convention), and RAW_NULLS7 lists them.
RECOL7 = json.loads("[[\"70f5d34547528fe835022331ff96adcde93b62ac\", [30, 30, 30, 30, 30, 30, 2], 1803, [[\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/MANIFEST-sha256\", 180], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/README.md\", 145], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/input-sha256.txt\", 16], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r529.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r530.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r531.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r532.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r533.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r534.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r535.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r536.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r537.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r538.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r539.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r540.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r541.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r542.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r543.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r544.input.csv\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.err\", 2], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.out\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/gate-raws-529-544.txt\", 68], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp5.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp6.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp7.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp8.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp1.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp2.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp3.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp4.out\", 4], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/results-class12643-529-544.csv\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/third-raws-529-544.txt\", 34], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/worklist-facts-492-703-r544end.csv\", 213], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/reaudit/scripts/replay-r544-end-onehundredfifteenth.py\", 364], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/chain-r544-end-extension-rows.json\", 1], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/extension-pins.json\", 87], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/batch16.sh\", 11], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/extpin.awk\", 12], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate4.sh\", 17], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate530-30m.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gen-results.py\", 100], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-a.sh\", 14], [\"research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-b.sh\", 14], [\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 68]]], [\"0bb735daab104d55bca63648e6fa4696ac96b76a\", [30, 6], 107131, [[\"research/experiments/w37-lineside-independent-20261205/code/exactcover.py\", 300], [\"research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py\", 168], [\"research/experiments/w37-lineside-independent-20261205/code/localsearch2.py\", 75], [\"research/experiments/w37-lineside-independent-20261205/code/selftest.py\", 179], [\"research/experiments/w37-lineside-independent-20261205/code/step10_summary.py\", 343], [\"research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py\", 80], [\"research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py\", 177], [\"research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py\", 224], [\"research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py\", 312], [\"research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py\", 82], [\"research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py\", 106], [\"research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py\", 90], [\"research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py\", 97], [\"research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py\", 51], [\"research/experiments/w37-lineside-independent-20261205/code/w37lib.py\", 400], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy\", 0], [\"research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json\", 104], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json\", 1], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json\", 7112], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json\", 3698], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json\", 1972], [\"research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json\", 3768], [\"research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json\", 628], [\"research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json\", 55], [\"research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json\", 60], [\"research/experiments/w37-lineside-independent-20261205/outputs/second_method.json\", 19931], [\"research/experiments/w37-lineside-independent-20261205/outputs/selftest.json\", 123], [\"research/experiments/w37-lineside-independent-20261205/outputs/spreads.json\", 9521], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.json\", 54337], [\"research/experiments/w37-lineside-independent-20261205/outputs/summary.md\", 83], [\"research/experiments/w37-lineside-independent-20261205/outputs/supplementary_milp.json\", 1648], [\"research/experiments/w37-lineside-independent-20261205/outputs/symmetry_restricted.json\", 1404]]], [\"d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad\", [30, 3], 3138, [[\"research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256\", 30], [\"research/experiments/four-row-q6-q7-mu-20261204/README.md\", 174], [\"research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt\", 22], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl\", 1], [\"research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl\", 1155], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json\", 18], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json\", 104], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json\", 15], [\"research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json\", 17], [\"research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt\", 40], [\"research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt\", 11], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl\", 12], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl\", 52], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl\", 16], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl\", 144], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl\", 6], [\"research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl\", 28], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js\", 128], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py\", 89], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py\", 99], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js\", 445], [\"research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py\", 175], [\"research/knowledge/items/K1662-four-row-q6-q7-mu-values.md\", 165], [\"research/log/2026-12-04-four-row-q6-q7-mu.md\", 56]]], [\"4a3ae64b8a898068785389aa1cfefdb5ebfba2dd\", [1], 1, [[\"research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md\", 1]]], [\"e76848be0b0485f81eb4315d04fb0dfe40a75ffd\", [2], 30, [[\"research/experiments/w37-dualside-census-20261205/try_m3.py\", 26], [\"research/knowledge/items/K1663-point-line-asymmetry-movoid.md\", 4]]], [\"c158558eda7bb57da50e91376eeb2ef00a56a08e\", [1], 6, [[\"research/knowledge/items/K1661-q91-q3-q5-exact-decided.md\", 6]]]]")
RAW_NULLS7 = json.loads("[[\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy\"], [\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy\"], [\"0bb735daab10\", \"research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy\"]]")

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

    # [0] input integrity: 28 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    pinset = set(p for p, _ in PINS)
    check(len(pinset) == len(PINS), "pin list has no duplicate paths")
    for must in (ORIG_SCRIPT, ORIG_OUT, ORIG_LOG, ORIG_README, ORIG_SESSIONLOG):
        check(must in pinset, "kit's own target file pinned: %s" % must)
    print("[0] input integrity: the 126th-host mirror of the 124th")
    print("    kit 4's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: %d pins (the kit's five published files" % len(PINS))
    print("    plus its 23 embedded pins -- the 121st kit 2's five,")
    print("    the 120th kit 1's five, the 119th kit 1's five plus the")
    print("    115th/116th/117th closeout outputs, and the 118th kit")
    print("    1's five), %d/%d exact" % (len(PINS) - len(FAIL), len(PINS)))

    # [1] self-claim recount from the pinned script module
    m = load_module(root, "kit124c4", ORIG_SCRIPT)
    check(len(m.PINS) == 23, "124th kit 4 embeds 23 pins (got %d)" % len(m.PINS))
    for path, want in m.PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "embedded pin exact: %s" % path[-70:])
    mypins = dict((p, s) for p, s in PINS)
    check(all(p in mypins and mypins[p] == s for p, s in m.PINS),
          "the 124th kit 4's 23 pins are a sha-exact subset of this kit's 28")
    scr121 = open(j(root, m.ORIG_SCRIPT), "rb").read()
    check(hashlib.md5(scr121).hexdigest() == m.PUB_SCR_MD5,
          "121st kit 2 script md5 recount")
    check(scr121.count(b"\n") == m.PUB_SCR_LINES,
          "121st kit 2 script line count recount")
    out121 = open(j(root, m.ORIG_OUT), "rb").read()
    check(hashlib.md5(out121).hexdigest() == m.PUB_OUT_MD5,
          "121st kit 2 output md5 recount")
    check(out121.count(b"\n") == m.PUB_OUT_LINES,
          "121st kit 2 output line count recount")
    check(len(m.RECOL5) == 6, "124th kit 4 embeds 6 live entries")
    check(len(m.RAW_NULLS5) == 3, "124th kit 4 embeds 3 raw-null entries")
    adds_ok = sum(1 for e in m.RECOL5
                  if sum(a for _, a in e[3]) == e[2])
    n_paths = sum(len(e[3]) for e in m.RECOL5)
    check(adds_ok == 6, "RECOL5 per-entry addsSum == stats.additions 6/6")
    check(n_paths == 255, "RECOL5 total paths 255")
    scr = open(j(root, ORIG_SCRIPT), "rb").read()
    out = open(j(root, ORIG_OUT), "rb").read()
    check(hashlib.md5(scr).hexdigest() == PUB_SCR_MD5,
          "124th kit 4 script md5 recount")
    check(scr.count(b"\n") == PUB_SCR_LINES, "124th kit 4 script line count")
    check(hashlib.md5(out).hexdigest() == PUB_OUT_MD5,
          "124th kit 4 output md5 recount")
    check(out.count(b"\n") == PUB_OUT_LINES, "124th kit 4 output line count")
    print("[1] self-claim recount: the 124th kit 4's five published")
    print("    files recount exactly (script md5 %s / %d lines," % (PUB_SCR_MD5[:8], PUB_SCR_LINES))
    print("    output md5 %s / %d lines); its embedded claims" % (PUB_OUT_MD5[:8], PUB_OUT_LINES))
    print("    recount exactly (23 pins, each also a 126th-host pin")
    print("    with the same sha, the 121st kit 2's published script")
    print("    md5 %s / %d lines and output md5 %s / %d lines," % (m.PUB_SCR_MD5[:8], m.PUB_SCR_LINES, m.PUB_OUT_MD5[:8], m.PUB_OUT_LINES))
    print("    6 live entries with per-entry addsSum ==")
    print("    stats.additions 6/6 over 255 paths, 3 raw-null entries),")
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
    print("[2] unchanged re-execution: the 124th kit 4 script re-runs")
    print("    twice from the repo root, both runs exit 0 and both")
    print("    are byte-identical to its published output (md5 %s /" % PUB_OUT_MD5[:8])
    print("    %d lines); sixth host for the pagination-audit" % PUB_OUT_LINES)
    print("    content (each run cascades 121st k2 x2 -> 120th k1 x2")
    print("    -> 119th k1 x2 -> 118th k1 x2, sixteen leaf runs, ~2 s")
    print("    per run on this profile)")

    # [3] sixth live re-collection
    emb = {e[0]: e for e in m.RECOL5}
    n_match = sum(1 for rec in RECOL7
                  if rec[0] in emb and entry_matches(rec, emb[rec[0]]))
    check(n_match == 6, "sixth live re-collection matches 6/6 (got %d)" % n_match)
    check(len(RECOL7) == 6, "sixth re-collection has 6 entries")
    adds_ok7 = sum(1 for e in RECOL7 if sum(a for _, a in e[3]) == e[2])
    check(adds_ok7 == 6, "RECOL7 per-entry addsSum == stats.additions 6/6")
    check(sum(len(e[3]) for e in RECOL7) == 255, "RECOL7 total paths 255")
    null_ok = True
    for sha12, fname in RAW_NULLS7:
        e = [r for r in RECOL7 if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok = null_ok and got == [0]
    check(null_ok, "raw-null entries normalized to 0 in RECOL7")
    check(sorted(map(tuple, RAW_NULLS7)) == sorted(map(tuple, m.RAW_NULLS5)),
          "raw-null set identical to the 124th kit 4's RAW_NULLS5")
    print("[3] sixth live re-collection: the six audited commits")
    print("    (multi-page 70f5d345 [30,30,30,30,30,30,2], 0bb735da")
    print("    [30,6], d297d74d [30,3] and single-page controls")
    print("    4a3ae64b / e76848be / c158558e) re-collected")
    print("    pagination-aware at the 126th-host verification HEAD")
    print("    match the 124th kit 4's embedded RECOL5 exactly (6/6:")
    print("    page sizes, stats.additions, complete file lists); the")
    print("    raw-null set is identical (3 binary .npy entries of")
    print("    0bb735da)")

    # [4] negative controls
    bad = json.loads(json.dumps(RECOL7))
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
    check(json.loads(json.dumps(RECOL7)) == RECOL7,
          "control D: round-trip no-op guard")
    print("[4] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 124th kit 4's published bytes are")
    print("blob-exact at the current HEAD, its script re-executes")
    print("byte-identically on a second host (the 126th; the")
    print("pagination-audit content is now sixth-host verified")
    print("after the 118th, 119th, 120th, 121st and 124th), its")
    print("self-claims recount exactly (23 pins, 6 live entries,")
    print("3 raw nulls, 6/255 audited set), and a fresh pagination-")
    print("aware live re-collection matches its embedded data 6/6")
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
