import sys,time,json,hashlib
from pathlib import Path
sys.path.insert(0, r".")
import encode
from pysat.solvers import Cadical195
target=int(sys.argv[1]) if len(sys.argv)>1 else 23
idx=int(sys.argv[2]) if len(sys.argv)>2 else 0
tag=f"a{target}_idx{idx}"
cl,meta=encode.build_instance(target,idx,"mtotalizer")
cnfpath=Path(f"{tag}_mtotalizer.cnf")
# Rebuild canonical CNF from same clause list and hash it.
encode.write_dimacs(cnfpath,cl,meta["nv"])
encode.write_meta(Path(f"{tag}_meta.json"),meta)
res={}
t=time.time()
s=Cadical195(bootstrap_with=cl,with_proof=True)
try:
    r=s.solve()
    res["solve_wall_s"]=time.time()-t
    res["status"]="SAT" if r else "UNSAT"
    res["stats"]=s.accum_stats()
    proof=s.get_proof() if r is None or not r else None
finally:
    s.delete()
if proof is not None:
    res["proof_type"]=type(proof).__name__
    res["proof_lines"]=len(proof)
    proof_text="\n".join(proof)+"\n"
    raw=proof_text.encode("ascii")
    pp=Path(f"{tag}_cadical195.drat")
    pp.write_bytes(raw)
    res["proof_bytes"]=len(raw)
    res["proof_sha256"]=hashlib.sha256(raw).hexdigest()
    res["cnf_sha256"]=hashlib.sha256(cnfpath.read_bytes()).hexdigest()
    res["proof_first"]=proof[:3]
    res["proof_last"]=proof[-8:]
print(json.dumps(res,indent=1))
Path(f"{tag}_solve_result.json").write_text(json.dumps(res,indent=1)+"\n")
