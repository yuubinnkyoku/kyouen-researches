#!/usr/bin/env python3
"""reparse_r5840.py -- THIRD-PARTY INDEPENDENT re-parse of the r5840
third-60M battery CLOSED kit (commit 3471b4b1, published 2026-12-09
12:03:34Z by the owning session). This implementation is independent of
the kit's own verifier (verify-r5840-60m.py is NOT executed here; it was
read only to diagnose the pid erratum); every fact is re-derived from
primary raws (knowledge-mount battery dir + 14165 lane dir + pinned
worklist) and from GitHub blob SHAs collected by this session's own
API fetches.

Findings so far (this session, before this script ran):
  * all 8 mount-backed kit files: git blob == GitHub blob (byte-exact)
  * kit-only files staged from GitHub, blob-verified
  * verify-output.txt == verify-output-run2.txt (same GitHub blob)
  * ERRATUM-2: README.md and the kit verifier's V6 message print
    "pid 2104"; the primary log says pid=2106. Same pattern as r5965
    (1661 vs 1663, ERRATUM-1 in the r5965 re-parse kit): the verifier
    never parses the pid (hardcoded string), so no check was
    bypassed; cosmetic, verdict chain unaffected.
  * ERRATUM-3 (minor): README prints third/gate node ratio "1.214";
    actual 36023868/29642973 = 1.2153 (rounding slip, cosmetic).

Checks (P1-P10). Exit 0 iff REPARSE_R5840_BAD == 0.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_n11-r5840-third60m-battery-20261209")
LANE = os.path.join(KJ, "_n11-176th-class14165-lane")
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit")
WL = os.path.join(LANE, "input", "probe-worklist.csv")

# GitHub blob SHAs (40-hex) collected 2026-12-09 ~12:1xZ by this session
# via github_app.get_file_contents on main (kit published at 3471b4b1).
GITHUB_BLOBS = {
    "MANIFEST-sha256": "5982c2d2c973514909a8c70056fcdbbb9389779b",
    "README.md": "d14bb1cd67bb4be863522105121841375c0fb475",
    "input/r5840.input.csv": "ecf4e2262b7117f97c10f49490390c8b02e1bea2",
    "output/r5840.third.A.60000000": "4091abf24f93042200ba46cfe944e85bcb7ae4ee",
    "output/r5840.third.A.60000000.err": "93ec4777bb5bf270b395e5d480d2d4cf01072a10",
    "output/r5840.third.B.60000000": "46bbeab530ecf59d4b6a4b3eea97f82eb497208f",
    "output/r5840.third.B.60000000.err": "1755731bc632a8d0478a2afd3d2ce39012489339",
    "output/third60m.log": "4976df6f258f8d28d46cb82615820e8a14360de8",
    "output/verify-output.txt": "ccba5db8c3617f38e7d6caf55d68c3720fbef384",
    "output/verify-output-run2.txt": "ccba5db8c3617f38e7d6caf55d68c3720fbef384",
    "scripts/third60m_r5840.sh": "3b2a9f12e13e9842342d16b51500098a092d03db",
    "scripts/third_impl.js": "75fe206adf8fba5a37b4154b43ffaeb7d1bfc385",
    "verify-r5840-60m.py": "4d68e0d2efc2ed73ef9e72299f318f5c8349d92d",
}
# kit files that must be byte-identical to the mount battery originals
MOUNT_MAP = {
    "input/r5840.input.csv": "input/r5840.input.csv",
    "output/r5840.third.A.60000000": "output/r5840.third.A.60000000",
    "output/r5840.third.A.60000000.err": "output/r5840.third.A.60000000.err",
    "output/r5840.third.B.60000000": "output/r5840.third.B.60000000",
    "output/r5840.third.B.60000000.err": "output/r5840.third.B.60000000.err",
    "output/third60m.log": "output/third60m.log",
    "scripts/third60m_r5840.sh": "scripts/third60m_r5840.sh",
    "scripts/third_impl.js": "third/third_impl.js",
}
KEY_LO, KEY_HI, LEGAL = "1152921504606847008", "65542", "110"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
THIRD_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
PREREG_BLOB = "c1d2504a8a01f9672760b38f010e4a42cc146e73"
PREREG_COMMIT_DATE = "2026-12-09T11:48:42Z"  # GitHub commit 4737b735 (this session's list_commits)
VERIFY_SCRIPT_COMMIT_DATE = "2026-12-09T11:49:18Z"  # GitHub commit 92509d78
KIT_COMMIT = "3471b4b1"      # published 2026-12-09T12:03:34Z
DEADLINE = "1796834700"
LOG_PID = "2106"             # primary log value (README/verifier print 2104: ERRATUM-2)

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
    Line format: replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi."""
    rows = re.findall(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$",
                      rd(p), re.M)
    if len(rows) != 1:
        return None
    f = rows[0]
    return {"id": f[0], "stones": f[1], "legal": f[2], "is_or": f[3], "budget": f[4],
            "result": f[5], "nodes": f[6], "wall": f[7], "key_lo": f[8], "key_hi": f[9]}


