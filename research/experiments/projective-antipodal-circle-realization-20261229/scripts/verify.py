import itertools as it, math, random, json
def det3(cols):
    (a,b,c),(d,e,f),(g,h,i)=cols
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def mv(B,a):
    return tuple(sum(x*y for x,y in zip(r,a)) for r in B)
def primitive(a):
    g=math.gcd(*map(abs,a))
    if not g:return None
    b=tuple(x//g for x in a)
    return b if next(x for x in b if x)!=-abs(next(x for x in b if x)) else tuple(-x for x in b)
def sqfree(n):
    k=1;f=2
    while f*f<=n:
        while n%(f*f)==0:n//=f*f;k*=f
        f+=1
    return k,n
def radical_zero(coefs,ns):
    groups={}
    for c,n in zip(coefs,ns):
        if not c:continue
        k,s=sqfree(n);groups[s]=groups.get(s,0)+c*k
    if not any(groups.values()):return True
    # Independent rational interval nonzero certification. Never accept uncertainty.
    for p in [16,32,64,128,256]:
        lo=hi=0
        for s,c in groups.items():
            t=math.isqrt(s<<(2*p));u=t if t*t==s<<(2*p) else t+1
            lo+=min(c*t,c*u);hi+=max(c*t,c*u)
        if lo>0 or hi<0:return False
    return None
def rank2(V):
    return all(det3(t)==0 for t in it.combinations(V,3))
def quad_edges(A):
    m=len(A);labels=[(i,s) for i in range(m) for s in [-1,1]]
    E={q for q in it.combinations(range(2*m),4) if rank2([A[labels[i][0]] for i in q])}
    return labels,E
def find(A,rng):
    labels,E=quad_edges(A);m=len(A)
    D=16*math.comb(m,4)+3
    for attempt in range(1,1001):
        B=[[rng.randrange(min(25,D)+1) for _ in range(3)] for _ in range(3)]
        if not det3(B):continue
        V=[mv(B,a) for a in A]
        N=[sum(x*x for x in v) for v in V]
        ok=True
        for q in it.combinations(range(2*m),4):
            idx=[labels[i][0] for i in q];sgn=[labels[i][1] for i in q]
            W=[V[j] for j in idx]
            coefs=[(-1)**(3+i)*sgn[i]*det3(W[:i]+W[i+1:]) for i in range(4)]
            z=radical_zero(coefs,[N[j] for j in idx])
            if z is None or z!=(q in E):ok=False;break
        if ok:return B,attempt,E
    raise AssertionError('no certified B')
def cap(A,E):
    m=len(A);masks=[sum(1<<i for i in e) for e in E]
    best=max(s.bit_count() for s in range(1<<(2*m)) if not any(s&e==e for e in masks))
    def allowed(ids,p=None):
        I=list(ids)
        for u,v in it.combinations(I,2):
            group=[w for w in I if det3([A[u],A[v],A[w]])==0]
            if len(group)>3 or p in group and len(group)>2:return False
        return True
    alpha0=0;alphap=[0]*m
    for s in range(1<<m):
        ids=[i for i in range(m) if s>>i&1]
        if allowed(ids):alpha0=max(alpha0,len(ids))
        for p in ids:
            if allowed(ids,p):alphap[p]=max(alphap[p],len(ids))
    assert best==max(alpha0,1+max(alphap))
    return best,alpha0,alphap
def main():
    rng=random.Random(20261229)
    As=[[(1,0,0)],[(1,0,0),(0,1,0)],[(1,t,0) for t in range(5)],
        [(1,t,0) for t in range(4)]+[(0,0,1),(1,0,1),(0,1,1)],
        [(1,t,t*t) for t in range(7)],[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,1,1)]]
    for _ in range(6):
        S=set()
        while len(S)<7:
            p=primitive([rng.randint(-3,3) for _ in range(3)])
            if p:S.add(p)
        As.append(sorted(S))
    rows=[]
    for A in As:
        B,attempt,E=find(A,rng);K,alpha0,alphap=cap(A,E)
        rows.append(dict(A=A,B=B,attempt=attempt,quadruples=math.comb(2*len(A),4),forbidden=len(E),capacity=K,alpha0=alpha0,alphap=alphap))
    print(json.dumps(dict(status='PASS',boards=len(rows),quadruple_checks=sum(r['quadruples'] for r in rows),safe_subset_checks=sum(1<<(2*len(r['A'])) for r in rows),results=rows),indent=2))
if __name__=='__main__':main()
