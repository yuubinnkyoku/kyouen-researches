#!/usr/bin/env python3
"""Third-party (1045z session) verification of the two 1015z laneside kits.

Kit A: research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212
       (byte-exact transport in input/kitA1015z/, 134 files)
Kit B: research/experiments/n11-20417-20423-laneside-thirdparty-xcheck-1015z-20261212
       (byte-exact transport in input/kitB1015z/, 15 files)

Checks (all from the transported bytes only, except X5/X6 which need the
published 0900z kit inputs, resolved from env or a repo checkout):
  X1  Kit A MANIFEST-sha256 rehash (133 entries)
  X2  Kit B MANIFEST-sha256.txt rehash (14 entries)
  X3  Kit A verifier rerun, self-contained mode, twice:
      run1 == run2 byte-identical; both == the kit's own published
      transcripts (path-echo comment normalized); FINAL 30/0/5.
  X4  git blob SHA transport provenance: every transported file's
      git blob sha1 == the pinned table (149 files).
  X5  Kit B xcheck_independent.py rerun, twice: run1 == run2 ==
      the kit's published output/xcheck-independent.txt; OK=34 BAD=0.
      Requires the 0900z kit input dir and the 0920z registry.csv
      (env KIT0900Z_DIR / REGISTRY_CSV, else repo-checkout defaults;
      SKIPPED with an explicit line if absent).
  X6  cross-kit identity: the 5 shared discharged rows' 8 lane files
      each in Kit A == the 0900z kit's input copies (40 files).
  X7  pinned sha256 of both kits' verifiers and both kits' MANIFESTs.

Deterministic: two consecutive runs are byte-identical.
"""
import os
import sys
import subprocess
import hashlib

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(KIT, "input", "kitA1015z")
B = os.path.join(KIT, "input", "kitB1015z")

OK = BAD = SKIP = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


def skip(msg):
    global SKIP
    SKIP += 1
    print("SKIP " + msg)