def third_fields(p):
    """Independent parse of a third raw line (13-15 csv fields)."""
    parts = rd(p).strip().split(",")
    if len(parts) < 13 or parts[0] != "third":
        return None
    return {"label": parts[1], "stones": parts[2], "legal1": parts[3], "legal2": parts[4],
            "result": parts[5], "nodes": parts[6], "visited": parts[7], "wall": parts[8],
            "key_lo": parts[9], "key_hi": parts[10], "status": parts[11], "tail": ",".join(parts[12:])}


# P1: all 13 kit files byte-exact to GitHub blobs (this session's own fetch)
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
    ok("P1", f"{len(GITHUB_BLOBS)} kit files git-blob-verified byte-exact against this session's GitHub fetch (incl. verify-output run1==run2 blob ccba5db8: 2-run byte-identical claim confirmed at blob level)")

# P2: kit copies == mount battery originals (byte level)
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

# P3: independent verdict re-derivation from MOUNT raws (battery 60M third)
A = third_fields(os.path.join(BAT, "output", "r5840.third.A.60000000"))
B = third_fields(os.path.join(BAT, "output", "r5840.third.B.60000000"))
p3bad = []
if A is None or B is None:
    p3bad.append("third parse")
else:
    for k in A:
        if k == "wall":
            continue
        if A[k] != B[k]:
            p3bad.append(f"A/B field {k}: {A[k]} != {B[k]}")
    if A["result"] != "2" or A["nodes"] != "36023868" or int(A["nodes"]) >= 60000000:
        p3bad.append(f"third verdict {A['result']}/{A['nodes']}")
    if A["visited"] != "17837483":
        p3bad.append(f"third visited {A['visited']}")
    if A["status"] != "clean":
        p3bad.append(f"third status {A['status']}")
    if A["wall"] != "455.92" or B["wall"] != "326.50":
        p3bad.append(f"walls {A['wall']}/{B['wall']}")
    if A["key_lo"] != KEY_LO or A["key_hi"] != KEY_HI or A["legal1"] != LEGAL or A["legal2"] != LEGAL:
        p3bad.append("third key/legal")
    if "quads=95670" not in A["tail"] or "ttOverwrites=31829564" not in A["tail"] or "memoPower=22" not in A["tail"]:
        p3bad.append(f"third tail {A['tail']}")
if p3bad:
    fail("P3", str(p3bad))
else:
    ratio = 36023868 / 29642973
    ok("P3", f"third A/B node-identical LOSS(2) @36,023,868 @60M (visited 17,837,483, clean, walls 455.92/326.50), re-derived from mount raws (vs gate ratio {ratio:.4f}; README prints 1.214, see ERRATUM-3)")

