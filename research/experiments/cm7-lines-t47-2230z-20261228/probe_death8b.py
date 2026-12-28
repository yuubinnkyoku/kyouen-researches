#!/usr/bin/env python3
"""probe_death8b.py - EXTENDED death-condition probe for the c=j-8 line.

probe_death8.py found the c=j-8 line qualitatively different from c=j-7
(K3713): right-side z0 = m-b-1 GROWING (vs saturated 6), alive region
apparently unbounded in m, double-FIT staircase with fast tail. The first
probe capped j at 16, truncating right-side j_max. This probe:
1. uncaps j (jmax=34) for right-side rows b=1..6, m<=45 -> true j_max;
2. sparse band-edge check b=1, m=40..64;
3. left-region detail: misfire rows, dead hole, per-row sequences;
4. z0 / j_max formula fit + holdout b=7..10.

EMPIRICAL PROBE ONLY. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - 8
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
        if vals[w] != 2 or w > 20:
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
    # Part 1: uncapped right-side rows, b=1..6, m=b..45, jmax=34, zmax=70
    print("### PART 1: right-side rows with jmax=34 (z0 formula, j_max formula fit)")
    print("### z0fit = m-b-1, jmaxfit = floor(z0fit/2)+4")
    bad = 0
    tot = 0
    for b in range(1, 7):
        for m in range(b, 46):
            seq, jm = seq_str(b, m, 34, 70)
            r0 = classify(b, m, 0, 70)
            z0 = None
            if r0 and r0[0] == "FIT":
                z0 = r0[1]
            elif r0 and r0[0] == "ECHO":
                z0 = r0[1][0]
            z0fit = m - b - 1
            jmfit = z0fit // 2 + 4
            tag = ""
            if z0 is not None and z0 == z0fit and jm is not None and jm == jmfit:
                tag = "FIT-OK"
            elif z0 is None and jm is None:
                tag = "DEAD"
            elif jm is None:
                tag = f"dead-row z0={z0}"
            elif jm == 34:
                tag = f"CAPPED z0={z0}"
            else:
                tag = f"OTHER z0={z0} jm={jm} (fit {z0fit},{jmfit})"
                bad += 1
            tot += 1
            if tag not in ("FIT-OK", "DEAD"):
                print(f"b={b} m={m:3d}: {tag}")
    print(f"part1: rows={tot} formula-mismatches={bad}")

    # Part 2: sparse band-edge check b=1, m=40..64 step 4, jmax=40
    print()
    print("### PART 2: band-edge sparse check b=1, m=40..64, jmax=40")
    for m in range(40, 65, 4):
        seq, jm = seq_str(1, m, 40, 90)
        r0 = classify(1, m, 0, 90)
        z0 = None
        if r0 and r0[0] == "FIT":
            z0 = r0[1]
        print(f"m={m:3d}: z0={z0} j_max={jm} fit(z0=m-2, jm=z0//2+4)={ (m-2)//2+4 }")

    # Part 3: holdout b=7..10, m=b..45, jmax=34
    print()
    print("### PART 3: holdout b=7..10")
    bad = 0
    tot = 0
    for b in range(7, 11):
        for m in range(b, 46):
            seq, jm = seq_str(b, m, 34, 70)
            r0 = classify(b, m, 0, 70)
            z0 = None
            if r0 and r0[0] == "FIT":
                z0 = r0[1]
            elif r0 and r0[0] == "ECHO":
                z0 = r0[1][0]
            z0fit = m - b - 1
            jmfit = z0fit // 2 + 4
            tot += 1
            if z0 is not None and z0 == z0fit and jm is not None and jm == jmfit:
                continue
            if z0 is None and jm is None:
                continue
            if jm == 34:
                print(f"b={b} m={m:3d}: CAPPED z0={z0} (fit {z0fit})")
                continue
            print(f"b={b} m={m:3d}: MISMATCH z0={z0} jm={jm} (fit {z0fit},{jmfit})")
            bad += 1
    print(f"part3 holdout: rows={tot} mismatches={bad}")

    # Part 4: dead-hole map b=1..10, m=b..30, jmax=24 (is the hole really dead?)
    print()
    print("### PART 4: dead-hole map (jm=None within jmax=24), b=1..10")
    for b in range(1, 11):
        holes = []
        for m in range(b, 31):
            seq, jm = seq_str(b, m, 24, 60)
            if jm is None:
                holes.append(m)
        print(f"b={b:2d}: dead rows m in {holes}")
