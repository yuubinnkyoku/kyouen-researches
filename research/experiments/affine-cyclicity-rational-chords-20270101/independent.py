"""Second construction: shift one vertex to zero and use symmetric affine coordinates.
No use of the agent's diagonal-length-product construction or checker.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def mul(s,x): return tuple(s*a for a in x)
def sub(x,y): return add(x,mul(-1,y))
def cross(x,y): return x[0]*y[1]-x[1]*y[0]

def quartet(h,k,l):
    # M = A aa^T - B bb^T, up to sign and coordinate swap.
    swapped = h==0 and l!=0
    if swapped: h,l=l,h
    if h<0: h,k,l=-h,-k,-l
    if h>0:
        A,B=F(h),F(k*k,h)-l
        a,b=(F(1),F(k,h)),(F(0),F(1))
    else:
        assert h==l==0 and k!=0
        A=B=F(abs(k),2)
        a,b=(F(1),F(1 if k>0 else -1)),(F(1),F(-1 if k>0 else 1))
    assert A>0 and B>0
    t=(1+A/B)/2
    u,v=add(a,b),sub(a,b)
    pts=[(F(0),F(0)),u,mul(2*t,a),v]
    if swapped: pts=[(y,x) for x,y in pts]
    scale=lcm(*(x.denominator for p in pts for x in p))
    pts=[tuple(int(scale*x) for x in p) for p in pts]
    turns=[cross(sub(pts[(i+1)%4],pts[i]),sub(pts[(i+2)%4],pts[(i+1)%4])) for i in range(4)]
    assert all(j>0 for j in turns) or all(j<0 for j in turns)
    return pts

def eval_cyclic(q,G):
    # Fit q(p)=linear(p) through 0,u,v with Cramer's rule; test w.
    _,u,w,v=q
    a,b,d=G
    def norm(p): x,y=p;return a*x*x+2*b*x*y+d*y*y
    den=cross(u,v)
    Lx=norm(u)*v[1]-norm(v)*u[1]
    Ly=u[0]*norm(v)-v[0]*norm(u)
    return den*norm(w) - Lx*w[0] - Ly*w[1]

cases=metrics=positives=0
gs=[(a,b,d) for a,d in product(range(1,6),repeat=2) for b in range(-4,5) if a*d>b*b]
for h,k,l in product(range(-6,7),repeat=3):
    if h*l>=k*k: continue
    q=quartet(h,k,l)
    # Match the whole linear form, using basis evaluations.
    got=tuple(eval_cyclic(q,G) for G in ((1,0,0),(0,1,0),(0,0,1)))
    want=(h,2*k,l)
    assert any(got)
    assert all(got[i]*want[j]==got[j]*want[i] for i in range(3) for j in range(3))
    for a,b,d in gs:
        actual=eval_cyclic(q,(a,b,d))==0
        expected=h*a+2*k*b+l*d==0
        assert actual==expected
        positives+=actual
        metrics+=1
    cases+=1
print(f'{cases} indefinite integer forms; {len(gs)} SPD integer metrics per form; {metrics} direct circle-equation checks; {positives} cyclic; all exact')
