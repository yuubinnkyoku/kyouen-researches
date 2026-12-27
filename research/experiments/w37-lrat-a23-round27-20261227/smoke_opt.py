import sys,time,subprocess,lzma,hashlib
from pathlib import Path
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
for idx in (0,1,7890):
    t=time.perf_counter(); cl,meta=encode.build_instance(23,idx,"mtotalizer"); tb=time.perf_counter()-t
    print('idx',idx,'m',meta['c12_count'],'nv',meta['nv'],'nclauses',meta['nclauses'],'build',round(tb,3),'base',meta['base_nv'])
    s=Cadical195(bootstrap_with=cl,with_proof=True); t=time.perf_counter(); r=s.solve(); ts=time.perf_counter()-t
    proof=s.get_proof(); s.delete()
    print(' status',r,'solve',round(ts,3),'proof lines',len(proof))
    if r is False:
        add=("\n".join(l for l in proof if not l.startswith("d "))+"\n").encode()
        cnfg=f'tmp_idx{idx}.cnf'; addp=f'tmp_idx{idx}.drat'
        encode.write_dimacs(cnfg,cl,meta["nv"]); Path(addp).write_bytes(add)
        dt=subprocess.run(['.\\drat-trim.exe',cnfg,addp],capture_output=True,text=True,timeout=120)
        print(' drat exit',dt.returncode,'verified',('s VERIFIED' in dt.stdout),'rawadd',len(add),'lz',len(lzma.compress(add,preset=6)))
        Path(cnfg).unlink(); Path(addp).unlink()
        if idx==0: Path('tmp_idx0_modifiedproof_info.txt').write_text(dt.stdout)
