"""Divisor-driven fixed-radius circle class enumeration; no third-party dependencies."""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
import json, importlib.util, sys
from pathlib import Path

def factors(n):
    assert n>=1
    a={}
    p=2
    while p*p<=n:
        while n%p==0:
            a[p]=a.get(p,0)+1;n//=p
        p=3 if p==2 else p+2
    if n>1: a[n]=1
    return a

def mul(z,w): return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def power(z,e):
    a=(1,0)
    while e:
        if e&1:a=mul(a,z)
        z=mul(z,z); e//=2
    return a

def shell(fac):
    """All ordered signed (x,y) of norm product p**e."""
    out={(1,0)}
    for p,e in fac.items():
        if p==2: opts=[power((1,1),e)]
        elif p%4==3:
            if e%2:return set()
            opts=[(p**(e//2),0)]
        else:
            for a in range(1,isqrt(p)+1):
                b=isqrt(p-a*a)
                if a*a+b*b==p:break
            else:raise AssertionError('split prime')
            opts=[mul(power((a,b),j),power((a,-b),e-j)) for j in range(e+1)]
        out={mul(z,w) for z in out for w in opts}
    return {mul(z,u) for z in out for u in ((1,0),(0,1),(-1,0),(0,-1))}

def feasible_lengths(T):
    A,B=T.numerator,T.denominator
    assert A>0
    # Factor 2A, not its square.
    f={p:2*e for p,e in factors(2*A).items()}
    return {(x+2*A)//B:abs(y) for x,y in shell(f)
            if x+2*A>0 and (x+2*A)%B==0}

def classes(T):
    T=F(T); A,B=T.numerator,T.denominator
    out=defaultdict(set)
    for d,E in feasible_lengths(T).items():
        for x,y in shell(factors(d)):
            if x<0 or (x==0 and y<=0):continue
            h=F(E,B*d)
            for q in {h,-h}:
                a=(x-y*q)/2;b=(y+x*q)/2
                i=a//1;j=b//1
                out[(a-i,b-j)].update([(-i,-j),(x-i,y-j)])
    return {c:sorted(P) for c,P in out.items() if len(P)>=3}

def audit():
    old_path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'fixed-radius-window-census-20261231'/'verify.py'
    spec=importlib.util.spec_from_file_location('old',old_path)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    n=0;points=0;cl=0;lengths=0
    for d in range(1,1201):
        z=shell(factors(d))
        w={(x,y) for x in range(-isqrt(d),isqrt(d)+1) for y in range(-isqrt(d),isqrt(d)+1) if x*x+y*y==d}
        assert z==w
    for T in sorted({F(a,b) for a in range(1,151) for b in range(1,17)}|{F(1105),F(65),F(5,2),F(25,9)}):
        f=feasible_lengths(T);A,B=T.numerator,T.denominator
        direct={d:isqrt(B*d*(4*A-B*d)) for d in range(1,int(4*T)+1) if isqrt(B*d*(4*A-B*d))**2==B*d*(4*A-B*d)}
        assert f==direct
        C=classes(T);assert C==old.classes(T),(T,C,old.classes(T))
        n+=1;cl+=len(C);points+=sum(map(len,C.values()));lengths+=len(f)
    large=[]
    for T in [F(1105),F(5**12),F(2*5**12,7),F(1000000007),F(10**12)]:
        f=feasible_lengths(T);C=classes(T)
        assert all(all((x-c[0])**2+(y-c[1])**2==T for x,y in P) for c,P in C.items())
        large.append(dict(T=str(T),lengths=len(f),classes=len(C),points=sum(map(len,C.values())),max_points=max(map(len,C.values()),default=0),max_chord_sq=int(4*T)))
    return dict(shell_checks=1200,radius_checks=n,permitted_lengths=lengths,nontrivial_classes=cl,points=points,large=large)
if __name__=='__main__': print(json.dumps(audit(),indent=2))
