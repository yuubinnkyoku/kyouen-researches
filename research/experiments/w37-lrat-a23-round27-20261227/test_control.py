import sys,time,json
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
cl,meta=encode.build_instance(24,7890,"mtotalizer")
print('control',meta['nv'],len(cl),'C12',len(meta['C12']),'base vars',meta['base_nv'])
t=time.time()
with Cadical195(bootstrap_with=cl) as s:
    r=s.solve()
    print('control solve',r,'time',time.time()-t)
    if r:
        model=s.get_model()
        P,N=encode.decode_model(model,meta)
        print('P',P); print('N',N)
        found=json.load(open(r"../../research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json"))
        print('match tracked found sets:',set(P)==set(found['P']),set(N)==set(found['N']), 'same sorted:',P==sorted(found['P']),N==sorted(found['N']))
        json.dump({'P':P,'N':N},open('control_decoded_found.json','w'))
