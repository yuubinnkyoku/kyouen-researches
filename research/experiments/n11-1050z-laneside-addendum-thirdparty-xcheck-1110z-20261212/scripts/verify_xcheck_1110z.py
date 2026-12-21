#!/usr/bin/env python3
"""Third-party (1110z session) verification of the 1050z raw-record
addendum kit (n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212),
which discharged OB-e (r6884 == r912) live and re-checked all landed rows.

Checks:
  X1  kit MANIFEST-sha256 rehash (145 entries).
  X2  git blob SHA transport provenance: all 146 kit files vs the
      pinned table (scripts/blobsha-pins-1110z.json).
  X3  kit verifier (sha256 2d94819e..., byte-identical to the 1015z kit
      verifier) rerun in self-contained mode, twice: exit 0, run1 ==
      run2, both == the kit's published
      output/verify-run-1050z-selfcontained-{1,2}.txt modulo the
      absolute path-echo comment lines, FINAL
      `FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4`.
  X4  cross-kit lineage identity: the 128 input files shared with the
      1015z raw-record addendum kit (lane20417 r6849/r6851/r6869/r6876,
      lane20423 r6907/r6909, all 80 partners) byte-equal between the
      two published kits.

The 1050z kit directory is resolved from env REPO1050Z_DIR or, in a
repo checkout, from the repo root. The 1015z kit likewise via
REPO1015Z_DIR. Deterministic: two consecutive runs print byte-identical
stdout (all path echoes are normalized to basename markers).
"""
import hashlib
import json
import os
import subprocess
import sys

OK = BAD = SKIP = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


def sha256f(p):
    h = hashlib.sha256()
    h.update(open(p, "rb").read())
    return h.hexdigest()


def blobsha(p):
    data = open(p, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def find_kit(envname, rel):
    p = os.environ.get(envname)
    if p and os.path.isdir(p):
        return p
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(6):
        if os.path.isdir(os.path.join(d, ".git")):
            return os.path.join(d, rel)
        d = os.path.dirname(d)
    return None


K1050 = find_kit("REPO1050Z_DIR",
                 "research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212")
K1015 = find_kit("REPO1015Z_DIR",
                 "research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212")
print(f"# KIT1050Z_DIR={os.path.abspath(K1050) if K1050 else None}")
print(f"# KIT1015Z_DIR={os.path.abspath(K1015) if K1015 else None}")


def norm(t):
    out = []
    for ln in t.splitlines():
        if ln.startswith("# LANE20417=") or ln.startswith("# LANE20423=") or ln.startswith("# PARTNERS="):
            tag = ln.split("=")[0]
            ln = tag + "=<...>/" + ln.replace("\\", "/").split("/")[-2] + "/" + ln.replace("\\", "/").split("/")[-1] \
                if tag == "# PARTNERS" else tag + "=<...>/" + ln.replace("\\", "/").split("/")[-1]
        out.append(ln)
    return "\n".join(out) + "\n"


if not K1050:
    print("XCHECK1110Z: 1050z kit not found (set REPO1050Z_DIR)")
    sys.exit(2)

# X1: manifest rehash
n = okc = 0
for line in open(os.path.join(K1050, "MANIFEST-sha256")):
    line = line.strip()
    if not line:
        continue
    sha, path = line.split("  ", 1)
    n += 1
    if sha256f(os.path.join(K1050, path)) == sha:
        okc += 1
    else:
        print("BAD  X1 manifest mismatch " + path)
rep(okc == n and n == 145, f"X1 1050z kit MANIFEST rehash {okc}/{n} (expect 145)")

# X2: blob transport
pins = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blobsha-pins-1110z.json")))
okc = n = 0
for rel, sha in pins.items():
    n += 1
    p = os.path.join(K1050, rel)
    if os.path.exists(p) and blobsha(p) == sha:
        okc += 1
    else:
        print(f"BAD  X2 blob mismatch {rel}")
rep(okc == n and n == 146, f"X2 git blob SHA transport {okc}/{n} (expect 146)")

# X3: verifier rerun
v = os.path.join(K1050, "scripts", "verify_20417_20423_laneside.py")
rep(sha256f(v) == "2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483",
    "X3 verifier sha256 == 2d94819e... (byte-identical to the 1015z kit verifier)")
env = dict(os.environ)
env["LANE20417_OUTPUT_DIR"] = os.path.join(K1050, "input", "lane20417")
env["LANE20423_OUTPUT_DIR"] = os.path.join(K1050, "input", "lane20423")
runs = []
for i in (1, 2):
    r = subprocess.run([sys.executable, v], cwd=K1050, env=env, capture_output=True, text=True)
    rep(r.returncode == 0, f"X3 verifier run{i} exit 0 (got {r.returncode})")
    runs.append(r.stdout)
rep(norm(runs[0]) == norm(runs[1]), "X3 verifier run1 == run2 (path echo normalized)")
pub1 = open(os.path.join(K1050, "output", "verify-run-1050z-selfcontained-1.txt")).read()
pub2 = open(os.path.join(K1050, "output", "verify-run-1050z-selfcontained-2.txt")).read()
rep(norm(runs[0]) == norm(pub1), "X3 rerun == published selfcontained-1 (path echo normalized)")
rep(norm(runs[1]) == norm(pub2), "X3 rerun == published selfcontained-2 (path echo normalized)")
final = runs[0].strip().splitlines()[-1]
rep(final == "FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4",
    "X3 FINAL == 35/0/4 (got " + final + ")")
obe = [ln for ln in runs[0].splitlines() if "r6884" in ln]
rep(len(obe) == 5 and all(ln.startswith("OK   ") for ln in obe),
    "X3 OB-e r6884 discharged: 5 OK lines (gate pin, battery, pp1 raw id, third pair, third.A raw id)")

# X4: cross-kit lineage identity
if K1015:
    shared = []
    for row in ("r6849", "r6851", "r6869", "r6876"):
        for k in ("15000000.pp1.out", "15000000.pp2.out", "15000000.pp3.out",
                  "15000000.pp4.out", "done", "third.A.15000000",
                  "third.B.15000000", "third.done"):
            shared.append(("lane20417", row + "." + k))
    for row in ("r6907", "r6909"):
        for k in ("15000000.pp1.out", "15000000.pp2.out", "15000000.pp3.out",
                  "15000000.pp4.out", "done", "third.A.15000000",
                  "third.B.15000000", "third.done"):
            shared.append(("lane20423", row + "." + k))
    for f in sorted(os.listdir(os.path.join(K1015, "input", "partners"))):
        shared.append(("partners", f))
    same = tot = 0
    for d, f in shared:
        tot += 1
        a = os.path.join(K1050, "input", d, f)
        b = os.path.join(K1015, "input", d, f)
        if os.path.exists(a) and os.path.exists(b) and open(a, "rb").read() == open(b, "rb").read():
            same += 1
        else:
            print(f"BAD  X4 differs/missing {d}/{f}")
    rep(same == tot and tot == 128, f"X4 cross-kit 1015z<->1050z shared input identity {same}/{tot} (expect 128)")
else:
    SKIP += 1
    print("SKIP X4 cross-kit lineage identity (1015z kit not present; set REPO1015Z_DIR)")

print(f"XCHECK1110Z_OK={OK} BAD={BAD} SKIP={SKIP}")
sys.exit(0 if BAD == 0 else 1)
