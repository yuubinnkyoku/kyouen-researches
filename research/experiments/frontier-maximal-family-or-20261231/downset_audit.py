"""Independent exhaustive small downward-closed families, including dead labels."""
import json
from collections import Counter
from frontier import markers
from stream import solve

def ideals(n):
    a=[0,1]
    for k in range(n):
        a=[u|(v<<(1<<k)) for u in a for v in a if not v&~u]
    return a

total=Counter()
for n in range(6):
    V=(1<<n)-1
    for family in ideals(n):
        if not family&1:continue
        F={t for t in range(V+1) if family>>t&1}
        E=[t for t in range(1,V+1) if t not in F and all(t^(1<<i) in F for i in range(n) if t>>i&1)]
        T=[t for t in F if all(t|(1<<i) not in F for i in range(n) if not t>>i&1)]
        U=[]
        for b in (0,1):
            # brute *all* subset markers, not using the maximal-marker formula
            z=[s for s in range(V+1) if all(t.bit_count()%2==b^bool(t&s) for t in T)]
            if z:
                big=0
                for s in z:big|=s
                assert big in z
                U.append(big)
            else:U.append(None)
            total['marker_tests']+=V+1
        d=markers(n,E);s=solve(n,E)
        assert d['targets']==s['targets']==U and d['facets']==s['facets']==len(T)
        total['families']+=1;total['legal_states']+=len(F);total['facets']+=len(T)
print(json.dumps(dict(total),indent=2))
