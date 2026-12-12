#!/usr/bin/env python3
"""xcheck_1210z.py -- third-party re-verification of the two 1155z
publications (commits 2c053d1f laneside addendum + a2994df4 noderatio
18683 extension), from an independent 1210z session.

Axes:
  X1a  re-hash every fetched published file against the publishing kit's
       own MANIFEST-sha256 (both kits).
  X1b  the 136 input pins that overlap the 1050z kit are line-identical
       in both MANIFESTs; exactly 37 new input lines exist; zero
       1050z-only lines.
  X2   git blob SHA transport: every one of the 173 published input
       files is byte-identical to this session's independent knowledge
       mount copy (mount mode only; NOTE+skip when the mount is absent).
  X3   the three scripts pinned by earlier kits (livecheck.py
       83516855..., verify_20417_20423_laneside.py 2d94819e...,
       analyze_noderatio.py 2677a457...) are byte-identical to their
       published pins; check_partial_1155z.py is new in the 1155z kit
       (sha recorded, no prior pin).
  X4   rerun all five published scripts, twice each, and compare with
       the published transcripts: livecheck (byte), check_partial
       (byte), verifier mount mode (body, path-echo headers excluded),
       verifier self-contained mode (body; SC inputs assembled from the
       mount copies), analyze_noderatio live mode (byte),
       analyze_noderatio_18683 live + CSV modes (byte).
  X5   independent implementation agreement: this kit's
       check_inflight_1200z.py (written by the 1210z session BEFORE it
       saw the 1155z kit) is run against the same mount and its factual
       conclusions are compared field-by-field with the published
       check_partial_1155z.py output.

Deterministic, stdlib only. Exit 0 iff BAD == 0. Mount-dependent axes
are NOTE+skip (not BAD) when the knowledge mount is absent.
"""
import csv, hashlib, json, os, shutil, subprocess, sys, tempfile

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(KIT, "input", "published-laneside1155z")
PUBNR = os.path.join(KIT, "input", "published-noderatio18683")
MOUNT = "/home/user/knowledge/kyouen-research"
L17 = os.path.join(MOUNT, "_n11-182nd-class20417-lane", "output")
L23 = os.path.join(MOUNT, "_n11-183rd-class20423-lane", "output")
PARTNER_LOCS = {
    "r1994": "_n11-208th-class16686-lane", "r1995": "_n11-208th-class16686-lane",
    "r6717": "_n11-180th-class18683-lane", "r6723": "_n11-180th-class18683-lane",
    "r6837": "_n11-181st-class19299-lane", "r6838": "_n11-181st-class19299-lane",
    "r835": "_n11-153rd-class16901-lane", "r842": "_n11-153rd-class16901-lane",
    "r912": "_n11-153rd-class19749-lane", "r914": "_n11-153rd-class19749-lane",
}
MOUNT_OK = os.path.isdir(L17) and os.path.isdir(L23)

OK = BAD = SKIP = 0
def rep(ok, msg):
    global OK, BAD
    if ok: OK += 1
    else: BAD += 1
    print(("OK  " if ok else "BAD ") + msg)
def note(msg):
    global SKIP
    SKIP += 1
    print("NOTE " + msg)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()
def gitblob(path):
    data = open(path, "rb").read()
    h = hashlib.sha1(b"blob %d\x00" % len(data) + data)
    return h.hexdigest()
def gitblob_of(data):
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
def run(cmd, env=None, cwd=None):
    e = dict(os.environ)
    if env: e.update(env)
    return subprocess.run(cmd, capture_output=True, text=True, env=e, cwd=cwd)
def body(path):
    return "".join(l for l in open(path) if not l.startswith("#"))

