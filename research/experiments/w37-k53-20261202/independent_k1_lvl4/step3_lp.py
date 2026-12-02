"""Step 3: solve the level-cover LP exactly for several families of subsets.

Reads a JSON file produced by step2_f_table.py  ({"rows": [{A, k, f, ...}, ...]})
and solves, for each family of included subset sizes, the exact rational LP

    minimise  sum_A lam_A f(A)   s.t.  sum_{A ni t} lam_A >= 1 (each level t), lam >= 0

prints the optimum, the optimal lam, the dual y, and the resulting integer bound
alpha(H') <= floor(optimum).
"""
import sys
import json
import itertools
from fractions import Fraction as F
from lp_exact import level_cover_lp

inputs = sys.argv[1:] or ["out_k12.json", "out_k34.json", "out_k5.json"]
rows = []
for fn in inputs:
    try:
        with open(fn) as f:
            rows += json.load(f)["rows"]
    except FileNotFoundError:
        pass

fvals = {}
for r in rows:
    A = tuple(r["A"])
    assert fvals.get(A, r["f"]) == r["f"], f"inconsistent f for {A}"
    fvals[A] = r["f"]
LEVELS = (1, 2, 3, 4, 5, 6)
cap = 8
print(f"known subsets: {len(fvals)}  "
      f"by size: { {k: sum(1 for A in fvals if len(A) == k) for k in range(1, 7)} }")

fam = {}
fam["singletons"] = [A for A in fvals if len(A) == 1]
fam["|A|<=2"] = [A for A in fvals if len(A) <= 2]
fam["|A|<=3"] = [A for A in fvals if len(A) <= 3]
fam["|A|<=4"] = [A for A in fvals if len(A) <= 4]
fam["|A|<=5"] = [A for A in fvals if len(A) <= 5]
fam["|A|<=6 (incl full set = alpha itself)"] = [A for A in fvals]

out = {}
for name, fam_keys in fam.items():
    sub = {A: fvals[A] for A in fam_keys}
    res = level_cover_lp(sub, LEVELS)
    val, lam = res[0], res[1]
    out[name] = {"value": str(val), "float": float(val),
                 "floor": val.numerator // val.denominator,
                 "lam": {",".join(map(str, A)): str(v) for A, v in lam.items() if v != 0},
                 "n_subsets": len(sub)}
    print(f"{name:45s} LP optimum = {val}  (floor {val.numerator//val.denominator})   "
          f"active lam: "
          f"{ {','.join(map(str,A)): str(v) for A,v in lam.items() if v != 0} }")

# ---- what deficits would be needed to reach a bound B?  -------------------
# value = sum_A lam_A (8|A| - delta_A) = 8*sum_t c_t - sum_A lam_A delta_A
# with c_t = sum_{A ni t} lam_A >= 1.  Hence  value <= 42  requires
# sum_A lam_A delta_A >= 8*sum_t c_t - 42 >= 6.
print("\nSensitivity: reaching a bound B needs total weighted deficit "
      "sum lam*delta >= 48 - B (when every level is covered exactly once).")
for B in (47, 46, 44, 43, 42, 41, 40, 36, 33, 31):
    print(f"   B={B}: needs sum_A lam_A delta_A >= {48-B}")

with open("lp_results.json", "w") as f:
    json.dump({"fvals": {",".join(map(str, A)): v for A, v in fvals.items()},
               "families": out}, f, indent=1)
print("\nwrote lp_results.json")
