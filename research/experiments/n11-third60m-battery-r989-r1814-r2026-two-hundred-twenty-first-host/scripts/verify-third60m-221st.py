#!/usr/bin/env python3
"""verify-third60m-221st.py -- verify the third-60M escalation battery kit
(r989 / r1814 / r2026) from this kit's files alone.

Gates:
  V1  each of the 6 output files is a well-formed third line whose
      row/stones/legal/lo/hi match the pinned probe-worklist facts
      (r989:  lo=1152921504606982208 hi=8    legal=91;
       r1814: lo=1152921504606912512 hi=12292 legal=99;
       r2026: lo=1152921504875548672 hi=16   legal=90).
  V2  A/B pair node-identity per row on fields 1-8,10- (wallS,
      field 9, excluded) -- asserts determinism of the two
      independent runs.
  V3  verdicts: all three rows result=1 (WIN); status 'clean'
      (resolved within the 60,000,000-node budget, not runlimit);
      nodes < 60,000,000.
  V4  two-implementation agreement with the gate verdicts published
      by the respective lane batteries (r989 gate WIN(1)
      26,328,003 nodes @30M; r1814 gate WIN(1) 27,612,566 @30M;
      r2026 gate WIN(1) 29,074,428 @30M; embedded constants) -- the
      corroboration-gap census's three OPEN third-cap rows are
      closed with full agreement.
  V5  the .err sidecar files carry only the host environment's benign
      UNDICI-EHPA proxy warnings (node stderr), no error-level content.
  V6  the driver log's SKIP lines match the surviving verdict files
      (resume-safe relaunch after the 03:14:26Z environment reset;
      the pre-reset log lines were lost -- disclosed in the README).

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
rows remain adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")

FACTS = {
    "989": dict(lo="1152921504606982208", hi="8", legal="91",
                result="1", nodes="31602512",
                gate_result="1", gate_nodes="26328003"),
    "1814": dict(lo="1152921504606912512", hi="12292", legal="99",
                 result="1", nodes="33084666",
                 gate_result="1", gate_nodes="27612566"),
    "2026": dict(lo="1152921504875548672", hi="16", legal="90",
                 result="1", nodes="34311625",
                 gate_result="1", gate_nodes="29074428"),
}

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
    for row, fact in FACTS.items():
        A = parse(f"r{row}.third.A.60000000")
        B = parse(f"r{row}.third.B.60000000")
        # V1
        for name, f_ in (("A", A), ("B", B)):
            if f_[1] != row or f_[2] != "5" or f_[3] != fact["legal"] \
               or f_[4] != fact["legal"] or f_[9] != fact["lo"] or f_[10] != fact["hi"]:
                die("V1", f"r{row} {name}: facts mismatch: {','.join(f_)}")
        # V2: fields 1-8,10- (0-based parts 1..7 and 9..)
        a_id = ",".join(A[1:8] + A[9:])
        b_id = ",".join(B[1:8] + B[9:])
        if a_id != b_id:
            die("V2", f"r{row}: A/B not node-identical:\n  {a_id}\n  {b_id}")
        # V3
        if A[5] != fact["result"] or A[6] != fact["nodes"]:
            die("V3", f"r{row}: result/nodes {A[5]}/{A[6]} != {fact['result']}/{fact['nodes']}")
        if A[11] != "clean":
            die("V3", f"r{row}: status {A[11]} != clean")
        if int(A[6]) >= 60_000_000:
            die("V3", f"r{row}: nodes {A[6]} not within 60M budget")
        # V4
        if A[5] != fact["gate_result"]:
            die("V4", f"r{row}: third result {A[5]} disagrees with published gate result {fact['gate_result']}")
        # V5: err sidecars carry only the host's benign UNDICI-EHPA
        # proxy warnings (node stderr), no error-level content.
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
              f"gate agreement {fact['gate_result']} [{fact['gate_nodes']} @30M])")
    # V6: driver log SKIP lines consistent with surviving verdicts
    logp = os.path.join(OUT, "third60m.log")
    if not os.path.exists(logp):
        die("V6", "missing third60m.log")
    with open(logp, "r", errors="replace") as f:
        log = f.read()
    if "THIRD60M_START" not in log or "THIRD60M_DONE" not in log:
        die("V6", "log missing START/DONE banners")
    if log.count("SKIP (done)") != 2 or "r989 A SKIP (done)" not in log \
       or "r989 B SKIP (done)" not in log:
        die("V6", "expected r989 A/B SKIP lines (resume-safe relaunch) not found")
    for row in ("1814", "2026"):
        if f"r{row} B done" not in log:
            die("V6", f"r{row} B done line missing from log")
    print("V6 PASS (driver log banners and SKIP/done lines consistent)")
    print("ALL GATES PASS (V1-V6): r989/r1814/r2026 all WIN(1) with full two-implementation agreement")
    print("Verdict-neutral: rows remain adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
