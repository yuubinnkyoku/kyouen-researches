"""Exact finite audit for the two-ring game; Python standard library."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
import json
from math import comb

@cache
def cyclo(n):
    a = [-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d: continue
        b=cyclo(d); q=[0]*(len(a)-len(b)+1)
        for j in reversed(range(len(q))):
            q[j]=a[j+len(b)-1]
            for k,v in enumerate(b): a[j+k]-=q[j]*v
        assert not any(a)
        a=q
    return a

perms=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2)))
       for p in permutations(range(4))]
def circ(points,N):
    # Rows [1, r*z, r/z, r^2], z a power of a primitive Nth root.
    poly=[0]*N
    for p,s in perms:
        (r,e),(t,f),(u,_)=(points[p[j]] for j in [1,2,3])
        poly[(e-f)%N]+=s*r*t*u*u
    b=cyclo(N)
    for j in reversed(range(len(poly)-len(b)+1)):
        c=poly[j+len(b)-1]
        if c:
            for k,v in enumerate(b):poly[j+k]-=c*v
    return not any(poly)

def audit(n,d2):
    # d2=0,2,1 selects d=0,1,1/2 respectively.
    N=4*n; pts=[(1,4*i) for i in range(n)]+[(2,4*i+d2) for i in range(n)]
    fs=[]; mixed=0
    for h in combinations(range(2*n),4):
        a=[v for v in h if v<n]; b=[v-n for v in h if v>=n]
        expected=not a or not b or (len(a)==2 and (2*(sum(a)-sum(b))-d2)%(2*n)==0)
        assert circ([pts[i] for i in h],N)==expected
        if expected:
            fs.append(sum(1<<i for i in h)); mixed+=bool(a and b)
    if d2%2: formula=0
    elif n%2: formula=n*((n-1)//2)**2
    else:
        m=n//2
        formula=m*((m-1)**2+m*m) if d2==0 else n*m*(m-1)
    assert mixed==formula
    # Independent bit-mask forced-loss enumeration and backward mex.
    lim=1<<(2*n); safe=bytearray(b'\x01')*lim
    for f in fs:
        rest=(lim-1)^f; s=rest
        while True:
            safe[f|s]=0
            if not s:break
            s=(s-1)&rest
    g={}; terminal=Counter()
    for mask in range(lim-1,-1,-1):
        if not safe[mask]:continue
        opt={g[mask|1<<j] for j in range(2*n) if not (mask>>j)&1 and safe[mask|1<<j]}
        v=0
        while v in opt:v+=1
        g[mask]=v
        if not opt: terminal[mask.bit_count()]+=1
    return dict(n=n,twice_phase=d2,determinants=comb(2*n,4),mixed_edges=mixed,
                safe_states=len(g),root_grundy=g[0],terminal_sizes=dict(sorted(terminal.items())),
                parity_exceptions=sum(v!=((6-s.bit_count())%2) for s,v in g.items()))
if __name__=='__main__':
    print(json.dumps([audit(n,d) for n in range(3,9) for d in (0,2,1)],indent=2))
