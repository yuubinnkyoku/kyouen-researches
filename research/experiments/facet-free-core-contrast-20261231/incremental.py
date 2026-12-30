"""One-point antichain update: only shortened edges can dominate unchanged edges."""
from functools import cache
from core import bits,union,project,mex,mini
def step(A,E,v):
    # E is a minimal antichain, rank >=2, and A exactly its support.
    shr=[];keep=[];dead=0
    for e in E:
        if e&v:
            a=e^v
            if a&(a-1)==0:dead|=a
            else:shr.append(a)
        else:keep.append(e)
    if dead:
        shr=[e for e in shr if not e&dead]
        keep=[e for e in keep if not e&dead]
    S=set(shr)
    # Original minimality forbids containment within either list or an unchanged
    # edge inside a shortened one. Only the reverse can arise.
    if len(shr)<=4:
        remain=[e for e in keep if all(e&a!=a for a in shr)]
    else:
        remain=[]
        for e in keep:
            t=(e-1)&e
            while t and t not in S:t=(t-1)&e
            if not t:remain.append(e)
    new=tuple(sorted(shr+remain))
    free=(A^v)&~(dead|union(new))
    return new,free
class Incremental:
    def __init__(self,n,E):
        self.n=n;self.E=tuple(E)
        @cache
        def G(E):
            if not E:return 0
            A=union(E)
            return mex(G(c)^(f.bit_count()%2) for v in bits(A) for c,f in [step(A,E,v)])
        self.G=G
    def at(self,S):
        A=((1<<self.n)-1)^S
        E,f=project(A,[e&~S for e in self.E])
        return self.G(E)^(f.bit_count()%2)
