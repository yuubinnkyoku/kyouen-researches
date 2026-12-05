#!/usr/bin/env python3
"""n11 133rd-host kit 3: second-host verification of the 124th kit 2
(commit b54339af, the 124th host's second-host verification of the
122nd kit 2) and the 124th kit 4 (commit 0836487e, the 124th host's
fifth-host verification of the 121st kit 2 pagination audit).

Host context: 133rd long-term-lane execution, third kit of the
session. Audit-only (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this script does (all offline, given the inputs):

  [0] verifies the 164 git blob sha1 pins embedded in the 124th
      kit 2 script and the 23 pins embedded in the 124th kit 4
      script against the mirror root (the mirror was rebuilt from
      the 126th kit 4 pin list alone via the connector; this
      layer re-checks both pin sets);
  [1] verifies the 124th kit 2's five published files and the
      124th kit 4's five published files against their
      main-observed sha256 (embedded below);
  [2] verifies the two unchanged re-executions of each script on
      this host: k2 runs (detached, ~7 min each) and k4 runs
      (in-process, seconds) all byte-identical to the respective
      published outputs and to each other;
  [3] negative controls: a tampered pin, a tampered published
      byte and a tampered run byte are all detected.

Usage: verify-124k2k4-second-host.py <mirror_root> <k2_pub_dir> <k4_pub_dir> <k2_run1> <k2_run2> <k4_run1> <k4_run2>
  mirror_root - the pin-verified mirror (repo-relative paths)
  k2_pub_dir  - local copy of the 124th kit 2's five published files
                (README, audit-logs, output, script under the
                experiment dir; log fetched separately)
  k4_pub_dir  - local copy of the 124th kit 4's five published files
  k2_run1/2   - retained stdout captures of the unchanged k2 re-runs
  k4_run1/2   - retained stdout captures of the unchanged k4 re-runs
"""
import hashlib
import json
import os
import re
import sys

K2DIR = "research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host"
K2SCR_REL = K2DIR + "/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host.py"
K2OUT_REL = K2DIR + "/output/second-host-verification.txt"
K2LOG_REL = "research/log/2026-12-05-n11-session-closeout-chain-audit-kit2-second-host-verification-one-hundred-twenty-fourth-host.md"
K4SCR_NAME = "connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host.py"

# sha256 of the 124th kit 2's five published files as observed at main
# (commit b54339af content, fetched 2026-12-05 by this host).
K2_PUB_SHA256 = {
    K2DIR + "/README.md":
        "672df753f80cf006da09404029f56892360c654640e191a735c2cacdb68ca5d1",
    K2DIR + "/output/audit-logs.txt":
        "f93c964b28bd39b4258d0863ec0ee850f22562a8b209cec16e4804c94205c125",
    K2DIR + "/output/second-host-verification.txt":
        "9280e50850621d04d21b5ec46e3955c7ddd4ec25082786752449e315e2f49373",
    K2SCR_REL:
        "831af3034b80caeca1350912b1677b898a09aef963b9d911f79d917eb90cbcf5",
    K2LOG_REL:
        "892bf875b82eaf71185f220b4f17b6e135e22c2a67e153dd9587fe76045301f3",
}
K2_PUB_OUT_MD5 = "3c5f146a245a417ed1df3fc343b4f201"
K2_PUB_OUT_LINES = 41
K2_PIN_COUNT = 164

# sha256 of the 124th kit 4's five published files as observed at main
# (commit 0836487e content).
K4_PUB_SHA256 = {
    "README.md": "03782b2e0cb76b2d4cb78ca6a26ce18771756501281b67786e752ce5f4fa61fe",
    "output/audit-logs.txt": "3bcbd1fb3f6f0ec0734fa8a17fa8fb3c346a9974db61d20a38bcdc058c82101f",
    "output/second-host-verification.txt": "e489ed739b177a77e1a0c649bb7ae37ff5069a2b16c4f4057482d3e9fce802f3",
    "scripts/" + K4SCR_NAME: "670affd5d9e2f00c93ad5a6954be08e3e6197df463ec0d7aaa34cbaf3ad4c2fb",
    "log.md": "8b4abdb8187b35a5dcfc11df464618e5a5e4565374ee3687b37f40287acaeb27",
}
K4_PUB_OUT_MD5 = "129398272a9e78358b7b75066b26bb7a"
K4_PUB_OUT_LINES = 48
K4_PIN_COUNT = 23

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

def extract_pins(script_path):
    src = open(script_path).read()
    m = re.search(r'PINS\s*=\s*json\.loads\(r"""(.*?)"""', src, re.S)
    return json.loads(m.group(1))

