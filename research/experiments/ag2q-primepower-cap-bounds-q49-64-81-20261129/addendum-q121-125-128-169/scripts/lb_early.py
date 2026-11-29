# early-stopping variant of the published field-free lemma table:
# stops at first admissible k (verdict logic verbatim from lemma_bounds_fieldfree.py)
import json, functools, sys
from math import comb
def maxsum(q,k,M):
    h=k//2; C=q+1
    @functools.lru_cache(None)
    def f(rem,cls):
        if rem==0: return 0
        if cls==0: return -10**18
        return max(comb(s,2)+f(rem-s,cls-1) for s in range(min(h,rem)+1))
    return f(M,C)
def verdict(q,k):
    M=comb(k,2); h=k//2
    if M*(q-2) < q*q-k: return ('A', M*(q-2), q*q-k)
    if M > (q+1)*h: return ('B2', None, None)
    P2min=comb(M,2)-k*comb(k-1,2)-maxsum(q,k,M)
    slack=M*(q-2)-(q*q-k)
    return ('C' if slack*h < 2*P2min else None, slack, P2min)
res={}
for q in [int(x) for x in sys.argv[1].split(',')]:
    first=None; rows={}
    for k in range(2, 200):
        v=verdict(q,k); rows[k]={'excluded_by':v[0],'slack':v[1],'P2min':v[2]}
        if v[0] is None: first=k; break
    res[q]={'first_admissible_k':first,'rows':{str(k):rows[k] for k in rows}}
print(json.dumps(res,indent=1))
