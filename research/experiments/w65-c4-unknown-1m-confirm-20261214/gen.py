import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "w64-c4-encoding-independence-omp-20261213"))
import w64_c4_p2207 as W
edges = W.load_edges()
clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
cnf = W.dimacs(clauses, nv)
assert W.sha(cnf) == "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
for k in [11,12,42,43,44]:
    d = W.H - k
    dd = HERE/"output"/f"d{d}"
    dd.mkdir(parents=True, exist_ok=True)
    (dd/"input_unit.cnf").write_bytes(W.cnf_plus_unit(cnf, W.v(d,"B")))
    print(k, d, W.v(d,"B"), flush=True)
