import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pysat.solvers import Solver

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True)
    ap.add_argument("--cnf", default="output/extend_m4_planes.cnf")
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    # read cnf
    clauses = []
    nv = 0
    with open(os.path.join(HERE, a.cnf)) as f:
        for line in f:
            line=line.strip()
            if not line or line.startswith('c'): continue
            if line.startswith('p'):
                parts=line.split()
                nv=int(parts[2])
                continue
            cl=[int(x) for x in line.split() if x!='0']
            if cl: clauses.append(cl)
    t0=time.time()
    with Solver(name=a.solver, use_timer=True) as s:
        s.append_formula(clauses)
        th=None
        import threading
        th=threading.Timer(a.time, s.interrupt)
        th.daemon=True; th.start()
        res=s.solve_limited(expect_interrupt=True)
        th.cancel()
        st=s.accum_stats()
        status = "limit" if res is None else ("sat" if res else "unsat")
        rec={"solver":a.solver,"status":status,"wall_s":round(time.time()-t0,2),
             "stats":{k:int(x) for k,x in st.items()}}
        print(json.dumps(rec,indent=1))
        if a.out:
            os.makedirs(os.path.dirname(a.out),exist_ok=True)
            json.dump(rec,open(a.out,"w"),indent=1)
    return 0
if __name__=="__main__":
    sys.exit(main())
EOF