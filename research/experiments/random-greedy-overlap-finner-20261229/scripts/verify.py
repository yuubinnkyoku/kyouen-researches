from itertools import combinations,permutations
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import comb
import random,json
def distribution(n,edges):
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in edges)
    mass={0:F(1)}; term={}
    for s in range(1<<n):
        if s not in mass:continue
        children=[s|1<<i for i in range(n) if not s>>i&1 and legal(s|1<<i)]
        if not children:term[s]=mass[s];continue
        for t in children:mass[t]=mass.get(t,F(0))+mass[s]/len(children)
    assert sum(term.values())==1
    return term
def limits(n,q,edges,T,p):
    blocks=[]; unique=True
    for v in range(n):
        if T>>v&1:continue
        b=sorted(e^(1<<v) for e in edges if e>>v&1 and (e^(1<<v))&T==(e^(1<<v)))
        assert b
        blocks.append(b[0]);unique &= len(b)==1
    m=len(blocks)
    @lru_cache(None)
    def pairing(s):
        if not s:return F(1)
        i=(s&-s).bit_length()-1
        rest=s^(1<<i)
        return max([pairing(rest)]+[F(2*q,2*q-(blocks[i]&blocks[j]).bit_count())*pairing(rest^(1<<j))
                                     for j in range(m) if rest>>j&1])
    simple=F(1,q**m); low=simple*pairing((1<<m)-1)
    assert p>=low
    result=Counter({'terminal_checks':1,'strict_improvement':low>simple,'lower_equal':p==low})
    if unique:
        result['unique_upper_checks']+=1
        if not m:
            assert p==1
            eq=True
        else:
            D=max(sum(b>>i&1 for b in blocks) for i in range(n))
            upper=F(1,comb(q-1+D,q-1)**m)
            assert p**D<=upper
            eq=p**D==upper
        result['upper_equal']+=eq
    return result
counts=Counter(); stats=Counter()
for q,nmax in [(2,4),(3,5),(4,5)]:
    for n in range(q,nmax+1):
        all_e=[sum(1<<i for i in s) for s in combinations(range(n),q)]
        for mask in range(1<<len(all_e)):
            edges=[e for j,e in enumerate(all_e) if mask>>j&1]
            for T,p in distribution(n,edges).items():stats.update(limits(n,q,edges,T,p))
            counts[f'q{q}-n{n}']+=1
rng=random.Random(20261229)
for q in (3,4):
    n=6;all_e=[sum(1<<i for i in s) for s in combinations(range(n),q)]
    for mask in rng.sample(range(1<<len(all_e)),64):
        edges=[e for j,e in enumerate(all_e) if mask>>j&1]
        for T,p in distribution(n,edges).items():stats.update(limits(n,q,edges,T,p))
        counts[f'q{q}-n6-sample']+=1
twocases=0
for q in range(2,6):
    r=q-1
    for s in range(r+1):
        A=set(range(r));B=set(range(s))|set(range(r,2*r-s))
        size=len(A|B);n=size+2;T=(1<<size)-1
        edges=[sum(1<<j for j in A)|(1<<size),sum(1<<j for j in B)|(1<<(size+1))]
        p=distribution(n,edges)[T]
        assert p==F(2,q*(2*q-s))
        twocases+=1
P=[(5,0),(3,4),(0,5),(-3,4),(-5,0)]
P=P+[(x+23,y+41) for x,y in P]
p4=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
edges=[]
for I in combinations(range(10),4):
    rows=[[x*x+y*y,x,y,1] for x,y in [P[i] for i in I]]
    d=sum(s*rows[0][p[0]]*rows[1][p[1]]*rows[2][p[2]]*rows[3][p[3]] for p,s in p4)
    if d==0: edges.append(sum(1<<i for i in I))
assert set(edges)=={sum(1<<i for i in I) for k in (0,5) for I in combinations(range(k,k+5),4)}
geom=Counter()
term=distribution(10,edges)
assert len(term)==100 and all(v==F(1,100) for v in term.values())
for T,p in term.items():geom.update(limits(10,4,edges,T,p))
assert geom['lower_equal']==geom['upper_equal']==100
print(json.dumps({'abstract_families':sum(counts.values()),'family_scopes':dict(counts),'abstract_checks':dict(stats),
                  'two_blocker_cases':twocases,'geometry_determinants':210,'geometry_checks':dict(geom),
                  'geometry_each_probability':'1/100','seed':20261229,'status':'PASS'},indent=2))
