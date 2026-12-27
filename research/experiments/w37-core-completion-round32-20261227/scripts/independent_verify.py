#!/usr/bin/env python3
"""Clean-room re-verification of task-152 completions using tracked wplane.build(7), tracked N/H, orbit JSON."""
from __future__ import annotations
import hashlib, json, sys, time
from pathlib import Path
from collections import Counter
import numpy as np
HERE=Path(__file__).resolve().parents[1]; ROOT=Path(__file__).resolve().parents[3]; EXP=ROOT/'research/experiments'
sys.path.insert(0,str(EXP/'w37-3ovoid-plane-20261205')); sys.path.insert(0,str(EXP/'w37-quotient-exact-20261206')); sys.path.insert(0,str(EXP/'w37-drat-a20-round29-20261227'))
import wplane, common
R24=EXP/'w37-bminus-round24-20261227'/'out'
def sha(b): return hashlib.sha256(b).hexdigest()
t0=time.time()
geom=wplane.build(7)
wlines=[tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]; wthrough=geom['lines_through']
assert len(wlines)==400 and all(len(L)==8 for L in wlines) and all(len(wthrough[p])==8 for p in range(400))
Nw=np.zeros((400,400),dtype=np.uint8)
for p in range(400):
    for l in wthrough[p]: Nw[p,l]=1
Ntr=np.load(R24/'N.npy'); Htr=np.load(R24/'H.npy')
assert np.array_equal(Nw,Ntr.astype(np.uint8))
pts,clines,cthrough,_=common.get_geom(); assert wlines==[tuple(sorted(L)) for L in clines]
Hcalc=(Nw.T.astype(np.int16)@Nw.astype(np.int16)>0).astype(np.int8)-np.eye(400,dtype=np.int8)
assert np.array_equal(Htr,Hcalc)
oc=json.loads((EXP/'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text()); masks=[int(h,16) for h in oc['mask_hex']]; known={m:i for i,m in enumerate(masks)}
wj=json.loads((EXP/'w37-covertrade-catalogue-round31-20261227/witnesses.json').read_text()); ws={w['overlap']:w for w in wj['witnesses']}
lp=np.load(R24/'line_perm_B.npy').astype(int)
def lines_of(m): return [l for l in range(400) if (m>>l)&1]
def loads_manual(U):
    load=[0]*400
    for l in lines_of(U):
        for p in wlines[l]: load[p]+=1
    return load
inp=HERE/'results'
candd=json.loads((inp/'candidates_new_explicit.json').read_text()); cand=candd['candidates']; assert len(cand)==3
known_other=json.loads((inp/'additional_known10080_completions.json').read_text())['completions']; assert len(known_other)==9
source=json.loads((inp/'status_by_core.json').read_text())['rows']; byc={r['c']:r for r in source}
# source hashes
hashes={str(p.relative_to(ROOT)).replace('\\','/'):sha(p.read_bytes()) for p in [inp/'candidates_new_explicit.json',inp/'additional_known10080_completions.json',inp/'status_by_core.json',inp/'status_by_core.tsv',inp/'validation_raw.json']}
verified=[]
for r in cand:
    c=r['c']; w=ws[c]; U=int(r['U_hex'],16); L=lines_of(U); C=masks[w['s_index']]&masks[w['t_index']]
    checks={}
    checks['size']=len(L)==100; checks['distinct']=len(set(L))==100
    checks['contains_core']=all(l in L for l in lines_of(C))
    checks['X_equals_UminusC']=sorted(set(L)-set(lines_of(C)))==sorted(r['X'])
    checks['manual_load_all2']=loads_manual(U)==[2]*400
    checks['trackedN_load_all2']=bool(np.all(Ntr[:,L].astype(int).sum(axis=1)==2))
    checks['outside_literal_known10080']=U not in known
    checks['matches_mask_sha256']=sha(U.to_bytes(50,'little'))==r['mask_sha256']
    checks['b_fixed_false']=not all((U>>l)&1==(U>>int(lp[l]))&1 for l in range(400))
    # profile skew CN
    adj=[0]*400
    for p in range(400):
        for l in wthrough[p]: adj[l]|=sum(1<<m for m in wthrough[p] if m!=l)
    hist=Counter()
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            a,b=L[i],L[j]
            if (adj[a]>>b)&1: continue
            hist[(adj[a]&adj[b]&U).bit_count()]+=1
    prof={str(k):hist[k] for k in sorted(hist)}
    checks['profile_H_A_exact']=prof=={'0':2356,'1':1664,'2':456,'3':72,'4':2}
    wm=r['known1428_membership']; term=wm['terminal_lines']; tm=sum(1<<l for l in term)
    checks['walk_positive']=wm['hit_step']>0; checks['terminal_size100_distinct']=len(set(term))==100 and len(term)==100
    checks['terminal_manual_load_all2']=loads_manual(tm)==[2]*400
    known1428=set(x.strip() for x in (EXP/'w37-orbit-flips-round27-20261227'/'out'/'known1428_hex.txt').read_text().splitlines() if x.strip())
    checks['terminal_literal_in_known1428']=f'{tm:0100x}' in known1428
    assert all(checks.values()),(c,checks)
    verified.append(dict(c=c,lex_pair=r['pair'],U_hex=r['U_hex'],mask_sha256=r['mask_sha256'],in_known1428_orbit=True,hit_step=wm['hit_step'],checks=checks))
for k in known_other:
    U=int(k['U_hex'],16); L=lines_of(U); C=masks[ws[k['c']]['s_index']]&masks[ws[k['c']]['t_index']]
    checks=dict(size=len(L)==100,distinct=len(set(L))==100,contains_core=all(l in L for l in lines_of(C)),manual_load_all2=loads_manual(U)==[2]*400,trackedN_load_all2=bool(np.all(Ntr[:,L].astype(int).sum(axis=1)==2)),literal_known10080=U in known and known[U]==k['known10080_index'],matches_mask_sha256=sha(U.to_bytes(50,'little'))==k['mask_sha256'])
    assert all(checks.values()),(k,checks)
    verified.append(dict(c=k['c'],lex_pair=k['lex_pair'],known10080_index=k['known10080_index'],U_hex=k['U_hex'],mask_sha256=k['mask_sha256'],checks=checks))
# controls crosscheck: for every core, both known residuals appear as cover solutions in clean-room geometry
for c,row in byc.items():
    w=ws[c]; s=masks[w['s_index']]&~0; t=masks[w['t_index']]; C=s&t
    for R in row['known_residuals']:
        U=C|sum(1<<l for l in R); L=lines_of(U)
        assert len(L)==100 and len(set(L))==100 and loads_manual(U)==[2]*400 and U in known
out=dict(verified=True,candidates_verified=len(cand),additional_known10080_verified=len(known_other),controls_known_residuals_crosschecked=69*2,
         geometry_routes=['wplane.build(7) iso_lines/lines_through clean-room','quotient/common.get_geom','tracked N.npy=wplane incidence','tracked H.npy=wplane intersection'],elapsed_s=round(time.time()-t0,3),output_hashes=hashes,records=verified)
(inp/'independent_verification.json').write_text(json.dumps(out,indent=1)+'\n')
print('verified candidates',len(cand),'known_other',len(known_other),'controls',69*2,'elapsed',out['elapsed_s'],'all checks true')
