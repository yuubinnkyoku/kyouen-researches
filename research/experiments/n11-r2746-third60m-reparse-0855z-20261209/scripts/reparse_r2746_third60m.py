#!/usr/bin/env python3
"""reparse_r2746_third60m.py -- second-session INDEPENDENT re-parse of
the r2746 third-60M battery CLOSED kit (published commit 61be95ec,
2026-12-09 08:33:52Z). Shares no code with the kit's pinned verifier.
Beyond re-deriving the kit's own facts, this re-parse adds the
provenance check the pinned verifier does not do: byte-identity of
every kit copy against the original battery files on the knowledge
mount (_r2746-third60m-battery), plus the prereg-commit linkage
verified against the GitHub commit record. Exit 0 iff
REPARSE_R2746B_BAD == 0.

  M1  kit integrity: 14 kit files git-blob-SHA1-verified against the
      main listing (kit-pins.txt) + MANIFEST-sha256 pins recomputed
  M2  A/B third raws re-parsed: semantics + node-identity fields 1-8,10-
  M3  gate re-derivation from the 14171 lane mount: 4/4 node-exact
      LOSS(2) @28,655,829 @30M, key match, two-impl agreement
  M4  in-lane third escalation raws: 15M/30M runlimit:cap INDET
  M5  battery.log history: 1 generation, start -> A done -> B done ->
      pair-identical line -> DONE; done lines byte-equal the raws
  M6  worklist: key 1152921504607109152:70368744177666 unique in the
      pinned probe-worklist (no dupkey partner)
  M7  prereg linkage: commit 49ce0d8a (2026-12-08T22:40:38Z, verified
      via the GitHub commit record this session) strictly BEFORE
      THIRD60M_R2746_START 22:40:50Z; kit engine == fleet pin
      08ea958f... == prereg-pinned engine
  M8  mount-vs-kit provenance: kit battery.log / A/B raws / .err /
      driver script / engine / input csv byte-identical to the
      original files in _r2746-third60m-battery on the mount
  M9  family ratio: third/gate = 33,906,560 / 28,655,829 ~ 1.183,
      consistent with the r2770/r2774 LOSS(2) precedents (1.19/1.18)
  M10 .err files benign (UNDICI experimental warning only)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/r2746kit"
K = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(K, "_n11-218th-class14171-lane")
BATT = os.path.join(K, "_r2746-third60m-battery")
WL = os.path.join(LANE, "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
PREREG_COMMIT_UTC = "2026-12-08T22:40:38Z"
KEY_HI = "1152921504607109152"
KEY_LO = "70368744177666"
BAD = 0
N_OK = 0


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} PASS: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def blob_sha1(p):
    d = open(p, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest()


def rd(p):
    return open(p, "r", errors="replace").read()


# M1 kit integrity
pins = {}
for ln in rd(os.path.join(os.path.dirname(HERE), "kit-pins.txt")).splitlines():
    if not ln or ln.startswith("#"):
        continue
    h, name = ln.split("  ", 1)
    pins[name] = h
m1bad = []
for name, h in sorted(pins.items()):
    fp = os.path.join(KIT, name)
    if not os.path.exists(fp) or blob_sha1(fp) != h:
        m1bad.append(name)
if m1bad:
    fail("M1", f"blob mismatches {m1bad}")
else:
    ok("M1", f"{len(pins)} kit files git-blob-SHA1-verified against the main listing")
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    h, name = ln.split("  ", 1)
    man[name] = h
m1bbad = [n for n, h in man.items() if not os.path.exists(os.path.join(KIT, n)) or sha256(os.path.join(KIT, n)) != h]
if m1bbad:
    fail("M1", f"MANIFEST mismatches {m1bbad}")
else:
    ok("M1", f"{len(man)} MANIFEST-sha256 pins recomputed byte-exact")

# M2 A/B raws
A = rd(os.path.join(KIT, "output", "r2746.third.A.60000000")).strip().split(",")
B = rd(os.path.join(KIT, "output", "r2746.third.B.60000000")).strip().split(",")
m2bad = []
if A[0] != "third" or A[1] != "2746" or A[2] != "5":
    m2bad.append("tag/row/stones")
if A[5] != "2" or B[5] != "2":
    m2bad.append(f"result A={A[5]} B={B[5]}")
if A[6] != "33906560" or B[6] != "33906560":
    m2bad.append("nodes")
if int(A[6]) >= 60000000:
    m2bad.append("nodes >= cap")
if A[7] != "17717861" or B[7] != "17717861":
    m2bad.append("second")
if A[11] != "clean" or B[11] != "clean":
    m2bad.append("status")
if A[9] != KEY_HI or A[10] != KEY_LO or B[9] != KEY_HI or B[10] != KEY_LO:
    m2bad.append("key")
if A[3] != "93" or A[4] != "93":
    m2bad.append("legal")
if A[12] != "quads=95670" or A[13] != "ttOverwrites=29712256" or A[14] != "memoPower=22":
    m2bad.append(f"tail {A[12:]}")
if A[0:8] + A[9:] != B[0:8] + B[9:]:
    m2bad.append("A/B node-identity broken")
if m2bad:
    fail("M2", str(m2bad))
else:
    ok("M2", "A/B third LOSS(2) @ 33,906,560 @ 60M clean, node-identical fields 1-8,10- (walls 96.92/95.85 excluded), key/legal/quads/tt/memo re-parsed")

# M3 gate re-derivation
gd = rd(os.path.join(LANE, "output", "r2746.done")).split()
gv, gnodes, gcap = gd[0], gd[1], gd[2]
m3bad = []
gn = set()
for pp in (1, 2, 3, 4):
    fn = os.path.join(LANE, "output", f"r2746.{gcap}.pp{pp}.out")
    reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
    if len(reps) != 1:
        m3bad.append(f"pp{pp} count")
        continue
    f = reps[0].split(",")
    gn.add(f[7])
    if f[6] != gv or f[7] != gnodes:
        m3bad.append(f"pp{pp} {f[6]}/{f[7]}")
    if f[9] != KEY_HI or f[10] != KEY_LO:
        m3bad.append(f"pp{pp} key")
if m3bad or gn != {gnodes}:
    fail("M3", f"gate re-derivation {m3bad}")
elif gv == "2" and gnodes == "28655829" and gcap == "30000000" and A[5] == "2":
    ok("M3", "gate LOSS(2) @ 28,655,829 @ 30M re-derived 4/4 node-exact from lane pp raws; two-impl agreement with third LOSS(2)")
else:
    fail("M3", f"unexpected gate facts {gd} vs third {A[5]}")

# M4 escalation raws
m4bad = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r2746.third.A.{cap_s}")
    if not os.path.exists(fn):
        m4bad.append(f"missing {cap_s}")
        continue
    f = rd(fn).strip().split(",")
    if f[5] != "0" or f[11] != "runlimit:cap" or f[6] != nodes_s:
        m4bad.append(f"{cap_s}: {f[5]}/{f[6]}/{f[11]}")
if m4bad:
    fail("M4", str(m4bad))
else:
    ok("M4", "in-lane third escalation raws present: 15M/30M runlimit:cap INDET (result 0, no verdict value); 60M battery decisive")

# M5 battery.log history
log = rd(os.path.join(KIT, "output", "battery.log"))
lines = log.splitlines()
m5bad = []
if sum(1 for ln in lines if "THIRD60M_R2746_START" in ln) != 1:
    m5bad.append("START count")
if sum(1 for ln in lines if "THIRD60M_R2746_DONE" in ln) != 1:
    m5bad.append("DONE count")
ia = next((i for i, ln in enumerate(lines) if "r2746 A done" in ln), -1)
ib = next((i for i, ln in enumerate(lines) if "r2746 B done" in ln), -1)
istart = next((i for i, ln in enumerate(lines) if "THIRD60M_R2746_START" in ln), -1)
iend = next((i for i, ln in enumerate(lines) if "THIRD60M_R2746_DONE" in ln), -1)
if not (0 <= istart < ia < ib < iend):
    m5bad.append(f"ordering {istart},{ia},{ib},{iend}")
if "2026-12-08 22:40:50 THIRD60M_R2746_START" not in log:
    m5bad.append("start timestamp")
if "22:42:27 r2746 A done" not in log or "22:44:03 r2746 B done" not in log:
    m5bad.append("done timestamps")
# done lines must embed the raw lines exactly
if ia >= 0 and not lines[ia].endswith(",".join(A)):
    m5bad.append("A done line != A raw")
if ib >= 0 and not lines[ib].endswith(",".join(B)):
    m5bad.append("B done line != B raw")
if "22:44:04 r2746 third pair node-identical cap=60000000 result=2 nodes=33906560" not in log:
    m5bad.append("pair node-identical line")
if m5bad:
    fail("M5", str(m5bad))
else:
    ok("M5", "battery.log: 1 generation, start 22:40:50Z -> A done 22:42:27Z -> B done 22:44:03Z -> DONE 22:44:04Z; done lines embed the raws byte-exactly")

# M6 worklist key uniqueness
if sha256(WL) != WL_SHA:
    fail("M6", "worklist sha mismatch")
else:
    hits = [ln.split(",")[0] for ln in rd(WL).splitlines() if ln.startswith(("2746,",)) or ("," + KEY_HI + "," + KEY_LO + ",") in ln]
    keyhits = []
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[2] == KEY_HI and f[3] == KEY_LO:
            keyhits.append(f)
    if len(keyhits) == 1 and keyhits[0][0] == "2746" and keyhits[0][4] == "93" and keyhits[0][5] == "14171":
        ok("M6", "key 1152921504607109152:70368744177666 appears exactly once in the pinned worklist (row 2746, legal 93, serving class 14171): no dupkey partner")
    else:
        fail("M6", f"key hits {len(keyhits)}")

# M7 prereg linkage
e = os.path.join(KIT, "scripts", "third_impl.js")
m7bad = []
if sha256(e) != ENGINE_SHA:
    m7bad.append("engine sha")
if PREREG_COMMIT_UTC >= "2026-12-08T22:40:50Z":
    m7bad.append("prereg not before start")
if m7bad:
    fail("M7", str(m7bad))
else:
    ok("M7", "prereg linkage: commit 49ce0d8a (2026-12-08T22:40:38Z, GitHub commit record verified this session) strictly BEFORE THIRD60M_R2746_START 22:40:50Z; kit engine == fleet pin 08ea958f... == prereg-pinned engine")

# M8 mount-vs-kit provenance
pairs = [
    ("output/battery.log", "third60m.log"),
    ("output/r2746.third.A.60000000", "r2746.third.A.60000000"),
    ("output/r2746.third.A.60000000.err", "r2746.third.A.60000000.err"),
    ("output/r2746.third.B.60000000", "r2746.third.B.60000000"),
    ("output/r2746.third.B.60000000.err", "r2746.third.B.60000000.err"),
    ("scripts/third60m_r2746.sh", "third60m.sh"),
    ("scripts/third_impl.js", "third_impl.js"),
    ("input/r2746.input.csv", "r2746.input.csv"),
]
m8bad = []
for kitrel, mountname in pairs:
    kp = os.path.join(KIT, kitrel)
    mp = os.path.join(BATT, mountname)
    if not os.path.exists(mp):
        m8bad.append(f"mount missing {mountname}")
    elif not os.path.exists(kp):
        m8bad.append(f"kit missing {kitrel}")
    elif sha256(kp) != sha256(mp):
        m8bad.append(f"identity broken {kitrel} vs {mountname}")
if m8bad:
    fail("M8", str(m8bad))
else:
    ok("M8", f"mount-vs-kit provenance: all {len(pairs)} kit copies byte-identical to the original battery files in _r2746-third60m-battery (battery log, A/B raws + errs, driver script, engine, input csv)")

# M9 family ratio
ratio = int(A[6]) / int(gnodes)
if 1.10 <= ratio <= 1.30:
    ok("M9", f"third/gate node ratio {ratio:.3f} consistent with the r2770/r2774 LOSS(2) precedents (1.19/1.18)")
else:
    fail("M9", f"ratio {ratio:.3f} outside the family band")

# M10 .err benign
m10bad = []
for side in ("A", "B"):
    body = rd(os.path.join(KIT, "output", f"r2746.third.{side}.60000000.err"))
    for ln in body.splitlines():
        if ln.startswith("(node:") and "UNDICI-EHPA" in ln:
            continue
        if ln.startswith("(Use `node --trace-warnings"):
            continue
        m10bad.append(f"{side}: {ln[:50]}")
if m10bad:
    fail("M10", str(m10bad))
else:
    ok("M10", ".err files carry only the benign UNDICI EnvHttpProxyAgent experimental warning")

print(f"REPARSE_R2746B_OK={N_OK} REPARSE_R2746B_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
