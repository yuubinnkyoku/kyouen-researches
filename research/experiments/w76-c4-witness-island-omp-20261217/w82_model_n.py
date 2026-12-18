import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from w82_tau_binary import prep, P, EDGES
from lp_window import load_kept
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
k = int(sys.argv[1]); W = int(sys.argv[2])
kept, _ = load_kept(EDGES, P)
sub = prep(k, kept)
h = (P - 1) // 2; d = h - k
vals = [v for v in range(h - W, h + 1) if v != d]
idx = {v: i + 1 for i, v in enumerate(vals)}; n = len(vals)
cnf = []
for mn, req in sub:
    if mn < h - W: continue
    lits = []
    for v, sign in req:
        lits.append(-idx[v] if sign else idx[v]); lits.append(n + idx[v])
    cnf.append(lits)
card = CardEnc.atmost(lits=[n + i + 1 for i in range(n)], bound=3, top_id=2*n, encoding=EncType.seqcounter)
cnf.extend(card.clauses)
s = Cadical195(bootstrap_with=cnf); res = s.solve()
rec = {"k": k, "W": W, "sat": bool(res), "nvars": n}
if res:
    m = set(l for l in s.get_model() if l > 0)
    N = [vals[i] for i in range(n) if n + i + 1 in m]
    rec["empty_pairs"] = N
    rec["h_minus_empty"] = [h - v for v in N]
    rec["empty_frac"] = [round(v / h, 4) for v in N]
s.delete()
Path(f"output/w82_model_k{k}_W{W}.json").write_text(json.dumps(rec, indent=2) + "\n")
print(json.dumps(rec), flush=True)
