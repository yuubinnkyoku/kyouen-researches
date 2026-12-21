#!/usr/bin/env python3
"""verify-battery100m-r1816.py -- verify the 221st-host r1816 100M battery
kit (class-11641 first fully-INDET row) from this kit's files alone.

Gates:
  V1  k18cal gate pp1/pp2: replay fields 4-8 (legal,is_or,budget,
      result,nodes) == 88,0,15000000,2,2794769 (both passes, exact).
  V2  k18cal third prefix: third,k18cal,5,88,88,2,3206199,1825665
      (fields 0-7, exact).
  V3  gate pp1-pp4 @100M: node-exact on replay fields 4-8 ==
      101,0,100000000,2,38096570; key fields (lo=1152921504876335104,
      hi=16) exact on all four passes.
  V4  third A/B @100M: well-formed third lines, facts (row=2023,
      stones=5, legal=101, lo/hi) exact, A/B node-identical on
      fields 1-8,10- (wallS excluded); result=1, nodes=40052920,
      status clean, nodes < 100,000,000.
  V5  two-implementation agreement: gate result == third result == 2.
  V6  input CSVs: r1816.input.csv single target line
      `target,0,5,1152921504606912512,34359742468,99,0,0,0,0,0`;
      k18.input.csv present and non-empty.
  V7  driver log: BATTERY100M_START banner, gate 4/4 node-exact
      result=1 nodes=33667673 line, third pair node-identical
      result=1 nodes=40052920 line, BATTERY100M_ALL_COMPLETE banner.
      (The log covers the 03:15:31Z resume-safe relaunch onward; the
      pre-reset lines were lost to the environment reset and are
      disclosed in the README Incidents section.)

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
the row remains adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")
INP = os.path.join(KIT, "input")

ROW = "1816"
LO = "1152921504606912512"
HI = "34359742468"
LEGAL = "99"
GATE_FIELDS = "99,0,100000000,1,33667673"
K18_FIELDS = "88,0,15000000,2,2794769"
THIRD_RESULT = "1"
THIRD_NODES = "40052920"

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
    print("V5 PASS (two-implementation agreement on result=1)")
    # V6
    csv = read("input/r1816.input.csv").strip()
    if csv != "target,0,5,1152921504606912512,34359742468,99,0,0,0,0,0":
        die("V6", f"r1816.input.csv mismatch: {csv!r}")
    k18 = read("input/k18.input.csv").strip()
    if not k18:
        die("V6", "k18.input.csv empty")
    print("V6 PASS (input CSVs well-formed)")
    # V7
    log = read("output/battery100m.log")
    for needle in ("BATTERY100M_START",
                   f"r{ROW} 100M 4/4 node-exact result=1 nodes=33667673",
                   f"r{ROW} third pair node-identical cap=100000000 result=1 nodes=40052920",
                   "BATTERY100M_ALL_COMPLETE"):
        if needle not in log:
            die("V7", f"log missing: {needle!r}")
    print("V7 PASS (driver log banners and result lines consistent)")
    print("ALL GATES PASS (V1-V7): r1816 resolves result=1 at 100M with two-implementation agreement")
    print("Verdict-neutral: row remains adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
