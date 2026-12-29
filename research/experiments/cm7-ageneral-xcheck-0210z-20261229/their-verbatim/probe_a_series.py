#!/usr/bin/env python3
"""probe_a_series.py - the ALL-ONES slice family A_t (t = the R offset):
cells X=(1^k), R=2k+z-t >= 0. Comprehensive structural probe for t=0..14
to find the general law (the S-side master theorem K3716 has no A-side
counterpart yet: death thresholds known are A5: k>=3, A6: k>=7,
A7: k>=4 ALIVE (sandwich@4), A8: k>=8, A9: k>=5, A10: k>=10 with an
isolated alive row k=9 FIT@1).

For each t, classify every row k=0..t+10 (z<=2t+30):
  FIT@w / ECHO(w,lo) / PURE / OTHER, and print the row-type staircase.
EMPIRICAL ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def classify(vals, sg, zmax):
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
        if v[w] != 2 or w > 24:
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


def main():
    for t in range(0, 15):
        zmax = 2 * t + 30
        kmax = t + 10
        rows = []
        for k in range(0, kmax + 1):
            sg = k % 2
            vals = []
            for z in range(0, zmax + 1):
                R = 2 * k + z - t
                if R < 0:
                    vals.append("..")
                else:
                    vals.append(str(H(R, tuple([1] * k), z)))
            tag = "EMPTY" if k == 0 and all(x == ".." for x in vals) else classify(vals, sg, zmax)
            rows.append((k, tag))
        # staircase summary
        pure_from = next((k for k, tag in rows if tag == "PURE"), None)
        alive_rows = [(k, tag) for k, tag in rows if tag.startswith("FIT") or tag.startswith("ECHO")]
        echo_ws = [tag for k, tag in rows if tag.startswith("ECHO")]
        print(f"t={t:2d}: PURE_from={pure_from}  alive/echo rows={alive_rows}")
        print(f"       echo widths: {echo_ws}")
    print("EMPIRICAL PROBE ONLY")


if __name__ == "__main__":
    main()
