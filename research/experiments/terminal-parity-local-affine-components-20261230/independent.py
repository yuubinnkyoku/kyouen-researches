"""Parent check: local affine hull equality, and terminal validity from separate subset enumeration."""
import random, json
from collections import Counter
import verify as V
from itertools import combinations
rng=random.Random(5151)
stats=Counter()
def rank(rows):
    basis={}
    for x in rows:
        while x:
            key=x.bit_length()
            if key in basis:x^=basis[key]
            else:basis[key]=x;break
    return len(basis)
for t in range(600):
    n=3+t%7; full=(1<<n)-1
    e=V.minimal(x for x in range(1,1<<n) if 2<=x.bit_count()<=4 and rng.random()<.035)
    inc={x:[a for a in e if a&x] for x in V.bits(full)}
    stars=set()
    for x in inc:
        u=x
        for a in inc[x]:u|=a
        stars.add(u)
    patches=stars|{a|b for a,b in combinations(stars,2) if a&b}
    legal=lambda s:all(s&a!=a for a in e)
    facets=[s for s in range(1<<n) if legal(s) and not any(legal(s|v) for v in V.bits(full^s))]
    stats['games']+=1;stats['facets']+=len(facets)
    for u in patches:
        a=[(x<<1)|b for x,b in V.patchrows(u,inc,e,Counter())]
        b=[(x<<1)|b for x,b in V.fastpatchrows(u,inc,e,Counter())]
        assert rank(a)==rank(b)==rank(a+b)
        for r in a+b:
            if r:
                assert all(((s&(r>>1)).bit_count()&1)==(r&1) for s in facets)
                stats['equation_facet_checks']+=len(facets)
        stats['patches']+=1
print(json.dumps(stats,sort_keys=True))
