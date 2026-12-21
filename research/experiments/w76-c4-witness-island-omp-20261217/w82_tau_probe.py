"""W82: probe LP_W SAT/UNSAT at specific W values for p=2207 k=10..12."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from w82_tau_binary import prep, solve_W, P, EDGES
from lp_window import load_kept
import pysat
from pysat.solvers import Cadical195

def main():
    ks = [int(x) for x in sys.argv[1].split(",")]
    Ws = [int(x) for x in sys.argv[2].split(",")]
    kept, _ = load_kept(EDGES, P)
    out = {}
    for k in ks:
        sub = prep(k, kept)
        for W in Ws:
            t = time.time()
            sat, ncl, nv = solve_W(k, W, sub)
            rec = {"k": k, "W": W, "sat": sat, "clauses": ncl, "vars": nv,
                   "seconds": round(time.time() - t, 2), "pysat": pysat.__version__}
            print(json.dumps(rec), flush=True)
            out[f"{k}@{W}"] = rec
    Path(f"output/w82_tau_probe_{'_'.join(map(str,ks))}.json").write_text(json.dumps(out, indent=2) + "\n")
if __name__ == "__main__":
    main()
