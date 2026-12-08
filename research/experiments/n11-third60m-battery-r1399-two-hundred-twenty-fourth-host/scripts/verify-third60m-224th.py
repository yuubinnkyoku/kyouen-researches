#!/usr/bin/env python3
"""verify-third60m-224th.py -- verify the third-60M escalation battery kit
(r1399, class 5160) from this kit's files alone.

Gates:
  V1  each of the 2 output files is a well-formed third line whose
      row/stones/legal/lo/hi match the pinned probe-worklist facts
      (r1399: lo=1153485622791372804 hi=0 legal=94).
  V2  A/B pair node-identity on fields 1-8,10- (wallS, field 9,
      excluded) -- asserts determinism of the two independent runs.
  V3  verdict: result=2; status 'clean' (resolved within the
      60,000,000-node budget, not runlimit); nodes < 60,000,000.
  V4  two-implementation agreement with the published gate verdict
      (r1399 gate result=2, 25,884,778 nodes @30M, 4/4 node-exact,
      class-5160 lane record; embedded constants) -- the one NEW open
      third-cap corroboration gap found by the 04:20Z session's
      raw-level scan is closed with full agreement.
  V5  the .err sidecar files carry only the host environment's benign
      UNDICI-EHPA proxy warnings (node stderr), no error-level content.
  V6  the driver log's banners and SKIP/done lines are consistent
      with the surviving verdict files (resume-safe relaunch after
      the ~04:38Z environment reset; the B-side partial file from the
      killed generation was lost to the reset and re-run -- disclosed
      in the README).

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
the row remains adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")

FACTS = dict(lo="1153485622791372804", hi="0", legal="94",
             result="2", nodes="31336736",
             gate_result="2", gate_nodes="25884778")

def die(g, m):
    print(f"FAIL {g}: {m}")
    sys.exit(1)

def parse(rel):
    p = os.path.join(OUT, rel)
    if not os.path.exists(p):
        die("V1", f"missing {rel}")
    with open(p, "r", errors="replace") as f:
        line = f.read()
    line = line.strip()
    f_ = line.split(",")
    if len(f_) < 13 or f_[0] != "third":
        die("V1", f"malformed third line in {rel}: {line!r}")
    return f_

def main():
    row = "1399"
    A = parse(f"r{row}.third.A.60000000")
    B = parse(f"r{row}.third.B.60000000")
    for name, f_ in (("A", A), ("B", B)):
        if f_[1] != row or f_[2] != "5" or f_[3] != FACTS["legal"] \
           or f_[4] != FACTS["legal"] or f_[9] != FACTS["lo"] or f_[10] != FACTS["hi"]:
            die("V1", f"r{row} {name}: facts mismatch: {','.join(f_)}")
    a_id = ",".join(A[1:8] + A[9:])
    b_id = ",".join(B[1:8] + B[9:])
    if a_id != b_id:
        die("V2", f"r{row}: A/B not node-identical:\n  {a_id}\n  {b_id}")
    if A[5] != FACTS["result"] or A[6] != FACTS["nodes"]:
        die("V3", f"r{row}: result/nodes {A[5]}/{A[6]} != {FACTS['result']}/{FACTS['nodes']}")
    if A[11] != "clean":
        die("V3", f"r{row}: status {A[11]} != clean")
    if int(A[6]) >= 60_000_000:
        die("V3", f"r{row}: nodes {A[6]} not within 60M budget")
    if A[5] != FACTS["gate_result"]:
        die("V4", f"r{row}: third result {A[5]} disagrees with published gate result {FACTS['gate_result']}")
    for side in ("A", "B"):
        ep = os.path.join(OUT, f"r{row}.third.{side}.60000000.err")
        if not os.path.exists(ep):
            die("V5", f"r{row} {side}: err sidecar missing")
        with open(ep, "r", errors="replace") as f:
            for ln in f:
                ln = ln.strip()
                if not ln:
                    continue
                if "UNDICI-EHPA" not in ln and "trace-warnings" not in ln:
                    die("V5", f"r{row} {side}: unexpected stderr: {ln!r}")
    print(f"r{row}: V1-V5 PASS (result={A[5]}, nodes={A[6]}, pair node-identical, "
          f"gate agreement {FACTS['gate_result']} [{FACTS['gate_nodes']} @30M])")
    logp = os.path.join(OUT, "third60m.log")
    if not os.path.exists(logp):
        die("V6", "missing third60m.log")
    with open(logp, "r", errors="replace") as f:
        log = f.read()
    if "THIRD60M_R1399_START" not in log or "THIRD60M_R1399_DONE" not in log:
        die("V6", "log missing START/DONE banners")
    if log.count("SKIP (done)") != 1 or "r1399 A SKIP (done)" not in log:
        die("V6", "expected r1399 A SKIP line (resume-safe relaunch) not found")
    if "r1399 B done" not in log:
        die("V6", "r1399 B done line missing from log")
    print("V6 PASS (driver log banners and SKIP/done lines consistent)")
    print("ALL GATES PASS (V1-V6): r1399 result=2 with full two-implementation agreement")
    print("Verdict-neutral: the row remains adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
