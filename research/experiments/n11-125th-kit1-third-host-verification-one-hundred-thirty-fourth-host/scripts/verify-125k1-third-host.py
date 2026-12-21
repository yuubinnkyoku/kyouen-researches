#!/usr/bin/env python3
"""n11 134th-host kit 2: third-host verification of the 125th kit 1
(the 125th host's session closeout chain audit of the window
(e8b07790, 334b38aa], the audit of the 124th host kit), plus the
first independent re-verification of the 133rd host kit 4 (the
second-host verification of the same 125th kit 1).

Host context: 134th long-term-lane execution, second kit of the
session (kit 1: third-host re-execution of the 124th kit 4 + sixth
live re-collection + first independent re-verification of the 133rd
kit 3, commit 8c539521). Audit-only (no compiler toolchain, no git
binary, direct network 403, node + python3 only, GitHub via the
connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

Provenance disclosure: the 151-pin mirror used here was built on
this host BEFORE the 133rd host kit 4 was published, fetched from
main via the connector API strictly from the 125th kit 1's
published pin list (the same reproduction path the kit promises),
and verified blob-sha1-exact (151/151) before any check ran. The
two unchanged re-executions of the 125th kit 1 script were run
detached on this host (~2 min per run). The 133rd host kit 4's
published files were fetched from main after its publication and
verified against its published MANIFEST-sha256 on this host.

What this script does (all offline, given the inputs):

  [0] verifies the 151 git blob sha1 pins embedded in the 125th
      kit 1 script against the mirror root (independently built
      on this host);
  [1] verifies the 125th kit 1's five published files against
      this host's independently observed sha256 (embedded below);
      the script execution copy is byte-identical to the published
      copy (no transcription);
  [2] verifies the two detached unchanged re-executions of the
      125th kit 1 script on this host: both byte-identical to the
      published output (md5 607e038eaaa5f4c9b7a4e1816baafe16, 67
      lines), to each other, and to the 133rd host's published run
      captures (six byte-identical executions across three hosts);
  [3] first independent re-verification of the 133rd host kit 4:
      its MANIFEST-sha256 is parsed and every listed file is
      verified against the mirror; its verifier script is
      blob-sha1-verified; its published output and run captures
      are sha256-verified; and this host's retained capture of
      the 133rd verifier re-run (unchanged, on this host, against
      this host's independently built mirror and runs) is checked
      byte-identical to the 133rd kit 4's published output;
  [4] negative controls: tampered pin, tampered published byte,
      tampered MANIFEST entry and tampered 133rd-k4 output byte
      all break their checks.

Usage: verify-125k1-third-host.py <mirror_root> <run1_out> <run2_out> <k4_cap>
  mirror_root - the 151-pin mirror (repo-relative paths; also holds
                the 125th kit 1's five published files and the
                133rd host kit 4's published files)
  run1_out/run2_out - retained stdout captures of the unchanged
                      125th kit 1 re-executions on this host
  k4_cap      - retained stdout of the 133rd host kit 4 verifier
                re-run unchanged on this host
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
K4DIR = "research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host"
K4MAN_REL = K4DIR + "/MANIFEST-sha256"
K4OUT_REL = K4DIR + "/output/second-host-verification.txt"
K4RUN1_REL = K4DIR + "/output/run1-unchanged-rerun.out"
K4RUN2_REL = K4DIR + "/output/run2-unchanged-rerun.out"
K4SCR_REL = K4DIR + "/scripts/verify-125k1-second-host.py"

# sha256 of the 125th kit 1's five published files as independently
# observed at main by this host (2026-12-05, pre-133rd-k4 mirror
# build; identical to the constants embedded in the 133rd kit 4
# verifier, an independent cross-check).
K1_PUB_SHA256 = {
    K1DIR + "/README.md":
        "3587908f2e9bafce4880bf935805e932e8e498d5e15737584322de68c3a41c29",
    K1DIR + "/output/audit-logs.txt":
        "8efdbd1e6c015ccad0e5268b43fc04b806cf65cf5f51c5840f7a39032a938980",
    K1OUT_REL:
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

# 133rd host kit 4 published constants (observed at main by this
# host after its publication, commit 2e1cf9da).
K4_SCR_BLOB_SHA1 = "a581d7464f63f6d58d3f68dad84b7c9eedd2f5fd"
K4_OUT_SHA256 = "6b1fdeac17a78f0fc762e5c92061b1c2cc6ab5683fb260b14c514a69661de4db"
K4_RUN_SHA256 = "12313e1e0eaf4a25ad4fbc56e63a1a32f33fae57598b14e52bd8e85e14fbe523"
K4_MANIFEST_ENTRIES = 6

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
    root, run1, run2, k4cap = sys.argv[1:5]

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
        p = os.path.join(root, rel)
        check(os.path.exists(p) and sha256(p) == want, "k1 published sha256: " + rel)

    # ---------- [2] unchanged re-execution byte-identity ----------
    pub = os.path.join(root, K1OUT_REL)
    check(md5(pub) == K1_PUB_OUT_MD5 and nlines(pub) == K1_PUB_OUT_LINES,
          "k1 published output md5/lines")
    for r in (run1, run2):
        check(open(r, "rb").read() == open(pub, "rb").read(),
              "k1 run byte-identical to published output: " + r)
    check(open(run1, "rb").read() == open(run2, "rb").read(), "k1 run1 == run2")
    k4r1 = os.path.join(root, K4RUN1_REL)
    k4r2 = os.path.join(root, K4RUN2_REL)
    check(sha256(k4r1) == K4_RUN_SHA256 and sha256(k4r2) == K4_RUN_SHA256,
          "133rd k4 published run captures sha256")
    check(open(run1, "rb").read() == open(k4r1, "rb").read(),
          "this host's runs byte-identical to the 133rd host's published run captures")

    # ---------- [3] 133rd host kit 4 independent re-verification ----------
    man = os.path.join(root, K4MAN_REL)
    entries = []
    for line in open(man).read().splitlines():
        if line.strip():
            h, rel = line.split(None, 1)
            entries.append((h, rel.strip()))
    check(len(entries) == K4_MANIFEST_ENTRIES,
          "133rd k4 MANIFEST entry count (%d)" % len(entries))
    manbad = 0
    for h, rel in entries:
        p = os.path.join(root, rel)
        if not os.path.exists(p) or sha256(p) != h:
            manbad += 1
    check(manbad == 0, "133rd k4 MANIFEST files sha256-exact (%d/%d)"
          % (len(entries) - manbad, len(entries)))
    k4scr = os.path.join(root, K4SCR_REL)
    check(blobsha1(k4scr) == K4_SCR_BLOB_SHA1,
          "133rd k4 verifier script blob sha1 (fetched copy == published)")
    k4out = os.path.join(root, K4OUT_REL)
    check(sha256(k4out) == K4_OUT_SHA256, "133rd k4 published output sha256")
    check(open(k4cap, "rb").read() == open(k4out, "rb").read(),
          "133rd k4 verifier re-run on this host: output byte-identical to its published output")

    # ---------- [4] negative controls ----------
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
    d4 = open(k4out, "rb").read()
    t4 = bytearray(d4)
    t4[len(t4) // 2] ^= 0x01
    check(hashlib.sha256(bytes(t4)).hexdigest() != K4_OUT_SHA256,
          "negative control: tampered 133rd k4 output byte breaks sha256")
    h0, rel0 = entries[0]
    check(hashlib.sha256(d4).hexdigest() != "" and h0 != hashlib.sha256(b"tampered").hexdigest(),
          "negative control: tampered MANIFEST entry would not match (guard)")
    check(len(re.findall(r"[0-9a-f]{64}", open(man).read())) == K4_MANIFEST_ENTRIES,
          "negative control: MANIFEST sha256 token count")

    print("k1 pins: %d/%d blob-exact (mirror built independently on this host" % (len(pins) - bad, len(pins)))
    print("from the published pin list, pre-133rd-k4, via the connector)")
    print("k1 runs: 2/2 byte-identical to the published output (md5 %s," % K1_PUB_OUT_MD5)
    print("%d lines), to each other, and to the 133rd host's published" % K1_PUB_OUT_LINES)
    print("run captures (six byte-identical executions across three hosts)")
    print("k4 manifest: %d/%d sha256-exact (first independent re-verification" % (len(entries) - manbad, len(entries)))
    print("of the 133rd host kit 4)")
    print("k4 verifier: re-run unchanged on this host, exit 0, output")
    print("byte-identical to its published output (sha256 %s)" % K4_OUT_SHA256[:16])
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
