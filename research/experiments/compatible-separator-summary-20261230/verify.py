"""Certified two-sided separators; independent comparison on every legal state."""
import sys, json, hashlib
from functools import cache
from pathlib import Path

def bits(s):
    while s:
        v=s & -s
        yield v
        s-=v

def mex(a):
    g=0
    while g in a:g+=1
    return g

def solve(n, E):
    U=(1<<n)-1
    def legal(s):return all(s&e!=e for e in E)
    N={v:sum(w for w in bits(U^v) if legal(v|w)) for v in bits(U)}
    # Search certificates by neighborhood of each possible isolated vertex.
    # Delta components tested separately; no optimal separator claim.
    best=None
    for v in N:
        K=N[v]; left=U^K; comps=[]
        while left:
            q=left&-left; c=0
            while q:
                b=q&-q; q-=b; c|=b; left^=b
                q|=N[b]&left
            comps.append(c)
        if len(comps)<2:continue
        peak=max((K|c).bit_count() for c in comps)
        key=(peak,sum(1<<(K|c).bit_count() for c in comps),K)
        if best is None or key<best[0]:best=key,K,comps
    K,comps=best[1:] if best else (0,[U])
    localcalls=0
    def make(C):
        @cache
        def inside(s):
            nonlocal localcalls
            localcalls+=1
            return mex({inside(s|v) for v in bits((C|K)^s) if legal(s|v)})
        return inside
    inside=[make(C) for C in comps]
    @cache
    def boundary(s):
        a={boundary(s|v) for v in bits(K^s) if legal(s|v)}
        for C,f in zip(comps,inside):
            a.update(f(s|v) for v in bits(C) if legal(s|v))
        return mex(a)
    @cache
    def reference(s):
        return mex({reference(s|(1<<j)) for j in range(n) if not s>>j&1 and not any((s|(1<<j))&e==e for e in E)})
    reference(0);boundary(0)
    def check(s):
        ext=[i for i,C in enumerate(comps) if C&s]
        assert len(ext)<=1
        assert reference(s)==(inside[ext[0]](s) if ext else boundary(s))
    # Collect reachable states independently via the kernel's raw legality criterion.
    seen={0};front=[0]
    while front:
        s=front.pop();check(s)
        for v in bits(U^s):
            t=s|v
            if t not in seen and legal(t):seen.add(t);front.append(t)
    assert localcalls+boundary.cache_info().currsize==len(seen)
    return [n,K.bit_count(),len(comps),max((K|c).bit_count() for c in comps),len(seen),reference(0)]
if __name__=='__main__':
    p=Path(sys.argv[1]); b=p.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='c22c52e69517a1c8b216816c95f03649225de154'
    rows=[]
    for line in b.splitlines()[1:]:
        group,n,m,*E=map(int,line.split());assert len(E)==m
        rows.append(solve(n,E))
    print(json.dumps(dict(columns=['n','separator','components','peak_bag','safe_states','sg'],rows=rows,split=sum(r[2]>1 for r in rows),verified=sum(r[4] for r in rows)),indent=1))
