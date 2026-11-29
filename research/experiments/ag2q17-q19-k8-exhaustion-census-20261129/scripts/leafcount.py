#!/usr/bin/env python3
"""Independent fixed-triangle k-cap leaf counter (pure Python, combination
DFS, incremental collinearity check). Same counted set as ecc leaves.
usage: leafcount.py q k"""
import sys
def main():
    q=int(sys.argv[1]); k=int(sys.argv[2])
    F=[(0,0),(1,0),(0,1)]
    def col(a,b,c):
        return ((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))%q==0
    cand=[]
    for y in range(q):
        for x in range(q):
            p=(x,y)
            if p in F: continue
            if col(F[0],F[1],p) or col(F[0],F[2],p) or col(F[1],F[2],p): continue
            cand.append(p)
    sys.stderr.write(f"q={q} k={k} ncand={len(cand)}\n")
    S=list(F)
    leaves=0
    def rec(depth,lo):
        nonlocal leaves
        if depth==k:
            leaves+=1; return
        for a in range(lo,len(cand)):
            p=cand[a]
            ok=True
            for i in range(depth):
                for j in range(i+1,depth):
                    if col(S[i],S[j],p): ok=False; break
                if not ok: break
            if not ok: continue
            S.append(p); rec(depth+1,a+1); S.pop()
    rec(3,0)
    print("LEAVES",leaves)
main()
