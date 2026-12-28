from itertools import combinations
from math import comb
import json
def C(n,k): return comb(n,k) if 0<=k<=n else 0
def formula(q):
    v=q*q+1;k=q+1;b=q*v
    if q%2:
        h=((q-3)*(q-1)**2+(q-1)*(q*q-2*q-1))//4
    else:h=q*(q-2)**2//2
    T=C(v,2)*(v-2)*h//12
    A=b*sum(C(k,j)*C(v-k,6-j) for j in range(4,7))
    B=C(v,2)*C(q+1,2)*C(q-1,2)**2
    return A,B,T,C(v,6)-A+B-T

def circles(q):
    # GF(q^2), represented either as a+b sqrt(d), or binary field.
    Q=q*q
    if q%2:
        d=next(i for i in range(2,q) if pow(i,(q-1)//2,q)==q-1)
        def add(a,b):return (a%q+b%q)%q+q*((a//q+b//q)%q)
        def mul(a,b):return (a%q*(b%q)+d*(a//q)*(b//q))%q+q*((a%q*(b//q)+a//q*(b%q))%q)
        F=set(range(q))
    else:
        mod={2:0b111,4:0b10011,8:0b1000011}[q]
        def add(a,b):return a^b
        def mul(a,b):
            r=0
            while b:
                if b&1:r^=a
                b>>=1;a<<=1
                if a&Q:a^=mod
            return r
        F=None
    def power(a,n):
        b=1
        while n:
            if n&1:b=mul(b,a)
            a=mul(a,a);n>>=1
        return b
    if F is None:F={x for x in range(Q) if power(x,q)==x}
    assert len(F)==q
    result=set()
    for z in range(1,Q):
        line=[mul(z,x) for x in F]
        for a in range(Q):
            result.add((1<<Q)|sum(1<<add(a,x) for x in line))
    for r in F-{0}:
        shell=[z for z in range(Q) if power(z,q+1)==r]
        assert len(shell)==q+1
        for a in range(Q):
            result.add(sum(1<<add(a,x) for x in shell))
    return sorted(result)

def audit(q):
    v=q*q+1;cs=circles(q)
    assert len(cs)==q*v and all(m.bit_count()==q+1 for m in cs)
    triples=set()
    for m in cs:
        for t in combinations([i for i in range(v) if m>>i&1],3):
            assert t not in triples
            triples.add(t)
    assert len(triples)==C(v,3)
    adj=[{} for _ in cs]
    pairs=0
    for i,j in combinations(range(len(cs)),2):
        x=cs[i]&cs[j]
        if x.bit_count()==2:
            adj[i][j]=x; pairs+=1
    T=0
    for i,row in enumerate(adj):
        for j,a in row.items():
            for k,c in adj[j].items():
                b=row.get(k,0)
                if b and not(a&b or a&c or b&c):T+=1
    A,B,t,S=formula(q)
    assert pairs*C(q-1,2)**2==B and T==t
    out=dict(q=q,circles=len(cs),pair_circle_secants=pairs,triple_circle_triangles=T,safe6=S)
    if q<=5:
        # Enumerate point-subsets directly and identify forbidden quadruples
        edges=set()
        for m in cs:
            for a in combinations([i for i in range(v) if m>>i&1],4):
                edges.add(sum(1<<i for i in a))
        count=0
        for a in combinations(range(v),6):
            if all(sum(1<<i for i in b) not in edges for b in combinations(a,4)):
                count+=1
        assert count==S
        out['direct_safe6']=count
    return out

print(json.dumps([audit(q) for q in (2,3,4,5,7,8)],indent=2))
