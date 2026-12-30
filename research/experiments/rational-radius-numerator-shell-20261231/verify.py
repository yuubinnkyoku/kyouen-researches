"""Independent exact small checks. python verify.py > audit.json"""
from fractions import Fraction as F
from math import gcd,lcm,isqrt
from collections import defaultdict,Counter
from functools import cache
import json
def norm(a):return a[0]**2+a[1]**2
def bar(a):return a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def gnorm(a,b):
    while b!=(0,0):
        x,y=mul(a,bar(b));n=norm(b)
        k=((2*x+n)//(2*n),(2*y+n)//(2*n))
        a,b=b,sub(a,mul(k,b))
    return norm(a)
@cache
def shell(n):
    out=set()
    for i in range(-isqrt(n),isqrt(n)+1):
        j=isqrt(n-i*i)
        if i*i+j*j==n:out.update([(i,j),(i,-j)])
    return tuple(sorted(out))
def cd(a,d):
    n=norm(d);x,y=mul(a,bar(d))
    return F(x,n),F(y,n)
def lift(z,alpha,d):
    x,y=cd(mul(bar(alpha),z),d);c=((-x)%1,(-y)%1)
    return c,(int(c[0]+x),int(c[1]+y))
def lcd(c):return lcm(c[0].denominator,c[1].denominator)
def denom(d):return norm(d)//gcd(*d)
@cache
def candidates(B,M):
    res=[]
    for u in range(1,M+1):
        for v in range(M+1):
            d=(u,v);n=norm(d);q=denom(d)
            if q>M or n%B:continue
            for al in shell(n//B):
                if all(k%norm(al)==0 for k in mul(d,bar(al))) and gnorm(bar(al),d)==1:
                    res.append((d,al));break
    return res
def shellcent(A,B):
    dic=defaultdict(set)
    for d,al in candidates(B,isqrt(8*A)):
        for z in shell(A):
            if gnorm(z,d)!=1:continue
            c,p=lift(z,al,d);assert lcd(c)==denom(d);dic[c].add(p)
    return {c:pts for c,pts in dic.items() if len(pts)>=2}
def chord(A,B):
    # no center-denominator or Gaussian construction/bound
    d=defaultdict(set); rad=isqrt(4*A//B)
    for x in range(-rad,rad+1):
        for y in range(-rad,rad+1):
            s=x*x+y*y
            if s==0 or B*s>4*A:continue
            h=B*s*(4*A-B*s);r=isqrt(h)
            if r*r!=h:continue
            for k in {r,-r}:
                a=(x-F(y*k,B*s))/2;b=(y+F(x*k,B*s))/2
                m=int(a//1);n=int(b//1)
                d[a-m,b-n].update([(-m,-n),(x-m,y-n)])
    return dict(d)
def witnesses():
    pairs=[];al=(1,0)
    for j in range(1,19):
        al=mul(al,(2,1));n=5**j;A=(n*n+1)//2
        z=((n+1)//2,(n-1)//2);zp=sub(z,(n,n));d=mul((1,1),al)
        c,p=lift(z,al,d);cp,pp=lift(zp,al,d)
        assert c==cp and lcd(c)==2*n==isqrt(8*A) and p!=pp
        assert all(sum((p0-c0)**2 for p0,c0 in zip(t,c))==F(A,2) for t in [p,pp])
        pairs.append(lcd(c))
    triples=[]
    for j in range(0,40,4):
        m=30*j+5;n=(m*m+9)//2
        x=(m**3-m*m+m-81)//4;y=(m**3+9*m*m+81*m+9)//4
        A=x*x+y*y;assert A%2==1
        zs=[sub((n*u,n*v),(x,y)) for u,v in [(0,0),(m,1),(-9,m)]]
        al=next(al for al in shell(n) if gnorm(al,bar(al))==1 and gnorm(zs[0],al)==1)
        d=mul((1,1),al);c,p=lift(zs[0],al,d)
        pts=set()
        for z in zs:
            cc,pt=lift(z,al,d);assert cc==c and norm(z)==A and lcd(c)==2*n
            assert sum((p0-c0)**2 for p0,c0 in zip(pt,c))==F(A,2);pts.add(pt)
        assert len(pts)==3;triples.append({'m':m,'A':A,'q':2*n})
    return {'exact_pair_upper_bound_hits':pairs,'explicit_triple_lifts':triples}
def main():
    totals=Counter();by=Counter()
    for A in range(1,151):
        for B in range(2,31):
            if gcd(A,B)!=1:continue
            ours=shellcent(A,B);ind=chord(A,B)
            assert ours==ind,(A,B,ours,ind)
            totals['rational_radii']+=1
            for c,pts in ours.items():
                q=lcd(c);k=2 if ((B&-B).bit_length()-1)%2 else 1
                assert q*q%B==0 and q*q<=(2 if q%2 else 4*k)*A
                if len(pts)>=3:assert 4*q**6<=27*(gcd(2,q)*k*A)**2
                for x,y in pts:assert (x-c[0])**2+(y-c[1])**2==F(A,B)
                totals['center_classes']+=1;totals['point_incidences']+=len(pts);by[len(pts)]+=1
    print(json.dumps({'range':'reduced 1<=A<=150, 2<=B<=30; all rational center classes with >=2 points','totals':totals,'occupancy':by,'witnesses':witnesses()},indent=2))
if __name__=='__main__':main()
