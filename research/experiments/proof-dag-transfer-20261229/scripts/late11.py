from itertools import combinations
from functools import lru_cache
from math import gcd
import random,json
def bits(m):
    while m:a=m&-m;yield a;m^=a
pts=[(i%11,i//11) for i in range(121)];sq=[x*x+y*y for x,y in pts];C={}
for i,j,k in combinations(range(121),3):
    x,y=pts[i];u,v=pts[j];w,z=pts[k];A=x*(v-z)+u*(z-y)+w*(y-v)
    if A:
        B=-(sq[i]*(v-z)+sq[j]*(z-y)+sq[k]*(y-v));D=sq[i]*(u-w)+sq[j]*(w-x)+sq[k]*(x-u);F=-(A*sq[i]+B*x+D*y)
    else:B=v-y;D=x-u;F=-B*x-D*y
    g=gcd(gcd(A,B),gcd(D,F))
    if next(t for t in (A,B,D,F) if t)<0:g=-g
    h=(A//g,B//g,D//g,F//g);C[h]=C.get(h,0)|(1<<i)|(1<<j)|(1<<k)
E={sum(q) for m in C.values() if m.bit_count()>=4 for q in combinations(bits(m),4)}
assert len(E)==95670
FULL=(1<<121)-1
def available(s):
    blocked=s
    for e in E:
        q=e&~s
        if q and not q&(q-1):blocked|=q
    return FULL&~blocked
rng=random.Random(20261230)
seeds=[('hard5',(0,12,20,60,93)),('K0423-loss5',(40,48,60,72,80)),('K0423-win5',(49,55,60,65,71))]
out=[]
for label,ids in seeds:
 for trajectory in range(3):
    s=sum(1<<i for i in ids);assert all(s&e!=e for e in E)
    avail=available(s)
    while avail.bit_count()>10:
        s|=rng.choice(list(bits(avail)));avail=available(s)
    V=list(bits(avail));n=len(V)
    if n<2:continue
    index={a:i for i,a in enumerate(V)};localE={sum(1<<index[a] for a in bits(e&~s)) for e in E if e&~(s|avail)==0}
    assert all(e.bit_count()>=2 for e in localE)
    f=(1<<n)-1;targets=list(bits(f));ALL=f
    @lru_cache(None)
    def legal(T):return all(T&e!=e for e in localE)
    @lru_cache(None)
    def win(T):return any(not win(T|a) for a in bits(f^T) if legal(T|a))
    truth=[win(t) for t in targets];pairs=[0,0];verified=0;nodes=0;checks=[0,0]
    for i,src in enumerate(targets):
        dag={}
        def build(T):
            if T in dag:return
            w=win(T|src);ch=[T|a for a in bits(f&~(T|src)) if legal(T|src|a)]
            if w:ch=[next(c for c in ch if not win(c|src))]
            dag[T]=(w,ch)
            for c in ch:build(c)
        build(0);nodes+=len(dag)
        for mode in (0,1):
            B={}
            for j,tgt in enumerate(targets):
                def swap(r):
                    return r^(src|tgt) if mode and bool(r&src)!=bool(r&tgt) else r
                for e in {tgt,*(e&~tgt for e in localE)}:
                    r=swap(e);B[r]=B.get(r,0)|(1<<j)
            @lru_cache(None)
            def L(T):
                mask=0
                for k in range(1,min(4,T.bit_count())+1):
                    for q in combinations(bits(T),k):mask|=B.get(sum(q),0)
                return ALL&~mask
            @lru_cache(None)
            def apply(T):
                w,ch=dag[T]
                if w:return L(ch[0])&apply(ch[0])
                mask=ALL
                for a in bits(f^T):
                    c=T|a;mask&=(ALL&~L(c))|(apply(c) if c in ch else 0)
                    if not mask:break
                return mask
            accept=apply(0);assert accept>>i&1
            pairs[mode]+=(accept&~(1<<i)).bit_count();checks[mode]+=L.cache_info().currsize
            for j,tgt in enumerate(targets):
                def safe(T):
                    x=T^(src|tgt) if mode and bool(T&src)!=bool(T&tgt) else T
                    return not x&tgt and legal(x|tgt)
                @lru_cache(None)
                def verify(T):
                    w,ch=dag[T]
                    if w:return safe(ch[0]) and verify(ch[0])
                    return all(c in ch and verify(c) for a in bits(f^T) if safe(c:=T|a))
                assert verify(0)==bool(accept>>j&1);verified+=1
                if accept>>j&1:assert truth[i]==truth[j]
    out.append(dict(seed=label,trajectory=trajectory,prefix=[a.bit_length()-1 for a in bits(s)],depth=s.bit_count(),legal=n,children=n,winning=sum(truth),source_win_states=win.cache_info().currsize,proof_nodes=nodes,identity_cross=pairs[0],aligned_cross=pairs[1],independent_checks=verified,legality_states=checks))
print(json.dumps(out,indent=2))
