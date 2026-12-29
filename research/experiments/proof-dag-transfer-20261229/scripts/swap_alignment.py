from itertools import combinations,permutations
from functools import lru_cache
import json
terms=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
def bits(m):
    while m:
        a=m&-m;yield a;m^=a
def run(side,depth):
    pts=[(i%side,i//side) for i in range(side*side)]; n=len(pts);FULL=(1<<n)-1
    def det(ids):
        a=[[pts[i][0]**2+pts[i][1]**2,*pts[i],1] for i in ids]
        return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in terms)
    E=[sum(1<<i for i in ids) for ids in combinations(range(n),4) if det(ids)==0]
    @lru_cache(None)
    def legal(S):return all(S&e!=e for e in E)
    @lru_cache(None)
    def win(S):return any(not win(S|v) for v in bits(FULL^S) if legal(S|v))
    targets=[sum(1<<i for i in ids) for ids in combinations(range(n),depth) if legal(sum(1<<i for i in ids))]
    residual=[{*bits(s),*(e&~s for e in E)} for s in targets];actual=[win(s) for s in targets]
    pairs=accept=static=identity=alignment_extra=checks=transform_ops=bitset_states=0
    sources_nonempty=0;max_spread=0;max_source=None
    def sw(m,a,b):
        return m^(a|b) if bool(m&a)!=bool(m&b) else m
    for i,src in enumerate(targets):
        neighbors=[j for j,tgt in enumerate(targets) if (tgt^src).bit_count()==2]
        if not neighbors:continue
        dag={}
        def build(T):
            if T in dag:return
            s=src|T;w=win(s);children=[T|v for v in bits(FULL^s) if legal(s|v)]
            if w:children=[next(t for t in children if not win(src|t))]
            dag[T]=(w,children)
            for t in children:build(t)
        build(0)
        ALL=(1<<len(neighbors))-1;B={};I={};swaps=[]
        for k,j in enumerate(neighbors):
            tgt=targets[j];a=src&~tgt;b=tgt&~src;swaps.append((a,b))
            for r in residual[j]:
                x=sw(r,a,b);B[x]=B.get(x,0)|(1<<k);I[r]=I.get(r,0)|(1<<k);transform_ops+=1
        def evaluate(M):
            @lru_cache(None)
            def L(T):
                illegal=0
                for k in range(1,min(4,T.bit_count())+1):
                    for x in combinations(bits(T),k):illegal|=M.get(sum(x),0)
                return ALL&~illegal
            @lru_cache(None)
            def apply(T):
                w,children=dag[T]
                if w:
                    c,=children;return L(c)&apply(c)
                m=ALL
                for v in bits(FULL^T):
                    c=T|v;m&=(ALL&~L(c))|(apply(c) if c in children else 0)
                    if not m:break
                return m
            accepted=apply(0);strict=ALL
            for T,(w,ch) in dag.items():
                if w:strict&=L(ch[0])
                else:
                    for v in bits(FULL^T):
                        if T|v not in ch:strict&=ALL&~L(T|v)
            assert strict&~accepted==0
            return accepted,strict,L.cache_info().currsize
        m,s,c=evaluate(B);m0,_,_=evaluate(I);bitset_states+=c
        pairs+=len(neighbors);accept+=m.bit_count();static+=s.bit_count();identity+=m0.bit_count()
        alignment_extra+=(m&~m0).bit_count();sources_nonempty+=bool(m)
        if m.bit_count()>max_spread:max_spread=m.bit_count();max_source=[v.bit_length()-1 for v in bits(src)]
        for k,j in enumerate(neighbors):
            if m>>k&1:assert actual[i]==actual[j]
            if i%max(1,len(targets)//12)==0:
                a,b=swaps[k];tgt=targets[j]
                def safe(T):
                    t=sw(T,a,b);return not t&tgt and legal(t|tgt)
                @lru_cache(None)
                def verify(T):
                    w,ch=dag[T]
                    if w:return safe(ch[0]) and verify(ch[0])
                    return all(c in ch and verify(c) for v in bits(FULL^T) if safe(c:=T|v))
                assert verify(0)==bool(m>>k&1);checks+=1
    return dict(side=side,depth=depth,roots=len(targets),neighbor_pairs=pairs,aligned_accept=accept,aligned_static=static,
                identity_accept=identity,alignment_extra=alignment_extra,sources_nonempty=sources_nonempty,max_spread=max_spread,
                max_source=max_source,independent_checks=checks,residual_edge_transforms=transform_ops,aligned_legality_bitset_states=bitset_states)
print(json.dumps([run(s,d) for s,d in [(3,2),(4,2),(4,3)]],indent=2))
