#!/usr/bin/env python3
"""Small split exception. Enumerate all equations incl. lines and reducible conics.
Count equation incidences only; take max over all rows, no extrapolation."""
from itertools import product, combinations
from collections import Counter
import json
p=5
xy=list(product(range(p),repeat=2))
def zero4(ids):
    pts=[(x,y,(x*x+y*y)%p) for x,y in (xy[i] for i in ids)]
    rows=[tuple(a-b for a,b in zip(row,pts[3])) for row in pts[:3]]
    (a,b,c),(d,e,f),(g,h,i)=rows
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%p==0
bad={sum(1<<i for i in q) for q in combinations(range(25),4) if zero4(q)}
forms=0; hist=Counter()
for pivot in range(6):
    for tail in product(range(5),repeat=5-pivot):
        A,B,C,D,E,F=(0,)*pivot+(1,)+tail
        forms+=1
        Q=sum(1<<j for j,(x,y) in enumerate(xy) if (A*x*x+B*x*y+C*y*y+D*x+E*y+F)%5==0)
        pts=[i for i in range(25) if (Q>>i)&1]
        edges=[e for q in combinations(pts,4) if (e:=sum(1<<i for i in q)) in bad]
        found=False
        for k in range(len(pts),-1,-1):
            for subset in combinations(pts,k):
                mask=sum(1<<i for i in subset)
                if not any(mask&e==e for e in edges):found=True;break
            if found:hist[k]+=1;break
print(json.dumps(dict(p=5,projective_equations=forms,safe_capacity_histogram=dict(sorted(hist.items())),maximum=max(hist)),indent=2))
