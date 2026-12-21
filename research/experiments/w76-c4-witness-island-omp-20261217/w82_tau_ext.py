"""W82: exact minimal window W with LP_W(d) UNSAT (tau_B) for p=2207,
using a single Cadical195 CNF per W with N_v indicators and sum N <= 3.
This removes the W<=24 cap of lp_window.py's w_star."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lp_window import load_kept, window_clauses
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType

def lp_unsat_cnf(p, k, W, kept):
    V, clauses = window_clauses(p, k, W, kept)
    vals = sorted(V)
    # vars: x_v in 1..n (True = H side), n_v in n+1..2n (N)
    idx = {v: i + 1 for i, v in enumerate(vals)}
    n = len(vals)
    cnf = []
    for c in clauses:
        # literal satisfied by choosing N on any v, or x_v == sign
        lits = []
        for v, sign in c:
            lits.append(-idx[v] if sign else idx[v])
            lits.append(n + idx[v])
        cnf.append(lits)
    # at most 3 N
    if n:
        card = CardEnc.atmost(lits=[n + i + 1 for i in range(n)], bound=3, top_id=2 * n,
                              encoding=EncType.seqcounter)
        cnf.extend(card.clauses)
        nv = card.nv
    else:
        nv = 2 * n
    s = Cadical195(bootstrap_with=cnf)
    sat = s.solve()
    s.delete()
    return (not sat), len(clauses), nv

def main():
    p = 2207
    kept, nraw = load_kept(Path("/home/hatch/workspace/kyouen-omp/full/research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt"), p)
    ks = [int(x) for x in sys.argv[1:]] or [10,11,12,13,14,41,42,43,44]
    out = {}
    for k in ks:
        t0 = time.time()
        h = (p - 1) // 2
        # prefilter: keep only quadruples whose non-{0,d} pairs are all >= h-120
        d = h - k
        sub = []
        for q in kept:
            req = {}
            ok = True
            for t in q:
                if t == 0 or min(t, p - t) == d:
                    continue
                v = min(t, p - t)
                if v < h - 120:
                    ok = False
                    break
                sign = t > h
                if v in req and req[v] != sign:
                    ok = False
                    break
                req[v] = sign
            if ok and req:
                sub.append((min(req), tuple(req.items())))
        rec = {"k": k, "first_unsat_W": None, "max_sat_W": None, "evidence": []}
        for W in range(1, 121):
            # rebuild clauses from prefiltered sub
            _ = None
            kept_w = [q for q in kept] if False else None
            # local LP using sub only
            vals = list(range(h - W, h + 1))
            vals = [v for v in vals if v != d]
            idx = {v: i + 1 for i, v in enumerate(vals)}
            n = len(vals)
            cnf = []
            ncl = 0
            for mn, req in sub:
                if mn < h - W:
                    continue
                ncl += 1
                lits = []
                for v, sign in req:
                    lits.append(-idx[v] if sign else idx[v])
                    lits.append(n + idx[v])
                cnf.append(lits)
            if n:
                card = CardEnc.atmost(lits=[n + i + 1 for i in range(n)], bound=3, top_id=2 * n,
                                      encoding=EncType.seqcounter)
                cnf.extend(card.clauses)
                nv = card.nv
            else:
                nv = 0
            s = Cadical195(bootstrap_with=cnf)
            uns = not s.solve()
            s.delete()
            nv = nv
            if not uns:
                rec["max_sat_W"] = W
            else:
                rec["first_unsat_W"] = W
                rec["evidence"].append({"W": W, "waived_clauses": ncl, "cnf_vars": nv})
                break
        rec["seconds"] = round(time.time() - t0, 2)
        out[k] = rec
        print(json.dumps(rec), flush=True)
    outpath = Path("output/w82_tau_ext_p2207.json")
    outpath.write_text(json.dumps(out, indent=2) + "\n")
if __name__ == "__main__":
    main()
