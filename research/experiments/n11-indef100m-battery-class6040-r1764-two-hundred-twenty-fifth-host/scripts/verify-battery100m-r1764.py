#!/usr/bin/env python3
"""verify-battery100m-r1764.py -- verify the 225th-host r1764 100M battery
kit (class-6040 gate-indef-30m row) from this kit's files alone.

Gates:
  V1  k18cal gate pp1/pp2: replay fields 4-8 (legal,is_or,budget,
      result,nodes) == 88,0,15000000,2,2794769 (both passes, exact).
  V2  k18cal third prefix: third,k18cal,5,88,88,2,3206199,1825665
      (fields 0-7, exact).
  V3  gate pp1-pp4 @100M: node-exact on replay fields 4-8 ==
      96,0,100000000,2,32167265; key fields (lo=1155314059088756736,
      hi=128) exact on all four passes.
  V4  third A/B @100M: well-formed third lines, facts (row=1764,
      stones=5, legal=96, lo/hi) exact, A/B node-identical on
      fields 1-8,10- (wallS excluded); result=2, nodes=38728057,
      status clean, nodes < 100,000,000.
  V5  two-implementation agreement: gate result == third result == 2.
  V6  input CSVs: r1764.input.csv single target line
      `target,0,5,1155314059088756736,128,96,0,0,0,0,0`;
      k18.input.csv present and non-empty.
  V7  driver log: BATTERY100M_START banner, gate 4/4 node-exact
      result=2 nodes=32167265 line, third pair node-identical
      result=2 nodes=38728057 line, BATTERY100M_ALL_COMPLETE banner.
      The log covers both generations (04:46Z gate by the claiming
      session, 08:51Z third pair by the reclaiming session) with no
      gap: the gate SKIP line records the resume-safe handoff.
  V8  lane reference: output/lane6040-r1764-lines.txt carries the
      pinned 223rd-kit lane records (15M/30M gate INDET 4/4 lines,
      third A 15M/30M runlimit:cap lines, done markers indef).

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
the row remains adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")
INP = os.path.join(KIT, "input")

ROW = "1764"
LO = "1155314059088756736"
HI = "128"
LEGAL = "96"
GATE_FIELDS = "96,0,100000000,2,32167265"
K18_FIELDS = "88,0,15000000,2,2794769"
THIRD_RESULT = "2"
THIRD_NODES = "38728057"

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
    print("V2 PASS (k18cal third prefix exact)")
    # V3
    for pp in range(1, 5):
        rel = f"output/gate/r{ROW}.100000000.pp{pp}.out"
        f_ = replay_line(read(rel), rel)
        if ",".join(f_[3:8]) != GATE_FIELDS:
            die("V3", f"gate pp{pp}: fields 4-8 {','.join(f_[4:9])} != {GATE_FIELDS}")
        if f_[9] != LO or f_[10] != HI:
            die("V3", f"gate pp{pp}: key {f_[9]}:{f_[10]} != {LO}:{HI}")
    print(f"V3 PASS (gate 4/4 node-exact {GATE_FIELDS})")
    # V4
    A = third_fields(f"output/third/r{ROW}.third.A.100000000")
    B = third_fields(f"output/third/r{ROW}.third.B.100000000")
    for name, f_ in (("A", A), ("B", B)):
        if f_[1] != ROW or f_[2] != "5" or f_[3] != LEGAL or f_[4] != LEGAL \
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
    print(f"V4 PASS (third A/B node-identical result={THIRD_RESULT} nodes={THIRD_NODES} clean)")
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
    log = read("output/battery100m.log")
    for needle in ("BATTERY100M_START",
                   f"r{ROW} 100M 4/4 node-exact result=2 nodes=32167265",
                   f"r{ROW} gate SKIP (done)",
                   f"r{ROW} third pair node-identical cap=100000000 result=2 nodes=38728057",
                   "BATTERY100M_ALL_COMPLETE"):
        if needle not in log:
            die("V7", f"log missing: {needle!r}")
    print("V7 PASS (driver log banners and result lines consistent, both generations)")
    # V8
    lane = read(f"output/lane6040-r{ROW}-lines.txt")
    for needle in (f"replay,0,5,96,0,15000000,0,15000000,138,{LO},128",
                   f"replay,0,5,96,0,30000000,0,30000000,245,{LO},128",
                   f"third,1764,5,96,96,0,30000001,15600755,422.00,{LO},128,runlimit:cap",
                   "r1764.done: 0 30000000 30000000 indef",
                   "r1764.third.done: 0 30000001 30000000 indef"):
        if needle not in lane:
            die("V8", f"lane reference missing: {needle!r}")
    print("V8 PASS (lane 15M/30M INDET reference records present)")
    print(f"ALL GATES PASS (V1-V8): r1764 resolves result=2 at 100M with two-implementation agreement")
    print("Verdict-neutral: row remains adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
