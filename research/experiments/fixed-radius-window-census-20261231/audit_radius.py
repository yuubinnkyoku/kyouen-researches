from collections import defaultdict,Counter
from itertools import combinations,product
from fractions import Fraction as F
from math import comb
from verify import classes,sweep
def inspect(w,h):
    P=list(product(range(w),range(h)))
    C=defaultdict(set)
    for a,b,c in combinations(P,3):
        x,y=a; u,v=b; q,r=c
        A=2*(u-x); B=2*(v-y); C0=2*(q-x); D=2*(r-y)
        e=u*u+v*v-x*x-y*y; f=q*q+r*r-x*x-y*y
        det=A*D-B*C0
        if det:
            a0=F(e*D-B*f,det); b0=F(A*f-e*C0,det); t=(a0-x)**2+(b0-y)**2
            C[a0,b0,t].update((a,b,c))
    hist=Counter()
    for (x,y,t),v in C.items():
        if len(v)>=4: hist[t]+=comb(len(v),4)
    return hist,len(C)
cases=0; total=q=0
for w,h in [(6,7),(4,9),(7,7)]:
    hist,n=inspect(w,h)
    assert hist
    for t,v in hist.items():
        actual=sum(sweep(P,w,h) for P in classes(t).values())
        assert actual==v,(w,h,t,actual,v)
        cases+=1
    total+=n;q+=sum(hist.values())
    print(w,h,n,len(hist),sum(hist.values()))
print(f'exact circumcenter triple oracle: {total} distinct circle instances, {cases} radius-board checks, {q} true concyclic quadruples PASS')
