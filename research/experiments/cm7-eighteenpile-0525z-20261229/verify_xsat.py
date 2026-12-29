#!/usr/bin/env python3
"""Saturation escalation extension: n<=30 / n<=34 / n<=38 / n<=42 windows,
each vs the accumulated signature set (K3745-K3752 lesson:
escalate until +0 repeats twice). Usage: verify_xsat.py [win_indices e.g. 0,1]"""
import sys
from verify_xidentity import check_window

WINS = [(30, 96, 80), (34, 102, 90), (38, 108, 100), (42, 114, 110)]
sel = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(WINS))
for i in sel:
    NHI, WHI, YHI = WINS[i]
    total, bad, sigs, _ = check_window(NHI, -8, WHI, YHI)
    print(f"window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total} pts, BAD={bad}, "
          f"signatures={len(sigs)}", flush=True)
