# Verbatim copy of research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/lemma_bounds.py
# (published kit, commit 4ac73cc0) - K1410 lemmas A/B2/C implemented from scratch there.
# Reused here because the lemmas are field-free (see PROOF.md): the bounds they
# give depend only on q, not on the field GF(p^e) structure.
#!/usr/bin/env python3
"""Lemma-based exclusions for complete k-caps in AG(2,q) (K1410 Lemmas A, B2, C),
implemented from scratch (independent of the published kit). For each k:
which lemma first excludes it, or ADM (admissible by all three)."""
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
def verdicts(q,kmax):
    out={}
    for k in range(2,kmax+1):
        M=comb(k,2); h=k//2
        row=dict(k=k,M=M)
        if M*(q-2) < q*q-k:
            row['excluded_by']='A'; row['A_lhs']=M*(q-2); row['A_rhs']=q*q-k
        elif M > (q+1)*h:
            row['excluded_by']='B2'
        else:
            P2min=comb(M,2)-k*comb(k-1,2)-maxsum(q,k,M)
            slack=M*(q-2)-(q*q-k)
            row['C_slack']=slack; row['C_P2min']=P2min
            row['excluded_by']='C' if slack*h < 2*P2min else None
        out[k]=row
    return out
if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37]
    res={}
    for q in qs:
        v=verdicts(q,q+2)
        first=None
        for k in sorted(v):
            if v[k]['excluded_by'] is None: first=k; break
        res[q]={'first_admissible_k':first,'rows':{str(k):v[k] for k in sorted(v)}}
    print(json.dumps(res,indent=1))
