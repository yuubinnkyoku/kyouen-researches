"""Tiny read-only pilot for Muse's A2-1 gate and A1-1 F count.

Reads existing K3291 JSON artifacts (no repo writes, no bytecode writes).
Computes the S-orbit matrix rank, the saturated integer kernel of N^T, the
dimensions of the 2-cover profile polytope, and the number of C5-orbits on
lines disjoint from Y0. Output: scratch/opencode-round2-muse/tiny_pilot.json.
"""
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np
from sympy import Matrix, ZZ, lcm
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "research/experiments/w37-singer-m4-split-20261225/output"
HERE = Path(__file__).resolve().parent

d = json.loads((OUT / "invariant_m4_covers.json").read_text(encoding="utf-8"))
s = json.loads((OUT / "structure.json").read_text(encoding="utf-8"))
N = d["N"]
orbs = d["line_orbits"]
Y0 = set(s["known_2covers"][0]["census_lines"])
caps = [25 - len(Y0 & set(o)) for o in orbs]
c = [25 - cap for cap in caps]

res = {
    "source": "research/experiments/w37-singer-m4-split-20261225/output/{invariant_m4_covers,structure}.json",
    "note": "Tiny scout pilot only; not a proof artifact and not part of the repo SSOT.",
    "rank_Q_N": int(Matrix(N).rank()),
    "caps": caps,
    "Y0_profile": c,
    "Y0_profile_check": [sum(c[k] * N[k][j] for k in range(16)) for j in range(16)],
}

ns = Matrix(N).T.nullspace()
B = []
for v in ns:
    den = lcm([x.q for x in v])
    iv = [int(x * den) for x in v]
    g = 0
    for x in iv:
        g = math.gcd(g, abs(x))
    B.append([x // g for x in iv])
res["nullity"] = len(ns)

# The cleared rational nullspace basis is NOT saturated: its row-lattice SNF
# is [1,1,1,5,5,5,5], index 625 in the full integer kernel.  Use Smith
# decomposition of B to obtain a saturated basis (rows of T^{-1}), then LLL.
dm = DomainMatrix([[ZZ(x) for x in row] for row in B], (7, 16), ZZ)
a, s, t = smith_normal_decomp(dm)
Am, Sm, Tm = a.to_Matrix(), s.to_Matrix(), t.to_Matrix()
Tinv = Tm.inv()
saturated = [[int(Tinv[i, j]) for j in range(16)] for i in range(7)]
assert all(
    all(sum(w[k] * N[k][j] for k in range(16)) == 0 for j in range(16))
    for w in saturated
)
SW = smith_normal_form(Matrix(saturated))
assert [int(SW[i, i]) for i in range(7)] == [1] * 7
Rb = [[int(x) for x in row] for row in Matrix(saturated).lll(delta=0.75).tolist()]
res["rational_basis_snf"] = [int(Am[i, i]) for i in range(7)]
res["saturated_kernel_snf"] = [int(SW[i, i]) for i in range(7)]
res["saturated_lll_basis"] = Rb

# Every integer solution is u = c + t Rb (t in Z^7).  Bound each t_i by LP
# over 0<=u<=caps using scipy HiGHS; the integer box below contains all
# feasible profiles.  Count in that box is estimated by uniform Monte Carlo.
from scipy.optimize import linprog

capsf = np.array(caps, dtype=float)
cf = np.array(c, dtype=float)
Rfl = np.array(Rb, dtype=float)
A = np.vstack([-Rfl.T, Rfl.T])
b = np.concatenate([cf, capsf - cf])
ranges = []
for i in range(7):
    e = np.zeros(7)
    e[i] = 1.0
    lo = linprog(e, A_ub=A, b_ub=b, bounds=[(None, None)] * 7, method="highs")
    hi = linprog(-e, A_ub=A, b_ub=b, bounds=[(None, None)] * 7, method="highs")
    ranges.append((lo.fun, -hi.fun))
assert all(lo <= hi for lo, hi in ranges)
lo_int = [math.floor(a_) for a_, _ in ranges]
hi_int = [math.ceil(b_) for _, b_ in ranges]
box_size = math.prod(h - l + 1 for l, h in zip(lo_int, hi_int))
res["t_lp_ranges"] = [[round(x, 6), round(y, 6)] for x, y in ranges]
res["t_enum_box"] = list(zip(lo_int, hi_int))
res["t_box_size"] = box_size

B_int = np.array(Rb, dtype=np.int64)
c_int = np.array(c, dtype=np.int64)
caps_int = np.array(caps, dtype=np.int64)
rng = np.random.default_rng(20261226)
n_samples = 2_000_000
seen = 0
examples = []
chunk = 200_000
for _ in range(n_samples // chunk):
    T = np.column_stack(
        [rng.integers(l, h + 1, size=chunk, dtype=np.int64) for l, h in zip(lo_int, hi_int)]
    )
    U = c_int + T @ B_int
    ok = np.all((U >= 0) & (U <= caps_int), axis=1)
    n_ok = int(ok.sum())
    seen += n_ok
    if n_ok and len(examples) < 5:
        for row in U[ok][: 5 - len(examples)]:
            examples.append(row.tolist())
frac = seen / n_samples
se = math.sqrt(frac * (1 - frac) / n_samples)
res["profile_count_method"] = "uniform Monte Carlo in full LP box; not exact enumeration"
res["mc_samples"] = n_samples
res["mc_feasible"] = seen
res["mc_fraction"] = frac
res["mc_fraction_se"] = se
res["estimated_capped_profiles_2cover"] = int(round(frac * box_size))
res["estimated_profiles_se"] = int(round(se * box_size))
res["profile_examples"] = examples

# C5 orbits: each S-orbit list is [L, gL, g^2 L, ...]; C5=<g^5> splits it
# into 5 orbits of size 5 with indices congruent mod 5.
C5_orbits = []
for orb in orbs:
    assert len(orb) == 25
    for r in range(5):
        C5_orbits.append([orb[r + 5 * t] for t in range(5)])
assert len({x for o in C5_orbits for x in o}) == 400
free_C5 = [o for o in C5_orbits if not (set(o) & Y0)]
res["C5_orbit_sizes"] = sorted({len(o) for o in C5_orbits})
res["C5_orbit_count"] = len(C5_orbits)
res["C5_free_orbits_F"] = len(free_C5)
res["C5_needed_for_100_lines"] = 20
# With F=21, a C5-invariant disjoint 100-line set is exactly 20 of the 21
# fully-free C5 orbits: C(21,20)=21 candidates. Check each directly.
lines = d["lines"]
candidates = []
if len(free_C5) >= 20:
    for omit in range(len(free_C5)):
        sel = [o for i, o in enumerate(free_C5) if i != omit]
        Z = {l for o in sel for l in o}
        assert len(Z) == 100 and not (Z & Y0)
        loads = Counter()
        for l in Z:
            loads.update(lines[l])
        hist = Counter(loads.get(pt, 0) for pt in range(400))
        defect = sum(abs(loads.get(pt, 0) - 2) for pt in range(400))
        candidates.append(
            {"omitted_free_C5_orbit": omit, "defect_L1": defect,
             "load_histogram": dict(sorted(hist.items()))}
        )
candidates.sort(key=lambda x: x["defect_L1"])
res["C5_invariant_disjoint_Z_found"] = any(x["defect_L1"] == 0 for x in candidates)
res["C5_candidates_tested"] = len(candidates)
res["C5_best_candidates"] = candidates[:3]

(HERE / "tiny_pilot.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k not in ("saturated_lll_basis", "mc_samples")}, indent=2))
