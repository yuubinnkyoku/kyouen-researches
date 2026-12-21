#!/usr/bin/env python3
"""fleetwipe_xcheck.py -- third-party (1230z) read-only verification that the
2026-12-13 ~12:05Z fleet-wide container wipe + the 1100z reclaim #3 relaunches
(4137 / 7791 / 20418, claim 60158faf) and the 1200z 4725 takeover relaunch
(claim 6a4d3cc6) lost ZERO completed passes.

Extends the pinned 1000z resume_xcheck.py (kit
n11-takeover-resume-xcheck-1000z-20261213) with:
  - the 4725 lane (1200z takeover);
  - "rN third INDET at C" line checks (third.A raw + .third.done indef marker);
  - gate-indef line checks ("... INDET (gate-indef-30m)": .done indef marker
    + 4 capped passes at the escalation cap);
  - escalation line checks ("rN CM 4/4 INDET -> 30M escalation": 4 capped
    passes at the lower cap, result=0 nodes=cap);
  - START line checks (key/legal vs input/rN.input.csv);
  - SKIP-scan checks at the LAST restart (every SKIPped row must have
    .done + .third.done).

Method (read-only, never writes into the lanes): every completed gate battery
line, every completed third-pair line, every INDET/gate-indef/escalation line
and every START line in each lane driver log is re-derived from the lane's raw
output files only. MATCH iff log line and raw re-derivation agree exactly.

Exit 0 iff zero BAD.
"""
import os, re, sys, glob

BASE = "/home/user/knowledge/kyouen-research"
LANES = [
    ("4137", f"{BASE}/_n11-174th-class4137-lane", "lane4137.log"),
    ("7791", f"{BASE}/_n11-224th-class7791-lane", "lane7791.log"),
    ("20418", f"{BASE}/_n11-227th-class20418-lane", "lane20418.log"),
    ("4725", f"{BASE}/_n11-175th-class4725-lane", "lane4725.log"),
]

