from itertools import combinations,permutations
from functools import lru_cache
from fractions import Fraction as Q
from math import lcm
from collections import Counter
import random,json

# canonical option sets up to birthday 3: G_0=0; G_i={G_j:j in bitset i}
games=[tuple(j for j in range(i.bit_length()) if i>>j&1) for i in range(16)]
assert all(all(j<i for j in opts) for i,opts in enumerate(games))
def mex(A):
    a=0
    while a in A:a+=1
    return a
def solve(n,edges,initial=0):
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in edges)
    @lru_cache(None)
    def h(s,g):
        assert legal(s)
        vals={h(s|1<<i,g) for i in range(n) if not s>>i&1 and legal(s|1<<i)}
        vals|={h(s,j) for j in games[g]}
        return mex(vals) if vals else 1
    return tuple(h(initial,g) for g in range(16))
def edges_for(n,k,F,L):
    return F+[b|(1<<(n+i)) for b in L for i in range(k)]
profiles=Counter(); comparisons=0
for n in range(4):
    e0=[s for s in range(1,1<<n) if s.bit_count()>=2]
    e1=list(range(1,1<<n))
    for fm in range(1<<len(e0)):
        F=[b for j,b in enumerate(e0) if fm>>j&1]
        for lm in range(1<<len(e1)):
            L=[b for j,b in enumerate(e1) if lm>>j&1]
            a,b=(solve(n+k,edges_for(n,k,F,L)) for k in (1,2))
            for k in (3,4,5):
                assert solve(n+k,edges_for(n,k,F,L))==(a if k%2 else b)
                comparisons+=16
            profiles[n]+=1

ps=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
def det(P):
    a=[[x*x+y*y,x,y,1] for x,y in P]
    return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in ps)
rng=random.Random(20261229);geometry=[];checks=0
for k in (3,4):
    # rational circles through O=(0,0), C=(2,0), center (1,t).
    for attempt in range(1,201):
        P=[(Q(0),Q(0)),(Q(2),Q(0))]
        for t in (2,3,5,7)[:k]:
            slopes=rng.sample([m for m in range(-20,21) if m and 1+t*m],2)
            for m in slopes:
                x=Q(2+2*t*m,1+m*m);P.append((x,m*x))
        if len(set(P))!=len(P):continue
        scale=lcm(*(v.denominator for p in P for v in p));P=[(int(x*scale),int(y*scale))for x,y in P]
        n=len(P)
        E={sum(1<<i for i in I) for I in combinations(range(n),4) if det([P[i] for i in I])==0}
        expected={3|(1<<(2+2*i))|(1<<(3+2*i))for i in range(k)}
        if E==expected:break
    else:raise AssertionError('no geometry')
    initial=1|sum(1<<(3+2*i) for i in range(k))
    keep=[i for i in range(n) if i not in [2+2*j for j in range(1 if k%2 else 2,k)]]
    QP=[P[i] for i in keep]
    E2=[sum(1<<i for i in I) for I in combinations(range(len(QP)),4) if det([QP[i] for i in I])==0]
    init2=sum(1<<j for j,i in enumerate(keep) if initial>>i&1)
    h=solve(n,tuple(E),initial);h2=solve(len(QP),E2,init2)
    assert h==h2
    checks+=16
    geometry.append({'twins':k,'attempt':attempt,'points':P,'forbidden_count':len(E),'h_empty_context':h[0]})
print(json.dumps({'profiles_by_external_n':dict(profiles),'profiles':sum(profiles.values()),
                 'contexts':16,'abstract_h_comparisons':comparisons,'geometry_h_comparisons':checks,
                 'geometry':geometry,'seed':20261229,'status':'PASS'},indent=2))
