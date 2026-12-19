#!/usr/bin/env python3
"""k6map.py — float failure map for k=6 (discovery only; boundaries are later
certified by Sturm). W, D via the fast candidate-bisection brute, float."""
import sys
from k6core import WD_float, isfail_float

if __name__ == '__main__':
    lo = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    hi = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    t = lo + step
    prev = None
    trans = []
    while t < hi:
        f = isfail_float(t)
        if prev is not None and f != prev:
            trans.append((t - step / 2, t + step / 2, 'enter' if f else 'exit'))
            print(f"transition near {t:.5f}: {'enter' if f else 'exit'}", flush=True)
        prev = f
        t += step
    print("done", trans)
