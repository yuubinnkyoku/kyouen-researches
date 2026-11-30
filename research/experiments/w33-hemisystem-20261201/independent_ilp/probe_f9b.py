import json, itertools
def mul(a,b): return ((a[0]*b[0] + 2*a[1]*b[1])%3, (a[0]*b[1]+a[1]*b[0])%3)
F9=[(a,b) for a in range(3) for b in range(3)]; Z=(0,0)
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
def symp(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%3
d=json.load(open('result.json',encoding='utf-8')); sets=d['maximum_sets']; S0set=set(sets[0])
gq_lines=set()
for i in range(40):
    for j in range(i+1,40):
        if symp(points[i],points[j])==0:
            # the 2-space
            L=frozenset(P[canon(tuple((a*points[i][k]+b*points[j][k])%3 for k in range(4)))] for a in range(3) for b in range(3) if (a,b)!=(0,0))
            gq_lines.add(L)
print("num gq lines:",len(gq_lines))
for idx,L in enumerate(flines):
    cp=sum(1 for a,b in itertools.combinations(sorted(L),2) if symp(points[a],points[b])==0)
    print(idx,"points",sorted(L),"collinear pairs",cp,"is_gq_line",L in gq_lines,"S0 count",len(S0set & set(L)))
