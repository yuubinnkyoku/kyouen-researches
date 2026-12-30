"""Finite P/N gate comparison on the same already-published small residual fixtures."""
from functools import cache
from time import perf_counter
import json
from verify import fixtures,bs
from frontier import markers
from stream import solve
def raw(n,E):
    allm=(1<<n)-1;inc={v:tuple(e^v for e in E if e&v) for v in bs(allm)}
    @cache
    def win(S):
        for v in bs(allm^S):
            if not any(S&e==e for e in inc[v]) and not win(S|v):return True
        return False
    return win(0)
def certified(n,E,z,b):
    if not z:return bool(b)
    if not b:return True
    pair=set(e for e in E if e.bit_count()==2)
    return any(all(v|w in pair for w in bs(z)) for v in bs(((1<<n)-1)^z))
def gate(n,E,method):
    a=method(n,E)
    for b,z in enumerate(a['targets']):
        if z is not None:return certified(n,E,z,b)
    return raw(n,E)
rows=[r for _,rr in fixtures() for r in rr]
ref=[raw(n,E) for n,E in rows]
methods={'raw':raw,'dag':lambda n,e:gate(n,e,markers),'stream':lambda n,e:gate(n,e,solve)}
clock={k:[] for k in methods}
for i in range(3):
    for name in list(methods)[i:]+list(methods)[:i]:
        t=perf_counter()
        assert [methods[name](n,E) for n,E in rows]==ref
        clock[name].append(perf_counter()-t)
print(json.dumps({'fixtures':len(rows),'timing':clock},indent=2))
