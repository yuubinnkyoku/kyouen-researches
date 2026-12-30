"""Independent plane-sweep (no use of symmetric polynomials to generate planes)."""
import sys,itertools,math,collections,json,runpy
from pathlib import Path
parent=runpy.run_path(str(Path(__file__).with_name('verify.py')))['predicted']
def check(p):
    f=range(p); pts=[(t,t*t%p,t**3%p) for t in f]
    count=collections.Counter(); pertriple=collections.Counter()
    inv=[None]+[pow(t,-1,p) for t in range(1,p)]
    for a,b,c in itertools.combinations(f,3):
        l=[y-x for x,y in zip(pts[a],pts[b])]
        m=[z-x for x,z in zip(pts[a],pts[c])]
        A,B,C=n=[(l[(j+1)%3]*m[(j+2)%3]-l[(j+2)%3]*m[(j+1)%3])%p for j in range(3)]
        assert C
        k=sum(h*t for h,t in zip(n,pts[a]))%p
        hits=0; on=[]
        for u in f:
            den=(B+C*u)%p; rhs=(k-A*u)%p
            vs=((rhs*inv[den]%p,) if den else (f if not rhs else ()))
            for v in vs:
                if v==u*u%p: on.append(u)
                else: count[u,v]+=1; hits+=1
        assert on==[a,b,c] and hits==p-4+p*(0 in ((a+b)%p,(a+c)%p,(b+c)%p)); pertriple[hits]+=1
    hist=collections.Counter()
    for u,v in itertools.product(f,f):
        d=(u*u-v)%p
        if not d: continue
        num,h=parent(u,v,p); assert num==count[u,v]
        assert h==sum((z**3-3*d*z-2*u*d)%p==0 for z in f)
        hist[num]+=1
    total=sum(count.values())
    assert total==math.comb(p,3)*(p-4)+p*(p-1)*(p-2)//2
    mins={x for x,y in count.items() if y==min(hist)}
    if p>5: assert mins=={(u,0) for u in f if u}
    return dict(p=p,n_external=sum(hist.values()),triples=sum(pertriple.values()),min=min(hist),min_multiplicity=hist[min(hist)],max=max(hist),max_multiplicity=hist[max(hist)],total=total,per_triple=pertriple,histogram=dict(sorted(hist.items())))
print(json.dumps([check(p) for p in (5,37,41,61)],indent=2))
