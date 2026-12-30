"""Independent parent oracle: all small graphs + random clutters, tangent inversion via simple preimage geometry."""
from itertools import combinations
from functools import lru_cache
from random import Random
import json

def audit(n, edges, fixed_pivot=None):
    full=(1<<n)-1
    # No reuse of shipped gate or determinant routines.
    blocked=[[] for _ in range(n)]
    for e in edges:
        for i in range(n):
            if e>>i&1: blocked[i].append(e)
    def moves(s):
        return [i for i in range(n) if not s>>i&1 and all((s|1<<i)&e!=e for e in blocked[i])]
    @lru_cache(None)
    def sg(s):
        a={sg(s|1<<i) for i in moves(s)}
        g=0
        while g in a:g+=1
        return g
    # Enumerate independent subsets by increasing labels, then terminal list.
    states=[]
    def enumerate_sets(s, minimum):
        states.append(s)
        for i in moves(s):
            if i>=minimum:enumerate_sets(s|1<<i,i+1)
    enumerate_sets(0,0)
    mt=[s for s in states if not moves(s)]
    pivots=range(n) if fixed_pivot is None else [fixed_pivot]
    valid=[]
    claims=0
    for z in pivots:
        parity={(t.bit_count()&1)^((t>>z)&1) for t in mt}
        if len(parity)!=1:continue
        b=next(iter(parity))
        valid.append(z)
        for s in states:
            m=moves(s);p=b^(s.bit_count()&1)
            if s>>z&1 or z not in m:
                expected=p^((s>>z)&1)
                assert sg(s)==expected
            else:
                expected=(p==0 or any(v!=z and z not in moves(s|1<<v) for v in m))
                assert bool(sg(s))==expected
            claims+=1
    return dict(states=len(states),terminals=len(mt),pivots=len(valid),claims=claims,root=sg(0),winning_openings=sum(sg(1<<i)==0 for i in moves(0)),terminal_sizes=sorted({s.bit_count() for s in mt}))

counts=dict(games=0,states=0,terminals=0,pivots=0,claims=0)
def record(a):
    counts['games']+=1
    for k in ('states','terminals','pivots','claims'):counts[k]+=a[k]
for n in range(1,6):
    pairs=[(1<<a)|(1<<b) for a,b in combinations(range(n),2)]
    for mask in range(1<<len(pairs)):
        record(audit(n,[e for i,e in enumerate(pairs) if mask>>i&1]))
r=Random(5050)
for t in range(500):
    n=5+t%5
    es=[sum(1<<a for a in e) for k in (2,3,4) for e in combinations(range(n),k) if r.random()<.055]
    record(audit(n,es))
# Preimage points are two parallel rows and infinity. A circle through 2+2 points
# has equal horizontal center, iff x sums agree. Three same-row points need a line.
n=9; z=2*n
edges=[]
for q in combinations(range(2*n+1),4):
    if z in q:
        v=q[:-1]
        forbidden=all(x<n for x in v) or all(x>=n for x in v)
    else:
        a=[x for x in q if x<n];b=[x-n for x in q if x>=n]
        forbidden=len(a) in (0,4) or len(a)==2 and sum(a)==sum(b)
    if forbidden:edges.append(sum(1<<i for i in q))
g=audit(2*n+1,edges,z)
assert len(edges)==524 and g['states']==13142 and g['root']==1 and g['winning_openings']==19 and g['terminal_sizes']==[5,6]
print(json.dumps(dict(abstract=counts,tangent=dict(quads=len(edges),**g)),sort_keys=True))
