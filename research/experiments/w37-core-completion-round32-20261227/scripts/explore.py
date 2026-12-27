import sys, json, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
EXP = ROOT / "research/experiments"
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206"))
(sys.path.insert(0, str(EXP / "w37-drat-a20-round29-20261227")))
import common
pts, lines, through, pop = common.get_geom()
A = np.zeros((400,400), dtype=np.uint8)
for li,L in enumerate(lines):
    for p in L: A[p,li]=1
assert A.sum()==3200
oc=json.loads((EXP/'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
masks=[int(h,16) for h in oc['mask_hex']]
assert len(masks)==10080==len(set(masks))
wj=json.loads((EXP/'w37-covertrade-catalogue-round31-20261227/witnesses.json').read_text())
ws=sorted(wj['witnesses'], key=lambda w:-w['overlap'])
print('overlaps', [w['overlap'] for w in ws])
for w in ws:
    c=w['overlap']; si,ti=w['s_index'],w['t_index']
    s,t=masks[si],masks[ti]
    assert (s&t).bit_count()==c
    assert w['s_mask_hex']==f'{s:0100x}' and w['t_mask_hex']==f'{t:0100x}'
    C=s&t
    Cl=[l for l in range(400) if C>>l&1]
    incC=A[:,Cl].sum(axis=1).astype(int)
    d=2-incC
    assert d.min()>=0 and set(np.unique(incC)) <= {0,1,2}
    Pl=[l for l in range(400) if (s>>l)&1 and not(C>>l&1)]
    Nl=[l for l in range(400) if (t>>l)&1 and not(C>>l&1)]
    # candidates: not core, and no saturated point
    sat = d==0
    bad = (A[sat].sum(axis=0)>0)
    cand = [l for l in range(400) if not(C>>l&1) and not bad[l]]
    # demands
    r=100-c
    assert incC.sum()==8*c and d.sum()==8*r
    # eligible degrees through each active point
    degs=[int(sum(1 for l in through[p] if l in set(cand))) for p in range(400)]
    act=d>0
    # they are candidates not through saturated; all through active pts
    P_ok=all(l in set(cand) for l in Pl); N_ok=all(l in set(cand) for l in Nl)
    # candidate lines point load types
    ltypes={}
    for l in cand:
        key=tuple(sorted(d[p] for p in lines[l]))
        ltypes[key]=ltypes.get(key,0)+1
    print(f"c={c:2d} a={100-c:2d} pair=({si},{ti}) d0/d1/d2={int((d==0).sum())}/{int((d==1).sum())}/{int((d==2).sum())} cand={len(cand)} P/N_elig={P_ok}/{N_ok} active_deg[{min(degs[p] for p in range(400) if act[p])},{max(degs[p] for p in range(400) if act[p])}] ltypes={ltypes}")
