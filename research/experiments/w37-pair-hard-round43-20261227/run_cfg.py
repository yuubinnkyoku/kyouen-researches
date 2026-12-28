import sys, os, time, json, argparse
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from cpsat_probe import rows, build
from ortools.sat.python import cp_model
ap=argparse.ArgumentParser()
ap.add_argument('idx',type=int); ap.add_argument('tlim',type=float); ap.add_argument('--workers',type=int,default=1); ap.add_argument('--seed',type=int,default=1)
ap.add_argument('--lin',type=int,default=0); ap.add_argument('--presolve',type=int,default=1); ap.add_argument('--sym',type=int,default=2)
ap.add_argument('--drat',type=int,default=0); ap.add_argument('--lrat',type=int,default=0); ap.add_argument('--checkdrat',type=int,default=0)
ap.add_argument('--outdir',default=''); ap.add_argument('--tag',default=''); ap.add_argument('--quietlog',type=int,default=0)
ap.add_argument('--extra',default='{}')
a=ap.parse_args()
outdir=os.path.abspath(a.outdir or os.path.join(HERE,'runs',f'idx{a.idx}'))
os.makedirs(outdir,exist_ok=True); os.chdir(outdir)
r=rows[a.idx]; m,x=build(r['mask'])
s=cp_model.CpSolver(); p=s.parameters
p.max_time_in_seconds=a.tlim; p.num_search_workers=a.workers; p.random_seed=a.seed
p.cp_model_presolve=bool(a.presolve); p.linearization_level=a.lin; p.symmetry_level=a.sym
if a.drat: p.output_drat_proof=True
if a.lrat: p.output_lrat_proof=True
if a.checkdrat: p.check_drat_proof=True
for k,v in json.loads(a.extra).items(): setattr(p,k,v)
p.log_search_progress=True; p.log_to_stdout=True
t=time.time(); st=s.Solve(m); dt=time.time()-t
res=dict(idx=a.idx,k=r['k'],mask=r['mask'],pairs=r['pairs'],status=s.StatusName(st),dt=dt,branches=s.NumBranches(),conflicts=s.NumConflicts(),workers=a.workers,seed=a.seed,tlim=a.tlim,lin=a.lin,presolve=a.presolve,sym=a.sym,extra=a.extra,tag=a.tag)
print('RESULT_JSON',json.dumps(res),flush=True)
json.dump(res,open(os.path.join(outdir,'result.json'),'w'),indent=1)
if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
    sel=[j for j in range(372) if s.Value(x[j])]
    json.dump(dict(idx=a.idx,mask=r['mask'],sel=sel),open(os.path.join(outdir,'solution.json'),'w'))