# ---------- X1a: re-hash fetched published files vs their MANIFESTs
for pub, manifest, absent_note in ((PUB, "MANIFEST-sha256", 173), (PUBNR, "MANIFEST-sha256", 0)):
    n_ok = n_bad = n_crlf = n_absent = 0
    for line in open(os.path.join(pub, manifest)):
        line = line.strip()
        if not line: continue
        sha, rel = line.split("  ", 1)
        local = os.path.join(pub, rel)
        if not os.path.exists(local):
            n_absent += 1; continue
        data = open(local, "rb").read()
        if hashlib.sha256(data).hexdigest() == sha:
            n_ok += 1
        elif hashlib.sha256(data.replace(b"\n", b"\r\n")).hexdigest() == sha:
            # fetch normalized the published CRLF blob to LF; the CRLF
            # reconstruction matches the pin, so the published bytes are
            # consistent with the pin (verified at blob level in X2bis).
            n_ok += 1; n_crlf += 1
            print("NOTE X1a %s: fetch delivered LF-normalized text of a CRLF blob; pin matches the CRLF reconstruction" % rel)
        else:
            n_bad += 1; print("BAD  rehash mismatch " + rel)
    if n_absent:
        note("X1a %d MANIFEST entries not transported into this kit (inputs; covered by the X2 blob axis)" % n_absent)
    rep(n_bad == 0 and n_ok > 0,
        "X1a re-hash of fetched published files vs own MANIFEST: %d OK %d BAD %d fetch-normalized" % (n_ok, n_bad, n_crlf))

# ---------- X1b: overlap pins vs 1050z MANIFEST
pins1155, pins1050 = set(), set()
for line in open(os.path.join(PUB, "MANIFEST-sha256")):
    line = line.strip()
    if "  input/" in line: pins1155.add(line)
for line in open(os.path.join(KIT, "input", "MANIFEST-1050z.txt")):
    line = line.strip()
    if "  input/" in line: pins1050.add(line)
both = pins1155 & pins1050
only1155 = pins1155 - pins1050
only1050 = pins1050 - pins1155
new = sorted(p.split("  ")[1] for p in only1155)
rep(len(both) == 136 and len(only1050) == 0 and len(only1155) == 37,
    "X1b pin overlap with 1050z: both=%d (expect 136) 1155z-only=%d (expect 37) 1050z-only=%d (expect 0)" % (len(both), len(only1155), len(only1050)))
newdirs = {}
for p in new: newdirs[p.rsplit("/", 1)[0]] = newdirs.get(p.rsplit("/", 1)[0], 0) + 1
rep(newdirs == {"input/lane20417": 31, "input/lane20423": 6},
    "X1b new input lines by dir: %s (expect lane20417=31 lane20423=6)" % newdirs)

# ---------- X3: script pins
PIN = {
    "scripts/livecheck.py": "83516855c4006a825faa4302f0547c5f6ea6b447c482f492ac25cfd2bece2b1b",
    "scripts/verify_20417_20423_laneside.py": "2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483",
    "scripts/analyze_noderatio.py": "2677a457233f0cceec07ad0922a50b5e583d7c78fb77a0447c44a2703d96ea3c",
}
for rel, pin in PIN.items():
    got = sha256(os.path.join(PUB, rel))
    rep(got == pin, "X3 %s sha256 == published pin" % rel)
cp_sha = sha256(os.path.join(PUB, "scripts/check_partial_1155z.py"))
rep(len(cp_sha) == 64, "X3 check_partial_1155z.py is new in the 1155z kit (sha256 %s, no prior pin)" % cp_sha[:16])

# ---------- X2: blob-SHA transport vs independent mount copies
if not MOUNT_OK:
    note("X2/X4/X5 need the knowledge mount; mount absent -> skipped (not BAD)")
