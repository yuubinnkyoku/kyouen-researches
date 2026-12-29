from fractions import Fraction as F
from itertools import combinations,product,permutations
from random import Random
import json
def echelon(rows,N):
    a=[list(map(F,x)) for x in rows];ids=list(range(len(a)));rs=[];cs=[];r=0
    for j in range(N):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r];ids[r],ids[i]=ids[i],ids[r];rs.append(ids[r]);cs.append(j)
        v=a[r][j];a[r]=[x/v for x in a[r]]
        for i in range(r+1,len(a)):
            v=a[i][j]
            if v:a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
    return rs,cs
def det(M):
    a=[list(map(F,x)) for x in M];z=F(1);n=len(a)
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:return 0
        if i!=j:a[j],a[i]=a[i],a[j];z=-z
        v=a[j][j];z*=v;a[j]=[x/v for x in a[j]]
        for i in range(j+1,n):
            v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[j])]
    assert z.denominator==1
    return int(z)
def criterion(N,H,quads):
    def row(q):return tuple(int(i in q) for i in range(N))
    A=[row(q) for q in H];rs,cs=echelon(A,N);r=len(rs)
    D=abs(det([[A[i][j] for j in cs] for i in rs]));assert D>=1
    forms=[row(q) for q in quads if q not in H]
    forms += [tuple(int(k==i)-int(k==j) for k in range(N)) for i,j in combinations(range(N),2)]
    forms += [row((i,)) for i in range(N)]
    force=[f for f in forms if len(echelon(A+[f],N)[0])==r]
    if not force:return True,D
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def components(m):
        # Independent enumeration of modular nullspace and bitmask of separated rows.
        return {sum(1<<i for i,f in enumerate(force) if dot(f,u)%m)
                for u in product(range(m),repeat=N) if not any(dot(a,u)%m for a in A)}
    X=components(D);Y=components(2)
    full=(1<<len(force))-1
    return any(x|y==full for x in X for y in Y),D
def masks_integer(N,quads):
    # All sorted distinct nonzero integer labels in [-6,6], then expand all relabelings.
    labels=[n for n in range(-6,7) if n]
    patterns={sum(1<<i for i,q in enumerate(quads) if sum(L[j] for j in q)==0) for L in combinations(labels,N)}
    idx={q:i for i,q in enumerate(quads)}
    return {sum(1<<idx[tuple(sorted(p[j] for j in q))] for i,q in enumerate(quads) if m>>i&1)
            for m in patterns for p in permutations(range(N))}
def main():
    rng=Random(9048);stats=[]
    for N in (4,5,6):
        quads=list(combinations(range(N),4));observed=masks_integer(N,quads)
        allm=range(1<<len(quads))
        if N==6:
            good=[]
            for m in allm:
                E=[q for i,q in enumerate(quads) if m>>i&1]
                if all(len(set(q)&set(t))<=2 for q,t in combinations(E,2)):good.append(m)
            bad=rng.sample([m for m in allm if m not in set(good)],40)
            masks=good+bad
            assert set(good)==observed
        else:masks=list(allm)
        ds=[]
        for m in masks:
            H={q for i,q in enumerate(quads) if m>>i&1}
            got,D=criterion(N,H,quads);assert got==(m in observed),(N,m,D)
            ds.append(D)
        stats.append(dict(N=N,cases=len(masks),realizable=sum(m in observed for m in masks),max_minor=max(ds)))
    torsion_cases=[]
    examples=[
      (3,[(-2,0),(-2,1),(-2,2),(-1,0),(1,1),(2,0),(2,1),(2,2)]),
      (4,[(1,2),(1,0),(1,1),(1,3),(-2,2),(-2,3),(0,1),(2,2),(0,3)]),
      (5,[(2,3),(0,2),(-1,2),(0,4),(-1,0),(0,3),(-1,1),(-1,4),(2,2)])]
    for m,L in examples:
        N=len(L);qs=list(combinations(range(N),4))
        H={q for q in qs if sum(L[i][0] for i in q)==0 and sum(L[i][1] for i in q)%m==0}
        def row(q):return tuple(int(i in q) for i in range(N))
        A=[row(q) for q in sorted(H)];rs,cs=echelon(A,N);r=len(rs)
        D=abs(det([[A[i][j] for j in cs] for i in rs]));assert D%m==0
        forms=[row(q) for q in qs if q not in H]
        forms += [tuple(int(k==i)-int(k==j) for k in range(N)) for i,j in combinations(range(N),2)]
        forms += [row((i,)) for i in range(N)]
        forced=[f for f in forms if len(echelon(A+[f],N)[0])==r]
        u=[z*(D//m) for n,z in L]
        dot=lambda a,b:sum(x*y for x,y in zip(a,b))
        assert all(dot(a,u)%D==0 for a in A)
        assert all(dot(f,u)%D!=0 for f in forced)
        torsion_cases.append(dict(modulus=m,N=N,minor=D,forced_rows=len(forced)))
    pairs=[[(i,0),(-i,(i-1)//3)] for i in range(1,16)];L=sum(pairs,[])
    def z(Q):
        t=0
        for _,v in Q:t^=v
        return sum(n for n,_ in Q)==0 and t==0
    for i,j in combinations(range(15),2):assert z(pairs[i]+pairs[j])==(i//3==j//3)
    edges=sum(z(Q) for Q in combinations(L,4))
    print(json.dumps(dict(status="PASS",criterion_cases=sum(x["cases"] for x in stats),cases=stats,
        torsion_witness_congruences=torsion_cases,abstract_witness_vertices=30,abstract_witness_edges=edges,pair_unions=105,forced_2torsion_elements=5),indent=2))
if __name__=="__main__":main()