# P4: engine pin, FULL sha256 (fleet pin)
if sha256(os.path.join(BAT, "third", "third_impl.js")) == THIRD_SHA:
    ok("P4", "third_impl.js full sha256 == fleet pin 08ea958f... (no host_bin in this battery: gate already decided in-lane, third-only escalation)")
else:
    fail("P4", "third_impl.js sha mismatch")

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
        if len(f) >= 6 and f[0] == "5840":
            row = f
    if hits == ["5840"]:
        ok("P5", "key 1152921504606847008:65542 appears exactly once in the 63,758-row pinned worklist (no dupkey partner)")
    else:
        fail("P5", f"key occurrences {hits}")
    if row and row[1] == "483837" and row[2] == KEY_LO and row[3] == KEY_HI and row[4] == LEGAL and row[5] == "14165":
        ok("P5", "r5840 worklist row facts (s5_index 483837, key/legal/serving_class 14165) re-derived")
    else:
        fail("P5", f"worklist row {row[:6] if row else None}")

# P6: in-lane escalation history, ALL FOUR gate pp files at each cap
# (the kit verifier reads only pp1 at 15M; this checks 8/8) + both third A caps
p6bad = []
for cap, res, nodes in (("15000000", "0", "15000000"), ("30000000", "2", "29642973")):
    got = set()
    for pp in (1, 2, 3, 4):
        fn = os.path.join(LANE, "output", f"r5840.{cap}.pp{pp}.out")
        if not os.path.exists(fn):
            p6bad.append(f"missing {os.path.basename(fn)}")
            continue
        r = replay_fields(fn)
        if r is None or r["result"] != res or r["nodes"] != nodes or r["budget"] != cap:
            p6bad.append(f"gate pp{pp}@{cap}: {r}")
        if r and (r["key_lo"] != KEY_LO or r["key_hi"] != KEY_HI or r["legal"] != LEGAL):
            p6bad.append(f"gate pp{pp}@{cap} facts")
        got.add(r["nodes"] if r else None)
    if got != {nodes}:
        p6bad.append(f"gate @{cap} not 4/4 node-exact: {sorted(got)}")
for cap, nodes, visited in (("15000000", "15000001", "7491016"), ("30000000", "30000001", "14838492")):
    ta = third_fields(os.path.join(LANE, "output", f"r5840.third.A.{cap}"))
    if ta is None or ta["result"] != "0" or ta["status"] != "runlimit:cap" or ta["nodes"] != nodes or ta["visited"] != visited:
        p6bad.append(f"third A @{cap}: {ta}")
lg = rd(os.path.join(LANE, "output", "r5840.done")).split()
lt = rd(os.path.join(LANE, "output", "r5840.third.done")).split()
if lg != ["2", "29642973", "30000000"]:
    p6bad.append(f"lane gate .done {lg}")
if lt != ["0", "30000001", "30000000", "indef"]:
    p6bad.append(f"lane third .done {lt}")
if p6bad:
    fail("P6", str(p6bad))
else:
    ok("P6", "in-lane escalation re-derived: gate 4/4 INDET @15M -> 4/4 node-exact LOSS(2) @29,642,973 @30M (all 8 pp files), third A runlimit:cap at both caps (7,491,016 / 14,838,492 visited), lane .done 2 29642973 30000000 + third .done indef -- two-impl-open at 30M confirmed")

# P7: battery log history + timestamp ordering chain + ERRATUM-2
log = rd(os.path.join(BAT, "output", "third60m.log"))
p7bad = []
starts = re.findall(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) THIRD60M_R5840_START pid=(\d+) deadline=(\d+) third=([0-9a-f]{16})",
                    log, re.M)
if len(starts) != 1:
    p7bad.append(f"START lines {starts}")
else:
    ts, pid, dl, eng = starts[0]
    if ts != "2026-12-09 11:48:45":
        p7bad.append(f"START ts {ts}")
    if pid != LOG_PID:
        p7bad.append(f"START pid {pid} != {LOG_PID}")
    if dl != DEADLINE:
        p7bad.append(f"START deadline {dl}")
    if eng != THIRD_SHA[:16]:
        p7bad.append(f"START engine pin {eng}")