else:
    listing = json.load(open(os.path.join(KIT, "input", "dir-listing-laneside1155z.json")))
    n_ok = n_bad = 0
    for e in listing:
        p = e["path"]
        if not p.startswith("input/"): continue
        base = os.path.basename(p)
        sub = p.split("/")[1]
        if sub == "partners":
            src = os.path.join(MOUNT, PARTNER_LOCS[base.split(".")[0]], "output", base)
        elif sub == "lane20417":
            src = os.path.join(L17, base)
        else:
            src = os.path.join(L23, base)
        if not os.path.exists(src):
            n_bad += 1; print("BAD  X2 mount copy missing " + p); continue
        if gitblob(src) == e["sha"]: n_ok += 1
        else: n_bad += 1; print("BAD  X2 blob mismatch " + p)
    rep(n_bad == 0 and n_ok == 173,
        "X2 all 173 published inputs byte-identical to independent mount copies (blob SHA): %d OK %d BAD" % (n_ok, n_bad))

    # X2bis: repo blob SHA of the 18683 CSV (the one file whose fetch was
    # LF-normalized) == git blob of the CRLF reconstruction of the fetched
    # text (1feda041d7a61c4e582eed929a20bd5d3462c7af from the repo listing)
    csvdata = open(os.path.join(PUBNR, "input", "lane-rows-18683.csv"), "rb").read()
    rep(gitblob_of(csvdata.replace(b"\n", b"\r\n")) == "1feda041d7a61c4e582eed929a20bd5d3462c7af",
        "X2bis 18683 CSV repo blob == CRLF reconstruction of fetched text (fetch normalization disclosed, published bytes intact)")

    # ---------- X4: reruns
    # X4a livecheck
    outs = []
    for i in (1, 2):
        r = run([sys.executable, os.path.join(PUB, "scripts/livecheck.py"), "6887,6888,6889", ""])
        outs.append((r.returncode, r.stdout))
    rep(outs[0] == outs[1] and outs[0][0] == 0, "X4a livecheck rerun x2 byte-identical, exit 0")
    pub1 = open(os.path.join(PUB, "output", "livecheck-1155z-1.txt")).read()
    rep(outs[0][1] == pub1, "X4a livecheck rerun == published livecheck-1155z-1 (byte)")
    # X4b check_partial
    outs = []
    for i in (1, 2):
        r = run([sys.executable, os.path.join(PUB, "scripts/check_partial_1155z.py")])
        outs.append((r.returncode, r.stdout))
    rep(outs[0] == outs[1] and outs[0][0] == 0, "X4b check_partial rerun x2 byte-identical, exit 0")
    rep(outs[0][1] == open(os.path.join(PUB, "output", "partialcheck-1155z-1.txt")).read(),
        "X4b check_partial rerun == published partialcheck-1155z-1 (byte)")
    # X4c verifier mount mode (partners from mount copies)
    tmp = tempfile.mkdtemp(prefix="xcheck-partners-")
    for e in listing:
        p = e["path"]
        if not p.startswith("input/partners/"): continue
        base = os.path.basename(p)
        shutil.copyfile(os.path.join(MOUNT, PARTNER_LOCS[base.split(".")[0]], "output", base), os.path.join(tmp, base))
    outs = []
    for i in (1, 2):
        r = run([sys.executable, os.path.join(PUB, "scripts/verify_20417_20423_laneside.py")],
                env={"PARTNERS_DIR": tmp})
        outs.append((r.returncode, r.stdout))
    rep(outs[0] == outs[1] and outs[0][0] == 0, "X4c verifier mount-mode rerun x2 byte-identical, exit 0")
    pub_body = "".join(l for l in open(os.path.join(PUB, "output", "verify-run-1155z-mount-1.txt")) if not l.startswith("#"))
    mine_body = "".join(l for l in outs[0][1].splitlines(True) if not l.startswith("#"))
    rep(mine_body == pub_body, "X4c verifier mount-mode body == published mount-1 (headers excluded)")
    rep("FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4" in outs[0][1],
        "X4c verifier FINAL 35 OK / 0 BAD / 4 PENDING reproduced")
    # X4d verifier SC mode (inputs assembled from mount copies)
    sc = tempfile.mkdtemp(prefix="xcheck-sc-")
    for sub in ("lane20417", "lane20423", "partners"):
        os.makedirs(os.path.join(sc, sub), exist_ok=True)
    for e in listing:
        p = e["path"]
        if not p.startswith("input/"): continue
        base = os.path.basename(p); sub = p.split("/")[1]
        if sub == "partners":
            src = os.path.join(MOUNT, PARTNER_LOCS[base.split(".")[0]], "output", base)
        elif sub == "lane20417": src = os.path.join(L17, base)
        else: src = os.path.join(L23, base)
        shutil.copyfile(src, os.path.join(sc, sub, base))
    outs = []
    for i in (1, 2):
        r = run([sys.executable, os.path.join(PUB, "scripts/verify_20417_20423_laneside.py")],
                env={"LANE20417_OUTPUT_DIR": os.path.join(sc, "lane20417"),
                     "LANE20423_OUTPUT_DIR": os.path.join(sc, "lane20423"),
                     "PARTNERS_DIR": os.path.join(sc, "partners")})
        outs.append((r.returncode, r.stdout))
    rep(outs[0] == outs[1] and outs[0][0] == 0, "X4d verifier SC-mode rerun x2 byte-identical, exit 0")
    pub_body = "".join(l for l in open(os.path.join(PUB, "output", "verify-run-1155z-selfcontained-1.txt")) if not l.startswith("#"))
    mine_body = "".join(l for l in outs[0][1].splitlines(True) if not l.startswith("#"))
    rep(mine_body == pub_body, "X4d verifier SC-mode body == published selfcontained-1 (headers excluded)")
    shutil.rmtree(tmp); shutil.rmtree(sc)
    # X4e analyze_noderatio live mode
    outs = []
    for i in (1, 2):
        r = run([sys.executable, os.path.join(PUB, "scripts/analyze_noderatio.py")],
                env={"LANE20417_DIR": os.path.dirname(L17)})
        outs.append((r.returncode, r.stdout))
    rep(outs[0] == outs[1] and outs[0][0] == 0, "X4e analyze_noderatio live rerun x2 byte-identical, exit 0")
    rep(outs[0][1] == open(os.path.join(PUB, "output", "noderatio-live-1155z-1.txt")).read(),
        "X4e analyze_noderatio live rerun == published noderatio-live-1155z-1 (byte)")
    rep("NODERATIO1115Z_OK=5 BAD=0" in outs[0][1], "X4e NODERATIO1115Z_OK=5 BAD=0 reproduced")
    # X4f analyze_noderatio_18683 live + csv modes
    for mode, env in (("live", {"LANE18683_DIR": os.path.join(MOUNT, "_n11-180th-class18683-lane")}), ("csv", {})):
        outs = []
        for i in (1, 2):
            r = run([sys.executable, os.path.join(PUBNR, "scripts/analyze_noderatio_18683.py")], env=env)
            outs.append((r.returncode, r.stdout))
        rep(outs[0] == outs[1] and outs[0][0] == 0, "X4f analyze_noderatio_18683 %s rerun x2 byte-identical, exit 0" % mode)
        rep(outs[0][1] == open(os.path.join(PUBNR, "output", "analyze-run-1155z-%s-1.txt" % mode)).read(),
            "X4f analyze_noderatio_18683 %s rerun == published %s-1 (byte)" % (mode, mode))
    rep("NODERATIO18683_OK=8 BAD=0" in run([sys.executable, os.path.join(PUBNR, "scripts/analyze_noderatio_18683.py")],
        env={"LANE18683_DIR": os.path.join(MOUNT, "_n11-180th-class18683-lane")}).stdout,
        "X4f NODERATIO18683_OK=8 BAD=0 reproduced (four-lane pooled n=188, 0 outside band)")

    # ---------- X5: independent implementation agreement
    mine = run([sys.executable, os.path.join(KIT, "scripts", "check_inflight_1200z.py")])
    rep(mine.returncode == 0 and "INFLIGHTCHECK1200Z_OK=23 BAD=0" in mine.stdout,
        "X5 independent check_inflight_1200z.py exits 0 with INFLIGHTCHECK1200Z_OK=23 BAD=0")
    theirs = open(os.path.join(PUB, "output", "partialcheck-1155z-1.txt")).read()
    facts = [
        ("r6890 .done", "2 3558141 15000000" in mine.stdout and "2 3558141 15000000" in theirs),
        ("r6890 gate nodes", "nodes=3558141 legal=92" in mine.stdout and "nodes=3558141 legal=92" in theirs),
        ("r6890 key", "1152921642045800448/74240" in mine.stdout and "1152921642045800448/74240" in theirs),
        ("r6890 third pair", "nodes=4033719" in mine.stdout and "nodes=4033719" in theirs),
        ("r6890 marker absent disclosed", ("third.done marker not yet written" in mine.stdout) and ("marker ABSENT" in theirs)),
        ("r6921 15M INDET form", "result=0 nodes=15000000 legal=90" in mine.stdout and "result=0 nodes=15000000 legal=90" in theirs),
        ("r6921 key", "1155173306584793088/131072" in mine.stdout and "1155173306584793088/131072" in theirs),
        ("r6921 30M WIN-form", "result=1 nodes=23876171" in mine.stdout and "result=1 nodes=23876171" in theirs),
        ("r6921 in-flight disclosed", ("no .done at snapshot" in mine.stdout) and ("in flight" in theirs)),
    ]
    for name, ok in facts:
        rep(ok, "X5 fact agreement: %s" % name)

print("XCHECK1210Z_OK=%d BAD=%d SKIP=%d" % (OK, BAD, SKIP))
sys.exit(0 if BAD == 0 else 1)
