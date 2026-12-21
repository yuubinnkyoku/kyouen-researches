"""Structure dump + exact-ILP probe for the surviving prime-order cell p3_01.

The orbit-quotient DFS of K1739 did not finish p3_01 within the time actually
spent on it.  Before writing a faster enumerator it is worth asking two
cheaper questions:

1. what does the reduced 0/1 system actually look like (weights, equation
   sizes, forced variables, the graph on the 10 fixed points), and
2. does HiGHS refute it outright?

A HiGHS "infeasible" here is a floating-point verdict (see K1717 for why it is
not a proof), but an *infeasible* answer on a 130-variable 0/1 system is worth
recording, and a feasible answer immediately exhibits candidate structure that
the DFS can then be pointed at.

Output: output/p3_01_structure.json and output/p3_01_ilp.json
"""
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

import quotient as Q

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def build(name, force=True):
    reps = load_reps()
    mod, info, geo = Q.model_for(name, reps[name], q=7, m=3, verbose=False,
                                 force=force)
    return mod, info, geo


def report(name, force=True):
    mod, info, geo = build(name, force=force)
    pts, lines, variables, side = geo
    wts = Counter(w for _rhs, terms in mod.cons for _v, w in terms)
    sizes = Counter(len(terms) for _rhs, terms in mod.cons)
    rhs = Counter(r for r, _t in mod.cons)
    return dict(name=name, side=side, order=info["order"],
                nvars=mod.nvars, reduced_vars=len({v for _r, t in mod.cons for v, _w in t}),
                ncons=len(mod.cons),
                trivial_fail=mod.trivial_fail,
                forced=dict(Counter(mod.forced.values())),
                n_forced=len(mod.forced),
                weights=dict(sorted(wts.items())),
                equation_sizes=dict(sorted(sizes.items())),
                rhs=dict(sorted(rhs.items())),
                target_size=info["target_size"],
                point_orbits=info["point_orbits"],
                line_orbits=info["line_orbits"],
                orbit_sizes=info["orbit_sizes"],
                line_orbit_sizes=info["line_orbit_sizes"],
                fixed_lines=len(info["fixed_lines"]),
                lemma_impossible=info["lemma_impossible"],
                frac_density=(sum(len(t) for _r, t in mod.cons)
                              / max(1, len(mod.cons) * mod.nvars)))


def ilp(name, time_limit=600.0, force=True):
    mod, info, _geo = build(name, force=force)
    if mod.trivial_fail:
        return dict(name=name, status="trivial_fail", proof=True)
    n = mod.nvars
    rows, cols, vals, lo, hi = [], [], [], [], []
    for i, (r, terms) in enumerate(mod.cons):
        for v, w in terms:
            rows.append(i)
            cols.append(v)
            vals.append(w)
        lo.append(r)
        hi.append(r)
    A = csr_matrix((vals, (rows, cols)), shape=(len(mod.cons), n))
    c = np.zeros(n)
    res = milp(c=c, constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options=dict(time_limit=time_limit, presolve=True, disp=False))
    out = dict(name=name, time_limit=time_limit, status=res.status,
               message=res.message, fun=res.fun, nvars=n, ncons=len(mod.cons))
    if res.x is not None:
        sol = [int(round(v)) for v in res.x]
        out["n_selected"] = sum(sol)
        out["max_violation"] = float(np.max(np.abs(A @ np.array(sol) - np.array(lo))))
        # expand and check against the full geometry
        size, bad = Q.verify_solution(_geo[0], _geo[1], _geo[2], 
                                     [k for k, v in enumerate(sol) if v], 3)
        out["expanded_size"] = size
        out["bad_lines"] = bad
        out["sol"] = [k for k, v in enumerate(sol) if v]
    return out


def main():
    OUT.mkdir(exist_ok=True)
    names = ["p3_01", "p3_00", "p5_02", "q7_22a"]
    struct = [report(n) for n in names]
    json.dump(struct, open(OUT / "p3_01_structure.json", "w"), indent=1)
    for s in struct:
        print(f"[{s['name']}] order {s['order']}  nvars={s['nvars']} "
              f"(reduced {s['reduced_vars']})  ncons={s['ncons']}  "
              f"forced={s['n_forced']}{s['forced']}  rhs={s['rhs']}")
        print(f"    weights={s['weights']}  eqsizes={s['equation_sizes']}")

    res = []
    for n in names:
        r = ilp(n)
        res.append(r)
        print(f"ILP [{n}]: {r['status']} {r['message']} "
              f"selected={r.get('n_selected')} bad_lines={r.get('bad_lines')}")
    json.dump(res, open(OUT / "p3_01_ilp.json", "w"), indent=1)


if __name__ == "__main__":
    main()
