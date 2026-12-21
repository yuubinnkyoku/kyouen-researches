"""Instrumented rerun (HiGHS log on stdout) purely to capture node counts / LP iterations
for the time-limited variants, which scipy does not expose in the MilpResult for status 1.

Usage: python disp_probe.py <name> <seconds>
The HiGHS log goes to stdout; redirect it to a file and grep the last 'Nodes' line.
"""
from __future__ import annotations

import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

import mip28


def main():
    name = sys.argv[1]
    tl = float(sys.argv[2])
    spec = dict(mip28.SPECS[name])
    c, A, lo, hi, nv, blocks = mip28.build_model(
        spec["K"], pairs=spec["pairs"], profile=spec["profile"], fix0=spec["fix0"])
    print("=== disp probe %s: %s nvars=%d rows=%d tl=%s" % (name, blocks, nv, A.shape[0], tl), flush=True)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0.0, 1.0),
               options={"time_limit": tl, "mip_rel_gap": 0.0, "disp": True})
    print("=== disp probe %s done status=%d %.1fs msg=%s" % (name, res.status, time.time() - t0, res.message), flush=True)


if __name__ == "__main__":
    main()
