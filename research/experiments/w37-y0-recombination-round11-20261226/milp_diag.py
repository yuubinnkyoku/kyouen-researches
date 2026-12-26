import gzip,json,numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csc_matrix
ROOT='.'
geo=json.load(open('research/experiments/w37-m4-local-round6-20261226/geometry.json')); lines=[tuple(x) for x in geo['lines']]
y0=0
for l in json.load(open('research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json'))['solution']: y0|=1<<l
def lines_of(m):
 out=[]
 while m:
  b=m&-m; out.append(b.bit_length()-1); m^=b
 return out
masks=[]
with gzip.open('scratch/y0-recomb-round11/output/all_masks_hex.txt.gz','rt') as f:
 for line in f: _,_,hx=line.split(); masks.append(int(hx,16))
pairs=[json.loads(x) for x in gzip.open('scratch/y0-recomb-round11/output/or_full_noncomp_pairs.jsonl.gz','rt')]
pr=pairs[0]; P,Q=masks[pr['i']],masks[pr['j']]
left=lines_of(P&~Q); right=lines_of(Q&~P); nL=len(left); n=2*nL
rows=[];cols=[];vals=[]
for c,l in enumerate(left):
 for p in lines[l]: rows.append(p);cols.append(c);vals.append(1.)
for c,l in enumerate(right):
 for p in lines[l]: rows.append(p);cols.append(nL+c);vals.append(-1.)
A=csc_matrix((vals,(rows,cols)),shape=(400,n))
def solve(name,lb,ub,obj=None):
 r=milp(c=np.ones(n) if obj is None else obj,integrality=np.ones(n),bounds=Bounds(lb,ub),constraints=LinearConstraint(A,np.zeros(400),np.zeros(400)),options=dict(time_limit=10))
 print(name, r.status, r.message, r.fun, None if r.x is None else (int(round(r.x[:nL].sum())),int(round(r.x[nL:].sum()))))
 return r
solve('all free',np.zeros(n),np.ones(n))
# forced adds only
lb=np.zeros(n); ub=np.ones(n)
for c,l in enumerate(right):
 if (y0>>l)&1: lb[nL+c]=1.
solve('force add right Y0 only',lb,ub)
# forced keep left only
lb=np.zeros(n); ub=np.ones(n)
for c,l in enumerate(left):
 if (y0>>l)&1: ub[c]=0.
solve('force keep left Y0 only',lb,ub)
# both
for c,l in enumerate(right):
 if (y0>>l)&1: lb[nL+c]=1.
solve('both',lb,ub)
print('left Y0',sum(1 for l in left if (y0>>l)&1),'right Y0',sum(1 for l in right if (y0>>l)&1))
print('Y0 common',(y0&P&Q).bit_count(),'missing',((y0&~(P|Q))).bit_count())
