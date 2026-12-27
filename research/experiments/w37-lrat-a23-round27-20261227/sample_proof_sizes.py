import sys,time,json,gzip,lzma,statistics
from pathlib import Path
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
idxs=sorted(set(round(i*16806/63) for i in range(64)))
rows=[]
t0=time.time()
for n,idx in enumerate(idxs):
    cl,meta=encode.build_instance(23,idx,"mtotalizer")
    s=Cadical195(bootstrap_with=cl,with_proof=True)
    t=time.time(); r=s.solve(); dt=time.time()-t
    assert r is False,(idx,r)
    proof=s.get_proof()
    s.prfile.seek(0); rawbin=s.prfile.read(); s.delete()
    text="\n".join(proof)+"\n"
    add="\n".join(l for l in proof if not l.startswith("d "))+"\n"
    lz_full=len(lzma.compress(text.encode(),preset=6))
    lz_add=len(lzma.compress(add.encode(),preset=6))
    rows.append(dict(idx=idx,conflicts=s.accum_stats()['conflicts'] if False else None,solve_s=round(dt,3),text=len(text),bin=len(rawbin),add=len(add),lz_full=lz_full,lz_add=lz_add,nlines=len(proof),nadd=sum(1 for l in proof if not l.startswith("d "))))
    print(n,idx,rows[-1],flush=True)
print('sample total wall',time.time()-t0)
print('SUMMARY n',len(rows))
for k in ('text','bin','add','lz_full','lz_add','solve_s'):
    vals=[r[k] for r in rows]
    print(k,'sum',sum(vals),'mean',round(statistics.mean(vals),1),'median',statistics.median(vals),'min',min(vals),'max',max(vals),'proj16807',round(sum(vals)/len(vals)*16807/1048576,1),'MiB')
Path('sample_64_sizes.json').write_text(json.dumps(rows,indent=1)+"\n")
