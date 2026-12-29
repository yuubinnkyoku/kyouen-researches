from functools import lru_cache
from itertools import combinations
from fractions import Fraction as Q
from math import lcm
from collections import Counter
import random,json

def mex(vals):
    v=0
    while v in vals:v+=1
    return v
def solver(n,edges):
    full=(1<<n)-1
    def legal(s):return all(s&e!=e for e in edges)
    @lru_cache(None)
    def sg(s):
        assert legal(s)
        return mex({sg(s|1<<j) for j in range(n)
                    if not s>>j&1 and legal(s|1<<j)})
    return legal,sg
def expected(n,g):
    if n%2==0:return 2 if g==0 else 0
    return 3 if g==1 else 1

def compare(n,nonfaces,geometric=None,anchors=4):
    legal,g=solver(n,nonfaces)
    cnt=Counter()
    for a in range(1,anchors+1):
        anchorbits=((1<<a)-1)<<n
        fedges=[anchorbits|e for e in nonfaces] if geometric is None else geometric
        ok,F=solver(n+a,fedges)
        for s in range(1<<n):
            for k in range(1,a+1):
                chosen=s|(((1<<(a-k))-1)<<n)
                assert ok(chosen)
                rem=n-s.bit_count()
                if not legal(s):
                    assert F(chosen)==(rem+k-1)%2
                    cnt['unsafe_base']+=1
                elif any(not(s>>j&1) and not legal(s|1<<j) for j in range(n)):
                    val=expected(rem,g(s)) if k==1 else (rem+k-1)%2
                    assert F(chosen)==val,(n,nonfaces,a,s,k,F(chosen),val)
                    cnt['one_anchor_dead' if k==1 else 'multi_anchor_dead']+=1
                else:
                    cnt['clean_not_claimed']+=1
    return cnt

def nonfaces(n,K):
    return tuple(s for s in range(1,1<<n) if s not in K and
                 all(s^(1<<j) in K for j in range(n) if s>>j&1))
totals=Counter(); families=Counter()
for n in range(5):
    for mask in range(1,1<<(1<<n),2):
        K={s for s in range(1<<n) if mask>>s&1}
        if any(s^(1<<j) not in K for s in K for j in range(n) if s>>j&1):continue
        totals.update(compare(n,nonfaces(n,K)));families[n]+=1
rng=random.Random(20261229); n=5; seen=set()
while len(seen)<512:
    es={rng.randrange(1,1<<n) for _ in range(rng.randrange(1,12))}
    K={s for s in range(1<<n) if all(s&e!=e for e in es)}
    seen.add(nonfaces(n,K))
for e in sorted(seen):
    totals.update(compare(n,e));families[n]+=1

def zero_det(points):
    mat=[[Q(x*x+y*y),Q(x),Q(y),Q(1)] for x,y in points]
    for j in range(4):
        pivot=next((i for i in range(j,4) if mat[i][j]),None)
        if pivot is None:return True
        mat[j],mat[pivot]=mat[pivot],mat[j]
        for i in range(j+1,4):
            f=mat[i][j]/mat[j][j]
            mat[i]=[x-f*y for x,y in zip(mat[i],mat[j])]
    return False

def det3(p,q,o):
    return (q[0]-p[0])*(o[1]-p[1])-(q[1]-p[1])*(o[0]-p[0])
T=list(range(-4,5)); n=len(T); geometry_counts=Counter(); det_count=0
for a in range(-2,3):
    raw=[(t,2*(t**3+a*t*t)) for t in T]
    c=1
    while any(det3(p,q,(0,c))==0 for p,q in combinations(raw,2)):c+=1
    P=[]
    for x,y in raw:
        y-=c; den=x*x+y*y
        P.append((Q(x,den),Q(y,den)))
    scale=lcm(*(e.denominator for p in P for e in p))
    pts=[(int(x*scale),int(y*scale)) for x,y in P]+[(0,0)]
    expected_nonfaces=tuple(sum(1<<j for j in I) for I in combinations(range(n),3)
                            if sum(T[j] for j in I)==-a)
    forbidden=[]
    for I in combinations(range(n+1),4):
        det_count+=1
        mask=sum(1<<j for j in I)
        if zero_det([pts[j] for j in I]):forbidden.append(mask)
    assert set(forbidden)=={(1<<n)|e for e in expected_nonfaces}
    geometry_counts.update(compare(n,expected_nonfaces,tuple(forbidden),anchors=1))
print(json.dumps({'abstract_families_by_n':dict(families),'abstract_state_checks':dict(totals),
                  'geometry_boards':5,'quadruple_determinants':det_count,
                  'geometry_state_checks':dict(geometry_counts),
                  'seed':20261229,'status':'PASS'},indent=2))
