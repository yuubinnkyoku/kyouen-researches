#!/usr/bin/env python3
"""probe_slices89.py - boundary slices of the c=j-8 line (s=8; next layer
after K3712's A9/S8). Tests the single-token boundary alternation law's
PREDICTION: S9 (c=-9) should be ALIVE (moving sandwich, m>=10=s+2) because
s=8 is even (dead <=> s odd, 5 proved points s=3..7).
A10 (c=k-10) has NO a priori prediction (the all-ones side does not
alternate: dead,dead,alive,dead,dead @ s=3..7).
S9: X=(m,), R=m+z-9 >= 0, m>=1 (m=0: empty family 0; 0-token row disclosed).
A10: X=(1^k), R=2k+z-10 >= 0.
EMPIRICAL PROBE ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def row(vals_fn, zmax):
    out = []
    for z in range(0, zmax + 1):
        R, ok = vals_fn(z)
        if not ok:
            out.append("..")
        else:
            out.append(str(H(R[0], R[1], z)))
    return out


def classify_row(vals, sg):
    """returns a compact tag for the row pattern"""
    zs = [z for z in range(len(vals)) if vals[z] != ".."]
    if not zs:
        return "EMPTY"
    v = {z: int(vals[z]) for z in zs}
    if all(v[z] == sg for z in zs):
        return "PURE"
    for zstar in [z for z in zs if v[z] == 2]:
        if all(v[z] == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z in zs):
            return f"FIT@{zstar}"
    for w in zs:
        if v[w] != 2 or w > 16:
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
                if v[z] != want:
                    ok = False
                    break
            if ok:
                return f"ECHO({w},{lo})"
    return "OTHER"


print("### S9: X=(m,), R=m+z-9 (single token, c=-9, s=8)")
for m in range(0, 41):
    sg = m % 2
    vals = []
    for z in range(0, 81):
        R = m + z - 9
        if R < 0:
            vals.append("..")
        elif m == 0:
            vals.append(str(H(R, (), z)) + "/" + str(H(R, (0,), z)))
        else:
            vals.append(str(H(R, (m,), z)))
    if m == 0:
        print(f"m={m:2d}: " + " ".join(vals))
    else:
        print(f"m={m:2d} [{classify_row(vals, sg):>12s}]: " + " ".join(vals))

print()
print("### A10: X=(1^k), R=2k+z-10 (all-ones, c=k-10, s=8)")
for k in range(0, 41):
    sg = k % 2
    vals = []
    for z in range(0, 81):
        R = 2 * k + z - 10
        if R < 0:
            vals.append("..")
        else:
            vals.append(str(H(R, tuple([1] * k), z)))
    print(f"k={k:2d} [{classify_row(vals, sg):>12s}]: " + " ".join(vals))
