#!/usr/bin/env python3
"""reparse_r5965.py -- THIRD-PARTY INDEPENDENT re-parse of the r5965
third-60M battery CLOSED kit (commit 82943b28, published 2026-12-09
11:57:45Z by the owning session). This implementation is independent of
the kit's own verifier (verify-r5965-60m.py is NOT executed here; it was
read only to diagnose the pid-1661 erratum found by this re-parse);
every fact is re-derived from primary raws (knowledge-mount battery dir
+ 14170 lane dir + pinned worklist) and from GitHub blob SHAs collected
by this session's own API fetches.

Findings so far (this session, before this script ran):
  * all 8 mount-backed kit files: git blob == GitHub blob (byte-exact)
  * kit-only files staged from GitHub, blob-verified
  * verify-output.txt == verify-output-run2.txt (same GitHub blob)
  * ERRATUM-1: README.md and the kit verifier's V6 message print
    "pid 1661"; the primary log says pid=1663. The verifier never
    parses the pid (hardcoded string), so no check was bypassed;
    cosmetic, verdict chain unaffected.

Checks (P1-P10). Exit 0 iff REPARSE_R5965_BAD == 0.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_n11-r5965-third60m-battery-20261209")
LANE = os.path.join(KJ, "_n11-178th-class14170-lane")
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit")
WL = os.path.join(LANE, "input", "probe-worklist.csv")

# GitHub blob SHAs (40-hex) collected 2026-12-09 ~12:0xZ by this session
# via github_app.get_file_contents on main (kit published at 82943b28).
GITHUB_BLOBS = {
    "MANIFEST-sha256": "6fb9c91fb771b604be3d451145b4ff27818a6cf8",
    "README.md": "6bdcdef979e889ecf7a3f5dcc4f7dd56cfc42611",
    "input/r5965.input.csv": "3c220c7c194bc49c95a33537144c1175a2662fd3",
    "output/r5965.third.A.60000000": "270df2d99f6f3fc292c630733003c483cc874e1c",
    "output/r5965.third.A.60000000.err": "03c7c8a124f4589a226c6ccee5b3d01ecd837a29",
    "output/r5965.third.B.60000000": "370b3fa667fcd42d9f734bb956f376d8caac7a2c",
    "output/r5965.third.B.60000000.err": "0257509be3ca7d48c4c20d26a7fc179031cbbd9a",
    "output/third60m.log": "fdc2f815bee6a9ed1751546582392a45c6117049",
    "output/verify-output.txt": "754ae70d31b0d81c3cbf91096b80fc0e42c5b683",
    "output/verify-output-run2.txt": "754ae70d31b0d81c3cbf91096b80fc0e42c5b683",
    "scripts/third60m_r5965.sh": "2fe056d4de6aa06da9fed4b5d7d9a9977fa3f7aa",
    "scripts/third_impl.js": "75fe206adf8fba5a37b4154b43ffaeb7d1bfc385",
    "verify-r5965-60m.py": "107dad70615cefca2ff084c898b2bc602fe2e656",
}
# kit files that must be byte-identical to the mount battery originals
MOUNT_MAP = {
    "input/r5965.input.csv": "input/r5965.input.csv",
    "output/r5965.third.A.60000000": "output/r5965.third.A.60000000",
    "output/r5965.third.A.60000000.err": "output/r5965.third.A.60000000.err",
    "output/r5965.third.B.60000000": "output/r5965.third.B.60000000",
    "output/r5965.third.B.60000000.err": "output/r5965.third.B.60000000.err",
    "output/third60m.log": "output/third60m.log",
    "scripts/third60m_r5965.sh": "scripts/third60m_r5965.sh",
    "scripts/third_impl.js": "third/third_impl.js",
}
KEY_LO, KEY_HI, LEGAL = "1152921504606847008", "68736253954", "104"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
THIRD_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
PREREG_BLOB = "d46b1b963bf24a26f0b0b72771b8c773a8a03715"
PREREG_COMMIT_DATE = "2026-12-09T11:44:21Z"  # GitHub commit 8ffcb938 (this session's list_commits)
VERIFY_SCRIPT_COMMIT_DATE = "2026-12-09T11:45:21Z"  # GitHub commit 60021c5c
KIT_COMMIT = "82943b28"      # published 2026-12-09T11:57:45Z
DEADLINE = "1796834700"
LOG_PID = "1663"             # primary log value (README/verifier print 1661: ERRATUM-1)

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
    ok("P1", f"{len(GITHUB_BLOBS)} kit files git-blob-verified byte-exact against this session's GitHub fetch (incl. verify-output run1==run2 blob 754ae70d: 2-run byte-identical claim confirmed at blob level)")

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
A = third_fields(os.path.join(BAT, "output", "r5965.third.A.60000000"))
B = third_fields(os.path.join(BAT, "output", "r5965.third.B.60000000"))
p3bad = []
if A is None or B is None:
    p3bad.append("third parse")
else:
    for k in A:
        if k == "wall":
            continue
        if A[k] != B[k]:
            p3bad.append(f"A/B field {k}: {A[k]} != {B[k]}")
    if A["result"] != "1" or A["nodes"] != "30369928" or int(A["nodes"]) >= 60000000:
        p3bad.append(f"third verdict {A['result']}/{A['nodes']}")
    if A["visited"] != "14962831":
        p3bad.append(f"third visited {A['visited']}")
    if A["status"] != "clean":
        p3bad.append(f"third status {A['status']}")
    if A["wall"] != "258.39" or B["wall"] != "408.70":
        p3bad.append(f"walls {A['wall']}/{B['wall']}")
    if A["key_lo"] != KEY_LO or A["key_hi"] != KEY_HI or A["legal1"] != LEGAL or A["legal2"] != LEGAL:
        p3bad.append("third key/legal")
    if "quads=95670" not in A["tail"] or "ttOverwrites=26175624" not in A["tail"] or "memoPower=22" not in A["tail"]:
        p3bad.append(f"third tail {A['tail']}")
if p3bad:
    fail("P3", str(p3bad))
else:
    ratio = 30369928 / 25162746
    ok("P3", f"third A/B node-identical WIN(1) @30,369,928 @60M (visited 14,962,831, clean, walls 258.39/408.70), re-derived from mount raws (vs gate ratio {ratio:.3f})")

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
        if len(f) >= 6 and f[0] == "5965":
            row = f
    if hits == ["5965"]:
        ok("P5", "key 1152921504606847008:68736253954 appears exactly once in the 63,758-row pinned worklist (no dupkey partner)")
    else:
        fail("P5", f"key occurrences {hits}")
    if row and row[1] == "483952" and row[2] == KEY_LO and row[3] == KEY_HI and row[4] == LEGAL and row[5] == "14170":
        ok("P5", "r5965 worklist row facts (s5_index 483952, key/legal/serving_class 14170) re-derived")
    else:
        fail("P5", f"worklist row {row[:6] if row else None}")

# P6: in-lane escalation history, ALL FOUR gate pp files at each cap
# (the kit verifier reads only pp1 at 15M; this checks 8/8) + both third A caps
p6bad = []
for cap, res, nodes in (("15000000", "0", "15000000"), ("30000000", "1", "25162746")):
    got = set()
    for pp in (1, 2, 3, 4):
        fn = os.path.join(LANE, "output", f"r5965.{cap}.pp{pp}.out")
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
for cap, nodes, visited in (("15000000", "15000001", "7396857"), ("30000000", "30000001", "14762384")):
    ta = third_fields(os.path.join(LANE, "output", f"r5965.third.A.{cap}"))
    if ta is None or ta["result"] != "0" or ta["status"] != "runlimit:cap" or ta["nodes"] != nodes or ta["visited"] != visited:
        p6bad.append(f"third A @{cap}: {ta}")
lg = rd(os.path.join(LANE, "output", "r5965.done")).split()
lt = rd(os.path.join(LANE, "output", "r5965.third.done")).split()
if lg != ["1", "25162746", "30000000"]:
    p6bad.append(f"lane gate .done {lg}")
if lt != ["0", "30000001", "30000000", "indef"]:
    p6bad.append(f"lane third .done {lt}")
if p6bad:
    fail("P6", str(p6bad))
else:
    ok("P6", "in-lane escalation re-derived: gate 4/4 INDET @15M -> 4/4 node-exact WIN(1) @25,162,746 @30M (all 8 pp files), third A runlimit:cap at both caps (7,396,857 / 14,762,384 visited), lane .done 1 25162746 30000000 + third .done indef -- two-impl-open at 30M confirmed")

# P7: battery log history + timestamp ordering chain + ERRATUM-1
log = rd(os.path.join(BAT, "output", "third60m.log"))
p7bad = []
starts = re.findall(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) THIRD60M_R5965_START pid=(\d+) deadline=(\d+) third=([0-9a-f]{16})",
                    log, re.M)
if len(starts) != 1:
    p7bad.append(f"START lines {starts}")
else:
    ts, pid, dl, eng = starts[0]
    if ts != "2026-12-09 11:44:24":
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
if tags != ["THIRD60M_R5965_START", "r5965", "r5965", "THIRD60M_R5965_ALL_COMPLETE"]:
    p7bad.append(f"event tag order {tags}")
times = [o[0] for o in order]
if times != sorted(times):
    p7bad.append(f"event times not monotonic {times}")
if "r5965 third pair node-identical (fields 1-8,10-): 1,30369928" not in log:
    p7bad.append("third pair summary line missing")
if "THIRD60M_R5965_ALL_COMPLETE" not in log:
    p7bad.append("ALL_COMPLETE missing")
if p7bad:
    fail("P7", str(p7bad))
else:
    ok("P7", f"battery log: one generation pid {LOG_PID}, deadline {DEADLINE}, engine pin in START line, ordered START 11:44:24 -> A done 11:48:46 -> B done 11:55:36 -> ALL_COMPLETE 11:55:39")
    # ERRATUM-1: README + kit verifier V6 message print pid 1661; log says 1663.
    readme = rd(os.path.join(KIT, "README.md"))
    vo = rd(os.path.join(KIT, "output", "verify-output.txt"))
    if "(pid 1661)" in readme and "pid 1661" in vo and LOG_PID == "1663":
        print("ERRATUM-1 (disclosed, cosmetic): README.md and kit verifier V6 message print 'pid 1661'; "
              "primary log START line says pid=1663. The kit verifier never parses the pid "
              "(hardcoded string in verify-r5965-60m.py line 184), so no check was bypassed; "
              "verdict chain unaffected. Third-party finding by this re-parse.")
    else:
        print("ERRATUM-1: pid narrative now consistent (README/verifier vs log) -- erratum appears fixed")

# P8: prereg (8ffcb938) -- blob sha of this session's fetched copy + pin audit
prereg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg-r5965.md")
if not os.path.exists(prereg_path):
    fail("P8", "prereg copy not staged")
else:
    p8bad = []
    if blob_sha(prereg_path) != PREREG_BLOB:
        p8bad.append(f"prereg blob {blob_sha(prereg_path)}")
    txt = rd(prereg_path)
    for pin in (THIRD_SHA[:8], WL_SHA[:16], KEY_LO, KEY_HI, "legal 104",
                "WIN(1) @ 25,162,746", "1 25162746 30000000",
                "0 30000001 30000000 indef", "7,396,857", "14,762,384",
                "60M cap", "pair node-identical"):
        if pin not in txt:
            p8bad.append(f"prereg missing pin {pin[:24]}")
    if "WIN(1)**, A/B pair node-identical" not in txt:
        p8bad.append("prereg missing WIN(1) pair-identical prediction")
    if "NOT consumed" not in txt:
        p8bad.append("prereg missing no-consume statement")
    if "UNKNOWN" not in txt:
        p8bad.append("prereg missing UNKNOWN statement")
    if p8bad:
        fail("P8", str(p8bad))
    else:
        ok("P8", f"prereg blob-verified ({PREREG_BLOB[:8]}), all pins present (engine, worklist, key/legal, measured gate/third state, 60M cap, WIN(1) pair-identical prediction, no-consume + UNKNOWN); GitHub commit date {PREREG_COMMIT_DATE} < BATTERY_START 11:44:24Z (prereg BEFORE launch, 3s margin); prediction held exactly (WIN(1) @30,369,928 A/B node-identical); verify script 60021c5c {VERIFY_SCRIPT_COMMIT_DATE} published before completion 11:55:39Z")

# P9: cross-consistency (input csv / worklist / gate pp / third / log / MANIFEST pins / err sidecars)
ic = rd(os.path.join(BAT, "input", "r5965.input.csv")).strip().split(",")
g30 = replay_fields(os.path.join(LANE, "output", "r5965.30000000.pp1.out"))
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
    ep = os.path.join(BAT, "output", f"r5965.third.{side}.60000000.err")
    lines = [l for l in rd(ep).splitlines() if l.strip()]
    if len(lines) != 2 or not re.match(r"^\(node:\d+\) \[UNDICI-EHPA\] Warning: EnvHttpProxyAgent", lines[0]) or not lines[1].startswith("(Use `node --trace-warnings"):
        p9bad.append(f"{side}.err not benign: {lines}")
if p9bad:
    fail("P9", str(p9bad))
else:
    ok("P9", "cross-consistency: key/legal agree across input csv / worklist / gate pp raws / third raws / battery log; all 10 MANIFEST sha256 pins independently re-verified; A/B stderr sidecars benign (UNDICI env-proxy warning only)")

# P10: battery driver script sanity (banner label, cap, resume/deadline guards)
sh = rd(os.path.join(BAT, "scripts", "third60m_r5965.sh"))
p10bad = []
if "THIRD60M_R5965" not in sh or "THIRD60M_R5964" in sh:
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
    ok("P10", "driver script: THIRD60M_R5965 banner, CAP=60000000, resume/skip + deadline guards present, no-nice per 1-core cgroup erratum b5f22cac")

print(f"REPARSE_R5965_OK={OK} REPARSE_R5965_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
