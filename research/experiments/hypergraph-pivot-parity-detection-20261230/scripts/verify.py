from itertools import combinations
from functools import lru_cache
from collections import Counter
from random import Random
from time import perf_counter
from statistics import median
import json
from reference import geometry,late,inc_list,direct,decision,detect
from check_certificate import check_certificate

def bits(mask):
    while mask:
        b=mask&-mask;mask-=b;yield b

def detector(N,E,p,*,strategy="pivot",target_only=True,record=None):
    """Return exception facets, exact branch-node count; no SAT or unknown-board search."""
    full=(1<<N)-1;inc=inc_list(N,E);out=[];nodes=0;prunes=0
    # Assumes singleton-free minimal residual edge family as in reference.
    assert all(e.bit_count()>=2 for e in E)
    def after(S,v,P,X):
        blocked=0
        for e in inc[v.bit_length()-1]:
            r=e&~S
            if r and r&(r-1)==0:blocked|=r
        return P&~blocked,X&~blocked
    def hitting(req):
        # Mandatory singleton witnesses first, then greedy hitting set.
        W=0;remaining=set(req)
        for r in remaining:
            if r&(r-1)==0:W|=r
        remaining={r for r in remaining if not r&W}
        while remaining:
            counts=Counter(b for r in remaining for b in bits(r))
            x=min(counts,key=lambda b:(-counts[b],b))
            W|=x;remaining={r for r in remaining if not r&x}
        return W
    def branch(S,P,X,x,cheap=False):
        req=[]
        for e in inc[x.bit_length()-1]:
            r=e&~(S|x)
            if r&P==r:
                assert r
                req.append(r)
        if cheap:
            W=0
            for r in req:
                if not r&W:W|=r&-r
        else:W=hitting(req)
        return W|(x&P)
    def go(S,P,X):
        nonlocal nodes,prunes
        nodes+=1
        if not P:
            if record is not None:record.append(("leaf",))
            if not X and (not target_only or S.bit_count()%2!=p):out.append(S)
            return
        # When the number of remaining candidates is 1, parity can sometimes
        # prove that this entire branch has no exception. With no candidates
        # the terminal check above already handles the case.
        if target_only and P.bit_count()==1:
            v=P;S2=S|v
            if S.bit_count()%2!=p:
                # S can never be maximal because v remains legal; only S2 possible,
                # whose parity is p.
                if record is not None:record.append(("parity",))
                prunes+=1;return
        chosen=0
        if strategy=="pivot":
            W=P;best=W.bit_count()
            # Excluded pivots first; a legal excluded point with no feasible
            # blocker makes every completion nonmaximal.
            for x in list(bits(X))+list(bits(P)):
                C=branch(S,P,X,x);n=C.bit_count()
                if n<best:W=C;best=n;chosen=x
                if best==0:break
        elif strategy=="first_pivot":
            # At most two pivots, using cheap first-bit hitting sets.
            probes=[x&-x for x in (X,P) if x]
            W,chosen=min([(P,0)]+[(branch(S,P,X,x,cheap=True),x) for x in probes],key=lambda z:(z[0].bit_count(),z[0]))
        elif strategy=="no_pivot":W=P
        else:raise ValueError(strategy)
        if record is not None:record.append(("branch",chosen,W))
        if not W:
            prunes+=1;return
        for v in bits(W):
            S2=S|v;P2,X2=after(S2,v,P&~v,X)
            go(S2,P2,X2)
            P&=~v;X|=v
    go(0,full,0)
    assert len(set(out))==len(out)
    return out,nodes,prunes

def parity_decision(N,E,p,exc,children):
    visits=0;exits=0
    @lru_cache(None)
    def x(S):
        nonlocal visits,exits
        if not any(S&f==S for f in exc):exits+=1;return False
        visits+=1;C=children(S)
        if not C:return True
        if 1-S.bit_count()%2!=p:return any(x(t) for t in C)
        return all(x(t) for t in C)
    winner=p^int(x(0))
    return winner,visits,exits

def run_timed(fn,repeats=3):
    times=[];a=None
    for _ in range(repeats):
        t=perf_counter();b=fn();times.append(perf_counter()-t)
        if a is not None:assert a==b
        a=b
    return a,median(times)

