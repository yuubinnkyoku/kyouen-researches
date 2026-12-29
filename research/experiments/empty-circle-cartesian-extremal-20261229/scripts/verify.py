import itertools as it, json, random
from fractions import Fraction as F
from functools import lru_cache
def geom_edges(xs,ys):
    P=list(it.product(xs,ys));out=set()
    for i,j,k in it.combinations(range(len(P)),3):
        x,y=P[i];u,v=P[j];s,t=P[k]
        a,b,c=2*(u-x),2*(v-y),u*u+v*v-x*x-y*y
        d,e,f=2*(s-x),2*(t-y),s*s+t*t-x*x-y*y
        D=a*e-b*d
        if not D:continue
        V,W=F(c*e-b*f,D),F(a*f-c*d,D)
        dist=[(z-V)**2+(q-W)**2 for z,q in P];r=dist[i]
        if min(dist)!=r:continue
        eq=[i for i,w in enumerate(dist) if w==r]
        assert len(eq)<=4
        if len(eq)==4:out.add(tuple(eq))
    return out
def edges(m,n):
    return {(i*n+j,i*n+j+1,(i+1)*n+j,(i+1)*n+j+1) for i in range(m-1) for j in range(n-1)}
def cap(m,n):
    es=[sum(1<<i for i in q) for q in edges(m,n)]
    best=0;num=0
    for s in range(1<<(m*n)):
        if s.bit_count()<best or any(s&e==e for e in es):continue
        if s.bit_count()>best:best=s.bit_count();num=0
        num+=1
    assert best==m*n-(m//2)*(n//2)
    return best,num
def cross(h,v):
    for i in range(1,len(h)):
        for j in range(1,len(v)):
            if h[i-1]>j>h[i] and v[j-1]<i<v[j]:return False
            if h[i-1]<j<h[i] and v[j-1]>i>v[j]:return False
    return True
def transfer(a,b):
    total=0
    for h in it.product(range(b+1),repeat=a):
        dp=[1]*(a+1)
        for j in range(1,b):
            dp=[sum(dp[u] for u in range(a+1) if all(not(h[i-1]>j>h[i] and u<i<w or h[i-1]<j<h[i] and u>i>w) for i in range(1,a))) for w in range(a+1)]
        total+=sum(dp)
    return total
def block_brute(a,b):
    m,n=2*a,2*b
    es=[sum(1<<p for p in q) for q in edges(m,n)]
    blocks=[[(2*i+r)*n+2*j+c for r,c in it.product(range(2),repeat=2)] for i,j in it.product(range(a),range(b))]
    hit=set()
    for inds in it.product(range(4),repeat=a*b):
        mask=sum(1<<block[k] for block,k in zip(blocks,inds))
        if all(mask&e for e in es):hit.add(mask)
    dec=set()
    for h in it.product(range(b+1),repeat=a):
        for v in it.product(range(a+1),repeat=b):
            if not cross(h,v):continue
            dec.add(sum(1<<((2*(i-1)+(i<=v[j-1]))*n+2*(j-1)+(j<=h[i-1])) for i in range(1,a+1) for j in range(1,b+1)))
    assert hit==dec and len(hit)==transfer(a,b)
    return len(hit)
def f(k):
    a,b=3,8
    for _ in range(k):a,b=b,3*b-a
    return a
def closed(b):
    return (b+1)*3**b+2*sum((b+1-d)*3**(b-d)*f(d-1) for d in range(1,b+1))
def main():
    rng=random.Random(20261229);ge=[];caps=[];counts=[]
    for m,n in [(1,1),(1,6),(2,2),(2,5),(3,3),(3,5),(4,4),(4,5),(5,5)]:
        for _ in range(3):
            xs=sorted(rng.sample(range(-40,41),m));ys=sorted(rng.sample(range(-40,41),n))
            G=geom_edges(xs,ys);assert G==edges(m,n)
            ge.append(dict(m=m,n=n,xs=xs,ys=ys,edges=len(G)))
    for m,n in [(1,6),(2,2),(2,5),(3,3),(3,4),(3,5),(4,4)]:
        k,N=cap(m,n);caps.append(dict(m=m,n=n,K=k,max_sets=N,subsets=2**(m*n)))
    for a,b in [(1,1),(1,2),(1,4),(2,1),(2,2),(2,3),(2,4),(3,2),(3,3)]:
        N=block_brute(a,b);counts.append(dict(a=a,b=b,count=N,block_assignments=4**(a*b)))
        if a==1:assert N==(b+1)*2**b
        if a==2:assert N==closed(b)
    rows=[dict(b=b,count=closed(b)) for b in range(1,17)]
    for r in rows:assert r['count']==transfer(2,r['b'])
    print(json.dumps(dict(status='PASS',geometry=ge,capacity=caps,extremal=counts,four_row=rows),indent=2))
if __name__=='__main__':main()
