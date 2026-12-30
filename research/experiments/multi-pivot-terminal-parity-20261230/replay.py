"""Reproduce fixture recognition; raw assurance and setup-inclusive timing."""
import json,statistics,sys
from pathlib import Path
from time import perf_counter
from collections import Counter
from certifier import make,check,bits
from verify import oracle,read,child,pn
def main():
 result={};fixtures={}
 for name in ['fixed27','holdout36','fresh36']:
    roots=list(read(name))
    fixtures[name+'-roots']=roots
    fixtures[name+'-children']=[child(n,E,v) for n,E in roots for v in bits((1<<n)-1)]
 for name,rows in fixtures.items():
    stats=Counter();stats['cases']=len(rows)
    for n,E in rows:
        g,T,_=oracle(n,E)
        for mode in ['single','clique','direct']:
            cert=make(n,E,mode)
            if cert is None:continue
            Z,b=cert['z'],cert['b'];assert all((t.bit_count()%2)^bool(t&Z)==b for t in T)
            assert check(n,E,cert)==bool(g)
            stats[mode]+=1;stats[mode+'-multi']+=Z.bit_count()>1;stats[mode+'-direct']+=cert['form']=='direct'
            mutated=dict(cert,b=1^b)
            try:check(n,E,mutated)
            except ValueError:stats['rejected-mutations']+=1
            else:raise AssertionError('mutation accepted')
    result[name]=dict(stats)
 groups=[1,2,12,48];E=tuple(a|b for i,A in enumerate(groups) for B in groups[i+1:] for a in bits(A) for b in bits(B))
 g,T,_=oracle(6,E);cert=make(6,E);assert check(6,E,cert)==bool(g)
 result['witness']={'sg':g,'terminals':T,'edges':E,'certificate':cert}
 print(json.dumps(result,indent=2))
 # Each mode receives all cases with no oracle/precomputation reused.
 allrows=[r for rows in fixtures.values() for r in rows]
 def decision(n,E,mode):
    if mode=='raw':return pn(n,E)
    c=make(n,E,mode)
    return pn(n,E) if c is None else check(n,E,c)
 expected=[decision(n,E,'raw') for n,E in allrows];timings={}
 for mode in ['raw','single','clique','direct']:
    seconds=[]
    for _ in range(3):
        start=perf_counter()
        assert [decision(n,E,mode) for n,E in allrows]==expected
        seconds.append(perf_counter()-start)
    timings[mode]={'seconds':seconds,'median':statistics.median(seconds)}
 print(json.dumps({'timing':timings},indent=2),file=sys.stderr)
if __name__=='__main__':main()
