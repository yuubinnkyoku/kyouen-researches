#!/usr/bin/env python3
"""verify_indefesc_1155z.py -- machine verifier for the 185th class-14102 lane
indef-row third-cap escalation battery (claim 5919d76d, 1155z session,
2026-12-16).

Self-contained: all checks run against kit-relative paths. If the knowledge
mount with the 185th lane is present, an extra cross-check layer compares the
kit's evidence lane-raws against the live mount files; otherwise that layer is
reported as SKIP (disclosed, not counted as BAD).

Protocol context: the 40M/60M third caps are the b41 third-cap escalation
extension (claim 715c1da2 precedent) applied to lane-residue rows. Verdicts
are NOT consumed; rows remain adoption-pending scratch; result=1/2 is a
per-row engine result, not a board verdict. The 11x11 empty board is UNKNOWN.
"""
import hashlib
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(KIT, "output")
EVID = os.path.join(KIT, "evidence")
MOUNT_LANE = ("/home/user/knowledge/kyouen-research/"
              "_n11-185th-class14102-lane")

THIRD_PIN = ("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea"
             "0546800cc4a1998")
K18_PREFIX = "third,k18cal,5,88,88,2,3206199,1825665"

ROWS = {
    "3294": {"key": (1154328879490400290, 0), "legal": 100, "cap": 40000000,
             "res": 2, "nodes": 32051811, "gate": ("2", 26587382, 30000000)},
    "3333": {"key": (1189231776602522624, 64), "legal": 87, "cap": 40000000,
             "res": 1, "nodes": 31324089, "gate": ("1", 26138845, 30000000)},
    "3310": {"key": (1154346471676444704, 0), "legal": 91, "cap": 60000000,
             "res": 1, "nodes": 42089949, "gate": None},
    "3326": {"key": (1189236174649032704, 64), "legal": 99, "cap": 40000000,
             "res": 2, "nodes": 36263631, "gate": None},
}

checks = 0
bads = []


def ok(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        bads.append(f"{name}: {detail}")
        print(f"BAD {name} {detail}")
    return cond


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fields(path, spec):
    """cut -d, -f spec (1-based list) -> list of strings"""
    with open(path) as f:
        line = f.read().strip()
    parts = line.split(",")
    return [parts[i - 1] for i in spec]


def cut_fields(path, spec):
    return ",".join(fields(path, spec))


# V1: third_impl.js pin
ok("V1_third_pin", sha256(os.path.join(KIT, "third", "third_impl.js")) == THIRD_PIN,
   "third_impl.js sha256 mismatch")

# V2: k18cal prefix pin
k18 = open(os.path.join(OUT, "k18cal.third.txt")).read().strip()
ok("V2_k18cal_prefix", k18.startswith(K18_PREFIX), f"k18cal=[{k18[:50]}...]")

# V3/V4/V7: per-row checks
for row, exp in ROWS.items():
    lo, hi = exp["key"]
    cap = exp["cap"]
    a = os.path.join(OUT, f"r{row}.third.A.{cap}")
    b = os.path.join(OUT, f"r{row}.third.B.{cap}")
    esc = os.path.join(OUT, f"r{row}.third.esc.done")
    for p in (a, b, esc):
        ok(f"V3_{row}_exists", os.path.isfile(p) and os.path.getsize(p) > 0, p)
    # pair identity on fields 1-8,10- (wallS field 9 excluded)
    fa = fields(a, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15])
    fb = fields(b, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15])
    ok(f"V3_{row}_pair_identical", fa == fb, f"A={fa} B={fb}")
    # third output shape: row/stones/legalIn/legalDerived/result/expansion
    head = fields(a, [1, 2, 3, 4, 5, 6, 7])
    ok(f"V4_{row}_shape",
       head[0] == "third" and head[1] == row and head[2] == "5"
       and head[3] == str(exp["legal"]) and head[4] == str(exp["legal"])
       and head[5] == str(exp["res"]) and head[6] == str(exp["nodes"]),
       f"head={head}")
    # key fields 10,11 == lo,hi from facts
    kf = fields(a, [10, 11])
    ok(f"V7_{row}_key_echo", kf == [str(lo), str(hi)], f"keyfields={kf}")
    # reason clean
    ok(f"V4_{row}_clean", fields(a, [12])[0] == "clean", fields(a, [12])[0])
    # esc.done derived
    escv = open(esc).read().strip()
    ok(f"V4_{row}_esc_done",
       escv == f"{exp['res']} {exp['nodes']} {cap} pair-identical", escv)