def audit(N,R,name,meta=None,repeats=3):
    t=perf_counter();g,G,F,states,children=direct(N,R);reference_time=perf_counter()-t
    (w,dirnodes),dsec=run_timed(lambda:decision(children),repeats)
    assert w==bool(g)
    row=dict(name=name,N=N,residual_edges=len(R),rank_hist=dict(Counter(e.bit_count() for e in R)),
             safe_states=len(states),terminal_hist=dict(Counter(f.bit_count() for f in F)),grundy=g,
             direct_PN_nodes=dirnodes,direct_PN_seconds=dsec,reference_full_seconds=reference_time)
    methods={}
    for p in (0,1):
        truth={f for f in F if f.bit_count()%2!=p};res={}
        for method in ("pivot","first_pivot","no_pivot","ordered"):
            if method=="ordered":
                (out,nodes),sec=run_timed(lambda:detect(N,R,p,children),repeats);prunes=None
            else:
                (out,nodes,prunes),sec=run_timed(lambda:detector(N,R,p,strategy=method),repeats)
            assert set(out)==truth,(name,p,method,truth,set(out))
            (win,vis,exits),tsec=run_timed(lambda:parity_decision(N,R,p,out,children),repeats)
            assert win==int(w)
            res[method]=dict(exception_facets=len(out),detector_nodes=nodes,detector_prunes=prunes,
                             detection_seconds=sec,decision_nodes=vis+exits,decision_nonexit=vis,
                             decision_seconds=tsec,total_seconds=sec+tsec)
        record=[];out,nodes,_=detector(N,R,p,strategy="first_pivot",record=record)
        t=perf_counter();checked=check_certificate(N,R,p,record);proof_time=perf_counter()-t
        assert set(checked)==truth and set(out)==truth and len(record)==nodes
        res["certificate"]=dict(records=len(record),json_bytes=len(json.dumps(record,separators=(",",":")).encode()),check_seconds=proof_time)
        methods[str(p)]=res
    row["methods"]=methods
    def fixed(method):
        S=0
        while (C:=children(S)):S=C[0]
        p=S.bit_count()%2
        exc,nodes,prunes=detector(N,R,p,strategy=method)
        winner,vis,exits=parity_decision(N,R,p,exc,children)
        return winner,p,nodes,vis+exits,len(exc)
    row["fixed_greedy_policy"]={}
    for m in ("pivot","first_pivot","no_pivot"):
        (winner,p,nodes,vis,exc),sec=run_timed(lambda:fixed(m),repeats)
        assert winner==int(w)
        row["fixed_greedy_policy"][m]=dict(baseline=p,detector_nodes=nodes,decision_nodes=vis,exception_facets=exc,total_seconds=sec)
    if meta:row.update(meta)
    return row
def main():
    rng=Random(9057);synthetic=[];start=perf_counter()
    for N in range(2,10):
        for i in range(40):
            E=sorted({sum(1<<j for j in Q) for q in range(2,min(N,4)+1)
                      for Q in combinations(range(N),q) if rng.random()<.13},key=lambda x:(x.bit_count(),x))
            R=[]
            for e in E:
                if not any(f&e==f for f in R):R.append(e)
            synthetic.append(audit(N,R,f"synthetic-{N}-{i}",repeats=1))
    R=[3];rec=[];detector(2,R,0,strategy="first_pivot",record=rec)
    corrupt=list(rec);corrupt[0]=("branch",0,0)
    try:check_certificate(2,R,0,corrupt)
    except AssertionError:pass
    else:raise AssertionError("corrupt certificate accepted")
    smallsec=perf_counter()-start
    t=perf_counter();E=geometry(11);geosec=perf_counter()-t
    assert len(E)==95670
    seeds=[[],[60],[60,27],[10,20,57,60],[0,12,20,60,93],[10,12,20,26,60,93]]
    actual=[]
    for cap in (16,20):
        for i,S0 in enumerate(seeds):
            for j in range(2):
                seed=9056+2*i+j;t=perf_counter();S,ids,R=late(121,E,seed,S0,cap);prep=perf_counter()-t
                meta=dict(cap=cap,seed=seed,initial=S0,occupied=[v for v in range(121) if S>>v&1],
                          remaining_ids=ids,prepare_seconds=prep)
                actual.append(audit(len(ids),R,f"grid11-{cap}-{i}-{j}",meta,repeats=11))
                if (cap,i,j)==(20,2,1):
                    N=len(ids);_,_,_,_,children=direct(N,R);S2=0
                    while (C:=children(S2)):S2=C[0]
                    p=S2.bit_count()%2;trace=[];exc,_,_=detector(N,R,p,strategy="first_pivot",record=trace)
                    winner,_,_=parity_decision(N,R,p,exc,children)
                    example=dict(N=N,edges=R,baseline=p,trace=trace,exception_facets=exc,winner=winner,**{k:v for k,v in meta.items() if k!="prepare_seconds"})
                    with open("output/certificate-example.json","w") as f:json.dump(example,f,separators=(",",":"))
    print(json.dumps(dict(status="PASS",seed=9057,grid_forbidden=len(E),grid_generation_seconds=geosec,
                          synthetic_boards=len(synthetic),synthetic_safe_states=sum(x["safe_states"] for x in synthetic),
                          synthetic_seconds=smallsec,actual=actual),indent=2))
if __name__=="__main__":main()
