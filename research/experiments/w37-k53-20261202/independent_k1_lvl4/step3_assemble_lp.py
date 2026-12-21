"""Step 3 (final): assemble the f(A) table and solve the level-cover LP exactly.

  * f for |A| = 1,2,3 from out_k12.json / out_k34.json  (all 6+15+20 subsets, exact)
  * f for |A| = 4 from f_<rep>.json for the three orbit representatives
    (1,2,3,4) [orbit size 6], (1,2,3,5) [6], (1,2,5,6) [3]; the other 12 quadruples are
    carried over by the automorphism (t,u) -> (sigma t, A u)  (det A = sigma), under which
    f is invariant.
  * f for |A| = 5 from f_12345.json (one orbit of size 6).
  * f for |A| = 6 is alpha(H') itself -- NOT computed here; the family "|A|<=6" is
    reported separately and is circular unless a proven value exists.
"""
import os
import json
import itertools
from fractions import Fraction as F
from lp_exact import level_cover_lp

LEVELS = (1, 2, 3, 4, 5, 6)
CAP = 8

fvals = {}
src = {}
for fn in ("out_k12.json", "out_k34.json"):
    if os.path.exists(fn):
        for r in json.load(open(fn))["rows"]:
            A = tuple(r["A"])
            fvals[A] = r["f"]
            src[A] = "exact ILP (step2)"

# --- quadruples by symmetry -------------------------------------------------
orbits4 = {}
if os.path.exists("build_and_orbits.json"):
    ob = json.load(open("build_and_orbits.json"))["orbits"]["4"]
    for o in ob["orbits"]:
        orbits4[tuple(o["rep"])] = [tuple(x) for x in o["members"]]

status4 = {}
for rep, members in orbits4.items():
    key = "".join(map(str, rep))
    fn = f"f_{key}.json"
    if not os.path.exists(fn):
        continue
    d = json.load(open(fn))
    val, bound = d.get("f_exact"), d.get("opt_dual_bound")
    status4[rep] = {"f_exact": val, "upper": bound, "primal": d.get("opt_primal"),
                    "status": d.get("opt_status"), "message": d.get("opt_message"),
                    "per_level": d.get("opt_primal_per_level"),
                    "cap_feasible": d.get("cap_feasible"),
                    "cap_seconds": d.get("cap_check_seconds")}
    if val is not None:
        for m in members:
            fvals[m] = val
            src[m] = f"exact ILP, orbit rep {rep}"

# --- quintuples ------------------------------------------------------------
status5 = {}
if os.path.exists("f_12345.json"):
    d = json.load(open("f_12345.json"))
    status5 = {"f_exact": d.get("f_exact"), "upper": d.get("opt_dual_bound"),
               "primal": d.get("opt_primal"), "status": d.get("opt_status"),
               "message": d.get("opt_message"), "cap_feasible": d.get("cap_feasible"),
               "per_level": d.get("opt_primal_per_level")}
    if d.get("f_exact") is not None:
        for A in itertools.combinations(LEVELS, 5):
            fvals[A] = d["f_exact"]
            src[A] = "exact ILP, orbit of (1,2,3,4,5)"

# ---------------- table ----------------------------------------------------
print("f(A) table  (cap = 8|A|)")
tab = {}
for k in range(1, 7):
    rows = []
    for A in itertools.combinations(LEVELS, k):
        if A in fvals:
            rows.append((A, fvals[A], CAP * k - fvals[A]))
    tab[k] = rows
    if rows:
        print(f"  |A|={k}: n={len(rows)}  values={sorted({v for _, v, _ in rows})}  "
              f"deficits={sorted({d for _, _, d in rows})}")
    else:
        print(f"  |A|={k}: not computed")

# ---------------- LP -------------------------------------------------------
fams = {
    "singletons (|A|=1)": [A for A in fvals if len(A) == 1],
    "|A|<=2": [A for A in fvals if len(A) <= 2],
    "|A|<=3": [A for A in fvals if len(A) <= 3],
    "|A|<=4": [A for A in fvals if len(A) <= 4],
    "|A|<=5": [A for A in fvals if len(A) <= 5],
}
res_out = {}
print("\nlevel-cover LP (exact rational):")
for name, keys in fams.items():
    if not keys:
        continue
    sub = {A: fvals[A] for A in keys}
    r = level_cover_lp(sub, LEVELS)
    val, lam = r[0], r[1]
    res_out[name] = {"value": str(val), "float": float(val),
                     "floor": val.numerator // val.denominator,
                     "lam": {",".join(map(str, A)): str(v)
                             for A, v in lam.items() if v != 0}}
    print(f"  {name:22s} -> {val}   (alpha <= {val.numerator//val.denominator})"
          f"   active: {res_out[name]['lam']}")

json.dump({"fvals": {",".join(map(str, A)): v for A, v in sorted(fvals.items())},
           "source": {",".join(map(str, A)): v for A, v in sorted(src.items())},
           "quadruple_status": {",".join(map(str, k)): v for k, v in status4.items()},
           "quintuple_status": status5,
           "lp": res_out},
          open("f_table_and_lp.json", "w"), indent=1)
print("\nwrote f_table_and_lp.json")
