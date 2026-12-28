import os, json, glob, time, collections
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
R42=os.path.join(ROOT,'research','experiments','w37-pair-decomposition-round42-20261227')
HARD=[3,5,6,8,9,14,15,17,19,20,21,23,27,31,32,33,34,42,43]
orbits=[]
for line in open(os.path.join(HERE,'root_pair_orbits.tsv')):
    p=line.rstrip('\n').split('\t'); orbits.append(dict(idx=int(p[0]),k=int(p[1]),mask=int(p[2]),pairs=[int(x) for x in p[3].split(',') if x!=''],orbit_size=int(p[4]),known=bool(int(p[5])),known_count=int(p[6])))
# round42 statuses
r42={}
for fn,label in [('cpsat_batch_t4_results.json','t4'),('cpsat_batch_t15_results.json','t15'),('cpsat_batch_results.json','t30')]:
    d=json.load(open(os.path.join(R42,fn)))
    for r in d['results']:
        r42[r['idx']]=dict(status=r['status'],dt=r['dt'],branches=r['branches'],conflicts=r['conflicts'],tlim=d.get('tlim'),pass_=label)
# our runs
def load_run(rel, tag, idx, tlim, cfg):
    rp=os.path.join(HERE,'runs',rel,f'idx{idx}','result.json')
    if not os.path.exists(rp): return None
    r=json.load(open(rp))
    return dict(run=tag,status=r['status'],dt=r['dt'],branches=r['branches'],conflicts=r['conflicts'],tlim=r.get('tlim',tlim),workers=r.get('workers'),seed=r.get('seed'),lin=r.get('lin'),presolve=r.get('presolve'),sym=r.get('sym'),xor=r.get('xor'),paritytype=r.get('paritytype'),extra=r.get('extra'))
runs_by={i:[] for i in HARD}
def add(rel,tag,tlim,cfg):
    for i in HARD:
        r=load_run(rel,tag,i,tlim,cfg)
        if r: runs_by[i].append(r)
add('long1_lin0','lin0_p0_sym1_180',180,'cp_model_presolve=0,lin=0,sym=1,w=1,seed=1')
add('lin1_default_540','lin1_default_540',540,'cp_model_presolve=1,lin=1,sym=2,w=1,seed=1 (default)')
for rel,tag,tl in [('lin1_final_s2_780','lin1_final_s2_780',780),('lin1_final_s3_780','lin1_final_s3_780',780),('lin1_final_w4_780','lin1_final_w4_780',780),('lin1_final_s2_900','lin1_final_s2_900',900),('lin1_final_s3_900','lin1_final_s3_900',900),('lin1_final_w4_900','lin1_final_w4_900',900)]:
    add(rel,tag,tl,'')
out_by={}
for i in HARD:
    o=orbits[i]; rr=r42.get(i)
    runs=runs_by[i]
    for r in runs:
        # attach cfg from directory name
        if r['run'].startswith('lin1_final_s2'): r['cfg']='cp_model_presolve=1,lin=1,sym=2,w=1,seed=2'
        elif r['run'].startswith('lin1_final_s3'): r['cfg']='cp_model_presolve=1,lin=1,sym=2,w=1,seed=3'
        elif r['run'].startswith('lin1_final_w4'): r['cfg']='cp_model_presolve=1,lin=1,sym=2,w=4,seed=1'
        elif r['run']=='long1_lin0': r['cfg']='cp_model_presolve=0,lin=0,sym=1,w=1,seed=1'
        elif r['run']=='lin1_default_540': r['cfg']='cp_model_presolve=1,lin=1,sym=2,w=1,seed=1'
    inf=[r for r in runs if r['status']=='INFEASIBLE']
    feas=[r for r in runs if r['status'] in ('FEASIBLE','OPTIMAL')]
    if inf:
        best=min(inf,key=lambda r:r['dt']); final='INFEASIBLE'
    elif feas:
        final='FEASIBLE'
    else:
        final='UNKNOWN'; best=max(runs,key=lambda r:r['tlim']*r['workers']) if runs else None
    out_by[str(i)]=dict(idx=i,k=o['k'],mask=o['mask'],pairs=o['pairs'],orbit_size=o['orbit_size'],round42=rr,final_status=final,closed_by=('round42' if rr and rr['status']=='INFEASIBLE' else ('round43_'+best['run'] if final=='INFEASIBLE' else None)),best_infeasible=(dict(run=best['run'],dt=best['dt'],branches=best['branches'],conflicts=best['conflicts'],cfg=best['cfg']) if final=='INFEASIBLE' else None),runs=runs)
