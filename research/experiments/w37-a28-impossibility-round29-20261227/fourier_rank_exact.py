#!/usr/bin/env python3
"""Exact finite-field ranks of additive-character evaluation matrices on mu8.
Q(zeta_7) -> F_q for primes q=1 mod 7; rank over F_q is a lower bound on rank over C."""
import itertools
P=7
def add(x,y): return ((x[0]+y[0])%P,(x[1]+y[1])%P)
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+3*b*d)%P,(a*d+b*c)%P)
F=[(a,b) for a in range(P) for b in range(P)]
FN=[x for x in F if x!=(0,0)]
def pw(x,e):
    r=(1,0)
    for _ in range(e): r=mul(r,x)
    return r
MU8=[x for x in FN if pw(x,8)==(1,0)]
def tr(x): return (2*x[0])%P

def rank_mod(M, q):
    # M list rows
    A=[row[:] for row in M]
    m=len(A); n=len(A[0]); rank=0; row=0
    for col in range(n):
        piv=None
        for r in range(row,m):
            if A[r][col]%q:
                piv=r; break
        if piv is None: continue
        A[row],A[piv]=A[piv],A[row]
        inv=pow(A[row][col],-1,q)
        A[row]=[(v*inv)%q for v in A[row]]
        for r in range(row+1,m):
            f=A[r][col]%q
            if f:
                A[r]=[(A[r][c]-f*A[row][c])%q for c in range(n)]
        rank+=1; row+=1
        if row==m: break
    return rank

def primitive_root(q):
    # factor q-1
    n=q-1; fac=set(); d=2; m=n
    while d*d<=m:
        while m%d==0: fac.add(d); m//=d
        d+=1
    if m>1: fac.add(m)
    for g in range(2,q):
        if all(pow(g,n//p,q)!=1 for p in fac): return g
    raise ValueError

PRIMES=[29,43,71,113,127,197,211]
ZETAS={}
for q in PRIMES:
    g=primitive_root(q)
    assert pow(g,(q-1)//7,q)!=1 and pow(g,(q-1)//7*7,q)==1
    ZETAS[q]=pow(g,(q-1)//7,q)

def evals(q, c, s):
    z=ZETAS[q]
    return [pow(z, tr(mul(c,(s,0)))*1, q) if False else pow(z, tr(mul(c,(s,0)))%7, q) for u in MU8] if False else None

def matrix(q, c, S):
    z=ZETAS[q]
    # rows u, cols [1, f_{c*s}(u) for s in S]
    cols=[[1]*8]
    for s in S:
        cols.append([pow(z, (tr(mul(c,(s,0))) * 0 + tr(mul(c, mul((s,0),u))))%7, q) for u in MU8])
        # recompute exponent = tr(c*s*u)
    cols=[[1]*8]
    for s in S:
        col=[]
        for u in MU8:
            x=mul(c, mul((s,0), u))
            col.append(pow(z, tr(x), q))
        cols.append(col)
    M=[[cols[j][i] for j in range(len(cols))] for i in range(8)]
    return M

results={}
for k in range(1,7):
    for B in itertools.combinations(range(1,7),k):
        rows=[]
        for q in PRIMES:
            for c in FN:
                rk=rank_mod(matrix(q,c,B),q)
                rows.append((q,c,rk))
        results[B]=rows

# Test scaling symmetry consistency: B and lam*B
def scale_set(B,lam): return tuple(sorted((lam*s)%7 for s in B))
print("Scaling consistency check (rank multiset over q=29 should match under c perm):")
for B in results:
    for lam in range(1,7):
        B2=scale_set(B,lam)
        r1=sorted(rk for q,c,rk in results[B] if q==29)
        r2=sorted(rk for q,c,rk in results[B2] if q==29)
        if r1!=r2:
            print("MISMATCH",B,lam,B2, r1, r2)
print("done consistency")

# Summaries: for each B, count c with full rank k+1 (for every prime; print min/max)
print("\nSupport B, k, full-rank c count per prime, dependent c (q=29):")
for B in results:
    k=len(B)
    counts=[]
    for q in PRIMES:
        full=sum(1 for q2,c,rk in results[B] if q2==q and rk==k+1)
        counts.append(full)
    dep29=[c for q,c,rk in results[B] if q==29 and rk<k+1]
    print(B,k,counts, "dep29",dep29 if len(dep29)<=24 else str(len(dep29))+" all")
