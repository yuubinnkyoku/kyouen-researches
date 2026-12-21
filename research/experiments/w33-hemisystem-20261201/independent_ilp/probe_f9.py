import json, itertools
from collections import Counter
def mul(a,b): return ((a[0]*b[0] + 2*a[1]*b[1])%3, (a[0]*b[1]+a[1]*b[0])%3)
F9=[(a,b) for a in range(3) for b in range(3)]
Z=(0,0)
def canon(v):
    for a in v:
        a%=3
        if a:
            i=1 if a==1 else 2
            return tuple((x*i)%3 for x in v)
    return None
points=sorted({canon(v) for v in itertools.product(range(3),repeat=4) if any(v)})
P={p:i for i,p in enumerate(points)}
def vec(x1,x2): return (x1[0],x1[1],x2[0],x2[1])
flines=set()
for a in F9:
    for b in F9:
        if a==Z and b==Z: continue
        L=set()
        for s in F9:
            if s==Z: continue
            L.add(P[canon(vec(mul(s,a),mul(s,b)))])
        flines.add(frozenset(L))
flines=sorted(flines,key=lambda s:sorted(s))
print("F9-lines:",len(flines),"sizes:",sorted({len(x) for x in flines}))
print("partition:",len(set().union(*flines))==40 and sum(len(x) for x in flines)==40)
def symp(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%3
print("internal collinear pairs:",sum(1 for L in flines for a,b in itertools.combinations(sorted(L),2) if symp(points[a],points[b])==0))
d=json.load(open('result.json',encoding='utf-8'))
sets=d['maximum_sets']
c=Counter()
for S in sets:
    Sset=set(S)
    c[tuple(len(Sset & set(L)) for L in flines)]+=1
print("distinct F9-line intersection patterns:",len(c))
for pat,n in c.most_common(8): print("  ",pat,"->",n,"sets")
S0=sets[0]; S0set=set(S0)
print("S0 per F9-line:",[len(S0set & set(L)) for L in flines])
