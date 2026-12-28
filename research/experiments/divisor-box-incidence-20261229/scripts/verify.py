from itertools import product,combinations,combinations_with_replacement
from math import prod,comb
from collections import Counter
import json

def C(n,k):return comb(n,k) if n>=k else 0

def edges_formula(e):
    T=prod(C(2*x+3,3)-4*C(x+2,3) for x in e)
    H=prod(((x+1)**2+1)//2 for x in e)
    N=prod(x+1 for x in e)
    R=prod(2*x//3-(x+2)//3+1 for x in e)
    Z=all(x%2==0 for x in e)
    v=T-6*H+3*N+8*R-6*Z
    assert v>=0 and v%24==0
    return v//24

def inside(a,e):return all(0<=x<=n for x,n in zip(a,e))

def pair_formula(a,b,e):
    s=tuple(x+y for x,y in zip(a,b))
    da=tuple(2*n-2*x-y for x,y,n in zip(a,b,e))
    db=tuple(2*n-x-2*y for x,y,n in zip(a,b,e))
    T=prod(n+1-abs(n-x) for x,n in zip(s,e))
    z=all(x%2==0 for x in s)
    assert (T-z)%2==0
    return (T-z)//2-int(inside(da,e) and da!=a)-int(inside(db,e) and db!=b)+int(s==e)

def degree_formula(a,e):
    T=prod(C(2*n-x+2,2)-3*C(n-x+1,2) for x,n in zip(a,e))
    Q=prod(n+1-abs(2*x-n) for x,n in zip(a,e))
    H=prod((2*n-x)//2-(n-x+1)//2+1 for x,n in zip(a,e))
    R=inside(tuple(2*n-3*x for x,n in zip(a,e)),e)
    W=all((2*n-x)%3==0 for x,n in zip(a,e))
    Z=all(2*x==n for x,n in zip(a,e))
    v=T-3*Q-3*H+3+6*R+2*W-6*Z
    assert v>=0 and v%6==0
    return v//6

def verify(e):
    V=list(product(*(range(x+1) for x in e)))
    target=tuple(2*n for n in e)
    deg=Counter();pair=Counter();E=0
    for q in combinations(range(len(V)),4):
        if tuple(map(sum,zip(*(V[i] for i in q))))!=target:continue
        E+=1; deg.update(q);pair.update(combinations(q,2))
    assert edges_formula(e)==E
    for i,a in enumerate(V):assert degree_formula(a,e)==deg[i]
    for i,j in combinations(range(len(V)),2):assert pair_formula(V[i],V[j],e)==pair[i,j]
    assert sum(deg.values())==4*E and sum(pair.values())==6*E
    return dict(exponents=e,vertices=len(V),edges=E,four_checks=C(len(V),4),
      vertex_checks=len(V),pair_checks=C(len(V),2),degree_histogram=dict(sorted(Counter(deg[i] for i in range(len(V))).items())))

if __name__=='__main__':
    cases=[(i,) for i in range(1,21)]
    cases += [e for k in (2,3,4) for e in combinations_with_replacement(range(1,7),k) if prod(x+1 for x in e)<=60]
    cases += [(1,)*5,(1,)*6]
    ans=[verify(e) for e in cases]
    print(json.dumps(dict(cases=len(ans),four_checks=sum(x['four_checks'] for x in ans),
      vertex_checks=sum(x['vertex_checks'] for x in ans),pair_checks=sum(x['pair_checks'] for x in ans),results=ans),indent=2))
