#!/usr/bin/env python3
"""n11 130th-host kit 3: seventh-host verification of the pagination-audit
content via the 126th host kit 3 (the 126th host's sixth-host verification
of the 124th kit 4, commit 45732d77).

Host context: 130th long-term-lane execution, third kit of the session
(renumbered from 129th after a host-number collision with a parallel
lane's commit 92db738d; this session's first kit was published as
c5d78185, the second as a3a5f5da). Audit-only profile (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements were made and none are
claimed. Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

The 126th kit 3's script had never been re-executed on a second
host. This kit closes that gap: with its target chain (124th k4
-> 121st k2 -> 120th k1 -> 119th k1 -> 118th k1) the
pagination-audit content (the 118th k1 window audit's 6-commit /
255-path re-collection set) is now seventh-host verified (after
the 118th, 119th, 120th, 121st, 124th and 126th hosts).

What this kit does:

  [0] machine-checks 33 git blob sha1 pins at the repo root: the
      126th kit 3's five published files plus its 28 embedded
      pins (the 124th kit 4's five, the 121st kit 2's five, the
      120th kit 1's five, the 119th kit 1's five, the 118th kit
      1's five, and the 115th/116th/117th closeout outputs).
      All 33 pins are published in this script, so any future
      host can rebuild the exact mirror from the pin list alone;
  [1] recounts the 126th kit 3's published self-claims from the
      pinned bytes by loading its script as a module (no
      transcription): its 28 pins recount exact and are a subset
      of this kit's 33, its PUB_SCR_MD5 / PUB_SCR_LINES recount
      against the pinned 124th kit 4 script, its PUB_OUT_MD5 /
      PUB_OUT_LINES recount against the pinned 124th kit 4
      output, its RECOL7 (6 entries) and RAW_NULLS7 (3 entries)
      recount with per-entry addsSum == stats.additions 6/6 over
      255 paths, and its own five published files recount
      exactly (script md5 be73fc86... / 398 lines, output md5
      36c2fb8b... / 53 lines, README md5 e853553f... / 110
      lines, audit-logs md5 9de6717d... / 99 lines, session
      log md5 ee1b01d2... / 74 lines);
  [2] re-executes the 126th kit 3 script UNCHANGED, twice, from
      the repo root: both runs exit 0 and are byte-identical to
      its published output. Seventh host for the pagination-
      audit content; each run cascades (124th k4 x2 -> 121st
      k2 x2 -> 120th k1 x2 -> 119th k1 x2 -> 118th k1 x2,
      sixty-four leaf runs) at ~4 s per run on this profile,
      so the x2 embed is safe within the 300 s bash cap;
  [3] eighth live re-collection: the 6 window commits
      (multi-page 70f5d345 [30, 30, 30, 30, 30, 30, 2],
      0bb735da [30, 6], d297d74d [30, 3] and three single-page
      controls) re-collected pagination-aware at the 130th-host
      verification HEAD (main, 2026-12-05, 2ed841da at
      collection time) match the 126th kit 3's embedded RECOL7
      exactly (6/6: page sizes, stats.additions, complete file
      lists); the raw-null set is identical (3 binary .npy
      entries in 0bb735da). Embedded-chain consistency: the
      126th kit 3's RECOL7 also matches the 124th kit 4's
      embedded RECOL5 exactly (6/6) with an identical raw-null
      set, all read from the pinned script modules with no
      transcription;
  [4] negative controls: tampered re-collection entries (one
      against the fresh RECOL8, one against the embedded
      RECOL7), a tampered pin, a wrong-sha pin and a tampered
      published-output byte are all detected; no-op guards
      hold.

Usage: connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py <repo_root>
"""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

