from fractions import Fraction as F
from itertools import combinations,product,permutations
from random import Random
from math import lcm
import json
A=-1872;B=-20736;P=(F(-32),F(80));T1=(F(-12),F(0));T2=(F(-36),F(0))
def add(p,q):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y==-w:return None
    m=(3*x*x+A)/(2*y) if p==q else (w-y)/(z-x)
    r=m*m-x-z;s=m*(x-r)-y
    assert s*s==r**3+A*r+B
    return r,s
def mul(n,p):
    if n<0:return mul(-n,(p[0],-p[1]))
    q=None
    while n:
        if n&1:q=add(q,p)
        p=add(p,p);n//=2
    return q
def point(k):
    n,z=k
    x,y=add(add(mul(n,P),T1 if z&1 else None),T2 if z&2 else None)
    return F(144,x),y/x
def det3(M):
    a,b,c=M
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def circle(Q):
    x,y=Q[0]
    return det3([(u-x,v-y,u*u+v*v-x*x-y*y) for u,v in Q[1:]])==0
def zero(Q):return sum(k[0] for k in Q)==0 and Q[0][1]^Q[1][1]^Q[2][1]^Q[3][1]==0
def rank(rows,N,mod=None):
    a=[list(map(F,row)) if mod is None else [x%2 for x in row] for row in rows];r=0
    for j in range(N):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        if mod is None:
            z=a[r][j];a[r]=[x/z for x in a[r]]
        for i in range(r+1,len(a)):
            if a[i][j]:
                z=a[i][j];a[i]=[(x-z*y) if mod is None else (x-y)%2 for x,y in zip(a[i],a[r])]
        r+=1
    return r
def criterion(N,H,r):
    allq=list(combinations(range(N),4))
    def row(Q):return tuple(int(i in Q) for i in range(N))
    R=[row(Q) for Q in H];Ff=[row(Q) for Q in allq if Q not in H]
    Ff += [tuple(int(k==i)-int(k==j) for k in range(N)) for i,j in combinations(range(N),2)]
    Ff += [row([i]) for i in range(N)]
    bad=[f for f in Ff if rank(R+[f],N)==rank(R,N)]
    # Enumerate maps from ambient space whose rows annihilate A mod2.
    def dot(a,b):return sum(x*y for x,y in zip(a,b))%2
    kernel=[u for u in product(range(2),repeat=N) if not any(dot(u,a) for a in R)]
    return any(all(any(dot(u,f) for u in us) for f in bad) for us in product(kernel,repeat=r))
def main():
    assert add(P,P)[0]==F(481,4)
    pairs=[[(i,0),(-i,(i-1)//3)] for i in range(1,10)]
    sep=sum(pairs,[]);rng=Random(9036);pool=[(i,z) for i in range(-6,7) for z in range(4) if i or z]
    boards=[sep]+[rng.sample(pool,rng.randint(5,13)) for _ in range(16)]
    n=e=0
    for labels in boards:
        pts=[point(k) for k in labels];L=lcm(*(v.denominator for p in pts for v in p))
        pts=[tuple(int(L*v) for v in p) for p in pts]
        for Q in combinations(range(len(labels)),4):
            got=circle([pts[j] for j in Q]);assert got==zero([labels[j] for j in Q]);n+=1;e+=got
    checks=0
    for i,j in combinations(range(9),2):
        assert circle([point(k) for k in pairs[i]+pairs[j]])==(i//3==j//3);checks+=1
    maps=0
    for N in (4,5):
        allq=list(combinations(range(N),4));index={q:i for i,q in enumerate(allq)}
        for r in range(3):
            labels=[(n,z) for n in range(-3,6) for z in range(2**r) if n or z]
            observed={sum((1<<j) for j,Q in enumerate(allq) if zero([L[k] for k in Q])) for L in combinations(labels,N)}
            # Expand relabelings only once per observed edge-mask.
            observed={sum(1<<index[tuple(sorted(p[k] for k in Q))] for j,Q in enumerate(allq) if mask>>j&1)
                      for mask in observed for p in permutations(range(N))}
            for mask in range(1<<len(allq)):
                H={q for j,q in enumerate(allq) if mask>>j&1}
                assert criterion(N,H,r)==(mask in observed),(N,r,mask)
                maps+=1
    print(json.dumps(dict(status="PASS",boards=len(boards),quadruples=n,edges=e,pair_unions=checks,finite_criterion_cases=maps),indent=2))
if __name__=="__main__":main()
