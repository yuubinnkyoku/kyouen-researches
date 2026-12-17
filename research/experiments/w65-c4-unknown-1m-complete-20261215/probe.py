"""W65-complete probe: one (solver, k, budget) run, no receipts (exploration).

CNF: W64 candidate-B (1,1,3) size-1102 class, p=2207, sha256 pinned.
"""
from __future__ import annotations
import argparse, json, re, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
KISSAT = HERE.parent / "w65-c4-unknown-1m-omp-20261214" / "kissat"

def build():
    assert W.sha(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    raw = W.dimacs(clauses, nv)
    assert W.sha(raw) == CNF_SHA
    return edges, clauses, nv, raw

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, required=True)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--protocol", default=None)
    a = ap.parse_args()
    edges, clauses, nv, raw = build()
    d = W.H - a.k
    b = W.v(d, "B")
    t0 = time.time()
    if a.solver == "cadical195":
        from pysat.solvers import Cadical195
        s = Cadical195(bootstrap_with=clauses, with_proof=False)
        s.conf_budget(a.budget)
        r = s.solve_limited(assumptions=[b])
        dt = time.time() - t0
        st = s.accum_stats()
        s.delete()
        print(json.dumps({"k": a.k, "d": d, "solver": "cadical195",
                          "protocol": "assump", "budget": a.budget,
                          "status": {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r],
                          "conflicts": st.get("conflicts"), "seconds": round(dt, 3),
                          "trail": st.get("trail")}))
    else:
        cnf = HERE / "scratch" / f"k{a.k}_b{a.budget}_unit.cnf"
        cnf.parent.mkdir(exist_ok=True)
        cnf.write_bytes(W.cnf_plus_unit(raw, b))
        cmd = [str(KISSAT), f"--conflicts={a.budget}", "--no-binary", str(cnf)]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=14400)
        dt = time.time() - t0
        m = re.search(r"^c conflicts:\s+(\d+)", r.stdout, re.M)
        out = {"k": a.k, "d": d, "solver": "kissat", "protocol": "unit",
               "budget": a.budget,
               "status": {10: "SAT", 20: "SOLVER_UNSAT", 0: "UNKNOWN"}.get(r.returncode, f"EXIT{r.returncode}"),
               "conflicts": int(m.group(1)) if m else None,
               "seconds": round(dt, 3), "exit_code": r.returncode}
        if r.returncode == 10:
            lits = [int(t) for line in r.stdout.splitlines() if line.startswith("v ")
                    for t in line[2:].split() if int(t)]
            chosen = sorted(W.decode(lits, W.CLASS[0]))
            cs = set(chosen)
            both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
            neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
            out.update({"witness_size": len(chosen), "both": both, "neither": neither,
                        "forbidden": sum(1 for q in edges if set(q) <= cs),
                        "points": chosen})
            (cnf.parent / f"k{a.k}_b{a.budget}_sat.stdout").write_text(r.stdout, encoding="ascii")
        out["stdout_tail"] = r.stdout.strip().splitlines()[-6:]
        print(json.dumps(out))

if __name__ == "__main__":
    main()