order = []
for ln in log.splitlines():
    m = re.match(r"^(?:\d{4}-\d{2}-\d{2} )?(\d{2}:\d{2}:\d{2}) (.+)", ln)
    if m:
        order.append((m.group(1), m.group(2)))
tags = [o[1].split()[0] for o in order]
if tags != ["THIRD60M_R5840_START", "r5840", "r5840", "THIRD60M_R5840_ALL_COMPLETE"]:
    p7bad.append(f"event tag order {tags}")
times = [o[0] for o in order]
if times != sorted(times):
    p7bad.append(f"event times not monotonic {times}")
if "r5840 third pair node-identical (fields 1-8,10-): 2,36023868" not in log:
    p7bad.append("third pair summary line missing")
if "THIRD60M_R5840_ALL_COMPLETE" not in log:
    p7bad.append("ALL_COMPLETE missing")
if p7bad:
    fail("P7", str(p7bad))
else:
    ok("P7", f"battery log: one generation pid {LOG_PID}, deadline {DEADLINE}, engine pin in START line, ordered START 11:48:45 -> A done 11:56:25 -> B done 12:01:52 -> ALL_COMPLETE 12:01:53")
    # ERRATUM-2: README + kit verifier V6 message print pid 2104; log says 2106.
    readme = rd(os.path.join(KIT, "README.md"))
    vo = rd(os.path.join(KIT, "output", "verify-output.txt"))
    if "(pid 2104)" in readme and "pid 2104" in vo and LOG_PID == "2106":
        print("ERRATUM-2 (disclosed, cosmetic): README.md and kit verifier V6 message print 'pid 2104'; "
              "primary log START line says pid=2106. The kit verifier never parses the pid "
              "(hardcoded string in verify-r5840-60m.py line 184), so no check was bypassed; "
              "verdict chain unaffected. Same pattern as r5965 (1661 vs 1663, ERRATUM-1 in the "
              "r5965 re-parse kit): systematic in the owning session's third-60M CLOSED kits.")
    else:
        print("ERRATUM-2: pid narrative now consistent (README/verifier vs log) -- erratum appears fixed")
    # ERRATUM-3: README ratio rounding
    if "1.214" in readme:
        print("ERRATUM-3 (disclosed, cosmetic): README prints third/gate node ratio '1.214'; "
              "actual 36023868/29642973 = 1.2153 (rounding slip). Primary node counts "
              "36,023,868 and 29,642,973 are re-derived and correct.")

# P8: prereg (4737b735) -- blob sha of this session's fetched copy + pin audit
prereg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg-r5840.md")
if not os.path.exists(prereg_path):
    fail("P8", "prereg copy not staged")
else:
    p8bad = []
    if blob_sha(prereg_path) != PREREG_BLOB:
        p8bad.append(f"prereg blob {blob_sha(prereg_path)}")
    txt = rd(prereg_path)
    for pin in (THIRD_SHA[:8], WL_SHA[:16], KEY_LO, KEY_HI, "legal 110",
                "LOSS(2) @ 29,642,973", "2 29642973 30000000",
                "0 30000001 30000000 indef", "7,491,016", "14,838,492",
                "60M cap", "pair node-identical"):
        if pin not in txt:
            p8bad.append(f"prereg missing pin {pin[:24]}")
    if "LOSS(2)**, A/B pair node-identical" not in txt:
        p8bad.append("prereg missing LOSS(2) pair-identical prediction")
    if "NOT consumed" not in txt:
        p8bad.append("prereg missing no-consume statement")
    if "UNKNOWN" not in txt:
        p8bad.append("prereg missing UNKNOWN statement")
    if "4th concurrent heavy process" not in txt:
        p8bad.append("prereg missing CPU disclosure")
    if p8bad:
        fail("P8", str(p8bad))
    else:
        ok("P8", f"prereg blob-verified ({PREREG_BLOB[:8]}), all pins present (engine, worklist, key/legal, measured gate/third state, 60M cap, LOSS(2) pair-identical prediction, no-consume + UNKNOWN + 4th-process CPU disclosure); GitHub commit date {PREREG_COMMIT_DATE} < BATTERY_START 11:48:45Z (prereg BEFORE launch, 3s margin); prediction held exactly (LOSS(2) @36,023,868 A/B node-identical); verify script 92509d78 {VERIFY_SCRIPT_COMMIT_DATE} published before completion 12:01:53Z")

