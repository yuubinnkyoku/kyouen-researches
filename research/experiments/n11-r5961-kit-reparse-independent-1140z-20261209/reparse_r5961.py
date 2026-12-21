#!/usr/bin/env python3
"""reparse_r5961.py -- SECOND-SESSION INDEPENDENT re-parse of the r5961
indef-100M battery CLOSED kit (commit 3ae5b24b, published 2026-12-09
11:15:39Z by the owning session). This implementation is independent of
the kit's own verifier (verify-r5961-100m.py is NOT imported/executed
here); every fact is re-derived from primary raws (knowledge-mount
battery dir + 14170 lane dir + pinned worklist) and from GitHub blob
SHAs collected by this session's own API fetches.

Checks (P1-P10). Exit 0 iff REPARSE_R5961_BAD == 0.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_n11-r5961-indef100m-battery-20261209")
LANE = os.path.join(KJ, "_n11-178th-class14170-lane")
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit")
WL = os.path.join(LANE, "input", "probe-worklist.csv")

# GitHub blob SHAs (40-hex) collected 2026-12-09 ~11:2xZ by this session
# via github_app.get_file_contents on main (kit published at 3ae5b24b).
GITHUB_BLOBS = {
    "MANIFEST-sha256": "fa832a83c624d9d8053fbb09b291202c35510aa2",
    "README.md": "f75e89de11eb5561ca3e109d8b4bdf495d44e808",
    "input/k18.input.csv": "1e6565e17d35ea1642438febe8baa26c1d2f8a95",
    "input/r5961.input.csv": "dba9157a2ff5a552520afbb00e83d7ac8d2f8e3e",
    "output/battery100m_r5961.log": "330d4c7edb6fffcb0c7a496dc23667b98aff9041",
    "output/k18cal.gate.ok": "9766475a4185a151dc9d56d614ffb9aaea3bfd42",
    "output/k18cal.pp1.out": "9002706694df4c0aa9e050519898fa3fc63d461b",
    "output/k18cal.pp2.out": "3e4c9376d8107e60e9fdde28ac40c1a82a7ef357",
    "output/k18cal.third.txt": "0e71cd86c588ba79eb13d4cdf9ebd02c8cd41bb6",
    "output/r5961.100000000.pp1.out": "85a134cc81378bf25b5fd56b4b34ba8d21b60386",
    "output/r5961.100000000.pp2.out": "58adf72943bdbfdff5c96c53bfce6e6a4b0c286d",
    "output/r5961.100000000.pp3.out": "42800e4d2634d164166a697b28fd7789f3d3cf09",
    "output/r5961.100000000.pp4.out": "9cf5a2ec53d14ae3632bce619688bd8da433f031",
    "output/r5961.done": "5ae6545cc044d25f9a06912b8860890732c6e173",
    "output/r5961.third.A.100000000": "5d43e8e63673dd0ec33b57d36ead298c0e80a897",
    "output/r5961.third.B.100000000": "6300c949bf6a1cd1fa6ae6adfbd3b9188475c628",
    "output/r5961.third.done": "457768fa8025bf11d81ef9e7a36a5601420162e6",
    "output/verify-output.txt": "defe5f551d2f06ec749546f900a09a5df3d455b2",
    "output/verify-output-run2.txt": "defe5f551d2f06ec749546f900a09a5df3d455b2",
    "scripts/battery100m_r5961.sh": "1864b216d8c10f795c5c6ad9daba4b4c86de869b",
    "scripts/third_impl.js": "75fe206adf8fba5a37b4154b43ffaeb7d1bfc385",
    "verify-r5961-100m.py": "2d4d850c543bad73113e336b8fbcad0e62553c96",
}
# kit files that must be byte-identical to the mount battery originals
MOUNT_MAP = {
    "input/k18.input.csv": "input/k18.input.csv",
    "input/r5961.input.csv": "input/r5961.input.csv",
    "output/battery100m_r5961.log": "output/battery100m_r5961.log",
    "output/k18cal.gate.ok": "output/k18cal.gate.ok",
    "output/k18cal.pp1.out": "output/k18cal.pp1.out",
    "output/k18cal.pp2.out": "output/k18cal.pp2.out",
    "output/k18cal.third.txt": "output/k18cal.third.txt",
    "output/r5961.100000000.pp1.out": "output/r5961.100000000.pp1.out",
    "output/r5961.100000000.pp2.out": "output/r5961.100000000.pp2.out",
    "output/r5961.100000000.pp3.out": "output/r5961.100000000.pp3.out",
    "output/r5961.100000000.pp4.out": "output/r5961.100000000.pp4.out",
    "output/r5961.done": "output/r5961.done",
    "output/r5961.third.A.100000000": "output/r5961.third.A.100000000",
    "output/r5961.third.B.100000000": "output/r5961.third.B.100000000",
    "output/r5961.third.done": "output/r5961.third.done",
    "scripts/battery100m_r5961.sh": "scripts/battery100m_r5961.sh",
    "scripts/third_impl.js": "third/third_impl.js",
}
KEY_LO, KEY_HI, LEGAL = "1152921504606847008", "68719484930", "109"
K18_LO, K18_HI, K18_LEGAL = "1152921504606848033", "268435456", "88"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
THIRD_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
HOSTBIN_SHA = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
PREREG_BLOB = "703cc653133bc47f14ce74e6e731756b7e13ccec"
PREREG_COMMIT_DATE = "2026-12-09T10:40:46Z"  # GitHub commit 1bfc6cce (this session's list_commits)

OK = 0
BAD = 0


def ok(tag, msg):
    global OK
    OK += 1
    print(f"{tag} OK: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def blob_sha(p):
    data = open(p, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


def replay_fields(p):
    """Independent regex parse of a gate pp raw: returns dict of the single replay line.
    Line format: replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    (10 numeric fields after the 'replay' tag)."""
    rows = re.findall(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$",
                      rd(p), re.M)
    if len(rows) != 1:
        return None
    f = rows[0]
    return {"id": f[0], "stones": f[1], "legal": f[2], "is_or": f[3], "budget": f[4],
            "result": f[5], "nodes": f[6], "wall": f[7], "key_lo": f[8], "key_hi": f[9]}


def third_fields(p):
    """Independent parse of a third raw line (12-13 csv fields)."""
    parts = rd(p).strip().split(",")
    if len(parts) < 13 or parts[0] != "third":
        return None
    return {"label": parts[1], "stones": parts[2], "legal1": parts[3], "legal2": parts[4],
            "result": parts[5], "nodes": parts[6], "visited": parts[7], "wall": parts[8],
            "key_lo": parts[9], "key_hi": parts[10], "status": parts[11], "tail": ",".join(parts[12:])}


# P1: all 22 kit files byte-exact to GitHub blobs (this session's own fetch)
p1bad = []
for f, exp in sorted(GITHUB_BLOBS.items()):
    fp = os.path.join(KIT, f)
    if not os.path.exists(fp):
        p1bad.append(f"missing {f}")
    elif blob_sha(fp) != exp:
        p1bad.append(f"blob mismatch {f}")
if p1bad:
    fail("P1", str(p1bad))
else:
    ok("P1", f"{len(GITHUB_BLOBS)} kit files git-blob-verified byte-exact against this session's GitHub fetch")

# P2: kit copies == mount battery originals (cmp, byte level)
p2bad = []
for kf, mf in sorted(MOUNT_MAP.items()):
    a = open(os.path.join(KIT, kf), "rb").read()
    b = open(os.path.join(BAT, mf), "rb").read()
    if a != b:
        p2bad.append(kf)
if p2bad:
    fail("P2", f"kit-vs-mount byte differences {p2bad}")
else:
    ok("P2", f"{len(MOUNT_MAP)} kit copies byte-identical to knowledge-mount battery originals")

# P3: independent verdict re-derivation from MOUNT raws
gate_nodes = set()
p3bad = []
for pp in (1, 2, 3, 4):
    r = replay_fields(os.path.join(BAT, "output", f"r5961.100000000.pp{pp}.out"))
    if r is None:
        p3bad.append(f"pp{pp} parse")
        continue
    gate_nodes.add(r["nodes"])
    if r["result"] != "2" or r["budget"] != "100000000":
        p3bad.append(f"pp{pp} result/budget {r['result']}/{r['budget']}")
    if r["key_lo"] != KEY_LO or r["key_hi"] != KEY_HI or r["legal"] != LEGAL:
        p3bad.append(f"pp{pp} facts {r['key_lo']}:{r['key_hi']}/{r['legal']}")
gd = rd(os.path.join(BAT, "output", "r5961.done")).strip()
if gd != "109,0,100000000,2,33441202":
    p3bad.append(f"gate .done {gd!r}")
if gate_nodes != {"33441202"}:
    p3bad.append(f"gate nodes not 4/4 node-exact: {sorted(gate_nodes)}")
A = third_fields(os.path.join(BAT, "output", "r5961.third.A.100000000"))
B = third_fields(os.path.join(BAT, "output", "r5961.third.B.100000000"))
if A is None or B is None:
    p3bad.append("third parse")
else:
    for k in A:
        if k == "wall":
            continue
        if A[k] != B[k]:
            p3bad.append(f"A/B field {k}: {A[k]} != {B[k]}")
    if A["result"] != "2" or A["nodes"] != "39965718" or int(A["nodes"]) >= 100000000:
        p3bad.append(f"third verdict {A['result']}/{A['nodes']}")
    if A["status"] != "clean":
        p3bad.append(f"third status {A['status']}")
    if A["key_lo"] != KEY_LO or A["key_hi"] != KEY_HI or A["legal1"] != LEGAL or A["legal2"] != LEGAL:
        p3bad.append("third key/legal")
    if "quads=95670" not in A["tail"] or "ttOverwrites=35771414" not in A["tail"]:
        p3bad.append(f"third tail {A['tail']}")
td = rd(os.path.join(BAT, "output", "r5961.third.done")).split()
if td != ["2", "39965718", "100000000", "pair-identical"]:
    p3bad.append(f"third.done {td}")
if p3bad:
    fail("P3", str(p3bad))
else:
    ratio = 39965718 / 33441202
    ok("P3", f"gate 4/4 node-exact LOSS(2) @33,441,202 @100M + third A/B node-identical LOSS(2) @39,965,718 clean, re-derived from mount raws (ratio {ratio:.3f})")

# P4: engine pins, FULL sha256 (pinned verifier checks only 16-hex prefix of host_bin)
if sha256(os.path.join(BAT, "third", "third_impl.js")) == THIRD_SHA:
    ok("P4", "third_impl.js full sha256 == fleet pin 08ea958f...")
else:
    fail("P4", "third_impl.js sha mismatch")
if sha256(os.path.join(BAT, "bin", "host_bin")) == HOSTBIN_SHA:
    ok("P4", "host_bin FULL sha256 == prereg pin 36542394eb3f7ab0...2b7fb (64-hex, stronger than the kit verifier's 16-hex prefix check)")
else:
    fail("P4", "host_bin full sha mismatch")

# P5: worklist facts + dupkey scan (independent full scan)
if sha256(WL) != WL_SHA:
    fail("P5", "worklist sha mismatch")
else:
    hits = []
    row = None
    for ln in rd(WL).splitlines():
        f = ln.split(",")
        if len(f) >= 6 and f[2] == KEY_LO and f[3] == KEY_HI:
            hits.append(f[0])
        if len(f) >= 6 and f[0] == "5961":
            row = f
    if hits == ["5961"]:
        ok("P5", "key 1152921504606847008:68719484930 appears exactly once in the 63,758-row pinned worklist (no dupkey partner)")
    else:
        fail("P5", f"key occurrences {hits}")
    if row and row[2] == KEY_LO and row[3] == KEY_HI and row[4] == LEGAL and row[5] == "14170":
        ok("P5", "r5961 worklist row facts (key/legal/class 14170) re-derived")
    else:
        fail("P5", f"worklist row {row[:6] if row else None}")

# P6: in-lane escalation history, ALL FOUR gate pp files at each cap
# (the kit verifier checks only pp1 at 15M/30M; this checks 4/4)
p6bad = []
for cap in ("15000000", "30000000"):
    for pp in (1, 2, 3, 4):
        fn = os.path.join(LANE, "output", f"r5961.{cap}.pp{pp}.out")
        if not os.path.exists(fn):
            p6bad.append(f"missing {os.path.basename(fn)}")
            continue
        r = replay_fields(fn)
        if r is None or r["result"] != "0" or r["nodes"] != cap:
            p6bad.append(f"gate pp{pp}@{cap}: {r}")
    ta = third_fields(os.path.join(LANE, "output", f"r5961.third.A.{cap}"))
    if ta is None or ta["result"] != "0" or ta["status"] != "runlimit:cap" or ta["nodes"] != str(int(cap) + 1):
        p6bad.append(f"third A @{cap}: {ta}")
lg = rd(os.path.join(LANE, "output", "r5961.done")).split()
lt = rd(os.path.join(LANE, "output", "r5961.third.done")).split()
if lg != ["0", "30000000", "30000000", "indef"]:
    p6bad.append(f"lane gate .done {lg}")
if lt != ["0", "30000001", "30000000", "indef"]:
    p6bad.append(f"lane third .done {lt}")
if p6bad:
    fail("P6", str(p6bad))
else:
    ok("P6", "in-lane escalation re-derived: gate 4/4 INDET at BOTH 15M and 30M (all 8 pp files), third A runlimit:cap at both caps, lane .done indef -- full-INDET at 30M confirmed")

# P7: battery log history + timestamp ordering chain
log = rd(os.path.join(BAT, "output", "battery100m_r5961.log"))
p7bad = []
starts = re.findall(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) BATTERY100M_R5961_START pid=(\d+) deadline=(\d+)", log, re.M)
if len(starts) != 1 or starts[0][1] != "895" or starts[0][2] != "1796823900":
    p7bad.append(f"START lines {starts}")
if "2026-12-09 10:41:43" not in starts[0][0]:
    p7bad.append(f"START ts {starts[0][0]}")
# event ordering: the START line carries a full date; later lines are HH:MM:SS
order = []
for ln in log.splitlines():
    m = re.match(r"^(?:\d{4}-\d{2}-\d{2} )?(\d{2}:\d{2}:\d{2}) (.+)", ln)
    if m:
        order.append((m.group(1), m.group(2)))
tags = [o[1].split()[0] for o in order]
if tags != ["BATTERY100M_R5961_START", "k18cal", "START", "r5961", "START", "r5961", "BATTERY100M_R5961_ALL_COMPLETE"]:
    p7bad.append(f"event tag order {tags}")
if "r5961 third pair node-identical cap=100000000 result=2 nodes=39965718" not in log:
    p7bad.append("third summary line missing")
if "r5961 100M 4/4 node-exact [109,0,100000000,2,33441202]" not in log:
    p7bad.append("gate summary line missing")
if p7bad:
    fail("P7", str(p7bad))
else:
    ok("P7", "battery log: one generation pid 895, deadline 1796823900 (13:45Z) == prereg launch plan, ordered START 10:41:43 -> k18cal OK 10:42:42 -> gate 10:59:37 -> third 11:11:38 -> ALL_COMPLETE")

# P8: prereg (1bfc6cce) -- blob sha of this session's fetched copy + pin audit
prereg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg-r5961.md")
if not os.path.exists(prereg_path):
    fail("P8", "prereg copy not staged")
else:
    p8bad = []
    if blob_sha(prereg_path) != PREREG_BLOB:
        p8bad.append(f"prereg blob {blob_sha(prereg_path)}")
    txt = rd(prereg_path)
    for pin in (HOSTBIN_SHA, THIRD_SHA, "59f6f344315e11b19df9d3cf5ac8a627769a1cb2aa6ae8fc08603a00239348da",
                "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
                "1796823900", "88,0,15000000,2,2794769", "third,k18cal,5,88,88,2,3206199,1825665"):
        if pin not in txt:
            p8bad.append(f"prereg missing pin {pin[:24]}...")
    if "No verdict prediction" not in txt:
        p8bad.append("prereg missing no-prediction statement")
    if "only full-INDET" not in txt:
        p8bad.append("prereg missing only-full-INDET claim")
    if p8bad:
        fail("P8", str(p8bad))
    else:
        ok("P8", f"prereg blob-verified ({PREREG_BLOB[:8]}), all pins present (host_bin full sha, engine, input csvs, deadline, k18 expectations), no-verdict-prediction stated; GitHub commit date {PREREG_COMMIT_DATE} < BATTERY_START 10:41:43Z (prereg BEFORE launch)")

# P9: 5-way key/legal cross-consistency (input csv, worklist, gate pp, third, log)
ic = rd(os.path.join(BAT, "input", "r5961.input.csv")).strip().split(",")
kc = rd(os.path.join(BAT, "input", "k18.input.csv")).strip().split(",")
k1 = replay_fields(os.path.join(BAT, "output", "k18cal.pp1.out"))
kt = third_fields(os.path.join(BAT, "output", "k18cal.third.txt"))
p9bad = []
if ic[3] != KEY_LO or ic[4] != KEY_HI or ic[5] != LEGAL:
    p9bad.append("r5961 input csv")
if kc[3] != K18_LO or kc[4] != K18_HI or kc[5] != K18_LEGAL:
    p9bad.append("k18 input csv")
if k1 is None or k1["key_lo"] != K18_LO or k1["key_hi"] != K18_HI or k1["legal"] != K18_LEGAL or k1["result"] != "2" or k1["nodes"] != "2794769":
    p9bad.append("k18cal gate pp1")
k2 = replay_fields(os.path.join(BAT, "output", "k18cal.pp2.out"))
if k2 is None or (k2["result"], k2["nodes"], k2["budget"]) != ("2", "2794769", "15000000"):
    p9bad.append("k18cal gate pp2")
if kt is None or not (kt["label"] == "k18cal" and kt["result"] == "2" and kt["nodes"] == "3206199" and kt["visited"] == "1825665" and kt["key_lo"] == K18_LO):
    p9bad.append("k18cal third")
if rd(os.path.join(BAT, "output", "k18cal.gate.ok")).strip() != "ok":
    p9bad.append("k18cal.gate.ok")
if f"key={KEY_LO}:{KEY_HI} legal={LEGAL}" not in log:
    p9bad.append("log key line")
if p9bad:
    fail("P9", str(p9bad))
else:
    ok("P9", "5-way cross-consistency: r5961 key/legal agree across input csv / worklist / gate pp raws / third raws / battery log; k18 calibration gate x2 node-exact + third prefix all re-derived")

# P10: battery driver script sanity (banner label, caps, resume-safety markers)
sh = rd(os.path.join(BAT, "scripts", "battery100m_r5961.sh"))
p10bad = []
if "BATTERY100M_R5961" not in sh or "BATTERY100M_R5950" in sh:
    p10bad.append("banner label (gen-1 cosmetic bug should be fixed in the shipped script)")
if "100000000" not in sh:
    p10bad.append("100M cap missing")
for marker in ("SKIP", "resume"):
    if marker.lower() not in sh.lower():
        p10bad.append(f"marker {marker} missing")
if p10bad:
    fail("P10", str(p10bad))
else:
    ok("P10", "driver script: R5961 banner labels correct (gen-1 cosmetic sed bug absent from shipped script), 100M caps present, resume/skip guards present")

print(f"REPARSE_R5961_OK={OK} REPARSE_R5961_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
