"""Independent maximal-terminal oracle and bounded tests; no external tools."""
import random,json,sys,statistics
from itertools import combinations
from collections import Counter
from pathlib import Path
from time import perf_counter
from frontier import markers,order_greedy,Budget
HERE=Path(__file__).resolve().parent
def bs(m):return [1<<i for i in range(m.bit_length()) if m>>i&1]
def est(n,E):
    F={0}
    for v in range(n):
        x=1<<v;F.update(s|x for s in list(F) if not any((s|x)&e==e for e in E))
    T=[s for s in F if all(s|(1<<i) not in F for i in range(n) if not s>>i&1)]
    out=[]
    for b in (0,1):
        z=(1<<n)-1
        for t in T:
            if t.bit_count()%2==b:z&=~t
        out.append(z if all(t&z for t in T if t.bit_count()%2!=b) else None)
    return out,len(T),len(F)
def child(n,E,v):
    D={e^v for e in E if e&v};dead=v
    for e in D:
        if e.bit_count()==1:dead|=e
    active=bs(((1<<n)-1)^dead)
    def remap(e):return sum(1<<j for j,w in enumerate(active) if e&w)
    out={remap(e^v if e&v else e) for e in E if not e&(dead^v)}
    return len(active),tuple(sorted(e for e in out if not any(f!=e and f&e==f for f in out)))
def fixtures():
    f=HERE.parent/'terminal-parity-local-affine-components-20261230'
    for name in ['fixed27','holdout36','fresh36']:
        roots=[]
        for row in (f/(name+'.txt')).read_text().splitlines()[1:]:
            _,n,k,*E=map(int,row.split());assert k==len(E);roots.append((n,tuple(E)))
        yield name+'-roots',roots
        yield name+'-children',[child(n,E,v) for n,E in roots for v in bs((1<<n)-1)]
def blownpath(k):
    groups=[];n=0
    for i in range(k):
        size=1 if i in (k//2-1,k//2) else 2
        groups.append(((1<<size)-1)<<n);n+=size
    E=tuple(a|b for A,B in zip(groups,groups[1:]) for a in bs(A) for b in bs(B))
    # Independent count of maximal independent sets of ordinary path:
    # binary strings with no 11, no 000, and no initial/final 00.
    dp={'':1}
    for i in range(k):
        d=Counter()
        for s,c in dp.items():
            for x in '01':
                if s.endswith('1') and x=='1' or s.endswith('00') and x=='0' or i==1 and s=='0' and x=='0':continue
                d[(s+x)[-2:]]+=c
        dp=d
    expected=sum(c for s,c in dp.items() if not s.endswith('00')) if k>1 else 1
    return n,E,expected,groups[k//2-1]|groups[k//2]
def main():
    rng=random.Random(20261231);counts=Counter();maxw=0
    for n in range(6):
        P=[a|b for a,b in combinations(bs((1<<n)-1),2)]
        for m in range(1<<len(P)):
            E=tuple(e for i,e in enumerate(P) if m>>i&1)
            T,c,_=est(n,E)
            for o in [None,order_greedy(n,E),list(reversed(bs((1<<n)-1)))]:
                a=markers(n,E,o);assert (a['targets'],a['facets'])==(T,c)
                counts['graph_orders']+=1
            counts['graphs']+=1
    for _ in range(1200):
        n=rng.randrange(0,10);E=tuple(e for e in range(1,1<<n) if e.bit_count()<=4 and rng.random()<0.075)
        T,c,_=est(n,E);o=bs((1<<n)-1);rng.shuffle(o)
        a=markers(n,E,o);assert (a['targets'],a['facets'])==(T,c)
        counts['mixed']+=1
    data={'small':dict(counts),'fixtures':{},'synthetic':[]}
    for name,rows in fixtures():
        s=Counter();peak=[];w=[]
        for n,E in rows:
            T,c,faces=est(n,E);a=markers(n,E,order_greedy(n,E));assert (a['targets'],a['facets'])==(T,c),(name,n,E,T,a)
            s['cases']+=1;s['recognized']+=any(x is not None for x in T);s['facets']+=c;s['legal_faces']+=faces
            s['dag_states']+=a['layer_states'];s['arcs']+=a['arcs'];peak.append(a['peak_states']);w.append(a['width'])
            s['dag_smaller_than_faces']+=a['layer_states']<faces
        s['max_peak']=max(peak);s['max_width']=max(w);data['fixtures'][name]=dict(s)
    for k in [12,24,48,61]:
        n,E,c,Z=blownpath(k);a=markers(n,E);assert a['facets']==c and a['targets'][0] is not None and a['targets'][0]&Z==Z,(k,a,Z,c)
        if k==12:
            T,count,faces=est(n,E);assert T==a['targets'] and count==c
        data['synthetic'].append({'sites':k,'labels':n,**a})
    print(json.dumps(data,indent=2))
    # Setup-inclusive direct terminal oracle vs greedy frontier, identical inputs.
    rows=[r for _,rr in fixtures() for r in rr];times={}
    for name in ['raw','frontier']:
        v=[]
        for _ in range(3):
            t=perf_counter()
            answer=[est(n,E)[0] if name=='raw' else markers(n,E,order_greedy(n,E))['targets'] for n,E in rows]
            v.append(perf_counter()-t)
            if name=='raw':ref=answer
            else:assert ref==answer
        times[name]=v
    print(json.dumps({'timing':times},indent=2),file=sys.stderr)
if __name__=='__main__':main()
