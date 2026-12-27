import sys,time,json,hashlib
sys.path.insert(0, r".")
import encode, encode_worker_snapshot as snap
from pysat.solvers import Cadical195
# 1. target23 optimized encoder identical to running-worker snapshot on sample indices
for idx in (0,1,100,7890,16806):
    cl,meta=encode.build_instance(23,idx,"mtotalizer")
    cl0,meta0=snap.build_instance(23,idx,"mtotalizer")
    same=(cl==cl0 and meta["nv"]==meta0["nv"] and meta["base_nv"]==meta0["base_nv"])
    print('idx',idx,'same_as_worker_snapshot',same,'nv',meta['nv'],'clauses',len(cl),'m',meta['c12_count'])
    assert same
# 2. a24 positive control with final optimized encoder
cl,meta=encode.build_instance(24,7890,"mtotalizer")
print('a24 control m',meta['c12_count'],'nv',meta['nv'],'clauses',len(cl))
t=time.time(); s=Cadical195(bootstrap_with=cl); r=s.solve(); dt=time.time()-t
print('a24 solve',r,'wall',round(dt,3),'stats',s.accum_stats())
assert r is True
P,N=encode.decode_model(s.get_model(),meta); s.delete()
print('P',P); print('N',N)
open('control_a24_idx7890_verify_input.json','w').write(json.dumps({'idx':7890,'crossers':meta['crossers'],'P':P,'N':N})+'\n')
# 3. tracked round25 FOUND witness: force x/y projection as assumptions, expect SAT
found=json.load(open(r"../../research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json"))
Pset=set(found['P']); Nset=set(found['N']); cross=set(found['crossers'])
assumps=[]
for k,v in meta['xvar'].items():
    l=int(k); assumps.append(v if l in Pset else -v)
for k,v in meta['yvar'].items():
    l=int(k); assumps.append(v if l in Nset else -v)
s=Cadical195(bootstrap_with=cl); r=s.solve(assumptions=assumps)
print('tracked round25 a24 witness accepted under forced projection:',r)
if r:
    Pr,Nr=encode.decode_model(s.get_model(),meta)
    print('projected equals tracked P,N sets:',set(Pr)==Pset,set(Nr)==Nset)
s.delete()
assert r is True
