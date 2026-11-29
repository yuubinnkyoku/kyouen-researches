#!/usr/bin/env python3
"""SA search for complete k-caps in AG(2,q), q prime. Index i = x*q + y
(PTS BUILT AS [(x,y) for x for y]); energy = # unattacked off-cap points.
usage: witness_search.py q k restarts iters seed -> prints JSON index list or NOTFOUND"""
import random, sys, json
def run(q,k,restarts,iters,seed):
    rng=random.Random(seed)
    pts=[(x,y) for x in range(q) for y in range(q)]  # index = x*q+y
    n=q*q
    def L(a,b):
        x1,y1=pts[a]; x2,y2=pts[b]
        dx=(x2-x1)%q; dy=(y2-y1)%q
        if dx==0: return ('v',x1)
        return ('s',dy*pow(dx,q-2,q)%q,(y1-((dy*pow(dx,q-2,q)%q)*x1))%q)
    def upd(cnt,p,S,add):
        px,py=pts[p]
        for b in S:
            bx,by=pts[b]
            dx=(px-bx)%q
            if dx==0:
                for y in range(q):
                    pp=px*q+y
                    if pp!=p and pp!=b: cnt[pp]+=add
            else:
                m=(py-by)*pow(dx,q-2,q)%q
                b2=(py-m*px)%q
                for x in range(q):
                    yy=(m*x+b2)%q
                    pp=x*q+yy
                    if pp!=p and pp!=b: cnt[pp]+=add
    for r in range(restarts):
        order=list(range(n)); rng.shuffle(order)
        S=[]
        for a in order:
            if len(S)>=k: break
            if len({L(a,b) for b in S})==len(S): S.append(a)
        if len(S)<k: continue
        S=set(S)
        cnt=[0]*n
        sl=sorted(S)
        for i in range(len(sl)):
            for j in range(i+1,len(sl)):
                upd(cnt,sl[i],{sl[j]},1)
        def energy():
            return sum(1 for p in range(n) if p not in S and cnt[p]==0)
        curE=energy()
        for it in range(iters):
            if curE==0: return sorted(S)
            p=rng.choice(list(S)); nw=rng.randrange(n)
            if nw in S: continue
            rest=S-{p}
            ks=[L(nw,b) for b in rest]
            if len(set(ks))!=len(ks): continue
            upd(cnt,p,rest,-1); upd(cnt,nw,rest,1)
            S=(S-{p})|{nw}
            e=energy()
            T=2.0*(1-it/iters)+0.05
            if e<=curE or rng.random()<pow(2.718,-(e-curE)/T):
                curE=e
            else:
                upd(cnt,nw,rest,-1); upd(cnt,p,rest,1)
                S=(S-{nw})|{p}
    return None
if __name__=="__main__":
    q=int(sys.argv[1]);k=int(sys.argv[2]);restarts=int(sys.argv[3]);iters=int(sys.argv[4]);seed=int(sys.argv[5])
    w=run(q,k,restarts,iters,seed)
    print("NOTFOUND" if w is None else json.dumps(w))
