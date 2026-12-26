import json,glob,os
from pathlib import Path
HERE=Path('scratch/neardefect-round10')
H_hex='0x51081092252050062144228068034026114110434030c0482604600682284110608a289100c48201a0a202a1128c10891148'
m=int(H_hex,16)
p=json.load(open(HERE/'pseudo1428_masks.json'))
masks=[int(x,16) for x in p['mask_hex']]
print('known1428 n',len(masks),'direct membership',m in set(masks))
# round6 candidates
cands=glob.glob('research/experiments/w37-new2covers-round6-20261226/candidates_round6/*.json')
print('round6 cand files',len(cands))
d=json.load(open(cands[0])); print('keys',list(d.keys()))
hits=[]
for fn in cands:
    r=json.load(open(fn))
    sol=r.get('solution') or r.get('lines')
    if sol is None: continue
    mm=sum(1<<int(l) for l in sol)
    if mm==m: hits.append(fn)
print('round6 direct membership',hits)
