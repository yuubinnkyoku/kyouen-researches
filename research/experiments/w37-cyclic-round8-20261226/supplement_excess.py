import sys,json,time,base64,numpy as np
sys.path.insert(0,'scratch/cyclic-round8'); import common
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix,hstack,vstack
lines,through,perms,adj=common.load_tools()
def solveE(sizes,A,tl):
 m=len(sizes); n=m+400
 c=np.r_[np.zeros(m),np.ones(400)]; integrality=np.r_[np.ones(m),np.zeros(400)]
 lb=np.zeros(n); ub=np.r_[np.ones(m),np.full(400,6.0)]
 AT=A.T.astype(float); I=np.eye(400)
 rows=[csr_matrix(np.r_[sizes.astype(float),np.zeros(400)][None,:]),hstack([csr_matrix(AT),csr_matrix(-I)])]
 M=vstack(rows,format='csc'); rlb=np.r_[100.0,np.full(400,-np.inf)]; rub=np.r_[100.0,np.full(400,2.0)]
 t=time.time(); res=milp(c,integrality=integrality,bounds=Bounds(lb,ub),constraints=LinearConstraint(M,rlb,rub),options={'time_limit':tl,'mip_rel_gap':0.0,'presolve':True})
 out={'status':int(res.status),'excess_objective':None if res.fun is None else float(res.fun),'defect_objective':None if res.fun is None else round(2*res.fun,6),'dual_defect':None if getattr(res,'mip_dual_bound',None) is None else round(2*res.mip_dual_bound,6),'seconds':round(time.time()-t,3)}
 if res.x is not None:
  sel=[i for i in range(m) if res.x[i]>0.5]; loads=A[sel].sum(axis=0); out['selected_orbits']=sel; out['total_size']=int(sum(int(sizes[i]) for i in sel)); out['defect_independent']=int(np.abs(loads-2).sum()); out['excess_independent']=int(np.maximum(loads-2,0).sum()); out['load_profile']={str(k):int((loads==k).sum()) for k in sorted(set(int(v) for v in loads))}
 return out
recs=[json.loads(l) for l in open('scratch/cyclic-round8/output/pilot_raw.jsonl')]
rows=[]
for r in recs:
 if r['idx'] not in [7,9,14,16,17,18,19,20,22,23,26]: continue
 g=np.frombuffer(base64.b64decode(r['g_int16_b64']),dtype='<i2').astype(int)
 order,cycles=common.order_and_cycles(g); sizes=np.asarray([len(c) for c in cycles]); _,A=common.orbit_matrix(cycles,lines)
 res=solveE(sizes,A,3.0); rows.append({'idx':r['idx'],'order':int(order),'n_orbits':len(cycles),'orbit_size_hist':r['orbit_size_hist'],'original_pilot':{'solve_status':r['solve_status'],'reported_defect':r.get('reported_defect'),'milp_seconds':r.get('milp_seconds')},'excess_formulation':res}); print(r['idx'],order,res.get('status'),res.get('defect_objective'),res.get('defect_independent'),flush=True)
common.save_json('scratch/cyclic-round8/output/supplement_excess_resolves.json',{'note':'Excess formulation E=sum_p max(0,load_p-2); defect=2E; time_limit=3s for the 11 pilot cases that were time_limit/one optimal; same stored g replayed. Status 0=optimal,1=time limit.','rows':rows})
