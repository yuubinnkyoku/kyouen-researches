import json,sys
from itertools import combinations, product
from math import gcd
from pathlib import Path

def norm(v):
    d=gcd(*v)
    if not d:return (0,0,0)
    sign=next(x for x in v if x)>0
    return tuple(x//(d if sign else -d) for x in v)

def d3(a,b,c,d,e,f,g,h,i):
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def coef(p,q,r,s):
    a,b=q[0]-p[0],q[1]-p[1]
    c,d=r[0]-p[0],r[1]-p[1]
    e,f=s[0]-p[0],s[1]-p[1]
    return norm((d3(a,b,a*a,c,d,c*c,e,f,e*e),d3(a,b,2*a*b,c,d,2*c*d,e,f,2*e*f),d3(a,b,b*b,c,d,d*d,e,f,f*f)))

def concyclic(p,q,r,s):
    a,b=q[0]-p[0],q[1]-p[1]
    c,d=r[0]-p[0],r[1]-p[1]
    e,f=s[0]-p[0],s[1]-p[1]
    return d3(a,b,a*a+b*b,c,d,c*c+d*d,e,f,e*e+f*f)==0

if __name__=='__main__':
    path=Path(sys.argv[1])
    for n,expected in ((2,2),(3,20),(4,190),(5,634)):
        data=json.loads((path/f'witness{n}.json').read_text())
        vs=[tuple(v) for v in data['classes']]
        idx={v:i for i,v in enumerate(vs)}
        vertices=list(product(range(n),repeat=2))
        quads=[]
        for q in combinations(range(len(vertices)),4):
            v=coef(*(vertices[i] for i in q))
            quads.append((q,idx[v] if v!=(0,0,0) else -1))
        assert len(data['patterns'])==expected
        got=set();checks=0;maxabs=0
        for P,A in data['patterns']:
            a,b,c,d=A
            assert a*d-b*c!=0
            assert all(0<=i<len(vs) for i in P)
            assert tuple(P) not in got
            got.add(tuple(P));P=set(P)
            V=[(a*x+b*y,c*x+d*y) for x,y in vertices]
            for (i,j,k,l),z in quads:
                assert concyclic(V[i],V[j],V[k],V[l])==(z==-1 or z in P),(n,A,i,j,k,l)
                checks+=1
            maxabs=max(maxabs,*map(abs,A))
        print(n,len(vs),len(got),maxabs,checks,flush=True)
