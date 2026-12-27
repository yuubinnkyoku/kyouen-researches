#!/usr/bin/env python3
"""Independent exact backtracking enumerator for anchored C4 residual exact-cover.
State sel = bitmask over 372 candidates. Remaining demand r_p=d_p-popcount(sel&mask_p).
Exclusion: once a point is saturated (r_p=0), every unselected candidate through p
is forbidden. Forcing: if available candidates at p == r_p, all are selected.
Branch on unsatisfied point with fewest combinations C(avail,r).
Only writes scratch/c4-anchor-round37."""
import json,time,sys,os,gzip,pickle
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
st=json.loads((HERE/'anchor_stats.json').read_text())
lines=[tuple(x) for x in st['lines']]; C4=st['C4']; cand=st['cand']; d=st['d']; N=len(cand)
cand_index={l:j for j,l in enumerate(cand)}
candmask=[0]*400
for j,l in enumerate(cand):
    for p in lines[l]: candmask[p]|=1<<j
FULL=(1<<N)-1
assert len(cand)==372 and sum(d)==768
point_order=sorted(range(400), key=lambda p:(d[p], p))
nodes=0; t0=time.time(); sols=[]; counts_by_depth=Counter()

def propagate(sel):
    global nodes
    while True:
        # compute r and forbidden
        r=[0]*400; forbidden=0; unsat=[]
        for p in point_order:
            dp=d[p]
            if dp==0: continue
            rp=dp-(sel & candmask[p]).bit_count()
            if rp<0: return None,None
            r[p]=rp
            if rp==0: forbidden|=candmask[p]
            else: unsat.append(p)
        allowed=FULL & ~sel & ~forbidden
        changed=0
        for p in unsat:
            avail=(allowed & candmask[p]).bit_count()
            rp=r[p]
            if avail<rp: return None,None
            if avail==rp:
                add=allowed & candmask[p]
                sel2=sel|add
                if sel2!=sel:
                    sel=sel2; changed=1
        if not changed: return sel,unsat

def dfs(sel,depth=0):
    global nodes
    nodes+=1
    sel,unsat=propagate(sel)
    if sel is None: return
    if not unsat:
        # solution: verify size
        if sel.bit_count()!=96: print('BAD size',sel.bit_count()); return
        sols.append(sel); counts_by_depth[depth]+=1
        if len(sols)%2000==0:
            print('SOL',len(sols),'nodes',nodes,'depth',depth,'elapsed',round(time.time()-t0,2),flush=True)
        return
    # choose pivot minimizing combinations
    best=None
    for p in unsat:
        avail=(FULL & ~sel & candmask[p]).bit_count()  # forbidden not matter since unsat r>0; candidates through satisfied point might include? avail upper bound includes forbidden, but pivot only needs lower bound? compute exact allowed
        # exact allowed: candidates whose all points unsat (no point r=0). Compute from propagate not returned; recompute allowed quick
    # compute exact allowed and r
    r=[0]*400; forbidden=0
    for p in point_order:
        if d[p]==0: continue
        rp=d[p]-(sel & candmask[p]).bit_count(); r[p]=rp
        if rp==0: forbidden|=candmask[p]
    allowed=FULL & ~sel & ~forbidden
    for p in unsat:
        a=(allowed & candmask[p]).bit_count(); rp=r[p]
        combos=a if rp==1 else a*(a-1)//2 if rp==2 else None
        assert combos is not None and combos>0,(p,rp,a)
        key=(combos,p)
        if best is None or key<best[0]: best=(key,p,a)
    _,p,a=best; rp=r[p]
    av=allowed & candmask[p]
    # enumerate rp-subsets of available bits
    bits=[]
    x=av
    while x:
        lb=x&-x; bits.append(lb); x^=lb
    if rp==1:
        for lb in bits:
            dfs(sel|lb,depth+1)
    else:
        for i in range(len(bits)):
            for k in range(i+1,len(bits)):
                dfs(sel|bits[i]|bits[k],depth+1)

if __name__=='__main__':
    limit=float(sys.argv[1]) if len(sys.argv)>1 else 20.0
    import threading
    # run in main with periodic? simpler watchdog
    def stop(): print('TIMEOUT_STOP',len(sols),'nodes',nodes,'elapsed',round(time.time()-t0,2),flush=True); os._exit(124)
    timer=threading.Timer(limit,stop); timer.daemon=True; timer.start()
    dfs(0)
    timer.cancel()
    print('DONE solutions',len(sols),'unique',len(set(sols)),'nodes',nodes,'elapsed',round(time.time()-t0,3),flush=True)
    # convert to full masks and save
    fulls=[]
    for sel in sols:
        m=sum(1<<l for l in C4)
        x=sel
        while x:
            lb=x&-x; j=lb.bit_length()-1; x^=lb; m|=1<<cand[j]
        fulls.append(f'{m:0100x}')
    with open(HERE/'enum_solutions.txt','w') as f:
        for h in fulls: f.write(h+'\n')
    json.dump(dict(solutions=len(fulls),unique=len(set(fulls)),nodes=nodes,elapsed=round(time.time()-t0,3)),open(HERE/'enum_run.json','w'),indent=1)
    print('saved',len(fulls),'unique',len(set(fulls)))
