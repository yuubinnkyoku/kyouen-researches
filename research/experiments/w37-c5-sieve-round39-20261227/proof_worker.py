import sys,time,json
from pathlib import Path
sys.path.insert(0,'scratch/c5-sieve-round39'); import common
from pysat.formula import CNF
from pysat.solvers import Cadical103, Cadical153, Cadical195
HERE=Path('scratch/c5-sieve-round39').resolve()
which=sys.argv[1] if len(sys.argv)>1 else 'cadical103'
C={'cadical103':Cadical103,'cadical153':Cadical153,'cadical195':Cadical195}[which]
t0=time.time(); cnf=CNF(from_file=str(HERE/'cnf_full_anchor.cnf'))
s=C(bootstrap_with=cnf,use_timer=True,with_proof=True)
print('loaded',which,round(time.time()-t0,2),flush=True)
sat=s.solve(); print('solve',sat,'time',round(time.time()-t0,2),flush=True)
proof=s.get_proof(); print('proof lines',len(proof),'t',round(time.time()-t0,2),flush=True)
out=HERE/f'proof_{which}.drat'
with open(out,'w',encoding='ascii',newline='\n') as f:
 buf=[]
 for line in proof:
  buf.append(line+'\n')
  if len(buf)>=20000: f.write(''.join(buf)); buf.clear()
 if buf:f.write(''.join(buf))
print('wrote',out,out.stat().st_size,'total',round(time.time()-t0,2),flush=True)
res=dict(solver=which,sat=bool(sat),proof_lines=len(proof),proof_bytes=out.stat().st_size,elapsed=round(time.time()-t0,2),stats=s.accum_stats())
(HERE/f'proof_{which}.json').write_text(json.dumps(res,indent=2)+'\n')
