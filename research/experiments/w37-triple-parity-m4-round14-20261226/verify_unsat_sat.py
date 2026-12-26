"""Independent CNF (CaDiCaL via PySAT) and LP (scipy HiGHS) checks that the
C-feasibility system of every eligible asymmetric m4 pair is infeasible.

CNF variables x_l = 1 iff line l (0..399) is in C.  Constraints per point p:
  exactly 4 of the 8 lines through p                     (C is m4)
  exactly r_p - 1 of the 2*r_p agreement lines E_p       (triple parity)
No clauses use the structure beyond these constraints; all cardinality
constraints are expanded explicitly as CNF clauses.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from solve_cpsat import geometry  # noqa: E402

from pysat.solvers import Cadical153, Glucose42  # noqa: E402


def subsets(items, k):
    return [list(c) for c in itertools.combinations(items, k)]


def cnf_for_pair(A, B, r_p, pt_lines):
    clauses = []
    for p in range(400):
        inc = list(pt_lines[p])
        assert len(inc) == 8
        # exactly 4 of 8: at least4 -> every 5-subset has a true;
        # at most4 -> every 5-subset has a false.
        for sub in subsets(inc, 5):
            clauses.append([l + 1 for l in sub])
            clauses.append([-(l + 1) for l in sub])
        E = [l for l in inc if ((A >> l) & 1) == ((B >> l) & 1)]
        assert len(E) == 2 * r_p[p]
        need = r_p[p] - 1
        if need == 0:
            for l in E:
                clauses.append([-(l + 1)])
        elif need == 1:
            assert len(E) == 4
            clauses.append([l + 1 for l in E])  # at least 1
            for a, b in itertools.combinations(E, 2):
                clauses.append([-(a + 1), -(b + 1)])  # at most 1
        elif need == 2:
            assert len(E) == 6
            # at least 2: every 5-subset contains a true
            for sub in subsets(E, 5):
                clauses.append([l + 1 for l in sub])
            # at most 2: every 3-subset contains a false
            for sub in subsets(E, 3):
                clauses.append([-(l + 1) for l in sub])
        else:
            raise AssertionError(need)
    return clauses


def lp_feasible(A, B, r_p, pt_lines):
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix

    rows = []
    rhs = []
    for p in range(400):
        inc = list(pt_lines[p])
        for cols, val in ((inc, 4), ([l for l in inc if ((A >> l) & 1) == ((B >> l) & 1)], r_p[p] - 1)):
            row = np.zeros(400)
            row[cols] = 1.0
            rows.append(row)
            rhs.append(val)
    res = linprog(np.zeros(400), A_eq=np.array(rows), b_eq=np.array(rhs), bounds=(0, 1), method="highs")
    return res.status, res.message


def main():
    lines, pt_lines = geometry()
    elig = json.load(open(HERE / "results/eligible_pairs.json"))["pairs"]
    out = []
    t0 = time.time()
    for k, e in enumerate(elig):
        A, B = int(e["A_hex"], 16), int(e["B_hex"], 16)
        clauses = cnf_for_pair(A, B, e["r_p"], pt_lines)
        rec = {"pair_index": k, "i": e["i"], "j": e["j"], "cnf_vars": 400, "cnf_clauses": len(clauses)}
        for name, cls in (("cadical153", Cadical153), ("glucose42", Glucose42)):
            t1 = time.time()
            with cls(bootstrap_with=clauses) as s:
                sat = s.solve()
                rec[name] = "SAT" if sat else "UNSAT"
                rec[name + "_s"] = round(time.time() - t1, 3)
                if sat:
                    model = s.get_model()
                    rec[name + "_model_pos"] = [i for i in model if i > 0]
            assert rec[name] == "UNSAT", (k, name, rec[name])
        st, msg = lp_feasible(A, B, e["r_p"], pt_lines)
        rec["highs_lp_status"] = int(st)
        rec["highs_lp_message"] = msg.strip()
        assert st == 2, (k, st, msg)
        out.append(rec)
        print(k, e["i"], e["j"], "clauses", len(clauses), "cadical", rec["cadical153"], rec["cadical153_s"], "glucose", rec["glucose42"], rec["glucose42_s"], "LP", st, flush=True)
    payload = {"pairs": out, "all_unsat_sat": all(r["cadical153"] == "UNSAT" and r["glucose42"] == "UNSAT" for r in out), "all_lp_infeasible": all(r["highs_lp_status"] == 2 for r in out), "elapsed_s": round(time.time() - t0, 3), "note": "independent cross-checks of solve_cpsat.py INFEASIBLE verdicts; kissat404 omitted because the Windows PySAT binding crashed access-violation on a trivial call"}
    with open(HERE / "results/unsat_crosscheck.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1)
    print(json.dumps({k: v for k, v in payload.items() if k != "pairs"}))


if __name__ == "__main__":
    main()
