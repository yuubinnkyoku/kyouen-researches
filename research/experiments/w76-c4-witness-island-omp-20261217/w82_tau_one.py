import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from w82_tau_binary import prep, solve_W, P, EDGES
from lp_window import load_kept
k = int(sys.argv[1]); W = int(sys.argv[2])
kept, _ = load_kept(EDGES, P)
sub = prep(k, kept)
t = time.time()
sat, ncl, nv = solve_W(k, W, sub)
rec = {"k": k, "W": W, "sat": sat, "clauses": ncl, "vars": nv, "seconds": round(time.time()-t, 2)}
Path(f"output/w82_tau_k{k}_W{W}.json").write_text(json.dumps(rec, indent=2) + "\n")
print(json.dumps(rec), flush=True)
