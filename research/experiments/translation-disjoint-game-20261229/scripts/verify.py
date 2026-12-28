"""Deterministic integer translation constructor and all-state direct mex audit."""
from itertools import combinations, product, permutations
from functools import cache
from math import comb
import json,random
PERM=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))) for p in permutations(range(4))]
def det(q):
    a=[(1,x,y,x*x+y*y) for x,y in q]
    return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in PERM)
def translate(B,v):
    u,w=v
    return [(x+u,y+w) for x,y in B]
def forbidden(P):
    return [sum(1<<i for i in q) for q in combinations(range(len(P)),4) if not det([P[i] for i in q])]
def construct(blocks):
    A=[]; rec=[]
    for B in blocks:
        assert len(set(B))==len(B)
        a,b=len(A),len(B)
        if not a or not b:
            A+=B;rec.append(dict(shift=[0,0],bound=0,tried=1));continue
        mixed=[q for q in combinations(range(a+b),4) if min(q)<a<=max(q)]
        M=comb(a+b,4)-comb(a,4)-comb(b,4)+a*b
        assert M==len(mixed)+a*b
        tested=0
        for v in product(range(2*M+1),repeat=2):
            tested+=1
            C=translate(B,v); U=A+C
            if len(set(U))!=len(U):continue
            if all(det([U[i] for i in q]) for q in mixed):
                rec.append(dict(shift=v,bound=2*M,tried=tested));A=U;break
        else:raise AssertionError("bound failed")
    return A,rec

def values(P):
    fs=forbidden(P)
    g={}
    for m in reversed(range(1<<len(P))):
        if any(m&e==e for e in fs):continue
        child={g[m|(1<<i)] for i in range(len(P)) if not m>>i&1 and m|(1<<i) in g}
        x=0
        while x in child:x+=1
        g[m]=x
    return g

def audit(blocks):
    P,rec=construct(blocks); g=values(P)
    e=[]; offset=0
    gs=[]
    for block in blocks:
        e += [m<<offset for m in forbidden(block)]
        gs.append(values(block));offset+=len(block)
    assert sorted(forbidden(P))==sorted(e)
    for state,gr in g.items():
        v=0;off=0
        for B,gi in zip(blocks,gs):
            v^=gi[(state>>off)&((1<<len(B))-1)];off+=len(B)
        assert v==gr
    from functools import reduce
    assert len(g)==reduce(lambda x,y:x*len(y),gs,1)
    return dict(sizes=[len(b) for b in blocks],inputs=blocks,placements=rec,
        safe_states=len(g),nimbers=[x[0] for x in gs],root=g[0],expected_forbidden=len(e))

def degree_check():
    rng=random.Random(101); nchecks=0
    for a in (1,2,3):
        for _ in range(50):
            # Four distinct initial points, including parallel and collinear samples below.
            P=rng.sample(list(product(range(-2,3),repeat=2)),4)
            A,B=P[:a],P[a:]
            f=lambda x,y:det(A+translate(B,(x,y)))
            # Interpolation on six points; test all 49 values.
            c=f(0,0); dx=f(1,0)-c; dy=f(0,1)-c
            dxx=f(2,0)-2*f(1,0)+c; dyy=f(0,2)-2*f(0,1)+c
            dxy=f(1,1)-f(1,0)-f(0,1)+c
            assert any((c,dx,dy,dxx,dyy,dxy))
            for x,y in product(range(-3,4),repeat=2):
                assert f(x,y)==c+dx*x+dy*y+dxx*x*(x-1)//2+dyy*y*(y-1)//2+dxy*x*y
                nchecks+=1
    return nchecks

if __name__=="__main__":
    sq=[(0,0),(0,2),(2,0),(2,2)]
    line=[(i,0) for i in range(4)]
    pairs=[[(0,0),(2,0)],[(0,0),(3,0)],[(0,0),(0,2)]]
    rng=random.Random(13); B=list(product(range(4),repeat=2))
    samples=[[sq,sq,line],[line,line],[sq,[(0,0)]],pairs,[[],sq,[]],
      [[(0,0),(1,0),(2,0)],[(0,0),(0,1),(0,2)]],
      [[(0,0),(1,0)],[(0,0),(2,0)]]]
    samples += [[[(1,3),(0,2),(1,1),(3,2),(2,3),(2,2)],sq],
      [[(1,3),(0,2),(1,1),(3,2),(2,3),(2,2)],[(0,2),(3,0),(1,3),(1,2),(2,2),(1,1),(2,1)]]]
    samples += [[rng.sample(B,rng.randint(2,5)) for _ in range(2)] for i in range(12)]
    print(json.dumps(dict(degree_interpolation_checks=degree_check(),cases=[audit(b) for b in samples]),indent=2))
