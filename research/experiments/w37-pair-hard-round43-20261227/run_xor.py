import sys, os, time, json, argparse
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from cpsat_probe import rows
from lib_residual import analyze, load_masks
from ortools.sat.python import cp_model
ap=argparse.ArgumentParser(); ap.add_argument('idx',type=int); ap.add_argument('tlim',type=float); ap.add_argument('--workers',type=int,default=1); ap.add_argument('--seed',type=int,default=1)
ap.add_argument('--lin',type=int,default=0); ap.add_argument('--presolve',type=int,default=0); ap.add_argument('--sym',type=int,default=1)
ap.add_argument('--xor',type=int,default=0); ap.add_argument('--paritytype',type=int,default=0); ap.add_argument('--outdir',default=''); ap.add_argument('--tag',default='')
a=ap.parse_args()
outdir=os.path.abspath(a.outdir or os.path.join(HERE,'runs',f'idx{a.idx}_{a.tag}')); os.makedirs(outdir,exist_ok=True); os.chdir(outdir)
r=rows[a.idx]
A=analyze(); lines=A['lines']; cand=A['cand']; dem=A['dem']; pvs=[j for j,l in A['pair_vars']]
inc=[[] for _ in range(400)]
for j,l in enumerate(cand):
    for p in lines[l]: inc[p].append(j)
m=cp_model.CpModel(); x=[m.NewBoolVar(f'x{j}') for j in range(372)]
for p in range(400):
    if dem[p]: m.Add(sum(x[j] for j in inc[p]) == int(dem[p]))
for i,j in enumerate(pvs): m.Add(x[j] == ((r['mask']>>i)&1))
# XOR basis construction over F2
pts=[p for p in range(400) if dem[p]>0]
basis={}
for p in pts:
    mask=0
    for j in inc[p]: mask ^= (1<<j)
    rh=dem[p]&1
    while mask:
        piv=mask.bit_length()-1
        if piv in basis:
            bm,br=basis[piv]; mask^=bm; rh^=br
        else:
            basis[piv]=(mask,rh); break
    else:
        if rh: raise RuntimeError('inconsistent mod2')
xorbasis=[basis[k] for k in sorted(basis,reverse=True)]
if a.xor in (1,3):
    tvar=m.NewBoolVar('TRUE_CONST'); m.Add(tvar==1)
    for bm,rh in xorbasis:
        lits=[x[j] for j in range(372) if (bm>>j)&1]
        # AddBoolXOr requires ODD count of true literals.
        if rh: m.AddBoolXOr(lits+[tvar.Not()])
        else: m.AddBoolXOr(lits+[tvar])
if a.xor in (2,3):
    tvar2=m.NewBoolVar('TRUE_CONST2'); m.Add(tvar2==1)
    for p in range(400):
        if dem[p]:
            lits=[x[j] for j in inc[p]]
            if dem[p]&1: m.AddBoolXOr(lits+[tvar2.Not()])
            else: m.AddBoolXOr(lits+[tvar2])
if a.paritytype:
    D2=set(A['D2']); pair_pts={q:set(lines[cand[q]]) for q in pvs}
    EAg=[];EBg=[];Zg=[]
    for j,l in A['neut_vars']:
        ptset=set(lines[l])&D2
        met=tuple(sorted(i for i,q in enumerate(pvs) if ptset&pair_pts[q]))
        if len(met)==0: Zg.append(j)
        elif len(met)==2: (EAg if met[0]<6 else EBg).append(j)
    for name,grp in [('EA',EAg),('EB',EBg),('Z',Zg)]:
        y=m.NewIntVar(0,len(grp),'Y'+name); m.Add(y==sum(x[j] for j in grp)); m.AddModuloEquality(0,y,2)
s=cp_model.CpSolver(); p=s.parameters
p.max_time_in_seconds=a.tlim; p.num_search_workers=a.workers; p.random_seed=a.seed
p.cp_model_presolve=bool(a.presolve); p.linearization_level=a.lin; p.symmetry_level=a.sym
p.log_search_progress=True; p.log_to_stdout=True
t=time.time(); st=s.Solve(m); dt=time.time()-t
res=dict(idx=a.idx,k=r['k'],mask=r['mask'],pairs=r['pairs'],status=s.StatusName(st),dt=dt,branches=s.NumBranches(),conflicts=s.NumConflicts(),workers=a.workers,seed=a.seed,tlim=a.tlim,lin=a.lin,presolve=a.presolve,sym=a.sym,xor=a.xor,paritytype=a.paritytype,tag=a.tag)
print('RESULT_JSON',json.dumps(res),flush=True)
json.dump(res,open(os.path.join(outdir,'result.json'),'w'),indent=1)
if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
    sel=[j for j in range(372) if s.Value(x[j])]
    json.dump(dict(idx=a.idx,mask=r['mask'],sel=sel),open(os.path.join(outdir,'solution.json'),'w'))
