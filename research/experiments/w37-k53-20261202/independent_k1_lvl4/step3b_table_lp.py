"""Step 3b: assemble the f(A) table (with honest labels) and solve the level-cover LP.

f-values and their status
  |A| = 1,2,3 : exact, all 6+15+20 subsets (out_k12.json, out_k34.json), deficit 0.
  |A| = 4     : the 15 quadruples form 3 orbits under t -> sigma t.
                rep (1,2,3,4) orbit size 6 : f = 29 exact  (f_1234.json)
                rep (1,2,5,6) orbit size 3 : f = 29 exact  (f_1256.json)
                rep (1,2,3,5) orbit size 6 : exact value not closed in the budget;
                                             only  27 <= f <= 31  (f_1235.json: primal
                                             27 with a checked witness, cap 32 proved
                                             infeasible, dual bound 32).
                Every f_4 is <= 31 PROVED (cap 32 infeasible by ILP, cap_checks.json).
  |A| = 5     : one orbit (all six 5-subsets).  cap 40 PROVED infeasible -> f_5 <= 39.
                exact value only if f_12345.json has one.

LP: because f(A) <= U(A) implies sum lam f <= sum lam U for lam >= 0, substituting an
*upper* bound for an unknown f(A) keeps the bound valid (only weaker).  We report
  (a) "exact-f only"  LP, and
  (b) "exact + proven upper bounds" LP.
"""
import os
import json
import itertools
from fractions import Fraction as F
from lp_exact import level_cover_lp

LEVELS = (1, 2, 3, 4, 5, 6)
CAP = 8
fval, ub, lab = {}, {}, {}

for fn in ("out_k12.json", "out_k34.json"):
    if os.path.exists(fn):
        for r in json.load(open(fn))["rows"]:
            A = tuple(r["A"])
            fval[A] = r["f"]
            ub[A] = r["f"]
            lab[A] = "exact"

orbs = json.load(open("build_and_orbits.json"))["orbits"]["4"]["orbits"]
qstat = {}
for o in orbs:
    rep = tuple(o["rep"])
    members = [tuple(x) for x in o["members"]]
    key = "".join(map(str, rep))
    cand = [f"f_{key}.json", f"f_{key}b.json"]
    got = None
    for c in cand:
        if os.path.exists(c):
            d = json.load(open(c))
            if d.get("f_exact") is not None:
                got = (d, c)
                break
    if got is None:
        # keep the best available information: proven upper bound from the cap check
        d = None
        for c in cand:
            if os.path.exists(c):
                d = json.load(open(c))
        info = {"rep": key, "orbit_size": len(members), "f_exact": None}
        if d is not None:
            info["primal_witness"] = d.get("opt_primal")
            info["dual_bound"] = d.get("opt_dual_bound")
        info["proven_upper"] = 31              # cap 32 proved infeasible for all 4-sets
        qstat[key] = info
        for m in members:
            ub[m] = 31                          # safe upper bound
            lab[m] = "upper bound 31 (cap 32 infeasible)"
        continue
    d, c = got
    qstat[key] = {"rep": key, "orbit_size": len(members), "f_exact": d["f_exact"],
                  "seconds": d.get("opt_seconds"), "source": c}
    for m in members:
        fval[m] = d["f_exact"]
        ub[m] = d["f_exact"]
        lab[m] = f"exact ({c}, orbit rep {key})"

if os.path.exists("f_12345.json"):
    d = json.load(open("f_12345.json"))
    if d.get("f_exact") is not None:
        for A in itertools.combinations(LEVELS, 5):
            fval[A] = d["f_exact"]
            ub[A] = d["f_exact"]
            lab[A] = "exact (quintuple orbit)"
    else:
        for A in itertools.combinations(LEVELS, 5):
            ub[A] = 39                                  # cap 40 proved infeasible
            lab[A] = "upper bound 39 (cap 40 infeasible)"

print("=== f(A) table ===")
for k in range(1, 7):
    subs = list(itertools.combinations(LEVELS, k))
    exact = [A for A in subs if A in fval]
    upper = [A for A in subs if A not in fval and A in ub]
    s = f"  |A|={k}: {len(subs)} subsets"
    if exact:
        s += f" | exact: {len(exact)} values {sorted({fval[A] for A in exact})}"
    if upper:
        s += f" | only UB: {len(upper)} values {sorted({ub[A] for A in upper})}"
    if not exact and not upper:
        s += " | NOT COMPUTED"
    print(s)

def run_lp(table, name):
    fams = {
        "|A|<=3": [A for A in table if len(A) <= 3],
        "|A|<=4": [A for A in table if len(A) <= 4],
        "|A|<=5": [A for A in table if len(A) <= 5],
    }
    out = {}
    for fam, keys in fams.items():
        if not keys:
            continue
        r = level_cover_lp({A: table[A] for A in keys}, LEVELS)
        val, lam = r[0], r[1]
        out[fam] = {"value": str(val), "float": float(val),
                    "floor": val.numerator // val.denominator,
                    "n_subsets": len(keys),
                    "lam": {",".join(map(str, A)): str(v) for A, v in lam.items() if v != 0}}
        print(f"  [{name}] {fam:8s} LP = {val}  "
              f"({float(val):.4f})  -> alpha(H') <= {val.numerator//val.denominator}"
              f"   (subsets used: {len(keys)})")
    return out

print("\n=== level-cover LP (exact rational arithmetic) ===")
lp_exact_only = run_lp({A: fval[A] for A in fval}, "exact f only")
lp_safe = run_lp(ub, "exact + proven UBs")

json.dump({"f_exact": {",".join(map(str, A)): v for A, v in sorted(fval.items())},
           "ub_used": {",".join(map(str, A)): v for A, v in sorted(ub.items())},
           "labels": {",".join(map(str, A)): v for A, v in sorted(lab.items())},
           "quadruple_orbits": qstat,
           "lp_exact_only": lp_exact_only,
           "lp_with_upper_bounds": lp_safe},
          open("f_table_and_lp.json", "w"), indent=1)
print("\nwrote f_table_and_lp.json")
