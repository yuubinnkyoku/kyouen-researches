from itertools import combinations,permutations
from functools import lru_cache
import json
terms=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
def bits(m):
    while m:
        a=m&-m;yield a;m^=a
def run(side,depth):
    pts=[(i%side,i//side) for i in range(side*side)]
    n=len(pts);FULL=(1<<n)-1
    def det(ids):
        a=[[pts[i][0]**2+pts[i][1]**2,*pts[i],1] for i in ids]
        return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in terms)
    E=[sum(1<<i for i in ids) for ids in combinations(range(n),4) if det(ids)==0]
    @lru_cache(None)
    def legal(S):return all(S&e!=e for e in E)
    @lru_cache(None)
    def win(S):return any(not win(S|v) for v in bits(FULL^S) if legal(S|v))
    targets=[sum(1<<i for i in ids) for ids in combinations(range(n),depth) if legal(sum(1<<i for i in ids))]
    ALL=(1<<len(targets))-1; B={}
    for i,s in enumerate(targets):
        for r in {*bits(s),*(e&~s for e in E)}:
            assert r;B[r]=B.get(r,0)|(1<<i)
    @lru_cache(None)
    def L(T):
        illegal=0
        for k in range(1,min(4,T.bit_count())+1):
            for x in combinations(bits(T),k):illegal|=B.get(sum(x),0)
        return ALL&~illegal
    actual=[win(s) for s in targets]
    rootW=sum(1<<i for i,v in enumerate(actual) if v)
    pairs=staticpairs=0;maxspread=0;nodes=0;accepted_distinct=0;checkpairs=0;maxsource=None;nonidentity=0;staticstrict=0
    for i,src in enumerate(targets):
        dag={}
        def build(T):
            if T in dag:return
            s=src|T;w=win(s);children=[T|v for v in bits(FULL^s) if legal(s|v)]
            if w:children=[next(t for t in children if not win(src|t))]
            dag[T]=(w,children)
            for t in children:build(t)
        build(0);nodes+=len(dag)
        @lru_cache(None)
        def applicable(T):
            w,children=dag[T]
            if w:
                c,=children
                return L(c)&applicable(c)
            m=ALL
            for v in bits(FULL^T):
                c=T|v
                m&=(ALL&~L(c))|(applicable(c) if c in children else 0)
                if not m:break
            return m
        accepted=applicable(0);assert accepted>>i&1
        assert accepted&~(rootW if actual[i] else ALL^rootW)==0
        strict=ALL
        for T,(w,children) in dag.items():
            if w:strict&=L(children[0])
            else:
                for v in bits(FULL^T):
                    if T|v not in children:strict&=ALL&~L(T|v)
        assert strict&~accepted==0 and strict>>i&1
        pairs+=accepted.bit_count();staticpairs+=strict.bit_count()
        if accepted.bit_count()>maxspread:maxspread=accepted.bit_count();maxsource=[v.bit_length()-1 for v in bits(src)]
        nonidentity+=(accepted&~(1<<i)).bit_count()
        staticstrict+=(accepted&~strict).bit_count()
        accepted_distinct|=accepted
        if i%max(1,len(targets)//12)==0:
            for j,tgt in enumerate(targets):
                def safe(T):return not T&tgt and legal(T|tgt)
                @lru_cache(None)
                def check(T):
                    w,ch=dag[T]
                    if w:return safe(ch[0]) and check(ch[0])
                    return all(c in ch and check(c) for v in bits(FULL^T) if safe(c:=T|v))
                assert check(0)==bool(accepted>>j&1)
                checkpairs+=1
    return dict(side=side,depth=depth,roots=len(targets),winning_roots=sum(actual),absolute_win_cache=win.cache_info().currsize,
                proof_nodes_total=nodes,legality_bitset_states=L.cache_info().currsize,
                accepted_pairs=pairs,accepted_cross_pairs=nonidentity,static_pairs=staticpairs,adaptive_extra_pairs=staticstrict,
                max_accepted_one_proof=maxspread,max_source=maxsource,distinct_accepted=accepted_distinct.bit_count(),independent_transfer_checks=checkpairs)
print(json.dumps([run(s,d) for s,d in [(3,1),(3,2),(4,2),(4,3)]],indent=2))