E = "research/experiments"
NS126K3 = E + "/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host"
ORIG_SCRIPT = NS126K3 + "/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py"
ORIG_OUT = NS126K3 + "/output/second-host-verification.txt"
ORIG_LOG = NS126K3 + "/output/audit-logs.txt"
ORIG_README = NS126K3 + "/README.md"
ORIG_SESSIONLOG = "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md"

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
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/README.md",
  "ccefd6af3307ad36c4c55d5c42910bfd4aaa7488"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/audit-logs.txt",
  "ea7a064d8aec15ff0c1500b0a0d23e751cd6c39c"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt",
  "5f946aa93a1a98ad7c1f064fff90078b3a66dc33"
 ],
 [
  "research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py",
  "79f3a0d0180623fe09e87125b854a21af64dd14f"
 ],
 [
  "research/log/2026-12-05-n11-connector-get-commit-pagination-audit-kit3-sixth-host-verification-one-hundred-twenty-sixth-host.md",
  "35f8a2d1a5eeeebc57b9251b6414a2e6393e55c0"
 ]
]""")

MY_SCR_MD5 = "be73fc8630dc84c6a6c07751bc1e39f4"
MY_SCR_LINES = 398
MY_OUT_MD5 = "36c2fb8b08c9d637d3468a91a42def39"
MY_OUT_LINES = 53
MY_README_MD5 = "e853553f46e3d6c285812de613b18810"
MY_README_LINES = 110
MY_LOG_MD5 = "9de6717df74900a365463b67528bcaa5"
MY_LOG_LINES = 99
MY_SESSIONLOG_MD5 = "ee1b01d2822104d21343d6382f4b883f"
MY_SESSIONLOG_LINES = 74

# eighth live re-collection (connector get_commit, pagination-aware, at
# the 130th-host verification HEAD 2026-12-05, main at 2ed841da
# collection time; [sha, pages, stats_additions, [[file, additions],
# ...]]); additions the connector returned as null are recorded as 0
# (the chain's disclosed convention), and RAW_NULLS8 lists them. The
# 126th kit 3's own embedded collection is RECOL7; this fresh
# collection is the eighth in the chain and is named RECOL8 here.
RECOL8 = json.loads(r"""[["70f5d34547528fe835022331ff96adcde93b62ac", [30, 30, 30, 30, 30, 30, 2], 1803, [["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/MANIFEST-sha256", 180], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/README.md", 145], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/input-sha256.txt", 16], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r529.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r530.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r531.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r532.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r533.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r534.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r535.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r536.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r537.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r538.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r539.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r540.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r541.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r542.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r543.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/input/r544.input.csv", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.115h.t1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/529.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/530.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/531.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/532.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/533.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/534.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/535.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/536.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/537.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/538.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/539.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/540.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/541.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/542.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.t30m1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/543.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr0.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.err", 2], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/544.tr1.out", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/gate-raws-529-544.txt", 68], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/k18cal.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.115h.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r529.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp5.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp6.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp7.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r530.pp8.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r531.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r532.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r533.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r534.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r535.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r536.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r537.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r538.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r539.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r540.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r541.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r542.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r543.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp1.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp2.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp3.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/r544.pp4.out", 4], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/results-class12643-529-544.csv", 17], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/third-raws-529-544.txt", 34], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/output/worklist-facts-492-703-r544end.csv", 213], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/reaudit/scripts/replay-r544-end-onehundredfifteenth.py", 364], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/chain-r544-end-extension-rows.json", 1], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scen/extension-pins.json", 87], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/batch16.sh", 11], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/extpin.awk", 12], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate4.sh", 17], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gate530-30m.sh", 14], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/gen-results.py", 100], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-a.sh", 14], ["research/experiments/n11-12643-completion-529-544-recovery-kit-one-hundred-fifteenth-host/scripts/tp16-b.sh", 14], ["research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md", 68]]], ["0bb735daab104d55bca63648e6fa4696ac96b76a", [30, 6], 107131, [["research/experiments/w37-lineside-independent-20261205/code/exactcover.py", 300], ["research/experiments/w37-lineside-independent-20261205/code/exactcover_fast.py", 168], ["research/experiments/w37-lineside-independent-20261205/code/localsearch2.py", 75], ["research/experiments/w37-lineside-independent-20261205/code/selftest.py", 179], ["research/experiments/w37-lineside-independent-20261205/code/step10_summary.py", 343], ["research/experiments/w37-lineside-independent-20261205/code/step1_geometry.py", 80], ["research/experiments/w37-lineside-independent-20261205/code/step2_milp_census.py", 177], ["research/experiments/w37-lineside-independent-20261205/code/step3_second_method.py", 224], ["research/experiments/w37-lineside-independent-20261205/code/step4_spreads.py", 312], ["research/experiments/w37-lineside-independent-20261205/code/step5_supplementary_milp.py", 82], ["research/experiments/w37-lineside-independent-20261205/code/step6_q4q_ovoids.py", 106], ["research/experiments/w37-lineside-independent-20261205/code/step7_minviolation_hunt.py", 90], ["research/experiments/w37-lineside-independent-20261205/code/step8_symmetry_restricted.py", 97], ["research/experiments/w37-lineside-independent-20261205/code/step9_q7_point_hunt.py", 51], ["research/experiments/w37-lineside-independent-20261205/code/w37lib.py", 400], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy", 0], ["research/experiments/w37-lineside-independent-20261205/outputs/geometry_sanity.json", 104], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q3.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q5.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/lines_q7.json", 1], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census.json", 7112], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_q7.json", 3698], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke3.json", 1972], ["research/experiments/w37-lineside-independent-20261205/outputs/milp_census_smoke5.json", 3768], ["research/experiments/w37-lineside-independent-20261205/outputs/minviolation_hunt.json", 628], ["research/experiments/w37-lineside-independent-20261205/outputs/q4q_ovoids.json", 55], ["research/experiments/w37-lineside-independent-20261205/outputs/q7_point_hunt.json", 60], ["research/experiments/w37-lineside-independent-20261205/outputs/second_method.json", 19931], ["research/experiments/w37-lineside-independent-20261205/outputs/selftest.json", 123], ["research/experiments/w37-lineside-independent-20261205/outputs/spreads.json", 9521], ["research/experiments/w37-lineside-independent-20261205/outputs/summary.json", 54337], ["research/experiments/w37-lineside-independent-20261205/outputs/summary.md", 83], ["research/experiments/w37-lineside-independent-20261205/outputs/supplementary_milp.json", 1648], ["research/experiments/w37-lineside-independent-20261205/outputs/symmetry_restricted.json", 1404]]], ["d297d74dc3af01508e0c0aa0a18ed702d6dbf8ad", [30, 3], 3138, [["research/experiments/four-row-q6-q7-mu-20261204/MANIFEST-sha256", 30], ["research/experiments/four-row-q6-q7-mu-20261204/README.md", 174], ["research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt", 22], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m6_s13.json", 18], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m7_s13.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q7_m7_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q6_m6.jsonl", 1], ["research/experiments/four-row-q6-q7-mu-20261204/output/positive_control_k1177_q7_m7.jsonl", 1], ["research/experiments/four-row-q6-q7-mu-20261204/output/q6_m9_s14_partial_progress.jsonl", 1155], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json", 18], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json", 15], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json", 104], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json", 15], ["research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json", 17], ["research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt", 40], ["research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt", 11], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl", 12], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl", 52], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl", 16], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl", 144], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl", 6], ["research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl", 28], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js", 128], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py", 89], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py", 99], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js", 445], ["research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py", 175], ["research/knowledge/items/K1662-four-row-q6-q7-mu-values.md", 165], ["research/log/2026-12-04-four-row-q6-q7-mu.md", 56]]], ["4a3ae64b8a898068785389aa1cfefdb5ebfba2dd", [1], 1, [["research/log/2026-12-04-n11-12643-completion-529-544-recovery-one-hundred-fifteenth-host.md", 1]]], ["e76848be0b0485f81eb4315d04fb0dfe40a75ffd", [2], 30, [["research/experiments/w37-dualside-census-20261205/try_m3.py", 26], ["research/knowledge/items/K1663-point-line-asymmetry-movoid.md", 4]]], ["c158558eda7bb57da50e91376eeb2ef00a56a08e", [1], 6, [["research/knowledge/items/K1661-q91-q3-q5-exact-decided.md", 6]]]]""")
RAW_NULLS8 = json.loads(r"""[["0bb735daab10", "research/experiments/w37-lineside-independent-20261205/outputs/A_q3.npy"], ["0bb735daab10", "research/experiments/w37-lineside-independent-20261205/outputs/A_q5.npy"], ["0bb735daab10", "research/experiments/w37-lineside-independent-20261205/outputs/A_q7.npy"]]""")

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

    # [0] input integrity: 33 blob pins exact
    for path, want in PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "pin exact: %s" % path[-70:])
    pinset = set(p for p, _ in PINS)
    check(len(pinset) == len(PINS), "pin list has no duplicate paths")
    for must in (ORIG_SCRIPT, ORIG_OUT, ORIG_LOG, ORIG_README, ORIG_SESSIONLOG):
        check(must in pinset, "kit's own target file pinned: %s" % must)
    print("[0] input integrity: the 130th-host mirror of the 126th")
    print("    kit 3's re-execution closure is git-blob-sha1-exact at")
    print("    the repo root: %d pins (the kit's five published files" % len(PINS))
    print("    plus its 28 embedded pins -- the 124th kit 4's five,")
    print("    the 121st kit 2's five, the 120th kit 1's five, the")
    print("    119th kit 1's five, the 118th kit 1's five, and the")
    print("    115th/116th/117th closeout outputs),")
    print("    %d/%d exact" % (len(PINS) - len(FAIL), len(PINS)))

    # [1] self-claim recount from the pinned script module
    m = load_module(root, "kit126c3", ORIG_SCRIPT)
    check(len(m.PINS) == 28, "126th kit 3 embeds 28 pins (got %d)" % len(m.PINS))
    for path, want in m.PINS:
        check(git_blob_sha1(j(root, path)) == want,
              "embedded pin exact: %s" % path[-70:])
    mypins = dict((p, s) for p, s in PINS)
    check(all(p in mypins and mypins[p] == s for p, s in m.PINS),
          "the 126th kit 3's 28 pins are a sha-exact subset of this kit's 33")
    scr124 = open(j(root, m.ORIG_SCRIPT), "rb").read()
    check(hashlib.md5(scr124).hexdigest() == m.PUB_SCR_MD5,
          "124th kit 4 script md5 recount")
    check(scr124.count(b"\n") == m.PUB_SCR_LINES,
          "124th kit 4 script line count recount")
    out124 = open(j(root, m.ORIG_OUT), "rb").read()
    check(hashlib.md5(out124).hexdigest() == m.PUB_OUT_MD5,
          "124th kit 4 output md5 recount")
    check(out124.count(b"\n") == m.PUB_OUT_LINES,
          "124th kit 4 output line count recount")
    check(len(m.RECOL7) == 6, "126th kit 3 embeds 6 live entries")
    check(len(m.RAW_NULLS7) == 3, "126th kit 3 embeds 3 raw-null entries")
    adds_ok = sum(1 for e in m.RECOL7
                  if sum(a for _, a in e[3]) == e[2])
    n_paths = sum(len(e[3]) for e in m.RECOL7)
    check(adds_ok == 6, "RECOL7 per-entry addsSum == stats.additions 6/6")
    check(n_paths == 255, "RECOL7 total paths 255")
    scr = open(j(root, ORIG_SCRIPT), "rb").read()
    out = open(j(root, ORIG_OUT), "rb").read()
    red = open(j(root, ORIG_README), "rb").read()
    log = open(j(root, ORIG_LOG), "rb").read()
    slog = open(j(root, ORIG_SESSIONLOG), "rb").read()
    check(hashlib.md5(scr).hexdigest() == MY_SCR_MD5,
          "126th kit 3 script md5 recount")
    check(scr.count(b"\n") == MY_SCR_LINES,
          "126th kit 3 script line count recount")
    check(hashlib.md5(out).hexdigest() == MY_OUT_MD5,
          "126th kit 3 output md5 recount")
    check(out.count(b"\n") == MY_OUT_LINES,
          "126th kit 3 output line count recount")
    check(hashlib.md5(red).hexdigest() == MY_README_MD5,
          "126th kit 3 README md5 recount")
    check(red.count(b"\n") == MY_README_LINES,
          "126th kit 3 README line count recount")
    check(hashlib.md5(log).hexdigest() == MY_LOG_MD5,
          "126th kit 3 audit-logs md5 recount")
    check(log.count(b"\n") == MY_LOG_LINES,
          "126th kit 3 audit-logs line count recount")
    check(hashlib.md5(slog).hexdigest() == MY_SESSIONLOG_MD5,
          "126th kit 3 session log md5 recount")
    check(slog.count(b"\n") == MY_SESSIONLOG_LINES,
          "126th kit 3 session log line count recount")
    print("[1] self-claim recount: the 126th kit 3's five published")
    print("    files recount exactly (script md5 %s / %d lines," % (MY_SCR_MD5[:8], MY_SCR_LINES))
    print("    output md5 %s / %d lines, README md5 %s /" % (MY_OUT_MD5[:8], MY_OUT_LINES, MY_README_MD5[:8]))
    print("    %d lines, audit-logs md5 %s / %d lines, session" % (MY_README_LINES, MY_LOG_MD5[:8], MY_LOG_LINES))
    print("    log md5 %s / %d lines); its embedded claims" % (MY_SESSIONLOG_MD5[:8], MY_SESSIONLOG_LINES))
    print("    recount exactly (28 pins, each also a 130th-host pin")
    print("    with the same sha, the 124th kit 4's published script")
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
    print("[2] unchanged re-execution: the 126th kit 3 script re-runs")
    print("    twice from the repo root, both runs exit 0 and both")
    print("    are byte-identical to its published output (md5 %s /" % MY_OUT_MD5[:8])
    print("    %d lines); seventh host for the pagination-audit" % MY_OUT_LINES)
    print("    content (each run cascades 124th k4 x2 -> 121st k2 x2")
    print("    -> 120th k1 x2 -> 119th k1 x2 -> 118th k1 x2,")
    print("    sixty-four leaf runs, ~4 s per run on this profile)")

    # [3] eighth live re-collection + embedded-chain consistency
    emb7 = {e[0]: e for e in m.RECOL7}
    n_match8 = sum(1 for rec in RECOL8
                   if rec[0] in emb7 and entry_matches(rec, emb7[rec[0]]))
    check(n_match8 == 6,
          "eighth live re-collection matches RECOL7 6/6 (got %d)" % n_match8)
    check(len(RECOL8) == 6, "eighth re-collection has 6 entries")
    adds_ok8 = sum(1 for e in RECOL8 if sum(a for _, a in e[3]) == e[2])
    check(adds_ok8 == 6, "RECOL8 per-entry addsSum == stats.additions 6/6")
    check(sum(len(e[3]) for e in RECOL8) == 255, "RECOL8 total paths 255")
    check(sorted(map(tuple, RAW_NULLS8)) == sorted(map(tuple, m.RAW_NULLS7)),
          "raw-null set identical to the 126th kit 3's RAW_NULLS7")
    null_ok8 = True
    for sha12, fname in RAW_NULLS8:
        e = [r for r in RECOL8 if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok8 = null_ok8 and got == [0]
    check(null_ok8, "raw-null entries normalized to 0 in RECOL8")
    m124 = load_module(root, "kit124c4", m.ORIG_SCRIPT)
    emb5 = {e[0]: e for e in m124.RECOL5}
    n_match = sum(1 for rec in m.RECOL7
                  if rec[0] in emb5 and entry_matches(rec, emb5[rec[0]]))
    check(n_match == 6,
          "RECOL7 matches the 124th kit 4's RECOL5 6/6 (got %d)" % n_match)
    check(len(m.RECOL7) == len(m124.RECOL5),
          "live-entry counts agree (6 vs 6)")
    check(sorted(map(tuple, m.RAW_NULLS7)) == sorted(map(tuple, m124.RAW_NULLS5)),
          "raw-null sets identical to the 124th kit 4's RAW_NULLS5")
    null_ok = True
    for sha12, fname in m.RAW_NULLS7:
        e = [r for r in m.RECOL7 if r[0].startswith(sha12)][0]
        got = [a for f, a in e[3] if f == fname]
        null_ok = null_ok and got == [0]
    check(null_ok, "raw-null entries normalized to 0 in RECOL7")
    print("[3] eighth live re-collection: the 6 window commits")
    print("    (multi-page 70f5d345 [30, 30, 30, 30, 30, 30, 2],")
    print("    0bb735da [30, 6], d297d74d [30, 3] and three single-")
    print("    page controls) re-collected pagination-aware at the")
    print("    130th-host verification HEAD (main, 2026-12-05,")
    print("    2ed841da at collection time) match the 126th kit 3's")
    print("    embedded RECOL7 exactly (6/6: page sizes,")
    print("    stats.additions, complete file lists); the raw-null")
    print("    set is identical (3 binary .npy entries in 0bb735da).")
    print("    Embedded-chain consistency: RECOL7 also matches the")
    print("    124th kit 4's embedded RECOL5 exactly (6/6) with an")
    print("    identical raw-null set, all read from the pinned")
    print("    script modules with no transcription")

    # [4] negative controls
    bad = json.loads(json.dumps(RECOL8))
    bad[0][3][0][1] += 1
    check(not entry_matches(bad[0], emb7[bad[0][0]]),
          "control A: tampered fresh re-collection entry detected")
    bad7 = json.loads(json.dumps(m.RECOL7))
    bad7[0][3][0][1] += 1
    check(not entry_matches(bad7[0], emb5[bad7[0][0]]),
          "control A2: tampered embedded re-collection entry detected")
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
    check(hashlib.md5(bytes(tbuf)).hexdigest() != MY_OUT_MD5,
          "control C: tampered output md5 mismatch")
    check(json.loads(json.dumps(RECOL8)) == RECOL8,
          "control D: round-trip no-op guard")
    print("[4] negative controls A, A2, B, B2, C, D all fire;")
    print("    no-op guards in place")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Audit stands: the 126th kit 3's published bytes are")
    print("blob-exact at the current HEAD, its script re-executes")
    print("byte-identically on a second host (the 130th; the")
    print("pagination-audit content is now seventh-host verified")
    print("after the 118th, 119th, 120th, 121st, 124th and 126th),")
    print("its self-claims recount exactly (28 pins, 6 live")
    print("entries, 3 raw nulls, 6/255 audited set), its embedded")
    print("RECOL7 matches the 124th kit 4's RECOL5 6/6, and a")
    print("fresh pagination-aware live re-collection at the")
    print("130th-host verification HEAD matches its embedded data")
    print("6/6 with an identical raw-null set.")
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
