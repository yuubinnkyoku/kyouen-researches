from math import gcd,isqrt,sqrt,pi
from fractions import Fraction

def primitive(a,b): return gcd(a,b)==1

def direct(u,v,q,H):
    M=u*u+v*v
    out=set()
    for a in range(-H,H+1):
        for b in range(-H,H+1):
            n=a*a+b*b
            if not (0<n<=H*H and primitive(a,b)):continue
            h=isqrt(M*n)
            if h*h==M*n and (u*a+v*b+h)%q==0:
                out.add((a,b,(u*a+v*b+h)//q))
    return out

def parametrized(u,v,q,H):
    M=u*u+v*v; L=2*q*M
    # g<=2M implies S<=2 H sqrt(M). Use an integer upper bound.
    k=isqrt(2*H*(isqrt(M)+1))+1
    out=set()
    for s in range(0,k+1):
        for t in range(-k,k+1):
            if (s==0 and t<=0) or not primitive(s,t):continue
            S=s*s+t*t; A=u*s+v*t
            x=2*A*s-S*u;y=2*A*t-S*v
            g=gcd(x,y); assert g and (2*M)%g==0
            assert x*x+y*y==M*S*S
            sr=s%L;tr=t%L
            Sr=sr*sr+tr*tr;Ar=u*sr+v*tr
            gr=gcd(2*Ar*sr-Sr*u,2*Ar*tr-Sr*v,2*M)
            assert gr==g and (2*A*A)%(q*g)==(2*Ar*Ar)%(q*g)
            if M*S*S>H*H*g*g or (2*A*A)%(q*g):continue
            line=(x//g,y//g,2*A*A//(q*g))
            assert line not in out
            out.add(line)
    return out

def constant_factor(u,v,q):
    # coefficient = result / (pi sqrt(M))
    M=u*u+v*v; L=2*q*M
    weight=0
    for s in range(L):
        for t in range(L):
            if gcd(s,t,L)!=1:continue
            S=s*s+t*t; A=u*s+v*t
            g=gcd(2*A*s-S*u,2*A*t-S*v,2*M)
            if 2*A*A%(q*g)==0:weight+=g
    d=L; p=2; prod=Fraction(1)
    while p*p<=d:
        if d%p==0:
            prod*=1-Fraction(1,p*p)
            while d%p==0:d//=p
        p+=1
    if d>1:prod*=1-Fraction(1,d*d)
    return Fraction(3*weight,L*L)/prod

if __name__=='__main__':
    count=0;lines=0
    for q in range(1,7):
        for u in range(-5,6):
            for v in range(-5,6):
                if (u,v)==(0,0) or gcd(u,v,q)!=1:continue
                a=direct(u,v,q,60);b=parametrized(u,v,q,60)
                assert a==b,(u,v,q,a-b,b-a)
                count+=1;lines+=len(a)
    print(f'exact complete-set comparisons: {count} labeled circles, H=60, {lines} eligible oriented line triples; no mismatches')
    for u,v,q,expected in [(1,0,1,Fraction(4)),(1,0,2,Fraction(2)),(1,0,3,Fraction(1)),(1,0,5,Fraction(2,3)),(1,0,7,Fraction(1,2)),(1,0,11,Fraction(1,3))]:
        coefficient=constant_factor(u,v,q)
        assert coefficient==expected,(q,coefficient,expected)
        print(f'center=(1/{q},0): coefficient={coefficient}/pi')
    for q in (1,2,3,5):
        c=float(constant_factor(1,0,q))/pi
        for H in (100,1000,10000):
            n=len(parametrized(1,0,q,H))
            print(f'q={q} H={H}: N={n}, N/H={n/H:.6f}, limit={c:.6f}')
