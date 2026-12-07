#!/usr/bin/env python3
"""verify-third60m-180th.py -- verify the 180th-host class-31600 third-60M
re-run kit (r724 / r730) from this kit's files alone.

Gates:
  V1  each of the 4 output files is a well-formed third line whose
      row/stones/legal/lo/hi match the pinned probe-worklist facts
      (r724: lo=1170935903669977088 hi=32768 legal=93;
       r730: lo=1152921505160495232 hi=32768 legal=94).
  V2  A/B pair node-identity per row on fields 1-8,10- (wallS,
      field 9, excluded) -- asserts determinism of the two
      independent runs.
  V3  verdicts: r724 result=1 (WIN), r730 result=2 (LOSS);
      status 'clean' (resolved within the 60,000,000-node budget,
      not runlimit); nodes < 60,000,000.
  V4  two-implementation agreement with the gate verdicts published
      by the 150th-host class-31600 battery (r724 gate WIN(1)
      26,474,935 nodes @30M; r730 gate LOSS(2) 25,735,327 @30M;
      embedded constants) -- the 163rd host's third-cap backlog
      item (third exhausted 30M with runlimit:cap on both rows)
      is closed with full agreement.
  V5  the .err sidecar files carry only the host environment's benign
      UNDICI-EHPA proxy warnings (node stderr), no error-level content.

Exit 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
rows remain adoption-pending scratch.
"""
import os, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(KIT, "output")

FACTS = {
    "724": dict(lo="1170935903669977088", hi="32768", legal="93",
                result="1", nodes="31766947",
                gate_result="1", gate_nodes="26474935"),
    "730": dict(lo="1152921505160495232", hi="32768", legal="94",
                result="2", nodes="31233637",
                gate_result="2", gate_nodes="25735327"),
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
    print("ALL GATES PASS (V1-V5): r724 WIN(1) / r730 LOSS(2) with full two-implementation agreement")
    print("Verdict-neutral: rows remain adoption-pending scratch; no verdict consumed.")

if __name__ == "__main__":
    main()
