from fractions import Fraction as F
from math import isqrt,lcm,gcd
from itertools import combinations,product
from random import Random
import json
R=(-42,-252,294);P=(F(-147),F(2205));Q=(F(-90),F(1728));T1=(F(-42),F(0));T2=(F(-252),F(0))
A=-75852;B=-3111696
def add(p,q):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y==-w:return None
    m=(3*x*x+A)/(2*y) if p==q else (w-y)/(z-x)
    r=m*m-x-z;s=m*(x-r)-y
    assert s*s==r**3+A*r+B
    return r,s
def mul(n,p):
    if n<0:return mul(-n,(p[0],-p[1]))
    u=None
    while n:
        if n&1:u=add(u,p)
        p=add(p,p);n//=2
    return u
def gp(k):
    n,m,z=k
    return add(add(mul(n,P),mul(m,Q)),add(T1 if z&1 else None,T2 if z&2 else None))
def delta(p):
    if p is None:return (F(1),)*3
    x,y=p
    return tuple(x-r if x!=r else F((r-R[(i+1)%3])*(r-R[(i+2)%3])) for i,r in enumerate(R))
def square(x):return x>0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
def point(k):
    x,y=gp(k);return F(1764,x),y/x
def det3(M):
    a,b,c=M
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def geom(Qp):
    x,y=Qp[0];M=[(u-x,v-y,u*u+v*v-x*x-y*y) for u,v in Qp[1:]]
    assert not all(M[0][0]*a[1]==M[0][1]*a[0] for a in M)
    return det3(M)==0
def zero(L):
    z=0
    for a,b,t in L:z^=t
    return sum(a for a,b,t in L)==0 and sum(b for a,b,t in L)==0 and z==0
def gadd(x,y):return x[0]+y[0],x[1]+y[1],x[2]^y[2]
def neg(x):return -x[0],-x[1],x[2]
def main():
    Z=(0,0,0);vals=[(-10,210,-21),(-210,65,-546),(-105,105,-1),(-3,2,-6)]
    for p,d in zip((T1,T2,P,Q),vals):assert all(square(x/F(y)) for x,y in zip(delta(p),d))
    for bits in product(range(2),repeat=4):
        if not any(bits):continue
        d=[F(1)]*3
        for e,row in zip(bits,vals):
            if e:d=[a*b for a,b in zip(d,row)]
        assert not all(map(square,d))
    rng=Random(9065);pool=[(i,j,z) for i in range(-3,4) for j in range(-3,4) for z in range(4)]
    points={k:gp(k) for k in pool}
    assert len(set(points.values()))==len(pool) and points[Z] is None
    hom=0
    for _ in range(300):
        x,y=rng.sample(pool,2);p,q=points[x],points[y];r=add(p,q)
        assert all(square(a*b/c) for a,b,c in zip(delta(p),delta(q),delta(r)))
        assert r==gp(gadd(x,y));hom+=1
    pool.remove(Z);n=e=f=0
    boards=[rng.sample(pool,rng.randint(6,14)) for _ in range(20)]
    boards.append([(i,j,z) for i,j in ((1,0),(-1,0),(0,1),(0,-1)) for z in (0,1)])
    for L in boards:
        pts=[point(k) for k in L];D=lcm(*(v.denominator for p in pts for v in p));pts=[tuple(int(D*v) for v in p) for p in pts]
        seen=set()
        for J in combinations(range(len(L)),4):
            got=geom([pts[i] for i in J]);assert got==zero([L[i] for i in J]);n+=1
            if got:seen.add(J);e+=1
        for J in combinations(range(len(L)),5):
            assert not all(K in seen for K in combinations(J,4));f+=1
    m=2;inner=[(i,j,z) for i in range(-m,m+1) for j in range(-m,m+1) for z in range(4) if (i,j,z)!=Z]
    U=[(i,j,z) for i in range(-1,2) for j in range(-1,2) for z in range(4)]
    by={}
    for x,y in combinations(inner,2):by.setdefault(gadd(x,y),[]).append((x,y))
    pair_checks=0
    for s,ps in by.items():
        for A0,B0 in zip(ps,ps[1:]+ps[:1]):
            bad={Z,*A0,*B0};u=next((u for u in U if u not in bad and (v:=gadd(neg(s),neg(u))) not in bad and u!=v),None)
            assert u is not None
            v=gadd(neg(s),neg(u));assert max(abs(v[0]),abs(v[1]))<=2*m+1
            assert zero([*A0,u,v]) and zero([*B0,u,v]);pair_checks+=1
    def split(t):
        vals=[]
        for _ in range(4):
            u=max(-m,min(m,t));vals.append(u);t-=u
        assert t==0;return vals
    decomposition=0;adjustments=0
    for x,y in product(range(-4*m,4*m+1),repeat=2):
        if not(x or y):continue
        coords=list(zip(split(x),split(y)));k=next(i for i,p in enumerate(coords) if any(p));coords[0],coords[k]=coords[k],coords[0]
        L=[(*p,z) for z,p in enumerate(coords)]
        assert len(set(L))==4 and Z not in L and sum(p[0] for p in L)==x and sum(p[1] for p in L)==y and not zero(L)
        decomposition+=1
        if gcd(abs(x),abs(y))==1:
            assert len(set(coords))>1
            for w in range(4):
                poss=False
                for zs in product(range(4),repeat=4):
                    if zs[0]^zs[1]^zs[2]^zs[3]!=w:continue
                    L=[(*p,z) for p,z in zip(coords,zs)]
                    if Z not in L and len(set(L))==4:
                        poss=True;break
                assert poss;adjustments+=1
    print(json.dumps(dict(status="PASS",square_class_combinations=15,homomorphism_checks=hom,
        lattice_points=len(points),boards=len(boards),quadruples=n,quintuples=f,edges=e,finite_pair_checks=pair_checks,
        kernel_decompositions=decomposition,primitive_kernel_torsion_adjustments=adjustments),indent=2))
if __name__=="__main__":main()
