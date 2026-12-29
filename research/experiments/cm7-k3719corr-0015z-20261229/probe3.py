#!/usr/bin/env python3
"""probe3.py - column value patterns for even-s T_s left part."""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def colseq(s, m, j, zcap):
    zs = [z for z in range(0, zcap+1) if m + 2*j + z - s >= 1]
    return "".join(str(T(s, m, j, z)) for z in zs), (min(zs) if zs else None)

def main():
    for s in [14]:
        zcap = s + 30
        print(f"### s={s} column value sequences (from zmin; head region + tail)")
        for m in range(1, s+2):
            for j in list(range(0, 14)) + [20]:
                seq, zmin = colseq(s, m, j, zcap)
                print(f"  m={m:2d} j'={j:2d} zmin={zmin}: {seq[:40]}")
            print()
if __name__ == "__main__":
    main()
