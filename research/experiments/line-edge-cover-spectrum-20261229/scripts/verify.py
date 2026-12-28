"""All labeled simple graphs n=2..6; independent geometric examples."""
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction as F
from math import lcm,comb
import json
def zeta(a,m):
    for i in range(m):
        for x in range(1<<m):
            if x>>i&1:a[x]|=a[x^(1<<i)]
def census(n):
    E=list(combinations(range(n),2));m=len(E);K=1<<m
    stars=[0]*K; match=[0]*K; deg=[]
    for s in range(K):
        d=[0]*n
        for i,(u,v) in enumerate(E):
            if s>>i&1:d[u]+=1;d[v]+=1
        deg.append(d)
        if max(d)<=1:match[s]=1<<s.bit_count()
        if min(d)>0 and all(min(d[u],d[v])==1 for i,(u,v) in enumerate(E) if s>>i&1):
            stars[s]=1<<(n-s.bit_count())
    zeta(stars,m);zeta(match,m)
    total=bounded=wide=0; maxwidth=0
    for s in range(K):
        d=deg[s]
        if min(d)==0:continue
        total+=1
        N=[1<<i for i in range(n)]
        for i,(u,v) in enumerate(E):
            if s>>i&1:N[u]|=1<<v;N[v]|=1<<u
        g=n
        for D in range(1,1<<n):
            if D.bit_count()>=g:continue
            covered=0
            for i in range(n):
                if D>>i&1:covered|=N[i]
            if covered==(1<<n)-1:g=D.bit_count()
        nu=match[s].bit_length()-1
        assert stars[s]==((1<<(nu+1))-(1<<g)),(n,s,g,nu,stars[s])
        maxwidth=max(maxwidth,nu-g)
        if max(d)<=4:
            bounded+=1;wide+=nu>g
    return dict(n=n,graphs_no_isolates=total,degree_le4=bounded,nonconstant_spectrum_le4=wide,maxwidth_all=maxwidth)

PERMS=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))) for p in permutations(range(4))]
def zero(points):
    a=[(1,x,y,x*x+y*y) for x,y in points]
    return not sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in PERMS)
def geometry(n,edges):
    # A deterministic fixed-seed search for a valid line arrangement for each example.
    import random
    rand=random.Random(802+n);m=len(edges);d=[0]*n
    for u,v in edges:d[u]+=1;d[v]+=1
    while True:
        L=list(zip(rand.sample(range(20),n),[rand.randrange(100) for _ in range(n)]))
        P=[];C=[]
        for u,v in edges:
            a,b=L[u];c,e=L[v]; x=F(e-b,a-c); P.append((x,a*x+b));C.append({u,v})
        if len(set(P))!=m:continue
        if any(sum(int(y==a*x+b) for a,b in L)!=2 for x,y in P):continue
        if any(zero([P[i] for i in q])!=bool(set.intersection(*(C[i] for i in q))) for q in combinations(range(m),4)):continue
        break
    for j,(a,b) in enumerate(L):
        for _ in range(4-d[j]):
            for x in range(2*comb(len(P),3)+len(P)+n):
                p=(F(x),F(a*x+b))
                if p in P or any(p[1]==c*x+e for i,(c,e) in enumerate(L) if i!=j):continue
                if any(j not in set.intersection(*(C[i] for i in q)) and zero([P[i] for i in q]+[p]) for q in combinations(range(len(P)),3)):continue
                P.append(p);C.append({j});break
            else:assert False
    scale=lcm(*(x.denominator for p in P for x in p))
    P=[tuple(int(x*scale) for x in p) for p in P]
    forbidden=[]
    for q in combinations(range(len(P)),4):
        actual=zero([P[i] for i in q]);expected=bool(set.intersection(*(C[i] for i in q)))
        assert actual==expected
        if actual:forbidden.append(sum(1<<i for i in q))
    anchors=((1<<len(P))-1)^((1<<m)-1)
    safe=[s for s in range(1<<m) if not any((s|anchors)&f==f for f in forbidden)]
    for s in range(1<<m):
        covered={u for i,e in enumerate(edges) if not s>>i&1 for u in e}
        assert (s in safe)==(len(covered)==n)
    ss=set(safe);termin=Counter(s.bit_count() for s in safe if all(s|1<<i not in ss for i in range(m) if not s>>i&1))
    return dict(n=n,edges=edges,points=P,anchors=anchors,determinants=comb(len(P),4),safe=len(safe),terminal_lengths=dict(termin))
if __name__=='__main__':
    print(json.dumps(dict(census=[census(n) for n in range(2,7)],geometry=[geometry(5,list(combinations(range(5),2))),geometry(4,[(0,1),(1,2),(2,3)])]),indent=2))
