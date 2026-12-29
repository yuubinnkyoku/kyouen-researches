from itertools import combinations, permutations
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import factorial,comb
import random,json

def check(n,q,edges):
    full=(1<<n)-1
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in edges)
    @lru_cache(None)
    def L(s):return sum(not(s>>i&1) and legal(s|1<<i) for i in range(n))
    direct=Counter()
    for perm in permutations(range(n)):
        s=0
        for i in perm:
            if legal(s|1<<i):s|=1<<i
        direct[s]+=1
    expected={s for s in range(1<<n) if legal(s) and not L(s)}
    assert set(direct)==expected
    @lru_cache(None)
    def dp(s):
        if not s:return F(1)
        return sum(dp(s^(1<<i))/L(s^(1<<i)) for i in range(n) if s>>i&1)
    equal=0
    for T,num in direct.items():
        prob=F(num,factorial(n)); m=n-T.bit_count()
        assert dp(T)==prob
        assert prob>=F(1,comb(n,T.bit_count())) and prob>=F(1,q**m)
        blocks=[]
        unique=True
        for v in range(n):
            if T>>v&1:continue
            b=[e^(1<<v) for e in edges if e>>v&1 and (e^(1<<v))&T==(e^(1<<v))]
            assert b
            if len(b)!=1:unique=False
            blocks.extend(b)
        disjoint=all(not(a&b) for a,b in combinations(blocks,2))
        eq=prob==F(1,q**m)
        assert eq==(unique and disjoint),(n,q,edges,T,prob,blocks)
        equal+=eq
    return len(direct),equal
counts=Counter(); terminal=equal=0
for q,nmax in [(2,4),(3,5),(4,5)]:
    for n in range(q,nmax+1):
        all_e=[sum(1<<i for i in s) for s in combinations(range(n),q)]
        for mask in range(1<<len(all_e)):
            edges=[e for j,e in enumerate(all_e) if mask>>j&1]
            a,b=check(n,q,edges);terminal+=a;equal+=b
            counts[f'q{q}-n{n}']+=1
rng=random.Random(20261229)
for q in (3,4):
    n=6; all_e=[sum(1<<i for i in s) for s in combinations(range(n),q)]
    masks=rng.sample(range(1<<len(all_e)),64)
    for mask in masks:
        edges=[e for j,e in enumerate(all_e) if mask>>j&1]
        a,b=check(n,q,edges);terminal+=a;equal+=b
        counts[f'q{q}-n{n}-sample']+=1
P=[(0,0),(1,0),(1,1),(0,1),(5,7),(6,7),(6,8),(5,8)]
p4=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
edges=[]
for I in combinations(range(8),4):
    rows=[[x*x+y*y,x,y,1] for x,y in [P[i] for i in I]]
    d=sum(s*rows[0][p[0]]*rows[1][p[1]]*rows[2][p[2]]*rows[3][p[3]] for p,s in p4)
    if d==0: edges.append(sum(1<<i for i in I))
assert edges==[15,240]
a,b=check(8,4,edges)
assert a==b==16
print(json.dumps({'families_by_scope':dict(counts),'abstract_hypergraphs':sum(counts.values()),
                  'abstract_terminal_probabilities':terminal,'abstract_equalities':equal,
                  'geometry_quadruples':comb(8,4),'geometry_terminal_sets':a,
                  'geometry_equalities':b,'geometry_each_probability':'1/16',
                  'seed':20261229,'status':'PASS'},indent=2))