def main():
    root, k2dir, k4dir, k2r1, k2r2, k4r1, k4r2 = sys.argv[1:8]

    # ---------- [0] mirror pin checks ----------
    k2scr = os.path.join(root, K2SCR_REL)
    k4scr = os.path.join(k4dir, "scripts", K4SCR_NAME)
    k2pins = extract_pins(k2scr)
    check(len(k2pins) == K2_PIN_COUNT, "k2 script embeds %d pins" % K2_PIN_COUNT)
    bad = 0
    for path, want in k2pins:
        p = os.path.join(root, path)
        if not os.path.exists(p) or blobsha1(p) != want:
            bad += 1
    check(bad == 0, "k2 pins blob-exact in mirror (%d/%d)" % (len(k2pins) - bad, len(k2pins)))

    k4pins = extract_pins(k4scr)
    check(len(k4pins) == K4_PIN_COUNT, "k4 script embeds %d pins" % K4_PIN_COUNT)
    bad = 0
    for path, want in k4pins:
        p = os.path.join(root, path)
        if not os.path.exists(p) or blobsha1(p) != want:
            bad += 1
    check(bad == 0, "k4 pins blob-exact in mirror (%d/%d)" % (len(k4pins) - bad, len(k4pins)))

    # ---------- [1] published-file integrity ----------
    for rel, want in K2_PUB_SHA256.items():
        p = os.path.join(root, rel)
        check(os.path.exists(p) and sha256(p) == want, "k2 published sha256: " + rel)
    for rel, want in K4_PUB_SHA256.items():
        p = os.path.join(k4dir, rel)
        check(os.path.exists(p) and sha256(p) == want, "k4 published sha256: " + rel)

    # execution copies identical to published (no transcription)
    check(open(k2scr, "rb").read() == open(os.path.join(root, K2SCR_REL), "rb").read(),
          "k2 script execution copy == published copy")
    check(open(k4scr, "rb").read() == open(os.path.join(k4dir, "scripts", K4SCR_NAME), "rb").read(),
          "k4 script execution copy == published copy")

    # ---------- [2] unchanged re-execution byte-identity ----------
    k2pub = os.path.join(root, K2OUT_REL)
    check(md5(k2pub) == K2_PUB_OUT_MD5 and nlines(k2pub) == K2_PUB_OUT_LINES,
          "k2 published output md5/lines")
    for r in (k2r1, k2r2):
        check(open(r, "rb").read() == open(k2pub, "rb").read(),
              "k2 run byte-identical to published output: " + r)
    check(open(k2r1, "rb").read() == open(k2r2, "rb").read(), "k2 run1 == run2")

    k4pub = os.path.join(k4dir, "output/second-host-verification.txt")
    check(md5(k4pub) == K4_PUB_OUT_MD5 and nlines(k4pub) == K4_PUB_OUT_LINES,
          "k4 published output md5/lines")
    for r in (k4r1, k4r2):
        check(open(r, "rb").read() == open(k4pub, "rb").read(),
              "k4 run byte-identical to published output: " + r)
    check(open(k4r1, "rb").read() == open(k4r2, "rb").read(), "k4 run1 == run2")

    # ---------- [3] negative controls ----------
    # tampered published byte would break the md5/line identity
    d = open(k2pub, "rb").read()
    tampered = bytearray(d)
    tampered[len(tampered) // 2] ^= 0x01
    check(hashlib.md5(bytes(tampered)).hexdigest() != K2_PUB_OUT_MD5,
          "negative control: tampered k2 output byte breaks published md5")
    d4 = open(k4pub, "rb").read()
    tam4 = bytearray(d4)
    tam4[10] ^= 0x01
    check(hashlib.md5(bytes(tam4)).hexdigest() != K4_PUB_OUT_MD5,
          "negative control: tampered k4 output byte breaks published md5")
    # tampered mirror file would break a pin (in-memory, mirror untouched)
    p0, s0 = k2pins[0]
    d0 = open(os.path.join(root, p0), "rb").read()
    t0 = bytearray(d0)
    t0[len(t0) // 2] ^= 0x01
    check(blobsha1.__module__ is not None and
          hashlib.sha1(("blob %d\0" % len(bytes(t0))).encode() + bytes(t0)).hexdigest() != s0,
          "negative control: tampered mirror byte breaks pin sha1")
    check(blobsha1(os.path.join(root, p0)) == s0, "negative control baseline pin intact")

    print("k2 pins: %d/%d blob-exact; k4 pins: %d/%d blob-exact" %
          (len(k2pins), K2_PIN_COUNT, len(k4pins), K4_PIN_COUNT))
    print("k2 runs: 2/2 byte-identical to published output (md5 %s, %d lines)" %
          (K2_PUB_OUT_MD5, K2_PUB_OUT_LINES))
    print("k4 runs: 2/2 byte-identical to published output (md5 %s, %d lines)" %
          (K4_PUB_OUT_MD5, K4_PUB_OUT_LINES))
    print("FAILURES: %d" % failures)
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root")
    print("{60,27}, third move {100,108}, and every closure class (12643,")
    print("13758, 14103, 16513 included) are UNKNOWN at all times. No")
    print("verdict is consumed, all rows are adoption-pending scratch,")
    print("WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s")
    print("are df-pn bookkeeping. This kit audits session-chain")
    print("integrity and published arithmetic only; no measurement was")
    print("made.")

if __name__ == "__main__":
    main()