def sha256f(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def blobsha(p):
    data = open(p, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


# ---------- X1: Kit A manifest rehash ----------
n = okc = 0
for line in open(os.path.join(A, "MANIFEST-sha256")):
    line = line.strip()
    if not line:
        continue
    sha, path = line.split("  ", 1)
    n += 1
    if sha256f(os.path.join(A, path)) == sha:
        okc += 1
    else:
        print("BAD  kitA manifest mismatch " + path)
rep(okc == n and n == 133, f"X1 kitA MANIFEST rehash {okc}/{n} (expect 133)")

# ---------- X2: Kit B manifest rehash ----------
n = okc = 0
for line in open(os.path.join(B, "MANIFEST-sha256.txt")):
    line = line.strip()
    if not line:
        continue
    sha, path = line.split("  ", 1)
    n += 1
    if sha256f(os.path.join(B, path)) == sha:
        okc += 1
    else:
        print("BAD  kitB manifest mismatch " + path)
rep(okc == n and n == 14, f"X2 kitB MANIFEST rehash {okc}/{n} (expect 14)")

# ---------- X3: Kit A verifier rerun (self-contained) ----------
env = dict(os.environ)
env["LANE20417_OUTPUT_DIR"] = "input/lane20417"
env["LANE20423_OUTPUT_DIR"] = "input/lane20423"
runs = []
for i in (1, 2):
    r = subprocess.run(
        [sys.executable, "scripts/verify_20417_20423_laneside.py"],
        cwd=A, env=env, capture_output=True, text=True)
    rep(r.returncode == 0, f"X3 kitA verifier run{i} exit 0 (got {r.returncode})")
    runs.append(r.stdout)
rep(runs[0] == runs[1], "X3 kitA verifier run1 == run2 byte-identical")


def norm(t):
    # normalize the absolute path echo in the PARTNERS comment line
    out = []
    for ln in t.splitlines():
        if ln.startswith("# PARTNERS="):
            ln = "# PARTNERS=<...>/" + ln.split("input/partners")[0].rsplit("/", 1)[-1] + "input/partners"
        out.append(ln)
    return "\n".join(out) + "\n"


pub1 = open(os.path.join(A, "output", "verify-run-selfcontained-1.txt")).read()
pub2 = open(os.path.join(A, "output", "verify-run-selfcontained-2.txt")).read()
rep(norm(runs[0]) == norm(pub1), "X3 kitA rerun == published selfcontained-1 (path echo normalized)")
rep(norm(runs[1]) == norm(pub2), "X3 kitA rerun == published selfcontained-2 (path echo normalized)")
final = runs[0].strip().splitlines()[-1]
rep(final == "FINAL2041723LANESIDE_OK=30 BAD=0 PENDING=5",
    "X3 kitA FINAL line == 30/0/5 (got " + final + ")")

# ---------- X4: git blob SHA transport provenance ----------
# pinned tables are loaded from the sibling pin file (kept separate for review)
pinf = os.path.join(KIT, "scripts", "blobsha-pins-1045z.json")
import json
pins = json.load(open(pinf))
okc = n = 0
for base, tag in ((A, "kitA1015z"), (B, "kitB1015z")):
    for rel, sha in pins[tag].items():
        n += 1
        p = os.path.join(base, rel)
        if os.path.exists(p) and blobsha(p) == sha:
            okc += 1
        else:
            print(f"BAD  X4 blob mismatch {tag}/{rel}")
rep(okc == n and n == 149, f"X4 git blob SHA transport {okc}/{n} (expect 149)")

# ---------- X5 / X6: need the 0900z kit inputs ----------
k0900 = os.environ.get("KIT0900Z_DIR")
reg = os.environ.get("REGISTRY_CSV")
if not k0900 or not reg:
    # repo-checkout defaults
    d = KIT
    root = None
    for _ in range(6):
        if os.path.isdir(os.path.join(d, ".git")):
            root = d
            break
        d = os.path.dirname(d)
    if root:
        k0900 = k0900 or os.path.join(
            root, "research/experiments/n11-20417-20423-laneside-xcheck-0900z-20261212")
        reg = reg or os.path.join(
            root, "research/experiments/n11-block-pin-registry-xcheck-0920z-20261212/output/registry.csv")
print(f"# KIT0900Z_DIR={k0900}")
print(f"# REGISTRY_CSV={reg}")
if k0900 and os.path.isdir(k0900) and reg and os.path.exists(reg):
    envb = dict(os.environ)
    envb["KIT0900Z_DIR"] = k0900
    envb["REGISTRY_CSV"] = reg
    bruns = []
    for i in (1, 2):
        r = subprocess.run(
            [sys.executable, "scripts/xcheck_independent.py"],
            cwd=B, env=envb, capture_output=True, text=True)
        rep(r.returncode == 0, f"X5 kitB xcheck run{i} exit 0 (got {r.returncode})")
        bruns.append(r.stdout)
    rep(bruns[0] == bruns[1], "X5 kitB xcheck run1 == run2 byte-identical")
    pubx = open(os.path.join(B, "output", "xcheck-independent.txt")).read()
    rep(bruns[0] == pubx, "X5 kitB xcheck rerun == published xcheck-independent.txt byte-identical")
    fin = bruns[0].strip().splitlines()[-1]
    rep(fin == "XCHECK0900Z_IND_OK=34 BAD=0", "X5 kitB xcheck final == OK=34 BAD=0 (got " + fin + ")")

    # X6: cross-kit identity of the 5 shared discharged rows
    shared = [("lane20417", "r6849"), ("lane20417", "r6851"), ("lane20417", "r6869"),
              ("lane20423", "r6907"), ("lane20423", "r6909")]
    kinds = ["15000000.pp1.out", "15000000.pp2.out", "15000000.pp3.out",
             "15000000.pp4.out", "done", "third.A.15000000",
             "third.B.15000000", "third.done"]
    same = tot = 0
    for lane, row in shared:
        for k in kinds:
            tot += 1
            pa = os.path.join(A, "input", lane, row + "." + k)
            pb = os.path.join(k0900, "input", row + "." + k)
            if os.path.exists(pa) and os.path.exists(pb) and \
                    open(pa, "rb").read() == open(pb, "rb").read():
                same += 1
            else:
                print(f"BAD  X6 differs/missing {lane}/{row}.{k}")
    rep(same == tot and tot == 40, f"X6 cross-kit shared-row identity {same}/{tot} (expect 40)")
else:
    skip("X5 kitB xcheck rerun (0900z kit inputs not present; set KIT0900Z_DIR/REGISTRY_CSV)")
    skip("X6 cross-kit shared-row identity (same dependency)")

# ---------- X7: pinned sha256 of verifiers and manifests ----------
rep(sha256f(os.path.join(A, "scripts", "verify_20417_20423_laneside.py")) ==
    "2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483",
    "X7 kitA verifier sha256 == 2d94819e...")
rep(sha256f(os.path.join(A, "MANIFEST-sha256")) ==
    "4842b32efa961c2f95e10a9b4c0cc5537a56e1cf810d1e7aef64c2918284f6f5",
    "X7 kitA MANIFEST sha256 == 4842b32e...")
rep(sha256f(os.path.join(B, "scripts", "xcheck_independent.py")) ==
    "2e081a99203108084def9aa313c4fb871287ab1bc2322cf60e88e0c808528649",
    "X7 kitB xcheck_independent.py sha256 == 2e081a99...")
rep(sha256f(os.path.join(B, "MANIFEST-sha256.txt")) ==
    "e651d39a5b1ce941b0e686e8494a7cba2aaeff3a5f3c2dc606983c43403c7f23",
    "X7 kitB MANIFEST sha256 == e651d39a...")

print(f"XCHECK1045Z_OK={OK} BAD={BAD} SKIP={SKIP}")
sys.exit(0 if BAD == 0 else 1)
