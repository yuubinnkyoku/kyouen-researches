import hashlib,json,random,time
from collections import Counter
from pathlib import Path
from itertools import combinations
from statistics import median
from cotree import bits,parse,solve,node,leaf
HERE=Path(__file__).parent
def minedges(E):
    out=[]
    for e in sorted(set(E),key=int.bit_count):
        if all(e&f!=f for f in out):out.append(e)
    return tuple(out)
def raw(V,E):
    T=[]
    def visit(S,avail):
        moves=sum(v for v in bits(V^S) if all((S|v)&e!=e for e in E))
        if not moves: T.append(S)
        else:
            for v in bits(moves&avail):
                visit(S|v,avail&(-2*v))
    visit(0,V);return T
def target(V,F,b):
    forbidden=0
    for s in F:
        if s.bit_count()%2==b:forbidden|=s
    Z=V&~forbidden
    return Z if all(s&Z for s in F if s.bit_count()%2!=b) else None
def child(V,E,v):
    dead=v
    for e in E:
        if e&v and e.bit_count()==2:dead|=e
    live=V&~dead
    return live,minedges(e&~v for e in E if not (e&~(live|v)))
def read(name):
    rows=(HERE/(name+'.txt')).read_text().splitlines();assert int(rows[0])==len(rows)-1
    for line in rows[1:]:
        _,n,q,*ee=map(int,line.split());assert q==len(ee)
        yield (1<<n)-1,minedges(ee)
def solveall(V,E,k):
    t=parse(V,E,k)
    return None if t is None else tuple(solve(t,V,b) for b in [0,1])
def main():
    rng=random.Random(113813)
    counters=Counter()
    for n in range(0,6):
        P=[a|b for a,b in combinations(bits((1<<n)-1),2)]
        for code in range(1<<len(P)):
            V=(1<<n)-1;E=tuple(e for i,e in enumerate(P) if code>>i&1)
            F=raw(V,E)
            for k in (1,3,5):
                ss=solveall(V,E,k)
                if ss is not None:
                    assert tuple(target(V,F,b) for b in (0,1))==ss
                    counters[f'complete_k{k}']+=1
            counters['graphs']+=1
    for _ in range(1000):
        n=rng.randrange(2,10);V=(1<<n)-1; E=minedges(sum(c) for k in (2,3,4) for c in combinations(bits(V),k) if rng.random()<(0.20 if k==2 else 0.10));F=raw(V,E)
        ss=solveall(V,E,n)
        assert ss==tuple(target(V,F,b) for b in (0,1))
        counters['mixed_games']+=1
    sets={}
    for name in ('fixed27','holdout36','fresh36'):
        roots=list(read(name))
        for label,rows in [('root',roots),('child',[child(V,E,v) for V,E in roots for v in bits(V)])]:
            counts=Counter();start=time.perf_counter()
            for V,E in rows:
                F=raw(V,E); want=tuple(target(V,F,b) for b in (0,1))
                counts['n']+=1;counts['facets']+=len(F)
                counts['oracle_yes']+=int(any(x is not None for x in want))
                for k in (1,3,4,6,8,10):
                    ss=solveall(V,E,k)
                    if ss is None:continue
                    assert ss==want; counts[f'decided_k{k}']+=1
                    if any(x is not None for x in ss):counts[f'yes_k{k}']+=1
            sets[name+'_'+label]=dict(counts)
    def ex(m):
        # Join of four edgeless blocks of sizes 1,1,2,2, then disjoint K2 blocks.
        groups=[1,2,12,48];t=leaf((groups[0],))
        for s in groups[1:]:t=node('J',t,leaf((s,)))
        for i in range(m):
            off=6+2*i;t=node('P',t,node('J',leaf((1<<off,)),leaf((2<<off,))))
        V=(1<<(6+2*m))-1;z=tuple(solve(t,V,b) for b in (0,1));assert z==(3,60) if m%2==0 else z==(60,3)
        return dict(n=6+2*m,m=m,terminals=4*2**m,tree_nodes=7+4*m,candidates=z)
    zz=[ex(m) for m in (0,1,10,40,101)]
    out={'audit':dict(counters),'fixtures':sets,'synthetic':zz,'fixtures_sha256':{n:hashlib.sha256((HERE/(n+'.txt')).read_bytes()).hexdigest() for n in ['fixed27','holdout36','fresh36']}}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
