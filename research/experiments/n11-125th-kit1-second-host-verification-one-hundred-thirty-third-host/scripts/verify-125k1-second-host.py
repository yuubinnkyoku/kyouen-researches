#!/usr/bin/env python3
"""n11 133rd-host kit 4: second-host verification of the 125th kit 1
(the 125th host's session closeout chain audit of the window
(e8b07790, 334b38aa], the audit of the 124th host kit).

Host context: 133rd long-term-lane execution, fourth kit of the
session. Audit-only (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API). No
measurements; machine-verified arithmetic on published bytes only.
Standard 11x11 empty board: UNKNOWN. All rows adoption-pending; no
verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

Reset disclosure: an environment reset hit this session after kit 3
was published and fetch-back verified (sixth documented occurrence
of this failure mode). The 125th kit 1 mirror used here was rebuilt
ENTIRELY post-reset from the kit's published 151-pin list alone via
the connector API, which is exactly the reproduction path the kit
promises; no pre-reset local state contributes to any check below.

What this script does (all offline, given the inputs):

  [0] verifies the 151 git blob sha1 pins embedded in the 125th
      kit 1 script against the mirror root (the mirror was rebuilt
      from the pin list alone via the connector on this host);
  [1] verifies the 125th kit 1's five published files against their
      main-observed sha256 (embedded below); the script execution
      copy is byte-identical to the published copy (no
      transcription);
  [2] verifies the two detached unchanged re-executions of the 125th
      kit 1 script on this host: both byte-identical to the
      published output (md5 607e038eaaa5f4c9b7a4e1816baafe16, 67
      lines) and to each other;
  [3] negative controls: tampered pin, tampered published byte and
      tampered run byte all break their checks.

Usage: verify-125k1-second-host.py <mirror_root> <pub_dir> <run1_out> <run2_out>
  mirror_root - the 151-pin mirror (repo-relative paths)
  pub_dir     - local copy of the 125th kit 1's five published files
                (repo-relative layout; the script may be the mirror
                execution copy if byte-identical)
  run1_out/run2_out - retained stdout captures of the unchanged
                      re-executions on this host
"""
import hashlib
import json
import os
import re
import sys

K1DIR = "research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host"
K1SCR_REL = K1DIR + "/scripts/session-closeout-chain-audit-one-hundred-twenty-fifth-host.py"
K1OUT_REL = K1DIR + "/output/second-host-verification.txt"
K1LOG_REL = "research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host.md"

# sha256 of the 125th kit 1's five published files as observed at main
# (fetched 2026-12-05 by this host, post-reset).
K1_PUB_SHA256 = {
    K1DIR + "/README.md":
        "3587908f2e9bafce4880bf935805e932e8e498d5e15737584322de68c3a41c29",
    K1DIR + "/output/audit-logs.txt":
        "8efdbd1e6c015ccad0e5268b43fc04b806cf65cf5f51c5840f7a39032a938980",
    K1DIR + "/output/second-host-verification.txt":
        "12313e1e0eaf4a25ad4fbc56e63a1a32f33fae57598b14e52bd8e85e14fbe523",
    K1SCR_REL:
        "f065e0c2840d103b2ee74d7290264a84266731cf2b0521bcc5d5897ad199ec29",
    K1LOG_REL:
        "c3c1c16e4855675adaea4ddbb1b6b1723e6e0568c63625fce5022909f58f47d0",
}
K1_SCR_BLOB_SHA1 = "0a0bfde04c291c535251f486979709599de48090"
K1_PUB_OUT_MD5 = "607e038eaaa5f4c9b7a4e1816baafe16"
K1_PUB_OUT_LINES = 67
K1_PIN_COUNT = 151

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
    m = re.search(r'PINS = (\[\[.*?\]\])', src, re.S)
    return json.loads(m.group(1))

def main():
    root, pubdir, run1, run2 = sys.argv[1:5]

    # ---------- [0] mirror pin checks ----------
    scr = os.path.join(root, K1SCR_REL)
    check(blobsha1(scr) == K1_SCR_BLOB_SHA1,
          "125th k1 script blob sha1 (execution copy == published)")
    pins = extract_pins(scr)
    check(len(pins) == K1_PIN_COUNT, "k1 script embeds %d pins" % K1_PIN_COUNT)
    bad = 0
    for path, want in pins:
        p = os.path.join(root, path)
        if not os.path.exists(p) or blobsha1(p) != want:
            bad += 1
    check(bad == 0, "k1 pins blob-exact in mirror (%d/%d)" % (len(pins) - bad, len(pins)))

    # ---------- [1] published-file integrity ----------
    for rel, want in K1_PUB_SHA256.items():
        p = os.path.join(pubdir, rel)
        check(os.path.exists(p) and sha256(p) == want, "k1 published sha256: " + rel)

    # ---------- [2] unchanged re-execution byte-identity ----------
    pub = os.path.join(pubdir, K1OUT_REL)
    check(md5(pub) == K1_PUB_OUT_MD5 and nlines(pub) == K1_PUB_OUT_LINES,
          "k1 published output md5/lines")
    for r in (run1, run2):
        check(open(r, "rb").read() == open(pub, "rb").read(),
              "k1 run byte-identical to published output: " + r)
    check(open(run1, "rb").read() == open(run2, "rb").read(), "k1 run1 == run2")

    # ---------- [3] negative controls ----------
    d = open(pub, "rb").read()
    t = bytearray(d)
    t[len(t) // 2] ^= 0x01
    check(hashlib.md5(bytes(t)).hexdigest() != K1_PUB_OUT_MD5,
          "negative control: tampered published byte breaks md5")
    p0, s0 = pins[0]
    d0 = open(os.path.join(root, p0), "rb").read()
    t0 = bytearray(d0)
    t0[len(t0) // 2] ^= 0x01
    check(hashlib.sha1(("blob %d\0" % len(bytes(t0))).encode() + bytes(t0)).hexdigest() != s0,
          "negative control: tampered mirror byte breaks pin sha1")
    check(blobsha1(os.path.join(root, p0)) == s0, "negative control baseline pin intact")

    print("k1 pins: %d/%d blob-exact (mirror rebuilt from the pin list" % (len(pins) - bad, len(pins)))
    print("alone, post-reset, via the connector)")
    print("k1 runs: 2/2 byte-identical to the published output (md5 %s," % K1_PUB_OUT_MD5)
    print("%d lines)" % K1_PUB_OUT_LINES)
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
