#!/usr/bin/env python3
"""Third-party (1115z session) rerun verification of the 1110z xcheck kit
(n11-1050z-laneside-addendum-thirdparty-xcheck-1110z-20261212), which
itself verified the 1050z raw-record addendum kit.

Checks (all against the published 1110z kit, resolved from
XCHECK1110Z_DIR, default: this kit's input/1110z/):
  R1  1110z kit MANIFEST-sha256 rehash (6 entries).
  R2  1110z blobsha pins (scripts/blobsha-pins-1110z.json, 146 entries)
      vs the 1050z kit resolved from REPO1050Z_DIR (default: this kit's
      input/1050z/). This is an INDEPENDENT recomputation: the pins are
      checked against a 1050z kit copy that was itself fetch-back
      verified against the repo (146/146 git blob SHA) at publish time.
  R3  rerun of the 1110z verifier (scripts/verify_xcheck_1110z.py),
      twice: exit 0 both, run1 == run2 byte-identical, body (headers
      excl) == the published output/verify-run-1110z-{1,2}.txt modulo
      X4 (SKIP here: no 1015z kit in input/; the published X4 pass is
      corroborated transitively by R2 + the 1050z kit's own
      provenance pins).
  R4  the 1110z kit's output/1050z-exactpath-rerun.txt is byte-identical
      to the 1050z kit's published
      output/verify-run-1050z-selfcontained-1.txt.

Deterministic: two consecutive runs print byte-identical stdout.
"""
import hashlib
import json
import os
import subprocess
import sys

OK = BAD = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


def sha256f(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def blobsha(p):
    data = open(p, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


HERE = os.path.dirname(os.path.abspath(__file__))
X = os.environ.get("XCHECK1110Z_DIR", os.path.join(HERE, "..", "input", "1110z"))
K1050 = os.environ.get("REPO1050Z_DIR", os.path.join(HERE, "..", "input", "1050z"))
print(f"# XCHECK1110Z_DIR={os.path.abspath(X)}")
print(f"# REPO1050Z_DIR={os.path.abspath(K1050)}")

# R1: manifest rehash
n = okc = 0
for line in open(os.path.join(X, "MANIFEST-sha256")):
    line = line.strip()
    if not line:
        continue
    sha, path = line.split("  ", 1)
    n += 1
    if sha256f(os.path.join(X, path)) == sha:
        okc += 1
    else:
        print("BAD  R1 manifest mismatch " + path)
rep(okc == n and n == 6, f"R1 1110z kit MANIFEST rehash {okc}/{n} (expect 6)")

# R2: pins vs local 1050z kit
pins = json.load(open(os.path.join(X, "scripts", "blobsha-pins-1110z.json")))
okc = n = 0
for rel, sha in pins.items():
    n += 1
    p = os.path.join(K1050, rel)
    if os.path.exists(p) and blobsha(p) == sha:
        okc += 1
    else:
        print(f"BAD  R2 pin mismatch {rel}")
rep(okc == n and n == 146, f"R2 1110z pins vs 1050z kit {okc}/{n} (expect 146)")

# R3: rerun the 1110z verifier twice
v = os.path.join(X, "scripts", "verify_xcheck_1110z.py")
env = dict(os.environ)
env["REPO1050Z_DIR"] = os.path.abspath(K1050)
runs = []
for i in (1, 2):
    r = subprocess.run([sys.executable, v], env=env, capture_output=True, text=True)
    rep(r.returncode == 0, f"R3 1110z verifier run{i} exit 0 (got {r.returncode})")
    runs.append(r.stdout)
rep(runs[0] == runs[1], "R3 rerun run1 == run2 (byte-identical, incl headers)")
pub1 = open(os.path.join(X, "output", "verify-run-1110z-1.txt")).read()
pub2 = open(os.path.join(X, "output", "verify-run-1110z-2.txt")).read()


def body(t):
    # drop the 2 path-echo header lines and the X4 line + final tally
    # (X4 SKIPs here: no 1015z kit); compare the invariant core.
    keep = []
    for ln in t.splitlines():
        if ln.startswith("# KIT") or ln.startswith("XCHECK1110Z_OK="):
            continue
        if ln.startswith("OK   X4") or ln.startswith("SKIP X4"):
            continue
        keep.append(ln)
    return keep


rep(body(runs[0]) == body(pub1), "R3 rerun body == published verify-run-1110z-1 (headers/X4 excl)")
rep(body(pub1) == body(pub2), "R3 published run1 body == run2 body (headers/X4 excl)")

# R4: exactpath rerun vs published 1050z transcript
exact = open(os.path.join(X, "output", "1050z-exactpath-rerun.txt"), "rb").read()
sc1 = open(os.path.join(K1050, "output", "verify-run-1050z-selfcontained-1.txt"), "rb").read()
rep(exact == sc1, "R4 1110z exactpath rerun == 1050z published selfcontained-1 (byte-identical)")

print(f"XCHECKRERUN1115Z_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
