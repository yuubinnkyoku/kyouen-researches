import sys, os, json, collections, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import base_model as M
ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
t0=time.time()
ids=json.load(open(os.path.join(HERE,'line_local_identities.json')))
# build selection matrix
masks=[]
with open(os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv'),encoding='utf-8') as f:
    for ln in f:
        if ln.startswith('#') or not ln.strip(): continue
        _,hx=ln.rstrip('\n').split('\t'); masks.append(int(hx,16))
nm=len(masks)
sel=np.zeros((nm,372),dtype=np.uint8)
for j in range(372):
    bit=M.cand[j]; sel[:,j]=np.array([(m>>bit)&1 for m in masks],dtype=np.uint8)
print('census',nm,'loaded',round(time.time()-t0,2)); sys.stdout.flush()
# family grouping and validation
fam=collections.defaultdict(list)
for c in ids:
    key=(c['jtype'],c['pointclass'],c['npts'])
    fam[key].append(c)
summary={}
failtotal=0
for key,cs in sorted(fam.items()):
    # validate in chunks
    fails=0; dist=collections.Counter()
    for c in cs:
        idx=[int(k) for k in c['w']]; w=np.array([c['w'][str(k)] for k in idx],dtype=np.int32)
        vals=sel[:,idx].astype(np.int32)@w
        bad=int(np.sum(vals!=c['rhs'])); fails+=bad
        dist[int(vals.min())]+=1; dist[int(vals.max())]+=1
        if bad: print('FAIL',key,c['j'])
    famname='%s_%s_%d'%key
    summary[famname]=dict(count=len(cs),evals=len(cs)*nm,failures=fails)
    failtotal+=fails
    print(famname,'count',len(cs),'rhs',cs[0]['rhs'],'evals',len(cs)*nm,'failures',fails); sys.stdout.flush()
print('TOTAL identities',len(ids),'evaluations',len(ids)*nm,'failures',failtotal,'elapsed',round(time.time()-t0,2))
json.dump(dict(census_masks=nm,identities=len(ids),evaluations=len(ids)*nm,total_failures=failtotal,families=summary,elapsed_s=round(time.time()-t0,2)),open(os.path.join(HERE,'newids_validation.json'),'w'),indent=1)
