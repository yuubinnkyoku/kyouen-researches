import sys,time,json
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
cl,meta=encode.build_instance(23,0,"mtotalizer")
print('target',meta['nv'],len(cl),'C12',len(meta['C12']),'base vars',meta['base_nv'],flush=True)
t=time.time()
with Cadical195(bootstrap_with=cl) as s:
    r=s.solve()
    dt=time.time()-t
    print('target solve',r,'time',dt,flush=True)
    print('stats',s.accum_stats(),flush=True)
    if r:
        P,N=encode.decode_model(s.get_model(),meta); print(P,N)
