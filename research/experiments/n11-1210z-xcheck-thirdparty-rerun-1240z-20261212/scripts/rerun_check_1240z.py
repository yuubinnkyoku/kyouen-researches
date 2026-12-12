#!/usr/bin/env python3
"""rerun_check_1240z.py -- third-party rerun verification of the 1210z
xcheck kit (n11-1155z-addenda-thirdparty-xcheck-1210z-20261212), closing
the mutual verification loop (1155z published -> 1210z verified -> this
rerun re-verifies the verifier). Precedent: the 1115z rerun of the 1110z
kit (n11-1110z-xcheck-thirdparty-rerun-1115z-20261212).

Axes:
  R1  re-hash every entry of the transported 1210z MANIFEST-sha256
      (31 pins) against the transported files.
  R2  rerun the transported scripts/xcheck_1210z.py twice; assert the
      two runs are byte-identical AND byte-identical to the published
      transcript output/xcheck-run-1210z-1.txt.
  R3  the final tally is exactly XCHECK1210Z_OK=37 BAD=0 SKIP=1.

Deterministic, stdlib only. Exit 0 iff BAD == 0. Requires the knowledge
mount (the 1210z script's X2/X4/X5 axes read it); without the mount the
1210z script itself degrades to NOTE+skip, which would break R2/R3
byte-identity, so this kit is mount-mode only."""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
PUB = os.path.join(KIT, "input", "xcheck-1210z-published")

OK = BAD = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# R1: MANIFEST re-hash
pins = 0
for line in open(os.path.join(PUB, "MANIFEST-sha256")):
    line = line.strip()
    if not line:
        continue
    sha, rel = line.split("  ", 1)
    p = os.path.join(PUB, rel)
    pins += 1
    if not os.path.exists(p):
        rep(False, "R1 missing transported file %s" % rel)
    else:
        got = sha256(p)
        if got != sha:
            rep(False, "R1 pin mismatch %s" % rel)
rep(pins == 31, "R1 re-hashed %d/31 transported pins, all match" % pins)

# R2: rerun twice, compare with each other and with the published transcript
runs = []
for i in (1, 2):
    r = subprocess.run([sys.executable, os.path.join(PUB, "scripts", "xcheck_1210z.py")],
                       capture_output=True, text=True, cwd=KIT)
    runs.append((r.returncode, r.stdout))
    rep(r.returncode == 0, "R2 rerun %d exit 0" % i)
pub = open(os.path.join(PUB, "output", "xcheck-run-1210z-1.txt")).read()
rep(runs[0][1] == runs[1][1], "R2 rerun pair byte-identical")
rep(runs[0][1] == pub, "R2 rerun body byte-identical to the published transcript xcheck-run-1210z-1.txt")

# R3: tally
rep(runs[0][1].rstrip().endswith("XCHECK1210Z_OK=37 BAD=0 SKIP=1"),
    "R3 final tally XCHECK1210Z_OK=37 BAD=0 SKIP=1")

print("RERUN1240Z_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
