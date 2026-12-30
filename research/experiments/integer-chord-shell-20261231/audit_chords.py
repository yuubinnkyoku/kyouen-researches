from collections import Counter
from math import isqrt
from itertools import product
def factor(n):
    d=2
    while d*d<=n:
        e=0
        while n%d==0: n//=d; e+=1
        if e: yield d,e
        d+=1
    if n>1: yield n,1
def vertices(N):
    return [(x,y) for x in range(-isqrt(N),isqrt(N)+1) if (t:=N-x*x)>=0 and isqrt(t)**2==t for y in sorted({isqrt(t),-isqrt(t)})]
def expected(N):
    fac=dict(factor(N))
    if any(p%4==3 and e%2 for p,e in fac.items()): return Counter()
    exps=[e for p,e in fac.items() if p%4==1]
    classes=Counter(2*__import__('math').prod((e+2-b)//2 for e,b in zip(exps,bits)) for bits in product(range(2),repeat=len(exps)) for u in range(2))
    if isqrt(N)**2==N: return Counter({(s,s*(s-1)//2):c for s,c in classes.items()})
    assert all(c%2==0 for c in classes.values())
    return Counter({(2*s,s*s):c//2 for s,c in classes.items()})
circles=points=pairs=edges=0
for n in range(1,4001):
    v=vertices(n); adj=[set() for _ in v]
    for i,(x,y) in enumerate(v):
        for j in range(i):
            u,w=v[j]; s=(x-u)**2+(y-w)**2
            pairs+=1
            if isqrt(s)**2==s: adj[i].add(j);adj[j].add(i);edges+=1
    seen=set(); sizes=Counter()
    for i in range(len(v)):
        if i in seen: continue
        st=[i]; c={i}; seen.add(i)
        while st:
            for j in adj[st.pop()]:
                if j not in c: c.add(j); seen.add(j);st.append(j)
        k=len(c); e=sum(len(adj[j]) for j in c)//2
        if isqrt(n)**2==n: assert e==k*(k-1)//2
        else:
            # Explicit complete bipartite (not inferred merely by edge count)
            side=adj[i]
            other=c-side
            assert len(side)==len(other)
            assert all(adj[j]==other for j in side) and all(adj[j]==side for j in other)
        sizes[k,e]+=1
    assert sizes==expected(n),(n,sizes,expected(n))
    circles+=bool(v); points+=len(v)
print(f'N=1..4000 nonempty={circles} vertices={points} all_pairs={pairs} integer_chords={edges}; components and size formulas PASS')