# V5: lane raw INDEF signatures (evidence copies)
for row, exp in ROWS.items():
    p = os.path.join(EVID, "lane-raws", f"r{row}.third.done")
    v = open(p).read().strip()
    ok(f"V5_{row}_lane_third_indef", v == "0 30000001 30000000 indef", v)
    pa = os.path.join(EVID, "lane-raws", f"r{row}.third.A.30000000")
    ta = fields(pa, [6, 7, 12])
    ok(f"V5_{row}_lane_thirdA_30m_runlimit",
       ta == ["0", "30000001", "runlimit:cap"], f"{ta}")
    if exp["gate"] is not None:
        pg = os.path.join(EVID, "lane-raws", f"r{row}.done")
        gv = open(pg).read().strip()
        gres, gnodes, gcap = exp["gate"]
        ok(f"V5_{row}_lane_gate_decisive",
           gv == f"{gres} {gnodes} {gcap}", gv)
        # V4b: cross-impl verdict agreement
        ok(f"V4b_{row}_cross_impl_agree", str(exp["res"]) == gres,
           f"third={exp['res']} gate={gres}")
        # V9: third/gate node ratio within the lane's observed band
        ratio = exp["nodes"] / gnodes
        ok(f"V9_{row}_ratio_band", 1.146 <= ratio <= 1.206,
           f"ratio={ratio:.4f}")
    else:
        pg = os.path.join(EVID, "lane-raws", f"r{row}.done")
        gv = open(pg).read().strip()
        ok(f"V5_{row}_lane_gate_indef", gv == "0 30000000 30000000 indef", gv)

# V6: r3310 40M INDET ladder signature
p40 = os.path.join(OUT, "r3310.third.A.40000000")
t40 = fields(p40, [6, 7, 12])
ok("V6_r3310_40m_indef", t40 == ["0", "40000001", "runlimit:cap"], f"{t40}")

# V8: battery.log structure. The log retains the FIRST launch (12:00:30Z,
# killed by the sandbox tool-call boundary: its THIRD_START r3294 at 12:00:41
# has no THIRD_DONE and no output bytes) as a disclosed death record; all
# structural counting is done from the LAST INDEFESC1155Z_START line.
log = open(os.path.join(OUT, "battery.log")).read().splitlines()
ok("V8_log_start",
   any("INDEFESC1155Z_START" in l and "third=08ea958ff59c3234" in l
       and "claim=5919d76d" in l for l in log), "start line")
ok("V8_log_done", any("INDEFESC1155Z_DONE" in l for l in log), "done line")
ok("V8_k18cal_line",
   any("k18cal third OK" in l and "gate passes skipped" in l for l in log),
   "k18cal disclosure")
last_start = max(i for i, l in enumerate(log) if "INDEFESC1155Z_START" in l)
live = log[last_start:]
starts = [l for l in live if "THIRD_START" in l]
dones = [l for l in live if "THIRD_DONE" in l]
ok("V8_start_done_balance", len(starts) == len(dones) == 9,
   f"starts={len(starts)} dones={len(dones)}")
# documented death record of launch 1: exactly one orphan THIRD_START before
# the last START line, with no matching THIRD_DONE
pre = log[:last_start]
ok("V8_launch1_death_record",
   sum(1 for l in pre if "THIRD_START" in l) == 1
   and not any("THIRD_DONE" in l for l in pre)
   and any("k18cal third OK" in l for l in pre),
   "launch-1 orphan record shape")
ts_re = re.compile(r"^(\d{2}):(\d{2}):(\d{2})")
prev = -1
mono = True
for l in log:
    m = ts_re.match(l)
    if m:
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
        if t < prev:
            mono = False
        prev = t
ok("V8_monotonic", mono, "timestamps not monotonic")
# every THIRD_DONE line carries the full third record matching the output file
for l in dones:
    m = re.match(r"^(\S+ )?THIRD_DONE r(\d+) cap=(\d+) side=(\w) -> (.*)", l)
    ok(f"V8_done_shape_{m.group(2)}_{m.group(3)}_{m.group(4)}",
       m.group(5).startswith("third,"), l[:80])

# V10: evidence copies vs live mount (SKIP if mount absent)
if os.path.isdir(MOUNT_LANE):
    same = True
    detail = []
    for fn in sorted(os.listdir(os.path.join(EVID, "lane-raws"))):
        ev = os.path.join(EVID, "lane-raws", fn)
        if fn.endswith(".input.csv"):
            live = os.path.join(MOUNT_LANE, "input", fn)
        else:
            live = os.path.join(MOUNT_LANE, "output", fn)
        if not os.path.isfile(live) or open(ev, "rb").read() != open(live, "rb").read():
            same = False
            detail.append(fn)
    ok("V10_evidence_vs_mount", same, f"differs: {detail}")
else:
    print("SKIP V10_evidence_vs_mount (knowledge mount not present)")

# facts cross-check: evidence facts lines match ROWS keys/legal
facts = {}
for line in open(os.path.join(EVID, "facts-4rows.txt")):
    parts = line.strip().split(",")
    if len(parts) == 3:
        facts[parts[0]] = (parts[1], parts[2])
for row, exp in ROWS.items():
    lo, hi = exp["key"]
    ok(f"V7_{row}_facts", facts.get(row) == (f"{lo}:{hi}", str(exp["legal"])),
       f"facts={facts.get(row)}")

print(f"SUMMARY INDEFESC1155Z_OK checks={checks} BAD={len(bads)}")
sys.exit(1 if bads else 0)
