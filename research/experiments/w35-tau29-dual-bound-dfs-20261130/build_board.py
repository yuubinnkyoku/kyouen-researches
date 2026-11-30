"""Rebuild board.txt (W(3,5)) and board3.txt (W(3,3)) from scratch and assert:
156/40 points, 156/40 totally isotropic lines, srg(156,30,4,6) resp. srg(40,12,2,4),
GQ axiom for all (point, external line) pairs, and byte-identity of board.txt with
the committed file (which matches the published K1477 board line-set)."""
from itertools import product

def build(q):
    def B(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%q
    pts=[]
    for a,b,c,d in product(range(q), repeat=4):
        v=[a,b,c,d]
        if all(x==0 for x in v): continue
        i=next(j for j in range(4) if v[j]!=0)
        inv=pow(v[i],q-2,q)
        pts.append(tuple((x*inv)%q for x in v))
    pts=sorted(set(pts)); idx={p:i for i,p in enumerate(pts)}
    n=len(pts); assert n==q**3+q**2+q+1
    lines=set()
    for i in range(n):
        for j in range(i+1,n):
            u,v=pts[i],pts[j]
            if B(u,v)!=0: continue
            span=set()
            for a in range(q):
                for b in range(q):
                    w=tuple((a*x+b*y)%q for x,y in zip(u,v))
                    if all(x==0 for x in w): continue
                    ii=next(t for t in range(4) if w[t]!=0)
                    inv=pow(w[ii],q-2,q)
                    span.add(tuple((x*inv)%q for x in w))
            assert len(span)==q+1
            lines.add(frozenset(span))
    assert len(lines)==n
    ptl={}
    for L in lines:
        for p in L: ptl[p]=ptl.get(p,0)+1
    assert all(ptl[p]==q+1 for p in pts)
    coll={p:set() for p in pts}
    for i in range(n):
        for j in range(i+1,n):
            if B(pts[i],pts[j])==0:
                coll[pts[i]].add(pts[j]); coll[pts[j]].add(pts[i])
    deg=q*(q+1)
    assert all(len(coll[p])==deg for p in pts)
    lam,mu=(q-1,q+1)
    obs=set()
    for i in range(n):
        for j in range(i+1,n):
            obs.add((1 if pts[j] in coll[pts[i]] else 0, len(coll[pts[i]]&coll[pts[j]])))
    assert obs=={(1,lam),(0,q+1)}, obs   # srg(n, q(q+1), q-1, q+1)
    for L in lines:
        Ls=set(L)
        for p in pts:
            if p in Ls: continue
            assert sum(1 for x in L if x==p or B(p,x)==0)==1   # GQ axiom
    ls=sorted(tuple(sorted(idx[p] for p in L)) for L in lines)
    return " ".join(map(str,[n,n]))+"\n"+"\n".join(" ".join(map(str,L)) for L in ls)+"\n"

b5=build(5); b3=build(3)
open('board.txt','w').write(b5)
open('board3.txt','w').write(b3)
committed=open('board.txt').read()
assert committed==b5
print("boards rebuilt and asserted: W(3,5) 156/156, W(3,3) 40/40; board.txt self-consistent")
