import itertools as it, math, json
from fractions import Fraction as F
from functools import lru_cache
def det(P):
    (x0,y0),*rest=P
    (a,b,c),(d,e,f),(g,h,i)=[(x-x0,y-y0,x*x+y*y-x0*x0-y0*y0) for x,y in rest]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def inv(A):
    n=len(A);M=[[F(x) for x in r]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if M[k][j])
        M[k],M[j]=M[j],M[k]
        v=M[j][j];M[j]=[x/v for x in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[x-v*y for x,y in zip(M[i],M[j])]
    return [r[n:] for r in M]
def matcols(P,ids):
    return [list(r) for r in zip(*[(1,P[i][0],P[i][1],P[i][0]**2+P[i][1]**2) for i in ids])]
def check(P,labels):
    V=range(8);E={q for q in it.combinations(V,4) if det([P[i] for i in q])==0}
    assert E==labels and len(E)==12
    assert all(not all(q in E for q in it.combinations(r,4)) for r in it.combinations(V,5))
    ordinary=set(it.combinations(V,3))-{q for e in E for q in it.combinations(e,3)}
    A=tuple(sorted({0}|{i for q in ordinary if 0 in q for i in q}))
    B=tuple(i for i in V if i not in A)
    assert len(A)==4 and ordinary==set(it.combinations(A,3))|set(it.combinations(B,3))
    X=inv(matcols(P,A));Y=matcols(P,B)
    M=[[sum(X[i][k]*Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    assert all(x for r in M for x in r)
    H=[[M[i][j]*M[0][0]/(M[i][0]*M[0][j]) for j in range(4)] for i in range(4)]
    assert all(x in (-1,1) for r in H for x in r)
    assert all(sum(x*y for x,y in zip(H[i],H[j]))==4*(i==j) for i in range(4) for j in range(4))
    masks=[sum(1<<i for i in e) for e in E]
    safe=[s for s in range(256) if not any(s&e==e for e in masks)]
    @lru_cache(None)
    def g(s):
        vs={g(s|(1<<i)) for i in V if not (s>>i&1) and not any((s|(1<<i))&e==e for e in masks)}
        return next(x for x in range(9) if x not in vs)
    assert len(safe)==159 and g(0)==0
    return dict(edges=len(E),ordinary=len(ordinary),parts=[A,B],normalized_H=[[int(x) for x in r] for r in H],safe=len(safe),grundy=g(0))
def main():
    rows=[]
    for a,b,c,R in [(1,2,2,3),(2,3,6,7),(4,4,7,9)]:
        Q=list(it.product((-a,a),(-b,b),(-c,c)))
        den=math.lcm(R-c,R+c)
        P=[(den*x//(R-z),den*y//(R-z)) for x,y,z in Q]
        E=set()
        for i,j,k,l in it.combinations(range(8),4):
            q=[Q[t] for t in (i,j,k,l)]
            u=q[0];D=[[x-y for x,y in zip(v,u)] for v in q[1:]]
            (x,y,z),(h,i1,j1),(k1,l1,m)=D
            if x*(i1*m-j1*l1)-y*(h*m-j1*k1)+z*(h*l1-i1*k1)==0:E.add((i,j,k,l))
        A=check(P,E)
        # choose center on horizontal line avoiding every generalized circle of triples
        W=max(max(abs(x),abs(y)) for x,y in P)
        C=next((x,W+1) for x in range(113) if all(det(list(q)+[(x,W+1)])!=0 for q in it.combinations(P,3)))
        U=[(x-C[0],y-C[1]) for x,y in P];ds=[x*x+y*y for x,y in U];L=math.lcm(*ds)
        I=[(L//d*x,L//d*y) for (x,y),d in zip(U,ds)]
        BI=check(I,E)
        assert all((q[1][0]-q[0][0])*(q[2][1]-q[0][1])!=(q[1][1]-q[0][1])*(q[2][0]-q[0][0]) for q in it.combinations(I,3))
        rows.append(dict(box=[a,b,c,R],plane=P,center=C,inverted=I,original=A,inverted_audit=BI))
    print(json.dumps(dict(status='PASS',boards=len(rows)*2,quadruple_checks=len(rows)*2*70,five_subset_checks=len(rows)*2*56,results=rows),indent=2))
if __name__=='__main__':main()
