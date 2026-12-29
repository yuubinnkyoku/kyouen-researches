from itertools import combinations,combinations_with_replacement
from functools import lru_cache
import json
def mex(s):
    v=0
    while v in s:v+=1
    return v
def formula(x):
    a,b,c=sorted(x);return 2*((b-a)%2)+(c-b)%2
@lru_cache(None)
def pile(x):
    return mex({pile(tuple(sorted(v-(i in s) for i,v in enumerate(x))))
                for k in (1,2) for s in combinations(range(len(x)),k) if all(x[i]>0 for i in s)})
triples=0
for x in combinations_with_replacement(range(61),3):
    assert pile(x)==formula(x),(x,pile(x),formula(x));triples+=1
graphs=states=0
for x in combinations_with_replacement(range(4),3):
    labels=[j for j,n in enumerate(x) for _ in range(n)]
    n=len(labels)
    edges=[(1<<u)|(1<<v) for u,v in combinations(range(n),2) if labels[u]!=labels[v]]
    edges += [(1<<u)|(1<<(u+n)) for u in range(n)]
    @lru_cache(None)
    def sg(mask):return mex({sg(mask^e) for e in edges if mask&e==e})
    assert sg((1<<(2*n))-1)==formula(x)
    graphs+=1;states+=sg.cache_info().currsize
print(json.dumps(dict(sorted_triples=triples,coordinate_max=60,corona_graphs=graphs,corona_states=states,status="PASS"),indent=2))
