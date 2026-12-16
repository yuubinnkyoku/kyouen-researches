#!/usr/bin/env python3
"""consolidate_lane10237.py -- consolidate the 223rd class-10237 lane per-pass raw files into
publishable raw transcripts (full raw lines, tagged with row/cap/pass).

Emits, in LANE/output:
  raw-gate-passes.txt   r<row>,<cap>,pp<i>,<full replay line>   (all passes incl. INDET)
  raw-third.txt         r<row>,<cap>,A|B,<full third line>      (all third passes)
  raw-k18cal.txt        gate pp1/pp2 replay lines + third line
"""
import os, glob

LANE = "/home/user/knowledge/kyouen-research/_n11-223rd-class10237-lane"
OUT = os.path.join(LANE, "output")

gate_lines = []
for path in sorted(glob.glob(os.path.join(OUT, "r*.15000000.pp*.out")) +
                   glob.glob(os.path.join(OUT, "r*.30000000.pp*.out"))):
    base = os.path.basename(path)  # r757.15000000.pp1.out
    row, cap, pp, _ = base.split(".")
    with open(path, "r", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("replay,") or line.startswith("#"):
                gate_lines.append(f"{row},{cap},{pp},{line}")
with open(os.path.join(OUT, "raw-gate-passes.txt"), "w") as f:
    f.write("\n".join(gate_lines) + "\n")

third_lines = []
for path in sorted(glob.glob(os.path.join(OUT, "r*.third.A.*")) +
                   glob.glob(os.path.join(OUT, "r*.third.B.*"))):
    base = os.path.basename(path)  # r757.third.A.15000000
    parts = base.split(".")
    row = parts[0]
    side = parts[2]
    cap = parts[3]
    with open(path, "r", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("third,") or line.startswith("#"):
                third_lines.append(f"{row},{cap},{side},{line}")
with open(os.path.join(OUT, "raw-third.txt"), "w") as f:
    f.write("\n".join(third_lines) + "\n")

k18 = []
for i in (1, 2):
    p = os.path.join(OUT, f"k18cal.pp{i}.out")
    if os.path.exists(p):
        with open(p, "r", errors="replace") as f:
            for line in f:
                line = line.rstrip("\n")
                if line.startswith("replay,") or line.startswith("#"):
                    k18.append(f"k18cal,15000000,pp{i},{line}")
p = os.path.join(OUT, "k18cal.third.txt")
if os.path.exists(p):
    with open(p, "r", errors="replace") as f:
        k18.append("k18cal,15000000,third," + f.read().rstrip("\n"))
with open(os.path.join(OUT, "raw-k18cal.txt"), "w") as f:
    f.write("\n".join(k18) + "\n")

print(f"gate lines: {len(gate_lines)}, third lines: {len(third_lines)}, k18: {len(k18)}")
