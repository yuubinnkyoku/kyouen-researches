import sys,time,json,collections,os
from pathlib import Path
sys.path.insert(0,'scratch/c5-sieve-round39'); import common
from pysat.formula import CNF
from pysat.solvers import Solver
tag=sys.argv[1]; name=sys.argv[2]; seed=sys.argv[3]; outdir=Path(sys.argv[4]); cnfpath=sys.argv[5] if len(sys.argv)>5 else 'scratch/c5-sieve-round39/cnf_full_anchor.cnf'
HERE=Path('scratch/c5-sieve-round39').resolve()
meta=json.loads((HERE/'full_cnf_meta.json').read_text()); free=meta['free_lines']
t0=time.time(); out=outdir/f'{tag}.json'
res=dict(tag=tag,solver=name,seed=seed,status='STARTED')
try:
 cnf=CNF(from_file=cnfpath)
 s=Solver(name=name,bootstrap_with=cnf,use_timer=True)
 res['loaded_s']=round(time.time()-t0,3)
 if seed not in ('default',''):
  try:s.configure({'seed':int(seed)})
  except Exception as e: res['seed_note']=str(e)
 try:
  sat=s.solve()
  res['sat_bool']=bool(sat); res['status']='SAT' if sat else 'UNSAT'
  if sat:
   model=s.get_model(); P=sorted([free[i] for i,v in enumerate(model) if v>0])+common.ANCHOR
   ok,info=common.verify_cover(P)
   P=sorted(P)
   res['verify_ok']=ok; res['verify_info']=info; res['lines']=P
   if ok:
    (HERE/'CANDIDATE.json').write_text(json.dumps(dict(lines=P,info=info,tag=tag),indent=2)+'\n')
   res['elapsed_s']=round(time.time()-t0,3)
  res['elapsed_s']=round(time.time()-t0,3)
  try:
   st=s.accum_stats(); res['stats']={k:int(v) if isinstance(v,(int,float)) else str(v) for k,v in st.items()}
  except Exception as e:res['stats_note']=str(e)
 except Exception as e:
  res['status']='ERROR'; res['error']=repr(e); res['elapsed_s']=round(time.time()-t0,3)
 try:s.delete()
 except:pass
except Exception as e:
 res['status']='CRASH';res['error']=repr(e);res['elapsed_s']=round(time.time()-t0,3)
out.write_text(json.dumps(res,indent=2)+'\n')
print(tag,res['status'],res.get('elapsed_s'),flush=True)
