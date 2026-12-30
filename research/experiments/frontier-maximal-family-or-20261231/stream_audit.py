import json,random,sys
from time import perf_counter
from itertools import combinations
from frontier import markers,order_greedy
from stream import solve
from verify import fixtures,est,blownpath,bs
rng=random.Random(9153);count=0
for n in range(6):
    P=[a|b for a,b in combinations(bs((1<<n)-1),2)]
    for mask in range(1<<len(P)):
        E=[e for i,e in enumerate(P) if mask>>i&1]
        T,c,_=est(n,E);a=solve(n,E);assert (a['targets'],a['facets'])==(T,c);count+=1
for _ in range(1200):
    n=rng.randrange(0,10);E=tuple(e for e in range(1,1<<n) if e.bit_count()<=4 and rng.random()<0.075)
    o=bs((1<<n)-1);rng.shuffle(o);T,c,_=est(n,E);a=solve(n,E,o);assert (a['targets'],a['facets'])==(T,c);count+=1
rows=[r for _,rr in fixtures() for r in rr];ref=[]
for n,E in rows:
    T,c,_=est(n,E);ref.append(T);a=solve(n,E,order_greedy(n,E));assert (a['targets'],a['facets'])==(T,c)
synthetic=[]
for k in (12,24,48,61,100,200):
    n,E,c,Z=blownpath(k);a=solve(n,E);d=markers(n,E);assert a['targets']==d['targets'] and a['facets']==d['facets']==c
    synthetic.append({'sites':k,'labels':n,**a,'stored_dag_states':d['layer_states']})
print(json.dumps({'small':count,'frozen':len(rows),'synthetic':synthetic},indent=2))
times={}
for name in ['raw','dag-natural','stream-natural','dag-greedy','stream-greedy']:
    v=[]
    for _ in range(3):
        t=perf_counter()
        ans=[est(n,E)[0] if name=='raw' else (solve if name.startswith('stream') else markers)(n,E,order_greedy(n,E) if name.endswith('greedy') else None)['targets'] for n,E in rows]
        assert ans==ref
        v.append(perf_counter()-t)
    times[name]=v
print(json.dumps(times,indent=2),file=sys.stderr)
