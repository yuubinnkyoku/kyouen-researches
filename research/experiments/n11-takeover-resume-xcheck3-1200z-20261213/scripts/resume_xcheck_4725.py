#!/usr/bin/env python3
"""resume_xcheck_4725.py -- read-only verification that the 2026-12-13
~12:05Z container wipe + 12:18Z takeover relaunch of the class-4725 lane
lost ZERO completed passes.

Adapted from the published takeover-resume xcheck kit
(research/experiments/n11-takeover-resume-xcheck-1000z-20261213/,
same method, lane set = 4725 only):
  - parse lane4725.log for every completed gate battery line
    ("rN <cap>M 4/4 node-exact result=R nodes=X") and every completed
    third line ("rN third pair node-identical cap=C result=R nodes=X");
  - re-derive the same facts from the raw output files only
    (.done markers, per-pass .out replay lines fields 4-8,
    third.A/third.B lines, A/B identity on fields 1-8,10-);
  - MATCH iff log line and raw re-derivation agree exactly;
  - verify the 12:18:35Z relaunch SKIP scan: every SKIPped row must
    have .done + .third.done, and the SKIP count must equal the
    fully-done row count at relaunch time;
  - verify no pass file lacks its "# replay_done" completion marker
    (an interrupted pass would leave a file without the marker; such a
    file must not be counted as a completed pass anywhere).

Exit 0 iff zero BAD.
"""
import os, re, sys

BASE = "/home/user/knowledge/kyouen-research"
LANE = f"{BASE}/_n11-175th-class4725-lane"
OUT = os.path.join(LANE, "output")
LOG = os.path.join(OUT, "lane4725.log")

def gate_fields(row, bud, p):
    path = os.path.join(OUT, f"r{row}.{bud}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                return line.rstrip("\n").split(",")[3:8]
    return None

def has_replay_done(row, bud, p):
    path = os.path.join(OUT, f"r{row}.{bud}.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        return "# replay_done" in f.read()

def third_line(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                return line.rstrip("\n").split(",")
    return None

def proto_fields(fields):
    return fields[1:8] + fields[9:]

def main():
    bad, match = [], 0
    with open(LOG, "r", errors="replace") as f:
        lines = f.read().splitlines()
    gate_re = re.compile(r"^\S+ r(\d+) (\d+)M 4/4 node-exact result=(\d+) nodes=(\d+)$")
    third_re = re.compile(r"^\S+ r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)$")
    skip_re = re.compile(r"^\S+ r(\d+) SKIP \(done\)$")
    start_re = re.compile(r"^(\S+ \S+) LANE4725_START pid=(\d+)")

    starts = [i for i, l in enumerate(lines) if start_re.match(l)]
    if len(starts) != 2:
        bad.append(f"expected exactly 2 START lines (11:53 launch + 12:18 relaunch), got {len(starts)}")
    relaunch_i = starts[1] if len(starts) >= 2 else len(lines)

    skipped = set()
    for l in lines[relaunch_i:]:
        m = skip_re.match(l)
        if m:
            skipped.add(m.group(1))

    for l in lines:
        m = gate_re.match(l)
        if m:
            row, capm, res, nodes = m.group(1), int(m.group(2)) * 1000000, m.group(3), m.group(4)
            passes = [gate_fields(row, capm, p) for p in (1, 2, 3, 4)]
            if any(x is None for x in passes):
                bad.append(f"r{row} gate@{capm}: missing pass file(s)")
                continue
            if not all(x == passes[0] for x in passes):
                bad.append(f"r{row} gate@{capm}: passes not node-exact {passes}")
                continue
            f1 = passes[0]
            if f1[3] != res or f1[4] != nodes:
                bad.append(f"r{row} gate@{capm}: log {res}/{nodes} vs raw {f1[3]}/{f1[4]}")
                continue
            dpath = os.path.join(OUT, f"r{row}.done")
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
            A = third_line(os.path.join(OUT, f"r{row}.third.A.{cap}"))
            B = third_line(os.path.join(OUT, f"r{row}.third.B.{cap}"))
            if A is None or B is None:
                bad.append(f"r{row} third@{cap}: A/B file missing")
                continue
            if proto_fields(A) != proto_fields(B):
                bad.append(f"r{row} third@{cap}: A/B not node-identical")
                continue
            if A[5] != res or A[6] != nodes:
                bad.append(f"r{row} third@{cap}: log {res}/{nodes} vs raw {A[5]}/{A[6]}")
                continue
            td = os.path.join(OUT, f"r{row}.third.done")
            if not os.path.exists(td):
                bad.append(f"r{row}: .third.done missing")
                continue
            with open(td) as f:
                t = f.read().split()
            if t[0] != res or t[1] != nodes or int(t[2]) != cap:
                bad.append(f"r{row}: .third.done {t} vs log {res}/{nodes}/{cap}")
                continue
            match += 1

    # SKIP-scan integrity at the 12:18Z relaunch: every SKIPped row must be
    # fully done (subset check; equality holds only if run before any new
    # row completes, so re-runs after lane progress use issubset).
    for row in sorted(skipped, key=int):
        d = os.path.join(OUT, f"r{row}.done")
        td = os.path.join(OUT, f"r{row}.third.done")
        if not (os.path.exists(d) and os.path.exists(td)):
            bad.append(f"r{row}: SKIPped at relaunch but .done/.third.done missing")
        else:
            match += 1
    fully_done = {fn[1:-5].lstrip("r") for fn in os.listdir(OUT)
                  if re.fullmatch(r"r\d+\.done", fn)
                  and os.path.exists(os.path.join(OUT, fn[:-5] + ".third.done"))}
    if skipped and not skipped.issubset(fully_done):
        bad.append(f"SKIP set {sorted(skipped)} not subset of fully-done set {sorted(fully_done)}")

    # every gate pass file on disk must carry its completion marker
    for fn in os.listdir(OUT):
        m = re.fullmatch(r"r(\d+)\.(\d+)\.pp([1-4])\.out", fn)
        if m:
            if not has_replay_done(m.group(1), int(m.group(2)), m.group(3)):
                bad.append(f"{fn}: no # replay_done marker (interrupted pass?)")

    print(f"MATCH={match} BAD={len(bad)}")
    for b in bad:
        print("BAD:", b)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