def replay_fields(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.rstrip("\n").split(",")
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
    # protocol fields 1-8,10- (0-based 1..7 and 9..) -- wallS (index 8) excluded
    return fields[1:8] + fields[9:]

def read_tokens(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        return f.read().split()

def gate_passes(out, row, bud):
    ps = []
    for p in (1, 2, 3, 4):
        fl = replay_fields(os.path.join(out, f"r{row}.{bud}.pp{p}.out"))
        if fl is None:
            return None
        ps.append(fl)
    return ps

def check_lane(tag, lane, logname):
    out = os.path.join(lane, "output")
    log = os.path.join(out, logname)
    bad = []
    match = 0
    counts = {"gate": 0, "third": 0, "thirdindef": 0, "gateindef": 0,
               "esc": 0, "start": 0, "skip": 0}
    with open(log, "r", errors="replace") as f:
        lines = f.read().splitlines()
    restarts = [l for l in lines if "_START pid=" in l]

    gate_re = re.compile(r"^\S+ r(\d+) (\d+)M 4/4 node-exact result=(\d+) nodes=(\d+)$")
    gate_indef_re = re.compile(r"^\S+ r(\d+) (\d+)M 4/4 node-exact INDET \(gate-indef-(\d+)m\)$")
    esc_re = re.compile(r"^\S+ r(\d+) (\d+)M 4/4 INDET -> (\d+)M escalation$")
    third_re = re.compile(r"^\S+ r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)$")
    third_indef_re = re.compile(r"^\S+ r(\d+) third INDET at (\d+)M$")
    start_re = re.compile(r"^\S+ START r(\d+) key=(\d+):(\d+) legal=(\d+)$")
    skip_re = re.compile(r"^\S+ r(\d+) SKIP \(done\)$")

    for l in lines:
        m = gate_re.match(l)
        if m:
            row, capm, res, nodes = m.group(1), int(m.group(2)) * 1000000, m.group(3), m.group(4)
            ps = gate_passes(out, row, capm)
            if ps is None:
                bad.append(f"r{row} gate@{capm}: missing pass file(s)")
                continue
            # node-exactness on fields 4-8 (1-based): legal,is_or,budget,result,nodes
            # (wall_s at index 8 legitimately differs between passes)
            if not all(p[3:8] == ps[0][3:8] for p in ps):
                bad.append(f"r{row} gate@{capm}: passes not node-exact")
                continue
            f1 = ps[0]
            # replay fields (1-based) 4-8 = legal,is_or,budget,result,nodes
            if f1[6] != res or f1[7] != nodes:
                bad.append(f"r{row} gate@{capm}: log {res}/{nodes} vs raw {f1[6]}/{f1[7]}")
                continue
            d = read_tokens(os.path.join(out, f"r{row}.done"))
            if d is None:
                bad.append(f"r{row}: .done missing for logged gate result")
                continue
            if d[0] != res or d[1] != nodes or int(d[2]) != capm:
                bad.append(f"r{row}: .done {' '.join(d)} vs log {res}/{nodes}/{capm}")
                continue
            counts["gate"] += 1
            match += 1
            continue
        m = gate_indef_re.match(l)
        if m:
            row, capm = m.group(1), int(m.group(2)) * 1000000
            ps = gate_passes(out, row, capm)
            if ps is None:
                bad.append(f"r{row} gate-indef@{capm}: missing pass file(s)")
                continue
            if not all(p[6] == "0" and p[7] == str(capm) for p in ps):
                bad.append(f"r{row} gate-indef@{capm}: passes not all capped result=0 nodes=cap")
                continue
            d = read_tokens(os.path.join(out, f"r{row}.done"))
            if d is None or d[0] != "0" or "indef" not in d or int(d[1]) != capm or int(d[2]) != capm:
                bad.append(f"r{row} gate-indef@{capm}: .done {' '.join(d or [])} unexpected")
                continue
            counts["gateindef"] += 1
            match += 1
            continue
        m = esc_re.match(l)
        if m:
            row, capm = m.group(1), int(m.group(2)) * 1000000
            ps = gate_passes(out, row, capm)
            if ps is None:
                bad.append(f"r{row} esc@{capm}: missing pass file(s)")
                continue
            if not all(p[6] == "0" and p[7] == str(capm) for p in ps):
                bad.append(f"r{row} esc@{capm}: passes not all capped result=0 nodes=cap")
                continue
            counts["esc"] += 1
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
            td = read_tokens(os.path.join(out, f"r{row}.third.done"))
            if td is None or td[0] != res or td[1] != nodes or td[2] != str(cap):
                bad.append(f"r{row} third@{cap}: .third.done {' '.join(td or [])} vs log {res}/{nodes}/{cap}")
                continue
            counts["third"] += 1
            match += 1
            continue
        m = third_indef_re.match(l)
        if m:
            row, cap = m.group(1), int(m.group(2)) * 1000000
            A = third_line(os.path.join(out, f"r{row}.third.A.{cap}"))
            if A is None:
                bad.append(f"r{row} third-indef@{cap}: third.A file missing")
                continue
            if A[5] != "0" or A[6] != str(cap + 1) or "runlimit:cap" not in A:
                bad.append(f"r{row} third-indef@{cap}: third.A not runlimit:cap result=0 nodes=cap+1")
                continue
            td = read_tokens(os.path.join(out, f"r{row}.third.done"))
            if td is None or td[0] != "0" or td[1] != str(cap + 1) or td[2] != str(cap) or "indef" not in td:
                bad.append(f"r{row} third-indef@{cap}: .third.done {' '.join(td or [])} unexpected")
                continue
            counts["thirdindef"] += 1
            match += 1
            continue
        m = start_re.match(l)
        if m:
            row, klo, khi, legal = m.group(1), m.group(2), m.group(3), m.group(4)
            ipath = os.path.join(lane, "input", f"r{row}.input.csv")
            if not os.path.exists(ipath):
                bad.append(f"r{row} START: input csv missing")
                continue
            with open(ipath, "r", errors="replace") as f:
                toks = f.read().strip().split(",")
            if toks[3] != klo or toks[5] != legal:
                bad.append(f"r{row} START: log key={klo}/{legal} vs input {toks[3]}/{toks[5]}")
                continue
            counts["start"] += 1
            match += 1
            continue
        m = skip_re.match(l)
        if m:
            row = m.group(1)
            if not (os.path.exists(os.path.join(out, f"r{row}.done"))
                    and os.path.exists(os.path.join(out, f"r{row}.third.done"))):
                bad.append(f"r{row} SKIP: .done/.third.done missing at relaunch scan")
                continue
            counts["skip"] += 1
            match += 1
            continue

    # last-restart SKIP scan: SKIP rows == fully-done rows at that moment
    if restarts:
        last = len(lines) - 1 - lines[::-1].index(next(l for l in reversed(lines) if "_START pid=" in l))
        skip_rows = {skip_re.match(l).group(1) for l in lines[last:] if skip_re.match(l)}
        done_rows = set()
        for dpath in glob.glob(os.path.join(out, "r*.done")):
            b = os.path.basename(dpath)
            if b.endswith(".third.done"):
                continue
            row = b.split(".")[0][1:]
            if os.path.exists(os.path.join(out, f"r{row}.third.done")):
                done_rows.add(row)
        # every SKIP must be fully done (checked above); additionally every
        # fully-done row BEFORE the last restart's current row must have been
        # SKIPped or be the in-flight row -- informational cross-count:
        # SKIPped rows must all precede the first START after last restart.
        starts_after = [i for i, l in enumerate(lines[last:], last) if start_re.match(l)]
        if starts_after:
            first_start = starts_after[0]
            for i, l in enumerate(lines[last:first_start], last):
                if start_re.match(l):
                    bad.append(f"START line before SKIP scan completed at restart: {l}")
        info = (len(skip_rows), len(done_rows))
    else:
        info = (0, 0)

    return match, bad, counts, len(restarts), info

total_match = 0
total_bad = []
for tag, lane, logname in LANES:
    m, b, counts, nrestart, info = check_lane(tag, lane, logname)
    total_match += m
    total_bad += [f"[{tag}] {x}" for x in b]
    print(f"lane {tag}: MATCH={m} BAD={len(b)} restarts={nrestart} "
          f"counts={counts} skip/done={info}")
    for x in b:
        print("  BAD:", x)
print(f"TOTAL MATCH={total_match} BAD={len(total_bad)}")
sys.exit(1 if total_bad else 0)