# P9: cross-consistency (input csv / worklist / gate pp / third / log / MANIFEST pins / err sidecars)
ic = rd(os.path.join(BAT, "input", "r5840.input.csv")).strip().split(",")
g30 = replay_fields(os.path.join(LANE, "output", "r5840.30000000.pp1.out"))
p9bad = []
if ic[3] != KEY_LO or ic[4] != KEY_HI or ic[5] != LEGAL or ic[2] != "5":
    p9bad.append("input csv facts")
if g30 is None or g30["key_lo"] != KEY_LO or g30["key_hi"] != KEY_HI or g30["legal"] != LEGAL:
    p9bad.append("gate pp1 key/legal")
if KEY_LO not in log or KEY_HI not in log:
    p9bad.append("log key line")
# MANIFEST pins: independent sha256 re-derivation of all 10 pinned kit files
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    parts = ln.split()
    if len(parts) == 2:
        man[parts[1]] = parts[0]
if len(man) != 10:
    p9bad.append(f"MANIFEST pin count {len(man)}")
for mf, ms in sorted(man.items()):
    fp = os.path.join(KIT, mf)
    if not os.path.exists(fp):
        p9bad.append(f"MANIFEST target missing {mf}")
    elif sha256(fp) != ms:
        p9bad.append(f"MANIFEST sha256 mismatch {mf}")
# A/B err sidecars: benign UNDICI warning only
for side in ("A", "B"):
    ep = os.path.join(BAT, "output", f"r5840.third.{side}.60000000.err")
    lines = [l for l in rd(ep).splitlines() if l.strip()]
    if len(lines) != 2 or not re.match(r"^\(node:\d+\) \[UNDICI-EHPA\] Warning: EnvHttpProxyAgent", lines[0]) or not lines[1].startswith("(Use `node --trace-warnings"):
        p9bad.append(f"{side}.err not benign: {lines}")
if p9bad:
    fail("P9", str(p9bad))
else:
    ok("P9", "cross-consistency: key/legal agree across input csv / worklist / gate pp raws / third raws / battery log; all 10 MANIFEST sha256 pins independently re-verified; A/B stderr sidecars benign (UNDICI env-proxy warning only)")

# P10: battery driver script sanity (banner label, cap, resume/deadline guards)
sh = rd(os.path.join(BAT, "scripts", "third60m_r5840.sh"))
p10bad = []
if "THIRD60M_R5840" not in sh or "THIRD60M_R5845" in sh:
    p10bad.append("banner label")
if "60000000" not in sh or "CAP=60000000" not in sh:
    p10bad.append("60M cap missing")
for marker in ("SKIP", "resume", "deadline"):
    if marker.lower() not in sh.lower():
        p10bad.append(f"marker {marker} missing")
if "nice" in sh and "NO nice" not in sh and "no nice" not in sh:
    p10bad.append("nice usage without the no-nice erratum note")
if p10bad:
    fail("P10", str(p10bad))
else:
    ok("P10", "driver script: THIRD60M_R5840 banner, CAP=60000000, resume/skip + deadline guards present, no-nice per 1-core cgroup erratum b5f22cac")

print(f"REPARSE_R5840_OK={OK} REPARSE_R5840_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
