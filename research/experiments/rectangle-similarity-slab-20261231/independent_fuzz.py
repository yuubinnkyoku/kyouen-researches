import sys
sys.dont_write_bytecode=True
# Import count.py from the adjacent script directory
import count as C
from random import Random
from math import gcd
from fractions import Fraction
import json
r=Random(58206511)
cc=ct=pc=0;mxcone=mxq=0; nnz=zero=0
for z in range(100):
    # P is primitive since it contains oriented unit edge; count and width in physical plane independent of normalizing this set.
    P={(0,0),(1,0)}
    s=r.choice([2,3,5,7])
    while not any(y for x,y in P): P.add((r.randint(-s,s),r.randint(-s,s)))
    for _ in range(r.randint(0,4)):P.add((r.randint(-s,s),r.randint(-s,s)))
    P=sorted(P)
    if z%4==0:P=[(x,-y) for x,y in P]
    # Test production normalization using a nontrivial complex dilation, shift and reordering.
    h,j=r.randint(1,13),r.randint(-5,5);ox,oy=r.randint(-20,20),r.randint(-20,20)
    S=[(ox+h*x-j*y,oy+h*y+j*x) for x,y in P];r.shuffle(S)
    def spans(a,b):
        xs=[a*x-b*y for x,y in P];ys=[a*y+b*x for x,y in P]
        return max(xs)-min(xs),max(ys)-min(ys)
    f=C.get_fan(S); menu=C.menu(f);onset,period,rho=C.periodic_onset(menu)
    mxcone=max(mxcone,len(f));mxq=max(mxq,period)
    for W,H in [(r.randint(0,32),r.randint(0,32)),(r.randint(40,80),r.randint(3,10)),(r.randint(3,10),r.randint(40,80))]:
        v=0
        for a in range(1-W,W):
            for b in range(1-H,H):
                if a or b:
                    X,Y=spans(a,b);v+=max(0,W-X)*max(0,H-Y)
        q=C.count(f,W,H)
        assert q==v,(P,S,W,H,v,q);cc+=1;nnz+=bool(q);zero+=not q
    for k in [0,1,r.randrange(2,42)]:
        ra=min((k*(1+abs(x)))//abs(y) for x,y in P if y)
        M=max(X for a in range(-ra,ra+1) for b in range(-k,k+1) if (v:=spans(a,b))[1]<=k for X in [v[0]])
        assert M==C.turnon(menu,k),(P,k,M,C.turnon(menu,k));ct+=1
        D=lambda W:C.count(f,W,k+1)
        if M:assert D(M+1)-2*D(M)+D(M-1)>0
        assert D(M+2)-2*D(M+1)+D(M)==0
    for k in (onset,onset+1,onset+int(r.random()*53)):
        assert C.turnon(menu,k+period)-C.turnon(menu,k)==rho*period;pc+=1
print(json.dumps(dict(templates=100,counts=cc,positive=nnz,zero=zero,thresholds=ct,affine_period_checks=pc,max_cones=mxcone,max_period_bound=mxq,seed=58206511)))
