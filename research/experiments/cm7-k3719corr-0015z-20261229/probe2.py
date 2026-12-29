#!/usr/bin/env python3
"""probe2.py - deep probe of even-s T_s left part: column patterns, floors/deaths."""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def col(s, m, j, zcap):
    zs = [z for z in range(0, zcap+1) if m + 2*j + z - s >= 1]
    return {z: T(s, m, j, z) for z in zs}

def classify(s, m, j, c):
    """return ('PURE', sig) or ('ALIVE', head, pattern-tag)"""
    vals = list(c.values())
    if len(set(vals)) == 1:
        return ("PURE", vals[0])
    head = max(z for z, v in c.items() if v == 2)
    # pattern tag: sequence of values from z=0 (if present) to head+3
    zmin = min(c)
    seq = "".join(str(c[z]) for z in range(zmin, min(head+4, max(c)+1)))
    return ("ALIVE", head, seq, zmin)

def main():
    import json
    for s in [6, 8, 10, 12, 14]:
        zcap = s + 60
        jcap = 24
        print(f"### s={s} mod4={s%4} rows m in [1,{s+1}] j'<={jcap} z<={zcap}")
        for m in range(1, s+2):
            items = []
            last_alive = None
            for j in range(0, jcap+1):
                c = col(s, m, j, zcap)
                if not c: items.append("."); continue
                cl = classify(s, m, j, c)
                if cl[0] == "PURE":
                    items.append(f"P{cl[1]}")
                else:
                    last_alive = j
                    items.append(str(cl[1]))
            print(f"  m={m:2d} lastalive={last_alive}: " + " ".join(f"{x:>3}" for x in items))
        print()
if __name__ == "__main__":
    main()
