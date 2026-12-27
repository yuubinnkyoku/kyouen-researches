import sys,time,lzma
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
t=time.perf_counter(); cl,meta=encode.build_instance(23,1,"mtotalizer"); t1=time.perf_counter()
s=Cadical195(bootstrap_with=cl,with_proof=True); t2=time.perf_counter(); r=s.solve(); t3=time.perf_counter()
proof=s.get_proof(); t4=time.perf_counter()
add=("\n".join(l for l in proof if not l.startswith("d "))+"\n").encode()
c=lzma.compress(add,preset=6); t5=time.perf_counter(); s.delete()
print('build',round(t1-t,3),'solver_create',round(t2-t1,3),'solve',round(t3-t2,3),'get_proof',round(t4-t3,3),'filter+lzma',round(t5-t4,3),'status',r,'rawadd',len(add),'lz',len(c),'lines',len(proof))
