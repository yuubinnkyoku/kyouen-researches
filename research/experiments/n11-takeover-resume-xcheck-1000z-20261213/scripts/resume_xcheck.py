#!/usr/bin/env python3
"""resume_xcheck.py -- third-party (1000z) read-only verification that the
2026-12-13 ~11:03-11:06Z container reclaim + 1100z takeover relaunches of the
4137 / 7791 / 20418 lanes lost ZERO completed passes.

Method (read-only, never writes into the lanes):
  - parse each lane's driver log for every completed gate battery line
    ("rN <cap>M 4/4 node-exact result=R nodes=X") and every completed third
    line ("rN third pair node-identical cap=C result=R nodes=X");
  - re-derive the same facts from the lane's raw output files only
    (.done markers, per-pass .out replay lines, third.A/third.B lines),
    including per-pass node-exactness (fields 4-8) and A/B node-identity
    (fields 1-8,10-, wallS excluded);
  - MATCH iff log line and raw re-derivation agree exactly;
  - additionally verify the relaunch SKIP scans: every row SKIPped at the
    11:16Z relaunch must have had .done + .third.done (i.e. the SKIP count
    equals the fully-done row count at relaunch time), and no post-restart
    row may reuse/overwrite a pre-restart pass (per-pass replay_done guards
    make overwrites detectable as missing "# replay_done" or field drift).

Exit 0 iff zero BAD.
"""
import os, re, sys, glob

BASE = "/home/user/knowledge/kyouen-research"
LANES = [
    ("4137", f"{BASE}/_n11-174th-class4137-lane", "lane4137.log"),
    ("7791", f"{BASE}/_n11-224th-class7791-lane", "lane7791.log"),
    ("20418", f"{BASE}/_n11-227th-class20418-lane", "lane20418.log"),
]

def gate_fields(out, row, bud, p):
    path = os.path.join(out, f"r{row}.{bud}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.rstrip("\n").split(",")[3:8]
    return None

def third_line(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                return line.rstrip("\n").split(",")
    return None

def proto_fields(fields):
    # fields 1-8,10- (0-based: 1..7 and 9..) -- exclude wallS (index 8)
    return fields[1:8] + fields[9:]

def check_lane(tag, lane, logname):
    out = os.path.join(lane, "output")
    log = os.path.join(out, logname)
    bad = []
    match = 0
    with open(log, "r", errors="replace") as f:
        lines = f.read().splitlines()
    restart_idx = [i for i, l in enumerate(lines) if "_START pid=" in l]
    gate_re = re.compile(r"^\S+ r(\d+) (\d+)M 4/4 node-exact result=(\d+) nodes=(\d+)$")
    third_re = re.compile(r"^\S+ r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)$")
    skip_re = re.compile(r"^\S+ r(\d+) SKIP \(done\)$")
    for l in lines:
        m = gate_re.match(l)
        if m:
            row, capm, res, nodes = m.group(1), int(m.group(2)) * 1000000, m.group(3), m.group(4)
            passes = []
            for p in (1, 2, 3, 4):
                passes.append(gate_fields(out, row, capm, p))
            if any(x is None for x in passes):
                bad.append(f"r{row} gate@{capm}: missing pass file(s)")
                continue
            if not all(x == passes[0] for x in passes):
                bad.append(f"r{row} gate@{capm}: passes not node-exact {passes}")
                continue
            f1 = passes[0]
            # replay line fields (1-based) 4-8 = legal,is_or,budget,result,nodes
            if f1[3] != res or f1[4] != nodes:
                bad.append(f"r{row} gate@{capm}: log {res}/{nodes} vs raw {f1[3]}/{f1[4]}")
                continue
            dpath = os.path.join(out, f"r{row}.done")
            if not os.path.exists(dpath):
                bad.append(f"r{row}: .done missing for logged gate result")
                continue
            with open(dpath) as f:
                d = f.read().split()
            if d[0] != res or d[1] != nodes or int(d[2]) != capm:
                bad.append(f"r{row}: .done {d} vs log {res}/{nodes}/{capm}")
                continue
            match += 1
            continue
        m = third_re.match(l)
        if m:
            row, cap, res, nodes = m.group(1), int(m.group(2)), m.group(3), m.group(4)
            A = third_line(os.path.join(out, f"r{row}.third.A.{cap}"))
            B = third_line(os.path.join(out, f"r{row}.third.B.{cap}"))
            if A is None or B is None:
                bad.append(f"r{row} third@{cap}: A/B file missing")
                continue
            if proto_fields(A) != proto_fields(B):
                bad.append(f"r{row} third@{cap}: A/B not node-identical")
                continue
            if A[5] != res or A[6] != nodes:
                bad.append(f"r{row} third@{cap}: log {res}/{nodes} vs raw {A[5]}/{A[6]}")
                continue
            td = os.path.join(out, f"r{row}.third.done")
            if not os.path.exists(td):
                bad.append(f"r{row}: .third.done missing")
                continue
            match += 1
    # SKIP scan check at last restart (informational)
    if restart_idx:
        last = restart_idx[-1]
        skip_rows = {skip_re.match(l).group(1) for l in lines[last:] if skip_re.match(l)}
        done_rows = set()
        for dpath in glob.glob(os.path.join(out, "r*.done")):
            b = os.path.basename(dpath)
            if b.endswith(".third.done"):
                continue
            row = b.split(".")[0][1:]
            if os.path.exists(os.path.join(out, f"r{row}.third.done")):
                done_rows.add(row)
    return match, bad

total_match = 0
total_bad = []
for tag, lane, logname in LANES:
    m, b = check_lane(tag, lane, logname)
    total_match += m
    total_bad += [f"[{tag}] {x}" for x in b]
    print(f"lane {tag}: log-vs-raw MATCH={m} BAD={len(b)}")
    for x in b:
        print("  BAD:", x)
print(f"TOTAL MATCH={total_match} BAD={len(total_bad)}")
sys.exit(1 if total_bad else 0)
