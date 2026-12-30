"""Independent triple-first Cartesian audit, and normalized orbit count (stdlib)."""
from collections import Counter
from math import gcd,isqrt
from functools import lru_cache
from random import Random
from json import dumps

@lru_cache(None)
def factor(n):
    d=2; f=Counter()
    while d*d<=n:
        while n%d==0:
            f[d]+=1;n//=d
        d=3 if d==2 else d+2
    if n>1:f[n]+=1
    return f

def strength(supp,budget):
    if not supp:return 1
    (p,e),*rest=supp
    return min(p**(e//s)*strength(rest,budget//s) for s in range(1,min(e+1,budget)+1))

def cartesian():
    rng=Random(826061); seen=set(); hist=Counter(); maxq=maxm=maxrank=n5=0; branches=Counter(); noncoprime=0
    for _ in range(13500):
        x,y,u,v=(rng.randrange(-37,38) for i in range(4))
        det=x*v-y*u
        if not det:continue
        su=x*x+y*y;sv=u*u+v*v;sd=(x-u)**2+(y-v)**2
        X,Y,q=v*su-y*sv,x*sv-u*su,2*det
        if q<0:X,Y,q=-X,-Y,-q
        g=gcd(gcd(X,Y),q); X//=g;Y//=g;q//=g
        R=X*X+Y*Y
        if R>170**2*q*q or (X,Y,q) in seen:continue
        seen.add((X,Y,q)); lim=isqrt(R)
        m=0
        for j in range(-((lim-X)//q),(X+lim)//q+1):
            sq=R-(j*q-X)**2;k=isqrt(sq)
            if k*k==sq:
                m+=(Y+k)%q==0
                if k:m+=(Y-k)%q==0
        assert m>=3
        g=gcd(R,q*q); A,B=R//g,q*q//g
        # factor numerator using chord-length formula rather than factoring large integers
        C=factor(su)+factor(sv)+factor(sd)
        C.subtract(factor(abs(2*det)));C.subtract(factor(abs(2*det)))
        f={p:e for p,e in C.items() if e>0}
        val=1
        for p,e in f.items():val*=p**e
        assert val==A
        supp=[(p,e) for p,e in f.items() if p%4==1 and q%p]
        parity=((B&-B).bit_length()-1)%2
        T=q*q//(1+parity) if q%2==0 else 2*q*q
        assert T<=4*strength(supp,m-1),(X,Y,q,A,B,m,supp)
        hist[m]+=1;branches['odd' if q%2 else 'even2' if parity else 'even1']+=1
        noncoprime+=gcd(A,q)>1;maxq=max(maxq,q);maxm=max(maxm,m);maxrank=max(maxrank,len(supp))
        n5+=m>=5 and len(supp)<=2
    return dict(small_triple_circles=len(seen),max_q=maxq,max_points=maxm,max_rank=maxrank,
                m_ge5_rank_le2=n5,gcd_A_q_gt1=noncoprime,parities=branches,hist=hist)

def orbit(L,M,a,b,branch):
    # normalize by bar(pi)^(L*M); with units absorbed, accepted k satisfy
    # ((3+4i)/5)^k lies in the images of the four units mod d.
    d=2*abs(b) if branch=='even1' else abs(a-b)
    q=2*d if branch=='even2' else d
    units=Counter((x%d,y%d) for x,y in [(1,0),(-1,0),(0,1),(0,-1)])
    kmax=L*M; inv=pow(5,-1,d); X,Y=(3*inv)%d,(4*inv)%d
    x,y=1%d,0;hits=0
    for k in range(kmax+1):
        hits+=units[x,y];x,y=(x*X-y*Y)%d,(x*Y+y*X)%d
    bound_factor={'even1':4,'even2':8,'odd':2}[branch]
    assert hits>=M+1
    assert q*q<=bound_factor*5**(kmax//(hits-1))
    if q*q>bound_factor*5**(kmax//(M+1)):assert hits==M+1
    return hits

def large():
    totals=Counter(); exact=Counter(); high_count=0; largest_q=0
    rng=Random(314159); Ls={1,2,3,4,5,7,17,21,51,127,227,257,311,512,1024}|set(rng.sample(range(21,310),45))
    a,b=1,0
    for L in range(1,max(Ls)+1):
        a,b=2*a-b,a+2*b
        if L not in Ls:continue
        for M in [1,2,4,11,23]:
            for branch in ['odd','even1','even2']:
                hits=orbit(L,M,a,b,branch)
                totals[branch]+=1;exact[branch]+=hits==M+1
                high_count=max(high_count,hits)
                largest_q=max(largest_q,2*abs(b),2*abs(a-b))
    return dict(construction_cases=sum(totals.values()),by_branch=totals,exact=exact,highest_actual_count=high_count,
                max_q_bitlength=largest_q.bit_length(),max_L=max(Ls),max_m=24)

def shared_prime():
    # Put centre at (1,y)/p and place origin on circle. Lift y^2=-1
    # modulo p^3 so p divides both reduced numerator and centre denominator.
    tested=0; roots=0; maxm=0
    for p in (5,13,17,29):
        for root in range(p**3):
            if (1+root*root)%(p**3):continue
            for j in range(2):
                y=root+j*p**3;R=1+y*y;lim=isqrt(R);q=p
                m=0
                for x in range(-((lim-1)//q),(lim+1)//q+1):
                    sq=R-(q*x-1)**2;k=isqrt(sq)
                    if k*k==sq:
                        m+=(y+k)%q==0
                        if k:m+=(y-k)%q==0
                A=R//(q*q);assert A%q==0
                roots+=1
                if m<2:continue
                supp=[(z,e) for z,e in factor(A).items() if z%4==1 and z!=p]
                assert 2*q*q<=4*strength(supp,m-1)
                tested+=1;maxm=max(maxm,m)
    return dict(constructed=roots,at_least_two=tested,max_points=maxm)
if __name__=='__main__':print(dumps([cartesian(),large(),shared_prime()],sort_keys=True,indent=2))
