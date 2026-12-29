#!/usr/bin/env python3
"""verify_maps.py - DIRECT anchor checks of the closed forms against the
pinned engine (K3734).  Modes: D / E / WIDE (both, wide window).

Direct check = compare closedforms.D_pred / E_pred against engine.H over a
grid of diagonals w, pile parameters n, z-values y.  BAD=0 required.
"""
import sys
sys.setrecursionlimit(5000000)
from engine import H
from closedforms import D_pred, E_pred


def check(family, wlo, whi, nmax, ymax):
    bad = tot = 0
    for w in range(wlo, whi):
        for n in range(1, nmax + 1):
            for y in range(0, ymax + 1):
                R = y + w
                if R < 0:
                    continue
                tot += 1
                v = H(R, (n,), y) if family == "D" else H(R, (n, 1), y)
                p = D_pred(w, n, y) if family == "D" else E_pred(w, n, y)
                if v != p:
                    bad += 1
                    if bad <= 10:
                        print(f"  BAD w={w} n={n} y={y} R={R}: actual={v} pred={p}")
    return tot, bad


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "WIDE"
    if which in ("D", "WIDE"):
        tot, bad = check("D", -12, 22, 30, 46)
        print(f"[D-direct] w in [-12,22) n<=30 y<=46: {tot} cells BAD={bad} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")
    if which in ("E", "WIDE"):
        tot, bad = check("E", -12, 22, 30, 46)
        print(f"[E-direct] w in [-12,22) n<=30 y<=46: {tot} cells BAD={bad} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")
    if which == "WIDE":
        tot, bad = check("D", -25, 55, 45, 69)
        print(f"[D-wide] w in [-25,55) n<=45 y<=69: {tot} cells BAD={bad} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")
        tot, bad = check("E", -25, 55, 45, 69)
        print(f"[E-wide] w in [-25,55) n<=45 y<=69: {tot} cells BAD={bad} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")


if __name__ == "__main__":
    main()
