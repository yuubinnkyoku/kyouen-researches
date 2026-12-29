#!/usr/bin/env python3
"""probe_evenTs.py - explore T_s (s EVEN) left part m in [1, s+1].
T_s(m,j,z) = H(m+2j+z-s, (m,1^j), z). Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def grid(s, jcap, zcap):
    """dict (m,j,z) -> value for m in [1,s+1], R>=1"""
    g = {}
    for m in range(1, s+2):
        for j in range(0, jcap+1):
            for z in range(0, zcap+1):
                if m + 2*j + z - s < 1:
                    continue
                g[(m,j,z)] = T(s, m, j, z)
    return g

def rowmap(s, g, jcap):
    """for each (m,j): classify column pattern over z"""
    out = {}
    for m in range(1, s+2):
        for j in range(0, jcap+1):
            zs = sorted(z for (mm,jj,z) in g if mm==m and jj==j)
            if not zs: continue
            vals = [g[(m,j,z)] for z in zs]
            # pure?
            if len(set(vals)) == 1:
                out[(m,j)] = ("PURE", vals[0])
                continue
            head = max(z for z in zs if g[(m,j,z)] == 2) if any(g[(m,j,z)]==2 for z in zs) else None
            out[(m,j)] = ("ALIVE", head, vals)
    return out

def main():
    for s in [4, 6, 8, 10]:
        jcap = min(s+2, 14); zcap = s+40
        g = grid(s, jcap, zcap)
        print(f"=== s={s} (even) left part m in [1,{s+1}], j<={jcap}, z<={zcap}, R>=1: {len(g)} cells ===")
        # A. row-vs-row equality over common (j,z) with R>=1
        print("-- row equality (pairs with mismatches; 'FULL' if none) --")
        for m1 in range(1, s+2):
            for m2 in range(m1+1, s+2):
                mism = []
                for j in range(0, jcap+1):
                    for z in range(0, zcap+1):
                        if m1+2*j+z-s < 1 or m2+2*j+z-s < 1: continue
                        if g[(m1,j,z)] != g[(m2,j,z)]:
                            mism.append((j,z,g[(m1,j,z)],g[(m2,j,z)]))
                if not mism:
                    print(f"  rows {m1} == {m2} FULL")
                elif len(mism) <= 12:
                    js = sorted(set(j for j,_,_,_ in mism))
                    print(f"  rows {m1} vs {m2}: {len(mism)} mism at j-set {js}")
        # B. compact row map: for each (m,j) alive/pure + head
        print("-- row map (m, j): P=sig | head h (max z with val 2) --")
        for m in range(1, s+2):
            desc = []
            for j in range(0, jcap+1):
                zs = sorted(z for (mm,jj,z) in g if mm==m and jj==j)
                if not zs: desc.append("."); continue
                vals = [g[(m,j,z)] for z in zs]
                if len(set(vals))==1:
                    desc.append(f"P{vals[0]}")
                else:
                    h = max(z for z in zs if g[(m,j,z)]==2)
                    desc.append(str(h))
            print(f"  m={m:2d}: " + " ".join(f"{d:>3}" for d in desc))
        print()

if __name__ == "__main__":
    main()
