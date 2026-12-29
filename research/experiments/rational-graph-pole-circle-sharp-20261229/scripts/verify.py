from fractions import Fraction as F
from math import lcm
import json

def trim(p):
    p=list(p)
    while p and not p[-1]:p.pop()
    return p
def add(p,q):
    z=[F(0)]*max(len(p),len(q))
    for a in (p,q):
        for i,v in enumerate(a):z[i]+=v
    return trim(z)
def scale(p,s):return trim([s*a for a in p])
def mul(p,q):
    z=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):z[i+j]+=a*b
    return trim(z)
def evalp(p,x):
    v=F(0)
    for a in reversed(p):v=v*x+a
    return v
def rem(p,q):
    p=trim(p)
    while p and len(p)>=len(q):
        k=len(p)-len(q);s=p[-1]/q[-1]
        for j,b in enumerate(q):p[j+k]-=s*b
        p=trim(p)
    return p
def gcd(p,q):
    while q:p,q=q,rem(p,q)
    return scale(p,F(1)/p[-1])
def variations(ss):
    s=[(x>0)-(x<0) for x in ss if x]
    return sum(a!=b for a,b in zip(s,s[1:]))
def roots(p):
    p=trim(p);q=trim([i*p[i] for i in range(1,len(p))]);seq=[p]
    while q:
        seq.append(q);p,q=q,scale(rem(p,q),-1)
    return variations([a[-1]*(-1)**(len(a)-1) for a in seq])-variations([a[-1] for a in seq])
def nullvector(rows):
    A=[r[:] for r in rows];n=len(A);m=len(A[0]);pivot=[];k=0
    for j in range(m):
        i=next((i for i in range(k,n) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k];s=A[k][j];A[k]=[a/s for a in A[k]]
        for i in range(n):
            if i!=k and A[i][j]:
                s=A[i][j];A[i]=[a-s*b for a,b in zip(A[i],A[k])]
        pivot.append(j);k+=1
        if k==n:break
    assert len(pivot)==n
    j=next(j for j in range(m) if j not in pivot)
    v=[F(0)]*m;v[j]=F(1)
    for i,k in enumerate(pivot):v[k]=-A[i][j]
    assert all(sum(a*b for a,b in zip(r,v))==0 for r in rows)
    return v
def circle_poly(P,Q,h,k,R):
    return add(mul(add(P,scale(Q,-k)),add(P,scale(Q,-k))),mul([h*h-R*R,-2*h,F(1)],mul(Q,Q)))
counts=0;sample_count=0;large_checks=0;max_radius=0;boards=[]
for m in range(1,9):
    for den in (1,2,3):
        points=[]
        for j in range(1,2*m+3):
            t=F(j,den);x=(t*t-1)/(t*t+1);y=(-1)**j*2*t/(1+t*t)
            points.append((x,y))
        v=nullvector([[x**j for j in range(m+2)]+[-y*x**j for j in range(m+1)] for x,y in points])
        P=trim(v[:m+2]);Q=trim(v[m+2:])
        assert len(P)==m+2 and len(Q)==m+1 and len(gcd(P,Q))==1
        assert roots(P)==m+1 and roots(Q)==m
        C=circle_poly(P,Q,F(0),F(0),F(1));fact=[F(1)]
        for x,y in points:
            assert evalp(Q,x) and evalp(P,x)==y*evalp(Q,x)
            fact=mul(fact,[-x,F(1)])
        assert C==scale(fact,C[-1]) and roots(C)==2*m+2
        L=lcm(*(a.denominator for p in points for a in p))
        ints=[tuple(int(a*L) for a in p) for p in points]
        assert all(x*x+y*y==L*L for x,y in ints)
        # Large-circle sharpness at three fixed centers; independent exact Sturm counts.
        radii=[]
        for h,k in [(F(0),F(0)),(F(1),F(2)),(F(-3),F(1))]:
            R=1
            while roots(circle_poly(P,Q,h,k,F(R)))<2*m+2:
                R*=2
                assert R<2**20
            assert roots(circle_poly(P,Q,h,k,F(2*R)))==2*m+2
            radii.append(R);large_checks+=2;max_radius=max(max_radius,2*R)
        boards.append(dict(m=m,den=den,points=len(points),integer_radius=L,sharp_radii=radii))
        counts+=1;sample_count+=len(points)
print(json.dumps(dict(boards=counts,integer_witness_points=sample_count,large_circle_sturm_checks=large_checks,max_radius_checked=max_radius,records=boards),indent=2))
