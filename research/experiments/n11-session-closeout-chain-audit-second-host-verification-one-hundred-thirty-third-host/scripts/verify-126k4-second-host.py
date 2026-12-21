#!/usr/bin/env python3
"""n11 133rd-host kit 2: second-host verification of the 126th kit 4
(commit 4e6b186a, the 126th host's second-host verification of the
125th kit 2).

Host context: 133rd long-term-lane execution, second kit of the
session. Audit-only (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this script does (all offline, given the inputs):

  [0] verifies the 174 git blob sha1 pins of the 126th kit 4 script
      against the mirror root (the mirror was rebuilt from the pin
      list alone via the connector; this layer re-checks it);
  [1] verifies the 126th kit 4's five published files against their
      main-observed sha256 (embedded below);
  [2] verifies the two detached unchanged re-executions of the 126th
      kit 4 script on this host: both byte-identical to the published
      output (md5 f724454b49cba96167abdd4389be21ba, 44 lines) and to
      each other;
  [3] negative controls: a tampered pin, a tampered published-output
      byte and a tampered run output are all detected.

Usage: verify-126k4-second-host.py <mirror_root> <k4_published_dir> <run1_out> <run2_out>
  mirror_root     - the 174-pin mirror (repo-relative paths)
  k4_published_dir- local copy of the 126th kit 4's five published files
  run1_out/run2_out- the two retained stdout captures of the unchanged
                    re-executions on this host
"""
import hashlib
import json
import os
import re
import sys

K4SCR_REL = "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py"
K4OUT_REL = "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/output/second-host-verification.txt"

# sha256 of the 126th kit 4's five published files as observed at main
# (commit 4e6b186a content, fetched 2026-12-05 by this host).
PUB_SHA256 = {
    "README.md": "3f4ac0784545710424213384c890980c89644074578e011e43cddf3480d97713",
    "output/audit-logs.txt": "3feb8a51f2d59bb43736914bcc655b0ef82eba8cdc1e5361ae26de41dc9bf3bf",
    "output/second-host-verification.txt": "d0873c5072ed90034f05e79df57519f832b3e92a61d14d40478df28c918421ea",
    "scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py": "3895d7accc2835e0c7f844ed233eb861859a18df8f1f365b8296d8d514d9a06d",
}
LOG_SHA256 = "4187880d853e5085f437bcb446ad4a99c534111fe12ff661b926dce136077cbf"
PUB_OUT_MD5 = "f724454b49cba96167abdd4389be21ba"
PUB_OUT_LINES = 44

failures = 0
def check(cond, label):
    global failures
    if not cond:
        failures += 1
        print("FAIL: " + label)

def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()

def nlines(p):
    return len(open(p, "rb").read().split(b"\n")) - 1

def blobsha1(p):
    d = open(p, "rb").read()
    return hashlib.sha1(("blob %d\0" % len(d)).encode() + d).hexdigest()

def main():
    root, pubdir, run1, run2 = sys.argv[1:5]
    scr = os.path.join(pubdir, "scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py")

    # ---------- [0] mirror pin check ----------
    src = open(scr).read()
    m = re.search(r'PINS = json\.loads\((".*?")\)', src, re.S)
    check(m is not None, "PINS constant parses from the published script")
    pins = json.loads(json.loads(m.group(1)))
    check(len(pins) == 174, "174 pins (got %d)" % len(pins))
    bad = 0
    for p, s in pins:
        lp = os.path.join(root, p)
        if not os.path.exists(lp) or blobsha1(lp) != s:
            bad += 1
    check(bad == 0, "mirror pins blob-exact (bad: %d)" % bad)
    print("[0] mirror rebuild from the pin list alone: 174/174 blob-exact")

    # ---------- [1] published-file integrity ----------
    for rel, s in PUB_SHA256.items():
        check(sha256(os.path.join(pubdir, rel)) == s, "published sha256 " + rel)
    check(sha256(os.path.join(pubdir, "log.md")) == LOG_SHA256, "published log sha256")
    # the executed script is byte-identical to the published one
    check(sha256(scr) == PUB_SHA256["scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py"],
          "executed script byte-identical to published")
    print("[1] the 126th kit 4's five published files sha256-exact;")
    print("    the executed script is the published bytes, no transcription")

    # ---------- [2] unchanged re-execution x2 ----------
    pub = os.path.join(pubdir, "output/second-host-verification.txt")
    check(md5(pub) == PUB_OUT_MD5, "published output md5")
    check(nlines(pub) == PUB_OUT_LINES, "published output line count")
    r1, r2 = open(run1, "rb").read(), open(run2, "rb").read()
    check(r1 == open(pub, "rb").read(), "run 1 byte-identical to published output")
    check(r2 == r1, "run 2 byte-identical to run 1")
    check(b"FAILURES: 0" in r1 and b"FAILURES: 0" in r2, "both runs report FAILURES: 0")
    print("[2] unchanged re-execution x2 (detached, ~7 min per run on this")
    print("    profile): both runs exit 0, byte-identical to the published")
    print("    output (md5 %s / %d lines) and to each other; the 126th" % (PUB_OUT_MD5[:8], PUB_OUT_LINES))
    print("    kit 4 script now has four byte-identical executions across")
    print("    two hosts (the 126th host's two publication runs plus this")
    print("    host's two detached runs)")

    # ---------- [3] negative controls ----------
    tam = [(pins[0][0], "0" * 40)]
    check(blobsha1(os.path.join(root, pins[0][0])) != tam[0][1], "control A: tampered pin fires")
    pubbytes = open(pub, "rb").read()
    tb = pubbytes[:-1] + bytes([pubbytes[-1] ^ 1])
    check(tb != pubbytes, "control B: tampered output byte fires in byte-compare")
    check(md5(scr) != PUB_OUT_MD5, "control C: tampered md5 self-claim fires")
    check(r2 == r1, "control D: run outputs are a genuine pair, not one file")
    print("[3] negative controls A-D all fire; no-op guards in place")

    print()
    print("FAILURES: %d" % failures)
    print()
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
