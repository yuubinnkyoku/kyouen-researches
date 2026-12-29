from itertools import combinations,product,permutations
from fractions import Fraction as F
from math import lcm
import json
INF=None
ZERO=(0,0)
def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def det3(m):
    (a,b,c),(d,e,f),(g,h,i)=m
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def det4(P):
    rows=[(0,0,0,1) if p is INF else (1,p[0],p[1],p[0]**2+p[1]**2) for p in P]
    if INF in P:
        return det3([r[:3] for p,r in zip(P,rows) if p is not INF])
    x,y=P[0];q=x*x+y*y
    return det3([(u-x,v-y,u*u+v*v-q) for u,v in P[1:]])
def col3(P):
    (x,y),(u,v),(s,t)=P
    return (u-x)*(t-y)==(v-y)*(s-x)
def circle_sets(P):
    return {I for I in combinations(range(len(P)),4) if det4([P[i] for i in I])==0}
def invert(p,q):
    if p is INF:return (F(0),F(0))
    x,y=p[0]-q[0],p[1]-q[1];n=x*x+y*y
    return F(x,n),F(-y,n)

templates=[
    [(1,0),(0,1),(-1,0),(0,-1)],
    [(1,0),(2,0),(3,0),(4,0)],
    [(1,0),(1,1),(2,0),(2,1),(3,2)],
    [(1,1),(2,3),(-1,2),(3,-2),(2,-1)],
    [(1,0),(0,1),(2,0),(0,2),(2,2)]]
boards=quad_checks=triple_checks=internal_edges=0
max_search=0
for s,A0,B0 in product(range(3),templates,templates):
    anchors=[ZERO,INF][:s]
    A=anchors+A0;B=anchors+B0
    n=len(A);M=len(B)
    idx=lambda i:i if i<s else n+i-s
    expected=circle_sets(A)|{tuple(idx(i) for i in I) for I in circle_sets(B)}
    N=n+M-s
    allq=list(combinations(range(N),4))
    mixed=[I for I in allq if any(s<=i<n for i in I) and any(i>=n for i in I)]
    attempts=0
    for u,v in product(range(1,31),repeat=2):
        attempts+=1
        P=A+[cmul((u,v),p) for p in B0]
        if len(set(P))!=N:continue
        if all(det4([P[i] for i in I]) for I in mixed):break
    else:raise AssertionError('grid search failed')
    assert circle_sets(P)==expected
    triples=list(combinations(P,3))
    for p in product(range(1,101),repeat=2):
        if p not in P and all(det4(T+(p,)) for T in triples):break
    else:raise AssertionError('pole not found')
    Q=[invert(q,p) for q in P]
    L=lcm(*(v.denominator for q in Q for v in q))
    Q=[tuple(int(v*L) for v in q) for q in Q]
    assert len(set(Q))==N
    assert circle_sets(Q)==expected
    assert not any(col3(T) for T in combinations(Q,3))
    boards+=1;quad_checks+=2*len(allq);triple_checks+=len(triples);internal_edges+=len(expected)
    max_search=max(max_search,attempts)
print(json.dumps(dict(templates=len(templates),boards=boards,quadruple_checks=quad_checks,triple_checks=triple_checks,internal_edges=internal_edges,max_lambda_attempts=max_search),indent=2))
