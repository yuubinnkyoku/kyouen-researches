from count import *
from itertools import product
from math import isqrt
from random import Random
import json

def oracle_pair(P,W,H):
    """Pick oriented image of TWO original labelled vertices; recover others and test exact board positions."""
    o=P[0];x,y=sub(P[1],o);d=x*x+y*y;ct=0
    pts=list(product(range(W),range(H)))
    coords=[(x*(p[0]-o[0])+y*(p[1]-o[1]),x*(p[1]-o[1])-y*(p[0]-o[0])) for p in P[2:]]
    for p in pts:
        for q in pts:
            if p==q:continue
            a,b=sub(q,p)
            for h,k in coords:
                X=a*h-b*k+p[0]*d;Y=b*h+a*k+p[1]*d
                if X%d or Y%d or not(0<=X<W*d and 0<=Y<H*d):break
            else:ct+=1
    return ct

def brute(P,W,H):
    P=primitive(P);M=isqrt((W-1)**2+(H-1)**2)
    total=0
    for a in range(-M,M+1):
        for b in range(-M,M+1):
            if (a,b)==(0,0):continue
            x=[a*px-b*py for px,py in P];y=[b*px+a*py for px,py in P]
            total+=max(0,W-max(x)+min(x))*max(0,H-max(y)+min(y))
    return total

def square(W,H):
    t=min(W,H)-1
    return 4*(W*H*t*(t+1)//2-(W+H)*t*(t+1)*(2*t+1)//6+(t*(t+1)//2)**2)

def main():
    fixtures={
      'square':[(0,0),(1,0),(1,1),(0,1)],
      'scaledrotated':[(7,2),(9,3),(8,5),(6,4)],
      'rectangle':[(0,0),(2,0),(2,1),(0,1)],
      'chiral_cyclic':[(1,2),(2,1),(-2,1),(-1,-2)],
      'thin_triangle':[(0,0),(9,1),(-1,0)],
      'trapezoid':[(0,0),(3,0),(2,1),(1,1)],
      'hull_interior':[(0,0),(4,1),(-1,3),(1,1)],
      'collinear_subset':[(0,0),(1,0),(2,0),(1,2)]}
    out={};rng=Random(1105)
    for name,P in fixtures.items():
        fan=get_fan(P);R=rho(fan);nc=0;nb=0;nl=0
        for W in range(1,8):
            for H in range(1,7):
                assert count(fan,W,H)==oracle_pair(P,W,H),(name,W,H)
                nc+=1
        for _ in range(20):
            W=rng.randrange(2,28);H=rng.randrange(2,28)
            assert count(fan,W,H)==brute(P,W,H)
            nb+=1
        for h in range(2,12):
            w=max(1,int(R*(h-1)))
            assert count(fan,w+2,h)-2*count(fan,w+1,h)+count(fan,w,h)==0
            nl+=1
        r=next(r for r,s,u,v in fan if Q(dot(u,r),dot(v,r))==R)
        u,v=next((u,v) for r0,s,u,v in fan if r0==r)
        for n in [1,2,7,31]:
            h=1+n*dot(v,r);w=n*dot(u,r)
            if w>1:
                assert count(fan,w+1,h)-2*count(fan,w,h)+count(fan,w-1,h)>0
            assert count(fan,w+2,h)-2*count(fan,w+1,h)+count(fan,w,h)==0
        st={'slabs':0,'residues':0}
        W=10**45+37;H=10**38+19
        huge=count(fan,W,H,st)
        assert count(fan,H,W)==huge
        if name in ['square','scaledrotated']:
            for i,j in [(W,H),(10**30,10**30),(13,7),(1,1)]:assert count(fan,i,j)==square(i,j)
        if name=='chiral_cyclic':
            n=10**12+17
            assert 2*count(fan,n,n)==141203703713305555555798916666669391074074085440
        out[name]=dict(pair_oracle=nc,wide_brute=nb,affine_tests=nl,critical_ray=r,rho=str(R),sharp_tests=4,huge=dict(W=str(W),H=str(H),labelled_direct=str(huge),**st))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
