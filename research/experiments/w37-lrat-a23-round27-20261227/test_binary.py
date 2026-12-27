import sys,time,json,hashlib,gzip,lzma
from pathlib import Path
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
cl,meta=encode.build_instance(23,0,"mtotalizer")
s=Cadical195(bootstrap_with=cl,with_proof=True)
t=time.time(); r=s.solve(); dt=time.time()-t
txt=s.get_proof()
s.prfile.seek(0); raw=s.prfile.read()
print('status',r,'solve',dt,'type raw',type(raw),'len',len(raw),'first',raw[:20],'last',raw[-20:])
s.delete()
Path('a23_idx0_cadical195_binary.drat').write_bytes(raw)
for name,fn in [('gzip',lambda b:gzip.compress(b,compresslevel=9)),('lzma6',lambda b:lzma.compress(b,preset=6)),('lzma9',lambda b:lzma.compress(b,preset=9))]:
    c=fn(raw); print(name,len(c),round(len(c)/len(raw),3))
