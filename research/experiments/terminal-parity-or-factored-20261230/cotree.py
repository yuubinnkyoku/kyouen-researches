"""Restricted join/product terminal-family DP (Python bitmasks are for small fixtures)."""
from itertools import combinations
from functools import lru_cache
from collections import namedtuple
Node=namedtuple('Node','op kids facets par')
def bits(S):
    while S:
        v=S&-S; yield v; S-=v
def parlist(mask): return [p for p in (0,1) if mask>>p&1]
def conv(p,q):return sum(1<<r for r in {i^j for i in parlist(p) for j in parlist(q)})
def par(T):return T.bit_count()%2
def leaf(F):
    return Node('L',(),F,sum(1<<r for r in {par(T) for T in F}))
def node(t,a,b):
    return Node(t,(a,b),(),a.par|b.par if t=='J' else conv(a.par,b.par))
def solve(tree,V,b):
    # allowed parity top-down: exclude vertices reachable in parity-b terminals
    excluded=0
    def mark(t,A):
        nonlocal excluded
        A &= t.par
        if A==0:return
        if t.op=='L':
            for T in t.facets:
                if (A>>par(T))&1: excluded |= T
        else:
            l,r=t.kids
            mark(l,A if t.op=='J' else conv(A,r.par))
            mark(r,A if t.op=='J' else conv(A,l.par))
    mark(tree,1<<b)
    Z=V & ~excluded
    def avoid(t):
        if t.op=='L':return sum(1<<a for a in {par(T) for T in t.facets if not(T&Z)})
        l,r=map(avoid,t.kids)
        return l|r if t.op=='J' else conv(l,r)
    return Z if not(avoid(tree)>>(1-b)&1) else None
def facets(V,E):
    # Only called on bounded prime leaves by parser.
    out=[]
    s=V
    while True:
        if all(s&e!=e for e in E) and all(any((s|v)&e==e for e in E) for v in bits(V^s)):out.append(s)
        if not s:break
        s=(s-1)&V
    return tuple(out)
def parse(V,E,k):
    # Reduced, singleton-free clutters; no empty forbidden edge.
    if V.bit_count()<=1: return leaf((V,))
    vs=list(bits(V)); adj={v:0 for v in vs}; notpair={v:V^v for v in vs}
    for e in E:
        for v in bits(e):
            adj[v]|=e^v
            if e.bit_count()==2:notpair[v]&=~(e^v)
    for t,A in [('P',adj),('J',notpair)]:
        rem=V;parts=[]
        while rem:
            seed=rem&-rem;c=seed;stack=[seed]
            while stack:
                v=stack.pop(); new=A[v]&~c;c|=new;stack.extend(bits(new))
            rem&=~c;parts.append(c)
        if len(parts)==1:continue
        sub=[parse(c,tuple(e for e in E if e&c==e),k) for c in parts]
        if any(n is None for n in sub):return None
        while len(sub)>1:
            b=sub.pop();a=sub.pop();sub.append(node(t,a,b))
        return sub[0]
    return leaf(facets(V,E)) if len(vs)<=k else None
