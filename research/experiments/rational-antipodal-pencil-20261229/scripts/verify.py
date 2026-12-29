import itertools as it, math, random, json
from fractions import Fraction as F
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det3(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
e=(F(0),F(0),F(1))
def unit(t,s):
    d=1+t*t+s*s
    return (2*t/d,2*s/d,(1-t*t-s*s)/d)
def circ(q):
    a,*vs=q
    return det3(*[(x-a[0],y-a[1],x*x+y*y-a[0]*a[0]-a[1]*a[1]) for x,y in vs])==0
def area(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def expected(ids,labels,groups):
    I={labels[i] for i in ids}
    return len(I)<=2 or len({groups[i] for i in I if i})<=1
def check(ms,rng):
    groups=[0]+[j+1 for j,m in enumerate(ms) for _ in range(m)];N=len(groups)
    labels=[i for i in range(N) for _ in range(2)]
    E={q for q in it.combinations(range(2*N),4) if expected(q,labels,groups)}
    for attempt in range(1,1001):
        U=[e]
        for j,m in enumerate(ms,1):
            s=F(j,len(ms)+1);v=((1-s*s)/(1+s*s),2*s/(1+s*s),0)
            for k in rng.sample(range(1,100),m):
                t=F(k,100);U.append(tuple((2*t*x+(1-t*t)*y)/(1+t*t) for x,y in zip(v,e)))
        V=[tuple(s*x for x in u) for u in U for s in [-1,1]]
        if any((det3(*(sub(V[i],V[q[0]]) for i in q[1:]))==0)!=(q in E) for q in it.combinations(range(2*N),4)):continue
        break
    else:raise AssertionError
    for t in range(1,100):
        p=unit(F(t,101),F(1,3))
        if all(det3(*(sub(x,p) for x in q)) for q in it.combinations(V,3)):break
    else:raise AssertionError
    w=sub(p,e);W=dot(w,w)
    R=[]
    for u in V:
        z=tuple(x-2*y*dot(w,u)/W for x,y in zip(u,w))
        assert dot(z,z)==1 and z[2]!=1
        R.append(tuple(x/(1-z[2]) for x in z[:2]))
    L=math.lcm(*(x.denominator for u in R for x in u))
    P=[tuple(int(x*L) for x in u) for u in R]
    assert len(set(P))==len(P) and all(area(*q) for q in it.combinations(P,3))
    assert all(circ([P[i] for i in q])==(q in E) for q in it.combinations(range(2*N),4))
    for q in it.combinations(range(2*N),5):
        assert all(circ([P[i] for i in k]) for k in it.combinations(q,4))==expected(q,labels,groups)
    masks=[sum(1<<i for i in q) for q in E]
    best=max(s.bit_count() for s in range(1<<(2*N)) if not any(s&m==m for m in masks))
    preds=[2+len(ms)]+[e1+sum(min(m,3-e1) for m in ms) for e1 in [0,1]]+[2+e1+min(m-1,1-e1)+sum(min(n,3-e1) for k,n in enumerate(ms) if k!=j) for j,m in enumerate(ms) for e1 in [0,1]]
    assert best==max(preds)
    return dict(ms=ms,attempt=attempt,points=P,quadruples=math.comb(2*N,4),quintuples=math.comb(2*N,5),subsets=2**(2*N),forbidden=len(E),capacity=best)
def main():
    rng=random.Random(20261229)
    rows=[check(ms,rng) for ms in [(1,),(4,),(1,1),(2,2),(1,3),(2,1,1),(2,2,2),(1,1,1,1),(3,3)]]
    print(json.dumps(dict(status='PASS',boards=len(rows),quadruples=sum(r['quadruples'] for r in rows),quintuples=sum(r['quintuples'] for r in rows),subsets=sum(r['subsets'] for r in rows),results=rows),indent=2))
if __name__=='__main__':main()
