"""Independent checker of maximal-facet parity enumeration certificates."""
import json,sys
from functools import lru_cache
def bits(mask):
    while mask:
        b=mask&-mask;mask-=b;yield b

def check_certificate(N,E,p,record):
    """Independent preorder certificate checker: never uses hitting() or detector incidence update."""
    full=(1<<N)-1;i=0;out=[]
    def safe(S):return all(S&e!=e for e in E)
    def legal(S,C):return sum(v for v in bits(C) if safe(S|v))
    def go(S,P,X):
        nonlocal i
        assert i<len(record);a=tuple(record[i]);i+=1
        assert safe(S) and not(P&X) and not(S&(P|X))
        assert P|X==legal(S,full&~S)
        if a==("leaf",):
            assert P==0
            if not X and S.bit_count()%2!=p:out.append(S)
            return
        if a==("parity",):
            assert P.bit_count()==1 and S.bit_count()%2!=p
            return
        assert len(a)==3 and a[0]=="branch" and P
        _,x,W=a
        assert W&P==W
        if not x:assert W==P
        else:
            assert x.bit_count()==1 and x&(P|X)
            if x&P:assert W&x
            for e in E:
                if e&x:
                    req=e&~(S|x)
                    if req&P==req:assert req and req&W
        for v in bits(W):
            S2=S|v
            go(S2,legal(S2,P&~v),legal(S2,X))
            P&=~v;X|=v
    go(0,full,0)
    assert i==len(record) and len(set(out))==len(out)
    return out


def check_file(path):
    if not __debug__:raise RuntimeError("run without Python -O (assertions required)")
    d=json.load(open(path))
    N,E,p,record=d["N"],d["edges"],d["baseline"],d["trace"]
    assert all(type(e)==int and 0<e<(1<<N) and e.bit_count()>=2 for e in E)
    assert p in (0,1)
    exc=check_certificate(N,E,p,record)
    assert sorted(exc)==sorted(d["exception_facets"])
    full=(1<<N)-1
    @lru_cache(None)
    def x(S):
        if not any(S&f==S for f in exc):return False
        C=[S|v for v in bits(full&~S) if all(e&(S|v)!=e for e in E)]
        if not C:return True
        if 1-S.bit_count()%2!=p:return any(x(t) for t in C)
        return all(x(t) for t in C)
    winner=p^int(x(0));assert winner==d["winner"]
    return dict(status="PASS",N=N,records=len(record),exception_facets=len(exc),winner=winner,
                decision_states=x.cache_info().currsize)
if __name__=="__main__":
    print(json.dumps(check_file(sys.argv[1]),indent=2))
