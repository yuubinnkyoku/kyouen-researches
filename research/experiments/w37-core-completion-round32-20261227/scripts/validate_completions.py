#!/usr/bin/env python3
"""Independent geometry validation + membership diagnostics for residual completions found by CP-SAT."""
from __future__ import annotations
import json, sys, hashlib, time
from pathlib import Path
from collections import Counter
import numpy as np
ROOT = Path(__file__).resolve().parents[3]; EXP = ROOT / "research/experiments"; HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206")); sys.path.insert(0, str(EXP / "w37-drat-a20-round29-20261227"))
import common
pts, lines, through, pop = common.get_geom()
A = np.zeros((400,400), dtype=np.uint8)
for li,L in enumerate(lines):
    for p in L: A[p,li]=1
oc=json.loads((EXP/'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
masks=[int(h,16) for h in oc['mask_hex']]; known={m:i for i,m in enumerate(masks)}
wj=json.loads((EXP/'w37-covertrade-catalogue-round31-20261227/witnesses.json').read_text())
ws={w['overlap']:w for w in wj['witnesses']}
lp=np.load(EXP/'w37-bminus-round24-20261227/out/line_perm_B.npy').astype(int)
assert np.array_equal(lp[lp],np.arange(400))
# line adjacency bitsets from point incidence
adj=[0]*400
for p in range(400):
    for l in through[p]: adj[l] |= sum(1<<m for m in through[p] if m!=l)
assert all(a.bit_count()==56 for a in adj)
def lines_of(m): return [l for l in range(400) if (m>>l)&1]
def permute_mask(m,perm):
    out=0
    for l in lines_of(m): out |= 1<<int(perm[l])
    return out
def profile(m):
    L=lines_of(m); hist=Counter()
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            a,b=L[i],L[j]
            if (adj[a]>>b)&1: continue  # intersecting pair ignored
            hist[(adj[a]&adj[b]&m).bit_count()]+=1
    return {str(k):hist[k] for k in sorted(hist)}
def validate_X(c,w,X):
    s,t=masks[w['s_index']],masks[w['t_index']]; C=s&t; r=100-c
    assert C.bit_count()==c==w['overlap']; assert len(X)==len(set(X))==r
    assert all(0<=l<400 for l in X); assert not(set(X)&set(lines_of(C)))
    U=C
    for l in X: U |= 1<<l
    assert U.bit_count()==100
    # manual load computation from geometry tuples
    loads=[0]*400
    for l in lines_of(U):
        for p in lines[l]: loads[p]+=1
    manual_ok=(len(loads)==400 and min(loads)==max(loads)==2)
    # matrix check independently
    A_ok=np.array_equal(A[:,lines_of(U)].sum(axis=1).astype(int),np.full(400,2))
    # residual check: loads of X equal d
    incC=A[:,lines_of(C)].sum(axis=1).astype(int); d=2-incC
    res_ok=np.array_equal(A[:,sorted(X)].sum(axis=1).astype(int),d)
    ki=known.get(U,-1)
    bs=permute_mask(U,lp); bfix=(bs==U)
    # B-pair diagnostics
    fixed=[l for l in range(400) if lp[l]==l]
    both=sum(1 for l in fixed if (U>>l)&1)
    mixed=0; pairs_both=0; pairs_neither=0
    for l in range(400):
        if lp[l]>l:
            a=(U>>l)&1; b=(U>>int(lp[l]))&1
            if a!=b: mixed+=1
            elif a: pairs_both+=1
            else: pairs_neither+=1
    P=masks[w['t_index']]&~C; N=masks[w['s_index']]&~C
    Xm=sum(1<<l for l in X)
    return dict(c=c,pair=[w['s_index'],w['t_index']],r=r,X=X,U_hex=f'{U:0100x}',U_lines=lines_of(U),
                distinct=len(set(lines_of(U)))==100,size100=U.bit_count()==100,
                manual_load_ok=manual_ok,matrix_load_ok=bool(A_ok),residual_load_ok=bool(res_ok),
                equals_known_residual_X=[('Ns=s\\C' if Xm==N else None) if Xm==N else ('Pt=t\\C' if Xm==P else None)][0],
                known10080_index=ki,known10080_member=ki>=0,
                b_fixed=bool(bfix),b_fixed_lines_selected=both,b_mixed_pairs=mixed,b_pairs_both=pairs_both,b_pairs_neither=pairs_neither,
                profile_skew_cn=profile(U) if ki<0 else None)
def main():
    files=[HERE/'results'/'third_top10_enum_60s.json',HERE/'results'/'third_remaining59_enum_15s.json']
    records=[]; outside=[]
    for fn in files:
        if not fn.exists(): continue
        d=json.loads(fn.read_text())
        for res in d['results']:
            c=res['c']; w=ws[c]
            for X in res['solutions']:
                v=validate_X(c,w,X); v['source_file']=fn.name; v['source_status']=res['status']; v['enumeration_complete']=res.get('enumeration_complete')
                records.append(v)
                if not v['known10080_member']:
                    outside.append(v)
                    print('OUTSIDE known10080:',c,'pair',v['pair'],'bfix',v['b_fixed'],'hex',v['U_hex'][:24]+'...', 'X',X)
                elif v['equals_known_residual_X'] is None:
                    print('THIRD but IN known10080:',c,'pair',v['pair'],'known idx',v['known10080_index'],'bfix',v['b_fixed'],'hex',v['U_hex'][:24]+'...')
                else:
                    print('known residual:',c,v['equals_known_residual_X'],'known idx',v['known10080_index'])
    out=dict(records=records,outside_known_count=len(outside))
    (HERE/'results'/'validation_raw.json').write_text(json.dumps(out,indent=1)+'\n')
    print('total records',len(records),'outside known10080',len(outside))
if __name__=='__main__': main()
