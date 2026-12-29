#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm
from random import Random
import json

def moment(T,d):
    return tuple(sum(t**j for t in T) for j in range(1,d))
def build(M,d):
    e=[F(1)]
    for k in range(1,d):
        e.append(sum((-1)**(j-1)*e[k-j]*M[j-1] for j in range(1,k+1))/k)
    c=[F(0)]*d+[F(1)]
    for k in range(1,d):
        n=2*d-k
        old=sum(c[i]*c[n-i] for i in range(d+1) if 0<=n-i<=d)
        old+=int(n%2==0 and 1<=n//2<=d-1)
        c[d-k]=(((-1)**k)*e[k]-old)/2
    return c
def poly(c,t):
    s=F(0)
    for v in reversed(c): s=s*t+v
    return s
def det(A):
    A=[list(r) for r in A]; n=len(A); sign=1; prev=1
    for k in range(n-1):
        p=next((i for i in range(k,n) if A[i][k]),None)
        if p is None: return 0
        if p!=k: A[k],A[p]=A[p],A[k];sign=-sign
        v=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=A[i][j]*v-A[i][k]*A[k][j]
                assert num%prev==0
                A[i][j]=num//prev
        for i in range(k+1,n): A[i][k]=0
        prev=v
    return sign*A[-1][-1]
def direct(Q,rows,d):
    base=[rows[j] for j in Q[:d+1]]
    assert det([r[:-1] for r in base])!=0
    return all(det(base+[rows[j]])==0 for j in Q[d+1:])
def one(T,M,d):
    c=build(M,d)
    P=[tuple([t**j for j in range(1,d)]+[poly(c,t)]) for t in T]
    L=lcm(*(F(x).denominator for p in P for x in p))
    P=[tuple(int(L*x) for x in p) for p in P]
    rows=[(1,*p,sum(v*v for v in p)) for p in P]
    E=[];n=0
    for Q in combinations(range(len(T)),2*d):
        want=moment([T[j] for j in Q],d)==M
        got=direct(Q,rows,d)
        assert got==want,(d,T,M,Q,c)
        if got:E.append(sum(1<<j for j in Q))
        n+=1
    pairs=0
    for a,b in combinations(E,2):
        assert (a&b).bit_count()<=d
        pairs+=1
    assert len(E)*comb(2*d,d+1)<=comb(len(T),d+1)
    maximal=0
    if len(T)<=12:
        N=len(T)
        def safe(S):return not any(S&e==e for e in E)
        for S in range(1<<N):
            if not safe(S):continue
            if any(not(S>>j&1) and safe(S|(1<<j)) for j in range(N)):continue
            k=S.bit_count()
            assert (N-k)*comb(2*d-1,d+1)<=comb(k,d+1)
            maximal+=1
    return dict(d=d,N=len(T),moment=[str(x) for x in M],quads_or_higher=n,edges=len(E),edge_pairs=pairs,maximal=maximal,scale=L)
def main():
    rng=Random(9030); ans=[]
    for d in range(2,7):
        for i in range(7):
            T=sorted(rng.sample(range(-13,14),2*d+3))
            if i==0:T=[F(x,3) for x in T]
            R=rng.sample(T,2*d); M=moment(R,d)
            ans.append(one(T,M,d))
            assert ans[-1]['edges']>=1
        # Fixed shifted moments, including impossible second moment for d≥3.
        T=list(range(-d-1,d+3)); M=tuple(F(-1,j) for j in range(1,d))
        ans.append(one(T,M,d))
        if d>=3:assert ans[-1]['edges']==0
    print(json.dumps(dict(status="PASS",seed=9030,boards=len(ans),
        **{k:sum(a[k] for a in ans) for k in ['quads_or_higher','edges','edge_pairs','maximal']},cases=ans),indent=2))
if __name__=="__main__":main()
