import json, itertools
def canon(v):
    for a in v:
        a%=3
        if a:
            inv=1 if a==1 else 2
            return tuple((x*inv)%3 for x in v)
points=sorted({canon(v) for v in itertools.product(range(3),repeat=4) if any(v)})
d=json.load(open('result.json',encoding='utf-8'))
S=d['maximum_sets'][0]
print("n sets",len(d['maximum_sets']))
print("S0 indices:",S)
print("S0 vectors:")
for i in S: print("  %2d %s"%(i,points[i]))
print("complement vectors:")
for i in range(40):
    if i not in S: print("  %2d %s"%(i,points[i]))
# look for simple predicates on the 40 points: check value distributions of all linear functionals
import numpy as np
P=np.array(points)
def val(f): return [(int(np.dot(f,p))%3) for p in P]
best=[]
for f in itertools.product(range(3),repeat=4):
    if not any(f): continue
    v=val(f)
    Sset=set(S)
    a=[i for i in range(40) if v[i]==0]
    b=[i for i in range(40) if v[i]==1]
    c=[i for i in range(40) if v[i]==2]
    for name,T in (("f=0",set(a)),("f=1",set(b)),("f=2",set(c)),("f=0 or 1",set(a)|set(b)),("f=0 or 2",set(a)|set(c))):
        if len(T)==20 and T==Sset: best.append((f,name))
print("linear-functional descriptions:",best)
