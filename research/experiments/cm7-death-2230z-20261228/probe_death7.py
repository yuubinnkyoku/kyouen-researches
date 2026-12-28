#!/usr/bin/env python3
"""probe_death7.py - death-condition mapping for (m,b,1^j) on the c=j-7 line.

K3705 found that (z0,P)-universality BREAKS: rows with equal z0 die at
different j_max. This probe maps j_max(b,m) and the per-j classification
sequence on a wide grid, plus the j=0 sandwich position z0(b,m), to find
the third parameter / inductive child-based death rule.
Row classification: PURE / FIT@w / ECHO(w,lo) / OTHER (same as probe_cm7.py).
EMPIRICAL PROBE ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - 7
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
    return vals


def classify(b, m, j, zmax):
    sg = (m + b + j) % 2
    vals = rowvals(b, m, j, zmax)
    if not vals:
        return None
    zs = sorted(vals)
    for zstar in [z for z in zs if vals[z] == 2]:
        if all(vals[z] == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z in zs):
            return ("FIT", zstar)
    if all(vals[z] == sg for z in zs):
        return ("PURE", None)
    for w in zs:
        if vals[w] != 2 or w > 14:
            continue
        for lo in range(0, w + 1):
            ok = True
            for z in zs:
                if z > w:
                    want = sg
                elif z >= lo and (z - w) % 2 == 0:
                    want = 2
                else:
                    want = 0
                if vals[z] != want:
                    ok = False
                    break
            if ok:
                return ("ECHO", (w, lo))
    return ("OTHER", None)


def seq_str(b, m, jmax, zmax):
    """classification sequence over j=0..jmax as compact string"""
    out = []
    jmax_alive = None
    for j in range(0, jmax + 1):
        r = classify(b, m, j, zmax)
        if r is None:
            out.append("--")
            continue
        t, info = r
        if t == "FIT":
            out.append(f"F{info}")
            jmax_alive = j
        elif t == "ECHO":
            out.append(f"E{info[0]}.{info[1]}")
            jmax_alive = j
        elif t == "PURE":
            out.append("P")
        else:
            out.append(f"O{info}")
            jmax_alive = j
    return out, jmax_alive


if __name__ == "__main__":
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 35
    jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    zmax = int(sys.argv[4]) if len(sys.argv) > 4 else 45

    # Table 1: j_max(b,m) matrix
    print("### j_max(b,m): last j in 0..%d with non-PURE row (None = all PURE)" % jmax)
    print("m:      " + " ".join(f"m={m:<3d}" for m in range(2, mmax + 1)))
    jmax_tab = {}
    z0_tab = {}
    for b in range(1, bmax + 1):
        cells = []
        for m in range(2, mmax + 1):
            if m < b:
                cells.append("  --  ")
                continue
            seq, jm = seq_str(b, m, jmax, zmax)
            jmax_tab[(b, m)] = jm
            r0 = classify(b, m, 0, zmax)
            if r0 and r0[0] == "FIT":
                z0_tab[(b, m)] = r0[1]
            elif r0 and r0[0] == "ECHO":
                z0_tab[(b, m)] = r0[1][0]
            else:
                z0_tab[(b, m)] = None
            cells.append(f"{str(jm):>5s} ")
        print(f"b={b}:   " + "".join(cells))

    print()
    print("### z0(b,m): j=0 sandwich position (FIT pos or ECHO head; None = PURE/OTHER at j=0)")
    print("m:      " + " ".join(f"m={m:<3d}" for m in range(2, mmax + 1)))
    for b in range(1, bmax + 1):
        cells = []
        for m in range(2, mmax + 1):
            z0 = z0_tab.get((b, m))
            cells.append(f"{str(z0):>5s} ")
        print(f"b={b}:   " + "".join(cells))

    print()
    print("### per-row classification sequences (b=1..%d, m=2..%d, j=0..%d)" % (bmax, mmax, jmax))
    for b in range(1, bmax + 1):
        print(f"### b={b}")
        for m in range(max(b, 2), mmax + 1):
            seq, jm = seq_str(b, m, jmax, zmax)
            print(f"m={m:3d} jmax={jm}: " + " ".join(f"{c:>7s}" for c in seq))
