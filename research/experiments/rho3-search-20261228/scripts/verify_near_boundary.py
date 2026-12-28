from itertools import combinations
from functools import lru_cache
from collections import Counter
from verify_robust_search import forbidden
import json,sys

def check(n,S):
    s=set(S); outer=set(range(n*n))-s
    blocks={p: [set(t) for t in combinations(S,3) if forbidden(n,t+(p,))] for p in outer}
    assert all(blocks.values()) and all(not forbidden(n,t) for t in combinations(S,4))
    assert all(not(all(a in t for t in es)) for a in S for es in blocks.values())
    out=[]; grundy=Counter()
    for a,b in combinations(S,2):
        D={a,b}; A=s-D
        P=sorted(p for p,es in blocks.items() if all(D & t for t in es))
        legal=sorted(D|set(P)); L=len(legal)
        # Direct mex recurrence over the small residual candidate set. Legality
        # is re-evaluated via all quadruples, not the facet-boundary theorem.
        @lru_cache(None)
        def safe(extra):
            T=tuple(A|{legal[i] for i in range(L) if extra>>i&1})
            return not any(forbidden(n,x) for x in combinations(T,4))
        @lru_cache(None)
        def g(extra):
            vals={g(extra|1<<i) for i in range(L) if not extra>>i&1 and safe(extra|1<<i)}
            j=0
            while j in vals:j+=1
            return j
        v=g(0); grundy[v]+=1
        if P: out.append({'deletions':[a,b],'outside_legal':P,'grundy':v})
        else: assert v==0
    return {'n':n,'k':len(S),'stones':list(S),'deletion_pairs':len(S)*(len(S)-1)//2,'escape_pairs':len(out),'pairs_with_escapes':out,'grundy_hist':dict(sorted(grundy.items()))}

if __name__=='__main__':
    v=json.load(open(sys.argv[1])); out=[]
    for r in v['runs']:
        if r['log'] in ('n9_search.log','n11_search.log'):
            a=r['best']; out.append(check(a['n'],a['stones']))
    print(json.dumps({'rows':out,'status':'PASS'},indent=2))
