#!/usr/bin/env python3
"""verify-battery100m-r3005.py -- verify the 232nd-host r3005 100M battery
kit (class-34197 first gate-indef-30m row) from this kit's files alone.

Gates:
  V1  k18cal gate pp1/pp2: replay fields 4-8 (legal,is_or,budget,
      result,nodes) == 88,0,15000000,2,2794769 (both passes, exact).
  V2  k18cal third prefix: third,k18cal,5,88,88,2,3206199,1825665
      (fields 0-7, exact); k18cal.gate.ok present.
  V3  gate pp1-pp4 @100M: node-exact on replay fields 4-8 ==
      99,0,100000000,2,41580593; key fields (lo=10376293542535364609,
      hi=67108864) exact on all four passes; r3005.done ==
      99,0,100000000,2,41580593.
  V4  third A/B @100M: well-formed third lines, facts (id=r3005x100m,
      stones=5, legal=99 in/out, lo/hi) exact, A/B node-identical on
      fields 1-8,10- (wallS excluded); result=2, nodes=49313183,
      status clean, nodes < 100,000,000; r3005.third.done ==
      "2 49313183 100000000 pair-identical".
  V5  two-implementation agreement: gate result == third result == 2.
  V6  input CSVs: r3005.input.csv single target line
      `target,0,5,10376293542535364609,67108864,99,0,0,0,0,0`;
      k18.input.csv present and non-empty.
  V7  driver log: BATTERY100M_R3005_START banner, k18cal OK line,
      gate 4/4 node-exact [99,0,100000000,2,41580593] line, third
      pair node-identical cap=100000000 result=2 nodes=49313183
      line, BATTERY100M_R3005_ALL_COMPLETE banner.
  V8  lane-lines file: the re-derived lane records for r3005 (15M/30M
      gate INDET cap-exhausted, third A runlimit:cap INDET, done
      markers) are present and internally consistent with the
      pre-registered lane state (gate-indef-30m).

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
the row remains adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")
INP = os.path.join(KIT, "input")

ROW = "3005"
THIRD_ID = "r3005x100m"
LO = "10376293542535364609"
HI = "67108864"
LEGAL = "99"
GATE_FIELDS = "99,0,100000000,2,41580593"
K18_FIELDS = "88,0,15000000,2,2794769"
THIRD_RESULT = "2"
THIRD_NODES = "49313183"

def die(g, m):
    print(f"FAIL {g}: {m}")
    sys.exit(1)

def read(rel):
    p = os.path.join(KIT, rel)
    if not os.path.exists(p):
        die("V1", f"missing {rel}")
    with open(p, "r", errors="replace") as f:
        return f.read()

def replay_line(txt, rel):
    for ln in txt.splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    die("V3", f"no replay line in {rel}")

def third_fields(rel):
    txt = read(rel).strip()
    f_ = txt.split(",")
    if len(f_) < 13 or f_[0] != "third":
        die("V4", f"malformed third line in {rel}: {txt!r}")
    return f_

def main():
    # V1
    for pp in ("pp1", "pp2"):
        f_ = replay_line(read(f"output/calibration/k18cal.{pp}.out"), f"k18cal.{pp}.out")
        if ",".join(f_[3:8]) != K18_FIELDS:
            die("V1", f"k18cal {pp}: fields 4-8 {','.join(f_[4:9])} != {K18_FIELDS}")
    print("V1 PASS (k18cal gate 2 passes exact)")
    # V2
    t = read("output/calibration/k18cal.third.txt").strip().split(",")
    if ",".join(t[0:8]) != "third,k18cal,5,88,88,2,3206199,1825665":
        die("V2", f"k18cal third prefix mismatch: {','.join(t[0:8])}")
    if read("output/calibration/k18cal.gate.ok").strip() != "ok":
        die("V2", "k18cal.gate.ok != ok")
    print("V2 PASS (k18cal third prefix exact, gate.ok present)")
    # V3
    for pp in range(1, 5):
        rel = f"output/gate/r{ROW}.100000000.pp{pp}.out"
        f_ = replay_line(read(rel), rel)
        if ",".join(f_[3:8]) != GATE_FIELDS:
            die("V3", f"gate pp{pp}: fields 4-8 {','.join(f_[4:9])} != {GATE_FIELDS}")
        if f_[9] != LO or f_[10] != HI:
            die("V3", f"gate pp{pp}: key {f_[9]}:{f_[10]} != {LO}:{HI}")
    if read(f"output/r{ROW}.done").strip() != GATE_FIELDS:
        die("V3", f"r{ROW}.done mismatch: {read(f'output/r{ROW}.done').strip()!r}")
    print(f"V3 PASS (gate 4/4 node-exact {GATE_FIELDS}; r{ROW}.done consistent)")
    # V4
    A = third_fields(f"output/third/r{ROW}.third.A.100000000")
    B = third_fields(f"output/third/r{ROW}.third.B.100000000")
    for name, f_ in (("A", A), ("B", B)):
        if f_[1] != THIRD_ID or f_[2] != "5" or f_[3] != LEGAL or f_[4] != LEGAL \
           or f_[9] != LO or f_[10] != HI:
            die("V4", f"third {name}: facts mismatch: {','.join(f_)}")
    a_id = ",".join(A[1:8] + A[9:])
    b_id = ",".join(B[1:8] + B[9:])
    if a_id != b_id:
        die("V4", f"third A/B not node-identical:\n  {a_id}\n  {b_id}")
    if A[5] != THIRD_RESULT or A[6] != THIRD_NODES:
        die("V4", f"third result/nodes {A[5]}/{A[6]} != {THIRD_RESULT}/{THIRD_NODES}")
    if A[11] != "clean":
        die("V4", f"third status {A[11]} != clean")
    if int(A[6]) >= 100_000_000:
        die("V4", f"third nodes {A[6]} not within 100M budget")
    td = read(f"output/r{ROW}.third.done").strip()
    if td != f"{THIRD_RESULT} {THIRD_NODES} 100000000 pair-identical":
        die("V4", f"r{ROW}.third.done mismatch: {td!r}")
    print(f"V4 PASS (third A/B node-identical result={THIRD_RESULT} nodes={THIRD_NODES} clean; third.done consistent)")
    # V5
    gate_result = GATE_FIELDS.split(",")[3]
    if gate_result != A[5]:
        die("V5", f"gate result {gate_result} != third result {A[5]}")
    print(f"V5 PASS (two-implementation agreement on result={THIRD_RESULT})")
    # V6
    csv = read(f"input/r{ROW}.input.csv").strip()
    if csv != f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0":
        die("V6", f"r{ROW}.input.csv mismatch: {csv!r}")
    k18 = read("input/k18.input.csv").strip()
    if not k18:
        die("V6", "k18.input.csv empty")
    print("V6 PASS (input CSVs well-formed)")
    # V7
    log = read("output/battery100m_r3005.log")
    for needle in ("BATTERY100M_R3005_START",
                   "k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok",
                   f"r{ROW} 100M 4/4 node-exact [{GATE_FIELDS}]",
                   f"r{ROW} third pair node-identical cap=100000000 result={THIRD_RESULT} nodes={THIRD_NODES}",
                   "BATTERY100M_R3005_ALL_COMPLETE"):
        if needle not in log:
            die("V7", f"log missing: {needle!r}")
    print("V7 PASS (driver log banners and result lines consistent)")
    # V8
    lane = read(f"output/lane34197-r{ROW}-lines.txt")
    for needle in (f"r{ROW}.15000000.pp1.out: replay,0,5,{LEGAL},0,15000000,0,15000000,",
                   f"r{ROW}.30000000.pp1.out: replay,0,5,{LEGAL},0,30000000,0,30000000,",
                   f"r{ROW}.third.A.30000000: third,3005,5,{LEGAL},{LEGAL},0,30000001,15675841,",
                   f"r{ROW}.done: 0 30000000 30000000 indef",
                   f"r{ROW}.third.done: 0 30000001 30000000 indef"):
        if needle not in lane:
            die("V8", f"lane-lines missing: {needle!r}")
    print("V8 PASS (lane r3005 pre-battery records consistent: gate-indef-30m)")
    print(f"ALL GATES PASS (V1-V8): r{ROW} resolves result={THIRD_RESULT} at 100M with two-implementation agreement")
    print("Verdict-neutral: row remains adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
