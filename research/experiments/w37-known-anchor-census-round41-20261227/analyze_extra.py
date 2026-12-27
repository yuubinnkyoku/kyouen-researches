import json,pathlib,re,struct
from collections import Counter,defaultdict
ROOT=pathlib.Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"); SCR=ROOT/"scratch/known-anchor-gen-round41"; INP=SCR/"inputs"; RESEARCH=ROOT/"research/experiments"
d=json.load(open(INP/"anchor_stats.json"))
def parse_hex(hx): return int(hx,16)
def ls(v): return [l for l in range(400) if (v>>l)&1]
Hraw=(INP/"H_144x400.u16").read_bytes(); H=[list(struct.unpack_from("<400H",Hraw,800*h)) for h in range(144)]
def orbit(v):
    L=ls(v); s=set()
    for h in H:
        m=0
        for l in L: m|=1<<h[l]
        s.add(m)
    return s
def canon(v):
    o=orbit(v); return min(o),len(o)
# generated maps
gen_orbits={int(l.split('\t')[5],16):(l.split('\t')[1],int(l.split('\t')[2])) for l in open(SCR/'generated_orbits.tsv') if not l.startswith('#')}
raw={}
for l in open(SCR/'generated_raw_masks.tsv'):
    if l.startswith('#'): continue
    lab,hx=l.rstrip().split('\t'); raw[int(hx,16)]=lab
# existing reps
base=set()
for l in open(INP/'base_out.tsv'):
    hx=l.split('\t')[1]; base.add(canon(parse_hex(hx))[0])
sat=[json.load(open(RESEARCH/'w37-c4-sat-enum-round40-20261227/summary_final.json'))['main_run']['new_orbits'][i]['full_mask_hex'] for i in range(3)]
for hx in sat: base.add(canon(parse_hex(hx))[0])
cm=[json.loads(x) for x in open(INP/'orbit_solutions.jsonl')]
existing=set(base)|{canon(parse_hex(cm[1]['hex']))[0]}|{canon(parse_hex(hx))[0] for hx in sat}
print('existing',len(existing))
# cpsat models
models=[]
for l in open(RESEARCH/'w37-c4-cpsat-round40-20261227/union_models.tsv'):
    if l.startswith('model'): continue
    hx=l.split('\t')[0]; models.append(parse_hex(hx))
print('cpsat',len(models),len(set(models)))
creps={}
for v in models:
    r,w=canon(v); creps.setdefault(r,w)
print('cpsat distinct H orbits',len(creps),Counter(creps.values()))
print('cpsat in baseline87',sum(r in base for r in creps),'in existing91',sum(r in existing for r in creps),'outside existing',sum(r not in existing for r in creps))
for r,w in sorted(creps.items(),key=lambda kv:(gen_orbits[kv[0]][0],kv[0])):
    print(gen_orbits[r][0], 'w',w, 'baseline' if r in base else ('existing_new' if r in existing else 'OUTSIDE_EXISTING91'), 'rawgenlabel',raw[r], 'hex',f'{r:0100x}'[:24])
# classifier compare
cl={}
for l in open(SCR/'classify_generated_reps.tsv'):
    c=l.rstrip().split('\t'); cl[int(c[0])]=(int(c[1]),c[3],c[4])
rows=[l.rstrip().split('\t') for l in open(SCR/'generated_orbits.tsv') if not l.startswith('#')]
mis=[]
for r in rows:
    i=int(r[0]);lab=r[1]; hx=r[5]
    if cl[i][1]!=lab or cl[i][2]!=hx: mis.append((i,lab,cl[i]))
print('classifier mismatches',len(mis),'max hit step',max(cl[i][0] for i in cl),'min',min(cl[i][0] for i in cl))
print('per label hits',Counter(cl[i][1] for i in cl))
# per-label weight hist
for lab in sorted(set(r[1] for r in rows)):
    rr=[r for r in rows if r[1]==lab]; print(lab,'orbits',len(rr),'weights',dict(sorted(Counter(int(x[2]) for x in rr).items())),'rawsum',sum(int(x[2]) for x in rr))
