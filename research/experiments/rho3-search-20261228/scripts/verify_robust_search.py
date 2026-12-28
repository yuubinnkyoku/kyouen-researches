#!/usr/bin/env python3
"""Independent verification of search records, using translated 4x4 determinant
and exact minimum hitting-set recurrence. No curve coefficients/shared code."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from functools import lru_cache
import json,re,sys

def forbidden(n, points):
    coords=[(i%n,i//n) for i in points]
    xa,ya=coords[0]
    (a,b,c),(d,e,f),(g,h,i)=[(x-xa,y-ya,(x-xa)**2+(y-ya)**2) for x,y in coords[1:]]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)==0

@lru_cache(None)
def tau(edges):
    if not edges: return 0
    p=edges[0]
    return 1+min(tau(tuple(t for t in edges if not t & (1<<x))) for x in range(p.bit_length()) if p>>x&1)

def verify(n,S):
    S=tuple(S)
    assert len(S)==len(set(S)) and all(0<=a<n*n for a in S)
    assert not any(forbidden(n,P) for P in combinations(S,4))
    b=Counter(); t=Counter(); low=[]
    for p in range(n*n):
        if p in S: continue
        edges=tuple(sum(1<<x for x in T) for T in combinations(range(len(S)),3) if forbidden(n,tuple(S[x] for x in T)+(p,)))
        assert edges, (n,S,p,'not maximal')
        a=tau(edges)
        b[len(edges)]+=1; t[a]+=1
        if a<=2: low.append(p)
    return {'n':n,'k':len(S),'stones':S,'b_hist':dict(sorted(b.items())),'tau_hist':dict(sorted(t.items())),'rho':min(t),'tau_le2_points':low}

def main(dirname):
    rows=[]; checked=0
    for file in sorted(Path(dirname).glob('n*.log')):
        if 'stderr' in file.name: continue
        records=[]
        for line in file.read_text().splitlines():
            m=re.fullmatch(r'best n=(\d+) i=(\d+) k=(\d+) t1=(\d+) t2=(\d+) b1=(\d+) b2=(\d+) coords=([\d,]+)',line)
            assert m,(file,line)
            n,i,k,t1,t2,b1,b2=map(int,m.groups()[:7]); S=list(map(int,m[8].strip(',').split(',')))
            v=verify(n,S)
            assert v['k']==k and v['tau_hist'].get(1,0)==t1 and v['tau_hist'].get(2,0)==t2 and v['b_hist'].get(1,0)==b1 and v['b_hist'].get(2,0)==b2,(line,v)
            v['iteration']=i; records.append(v); checked+=1; tau.cache_clear()
        rows.append({'log':file.name,'record_count':len(records),'best':records[-1]})
    print(json.dumps({'records_checked':checked,'runs':rows,'status':'PASS'},indent=2))
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else '.')
