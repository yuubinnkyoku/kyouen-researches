"""W82: exact tau_B(p=2207,k) for k=10,11,12 by binary search on W.
LP_W(d): pairs in V={h-W..h}\\{d}, labels L/H/N, <=3 N, all kept
quadruples with non-{0,d} points inside +-V Imposed. Monotone in W."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lp_window import load_kept
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType

P = 2207
EDGES = Path("/home/hatch/workspace/kyouen-omp/full/research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt")

def prep(k, kept, p=P):
    h = (p - 1) // 2
    d = h - k
    sub = []
    for q in kept:
        req = {}
        ok = True
        for t in q:
            if t == 0 or min(t, p - t) == d:
                continue
            v = min(t, p - t)
            sign = t > h
            if v in req and req[v] != sign:
                ok = False
                break
            req[v] = sign
        if ok and req:
            sub.append((min(req), tuple(req.items())))
    return sub

def solve_W(k, W, sub, p=P):
    h = (p - 1) // 2
    d = h - k
    vals = [v for v in range(h - W, h + 1) if v != d]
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
        card = CardEnc.atmost(lits=[n + i + 1 for i in range(n)], bound=3,
                              top_id=2 * n, encoding=EncType.seqcounter)
        cnf.extend(card.clauses)
    s = Cadical195(bootstrap_with=cnf)
    sat = s.solve()
    s.delete()
    return sat, ncl, len(vals)

def main():
    kept, nraw = load_kept(EDGES, P)
    out = {}
    outpath = Path("output/w82_tau_binary_p2207.json")
    for k in [int(x) for x in sys.argv[1:]] or [10, 11, 12]:
        t0 = time.time()
        sub = prep(k, kept)
        h = 1103
        # full window must be UNSAT
        rec = {"k": k, "sub_clauses": len(sub), "probes": []}
        lo = 120  # LP_120 known SAT (w82_tau_ext)
        hi = lo
        while hi < h:
            hi = min(h, lo * 2)
            sat, ncl, nv = solve_W(k, hi, sub)
            rec["probes"].append({"W": hi, "sat": sat, "clauses": ncl, "vars": nv})
            print(json.dumps({"k": k, "probe": rec["probes"][-1]}), flush=True)
            if not sat:
                break
            lo = hi
        if sat:
            rec["note"] = "LP full window SAT -> class should be SAT; unexpected"
        else:
            # lo SAT, hi UNSAT; bisect
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                sm, ncl, nv = solve_W(k, mid, sub)
                rec["probes"].append({"W": mid, "sat": sm, "clauses": ncl, "vars": nv})
                print(json.dumps({"k": k, "probe": rec["probes"][-1]}), flush=True)
                if sm:
                    lo = mid
                else:
                    hi = mid
                out[k] = rec
                outpath.write_text(json.dumps(out, indent=2) + "\n")
            rec["tau_B"] = hi
            rec["max_sat_W"] = lo
            sat_lo, _, _ = solve_W(k, lo, sub)
            sat_hi, _, _ = solve_W(k, hi, sub)
            rec["verify_lo_sat"] = sat_lo
            rec["verify_hi_unsat"] = (not sat_hi)
        rec["seconds"] = round(time.time() - t0, 2)
        out[k] = rec
        outpath.write_text(json.dumps(out, indent=2) + "\n")
        print(json.dumps({kk: vv for kk, vv in rec.items() if kk != "probes"}), flush=True)

if __name__ == "__main__":
    main()