allruns={}
for rel,tag in [('long1_lin0','long1_lin0'),('lin1_default_540','lin1_default_540')]:
    pass
# include all104 round42 table
all104=[]
for i,o in enumerate(orbits):
    if not o['known']:
        rr=r42.get(i,{})
        all104.append(dict(idx=i,k=o['k'],mask=o['mask'],orbit_size=o['orbit_size'],round42_status=rr.get('status'),round42_dt=rr.get('dt'),round42_branches=rr.get('branches'),round42_conflicts=rr.get('conflicts'),round43_final_status=out_by.get(str(i),{}).get('final_status','not_attacked')) )
def wsum(lst): return sum(o['orbit_size'] for o in lst)
exc=[o for o in orbits if not o['known']]
r42inf=[o for o in exc if r42[o['idx']]['status']=='INFEASIBLE']
newinf=[o for o in exc if out_by.get(str(o['idx']),{}).get('final_status')=='INFEASIBLE']
totalinf=[o for o in exc if r42[o['idx']]['status']=='INFEASIBLE' or out_by.get(str(o['idx']),{}).get('final_status')=='INFEASIBLE']
rem=[o for o in exc if not (r42[o['idx']]['status']=='INFEASIBLE' or out_by.get(str(o['idx']),{}).get('final_status')=='INFEASIBLE')]
summary=dict(task='task-205 Round43 remaining19 excluded pair-subset H-orbits',generated_at=time.strftime('%Y-%m-%d %H:%M:%S'),inputs=dict(residual_cnf_sha256='cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd',orbits='root_pair_orbits.tsv reconstructed from tracked research/experiments/w37-known-anchor-census-round41-20261227/pairline_orbit_census_round42.tsv',solver='ortools 9.15.6755 CP-SAT'),hard19=out_by,totals=dict(excluded_orbits=len(exc),excluded_weight=wsum(exc),round42_infeasible_orbits=len(r42inf),round42_infeasible_weight=wsum(r42inf),round43_new_infeasible_orbits=len(newinf),round43_new_infeasible_weight=wsum(newinf),combined_infeasible_orbits=len(totalinf),combined_infeasible_weight=wsum(totalinf),combined_infeasible_pct=round(100*wsum(totalinf)/wsum(exc),3),remaining_orbits=[o['idx'] for o in rem],remaining_weight=wsum(rem),weighted_by_k=dict(round43_new=[(o['idx'],o['k'],o['orbit_size']) for o in newinf],remaining=[(o['idx'],o['k'],o['orbit_size']) for o in rem])),all104=all104)
json.dump(summary,open(os.path.join(HERE,'summary_all19.json'),'w'),indent=1)
print('written summary_all19.json')
print('r42 inf',len(r42inf),wsum(r42inf),'new',len(newinf),wsum(newinf),'combined',len(totalinf),wsum(totalinf),'rem',[o['idx'] for o in rem],wsum(rem))
for i in HARD:
    e=out_by[str(i)]
    print(i,'k',e['k'],'size',e['orbit_size'],'r42',e['round42']['status'],'final',e['final_status'],'closedby',e['closed_by'],'best',e['best_infeasible'])
print('FINAL RUNS SO FAR:')
for r in sorted(glob.glob(os.path.join(HERE,'runs','lin1_final*','idx*','result.json'))):
    j=json.load(open(r)); print(r.split('runs')[-1],j['status'],round(j['dt'],1),j['branches'],j['conflicts'])
