#!/usr/bin/env python3
"""Randomized greedy complete-cap growth in AG(2,q), q prime.
Index convention i = y*q + x (same as verify_witness.py).
usage: greedy_cap.py q restarts seed -> prints JSON of smallest terminal cap."""
import random, sys, json
def greedy(q,rng):
    n=q*q
    pts=[(i%q,i//q) for i in range(n)]
    cnt=[0]*n
    def upd(p,S,add):
        px,py=pts[p]
        for b in S:
            bx,by=pts[b]
            dx=(px-bx)%q
            if dx==0:
                for y in range(q):
                    pp=y*q+px
                    if pp!=p and pp!=b: cnt[pp]+=add
            else:
                m=(py-by)*pow(dx,q-2,q)%q
                b2=(py-m*px)%q
                for x in range(q):
                    yy=(m*x+b2)%q
                    pp=yy*q+x
                    if pp!=p and pp!=b: cnt[pp]+=add
    while True:
        t=rng.sample(range(n),3)
        (x1,y1),(x2,y2),(x3,y3)=pts[t[0]],pts[t[1]],pts[t[2]]
        if ((x2-x1)*(y3-y1)-(x3-x1)*(y2-y1))%q!=0: break
    S=set(t)
    sl=sorted(S)
    for i in range(3):
        for j in range(i+1,3):
            upd(sl[i],{sl[j]},1)
    while True:
        addable=[p for p in range(n) if p not in S and cnt[p]==0]
        if not addable: return S
        best=[];bestg=-1
        rng.shuffle(addable)
        for p in addable:
            px,py=pts[p]; gain=0
            for b in S:
                bx,by=pts[b]
                dx=(px-bx)%q
                if dx==0:
                    for y in range(q):
                        pp=y*q+px
                        if pp!=p and pp!=b and cnt[pp]==0: gain+=1
                else:
                    m=(py-by)*pow(dx,q-2,q)%q
                    b2=(py-m*px)%q
                    for x in range(q):
                        yy=(m*x+b2)%q
                        pp=yy*q+x
                        if pp!=p and pp!=b and cnt[pp]==0: gain+=1
            if gain>bestg: bestg=gain;best=[p]
            elif gain==bestg: best.append(p)
        p=rng.choice(best)
        upd(p,S,1); S.add(p)
if __name__=="__main__":
    q=int(sys.argv[1]);N=int(sys.argv[2]);seed=int(sys.argv[3])
    rng=random.Random(seed)
    best=None
    for i in range(N):
        S=greedy(q,rng)
        if best is None or len(S)<len(best): best=S
    print(json.dumps(sorted(best)))
