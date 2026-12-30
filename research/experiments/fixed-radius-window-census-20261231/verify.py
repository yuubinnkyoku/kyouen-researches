"""Exact fixed-radius circle-orbit census and translated rectangle moment sweep."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt
from collections import defaultdict, Counter
import json

def classes(T):
    T=F(T); assert T>0
    cut=4*T; s=isqrt(int(cut)); out=defaultdict(set)
    for x,y in product(range(-s,s+1),repeat=2):
        if x<0 or (x==0 and y<=0): continue
        d=x*x+y*y
        if d>cut: continue
        z=(cut-d)/d; u=isqrt(z.numerator); v=isqrt(z.denominator)
        if u*u!=z.numerator or v*v!=z.denominator: continue
        for h in {F(u,v),-F(u,v)}:
            a=(x-y*h)/2; b=(y+x*h)/2
            i=a//1;j=b//1; P=out[(a-i,b-j)]
            P.update([(-i,-j),(x-i,y-j)])
    return {c:sorted(P) for c,P in out.items() if len(P)>=3}

def sweep(P,W,H,k=4):
    if W<=0 or H<=0 or len(P)<k:return 0
    Y=sorted({t for x,y in P for t in [-y,H-y]})
    iy={y:i for i,y in enumerate(Y)}; n=len(Y)-1
    events=defaultdict(list)
    for x,y in P:
        i=iy[-y];j=iy[H-y]
        events[-x].append((i,j,1));events[W-x].append((i,j,-1))
    tags=[0]*(4*n+4); A=[[0]*(k+1) for _ in tags]
    def init(v,l,r):
        A[v][0]=Y[r]-Y[l]
        if r>l+1:
            m=(r+l)//2;init(2*v,l,m);init(2*v+1,m,r)
    def add(v,l,r,i,j,z):
        if j<=l or r<=i:return
        if i<=l and r<=j: tags[v]+=z
        else:
            m=(r+l)//2;add(2*v,l,m,i,j,z);add(2*v+1,m,r,i,j,z)
        h=tags[v];assert h>=0
        if r==l+1:
            A[v]=[(Y[r]-Y[l])*comb(h,t) for t in range(k+1)]
        else:
            B=[a+b for a,b in zip(A[2*v],A[2*v+1])]
            A[v]=[sum(comb(h,t-u)*B[u] for u in range(t+1)) for t in range(k+1)]
    init(1,0,n); last=min(events); total=0
    for x in sorted(events):
        total+=(x-last)*A[1][k];last=x
        for i,j,z in events[x]:add(1,0,n,i,j,z)
    assert A[1][k]==0
    return total

def hist(P,k):
    return Counter((max(x)-min(x),max(y)-min(y))
                   for Q in combinations(P,k) for x,y in [zip(*Q)])
def kernel(G,w,h):return sum(v*max(w-a,0)*max(h-b,0) for (a,b),v in G.items())
def translated(P,w,h,k):
    c=Counter((u-x,v-y) for x,y in P for u,v in product(range(w),range(h)))
    return sum(comb(n,k) for n in c.values())

def direct_board(W,H):
    cnt=Counter()
    for a,b,c,d in combinations(product(range(W),range(H)),4):
        z=[(p[0]-a[0],p[1]-a[1]) for p in (b,c,d)]
        (u,v),(s,t),(x,y)=z
        D=u*t-v*s
        if not D:continue
        U=u*u+v*v; S=s*s+t*t; X=x*x+y*y
        # Determinant of three translated lifted rows.
        if D*X+(v*x-u*y)*S+(s*y-t*x)*U:continue
        cnt[F(U*S*((u-s)**2+(v-t)**2),4*D*D)]+=1
    return cnt

def main():
    small={}
    for w,h in [(3,3),(3,5),(4,4),(4,5),(5,5),(2,8)]:
        c=direct_board(w,h);small[w,h]=c
    ts=sorted(set().union(*(set(c) for c in small.values()),{F(1),F(13),F(65),F(1,8)}))
    pools={T:classes(T) for T in ts}; boards=0;arbitrary=0; inversion=0
    for (w,h),c in small.items():
        for T in ts:
            assert sum(sweep(P,w,h) for P in pools[T].values())==c[T]
            boards+=1
    patterns=[[(0,0),(0,2),(2,1),(2,2),(3,-1),(5,3)]]
    for T in ts:
        for o,P in pools[T].items():
            assert all((x-o[0])**2+(y-o[1])**2==T for x,y in P)
        patterns.extend(list(pools[T].values())[:1])
    for P in patterns:
        for k in [2,3,4,5]:
            G=hist(P,k)
            for w,h in [(1,3),(4,7),(5,1),(13,9),(31,44)]:
                s=sweep(P,w,h,k)
                assert s==kernel(G,w,h)==translated(P,w,h,k);arbitrary+=1
            # Centered second differences recover mass at (a,b), including span zero.
            for a,b in set(G)|{(1,1),(8,5)}:
                z=sum(i*j*kernel(G,a+di,b+dj) for di,i in [(-1,1),(0,-2),(1,1)]
                      for dj,j in [(-1,1),(0,-2),(1,1)])
                assert z==G[a,b];inversion+=1
    large={}
    for T in [F(5,2),F(25,9),F(65),F(1105)]:
        C=classes(T);w=10**12+3;h=10**12+17
        val=sum(sweep(P,w,h) for P in C.values())
        assert val==sum(kernel(hist(P,4),w,h) for P in C.values())
        L=max(1,isqrt(int(4*T)))
        def f(w,h): return sum(sweep(P,w,h) for P in C.values())
        f00=f(L,L);dx=f(L+1,L)-f00;dy=f(L,L+1)-f00
        dxy=f(L+1,L+1)-f00-dx-dy
        assert dxy==sum(comb(len(P),4) for P in C.values())
        assert f00+dx*(w-L)+dy*(h-L)+dxy*(w-L)*(h-L)==val
        large[str(T)]={'classes_at_least_3':len(C),'classes_at_least_4':sum(len(P)>=4 for P in C.values()),'max_points':max(map(len,C.values()),default=0),'total_quads':str(val),'stable_anchor':L,'bilinear_local_coeffs':[f00,dx,dy,dxy]}
    return {'direct_board_sizes':[list(k) for k in small],'direct_board_quadruples':sum(comb(w*h,4) for w,h in small),'direct_circular_quads':sum(sum(c.values()) for c in small.values()),'radii':list(map(str,ts)),'radius_board_checks':boards,'triple_method_checks':arbitrary,'histogram_recovery_checks':inversion,'large_board':[w,h],'large_board_results':large}
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
