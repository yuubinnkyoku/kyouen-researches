"""Second-order / third-order identities for m-ovoids of W(3,q): symbolic derivation.

Everything here is exact sympy algebra modulo no assumptions beyond q odd prime.

Symbols
-------
q : field order (odd)
m : ovoid parameter, 1 <= m <= q+1
N = m(q^2+1)        |S|
v = (q+1)(q^2+1)    number of points / number of planes of PG(3,q)
a = (q+1)m - q      |S cap pi| for a plane pi with pole in S
b = (q+1)m          |S cap pi| for a plane pi with pole not in S
n_j                 number of non-isotropic lines L with |S cap L| = j

Identities derived and checked
------------------------------
L1  point-line flags         sum_{L noniso, p in L} |S cap L|  (p in S, p not in S)
L2  second moment of n_j     sum_j j^2 n_j                (via pairs of S-points)
L3  pair-of-lines sums       sum over meeting / skew / polar-paired line pairs
L4  THIRD MOMENT (new)       sum_j C(j,3) n_j  via plane triple counts
L5  order-4 relation         sum_j C(j,4) n_j  vs  D = #general-position 4-subsets
"""
from __future__ import annotations

import json

import sympy as sp

q, m = sp.symbols("q m", positive=True, integer=True)


def C(x, k):
    """Falling-factorial binomial for symbolic x (integer-valued on integers)."""
    r = sp.Integer(1)
    for i in range(k):
        r *= (x - i)
    return sp.expand(r / sp.factorial(k))


N = m * (q ** 2 + 1)
v = (q + 1) * (q ** 2 + 1)
a = (q + 1) * m - q
b = (q + 1) * m
NL = q ** 2 * (q ** 2 + 1)          # number of non-isotropic lines

report = {}

# --------------------------------------------------------------------------
# L1: point-line flag identities (first order, but the "point + line" form)
#   p in S : sum over non-isotropic lines through p of |S cap L|
#   p not in S : same
# --------------------------------------------------------------------------
# p in S: each non-isotropic line through p carries p plus the S-points of S\perp(p)
L1_in = sp.expand(q * m * (q - 1) + q ** 2 + q)
L1_out = sp.expand(m * q * (q - 1))
# independent check: sum over p in S of the two values must equal sum_j j n_j
check_L1 = sp.simplify(
    N * L1_in + (v - N) * L1_out - (m * NL) * (q + 1)
)
# sum over all points p of "sum over nonisotropic lines through p of |S cap L|"
# = sum_L |S cap L| * (q+1) = (q+1) * m * NL ; must match identically
report["L1_in_S"] = str(L1_in)
report["L1_out_S"] = str(L1_out)
report["L1_global_check"] = str(check_L1)

# --------------------------------------------------------------------------
# L2: second moment -- determined by (q,m)
#   P2 := sum_j C(j,2) n_j = #pairs of S-points joined by a non-isotropic line
#        = C(N,2) - (q+1)(q^2+1) C(m,2)
# --------------------------------------------------------------------------
P2 = sp.expand(C(N, 2) - (q + 1) * (q ** 2 + 1) * C(m, 2))
M1 = sp.expand(m * NL)                                   # sum j n_j
M2 = sp.expand(2 * P2 + M1)                              # sum j^2 n_j
report["L2_P2"] = str(P2)
report["L2_M1"] = str(M1)
report["L2_M2"] = str(M2)

# --------------------------------------------------------------------------
# L3: pair-of-lines sums (second order in the lines)
#   (i)  sum over non-isotropic L, M meeting at a point, L != M, of |S cap L||S cap M|
#        = sum_p sigma_p^2 - sum_L |S cap L|^2 ,  sigma_p = sum_{L noniso, p in L} |S cap L|
#   (ii) sum over skew pairs of non-isotropic lines
# Both are determined by M1, M2, L1_in, L1_out.
# --------------------------------------------------------------------------
sigma_in, sigma_out = L1_in, L1_out
meet_sum = sp.expand(N * sigma_in ** 2 + (v - N) * sigma_out ** 2 - M2)
allpairs_sum = sp.expand(M1 ** 2)
skew_sum = sp.expand(allpairs_sum - M2 - meet_sum)       # unordered, L != M
report["L3_sigma_in"] = str(sigma_in)
report["L3_sigma_out"] = str(sigma_out)
report["L3_meeting_pairs"] = str(meet_sum)
report["L3_skew_pairs"] = str(skew_sum)

# polar-paired contribution: sum over the q^2(q^2+1)/2 polar pairs of j*(2m-j)
P2m = sp.expand(m * NL)
polar_pair_sum = sp.expand(
    sp.Rational(1, 2) * (sp.expand(2 * m * M1) - M2)
)
report["L3_polar_pair_sum"] = str(polar_pair_sum)

# --------------------------------------------------------------------------
# L4: THIRD MOMENT (new identity).  Planes: every plane is perp(p) for a unique
# pole p, so Sum_pi C(t_pi,3) = N C(a,3) + (v-N) C(b,3).  Every 3-subset of
# PG(3,q) is collinear (q+1 planes through its line) or spans a unique plane, so
#   Sum_pi C(t_pi,3) = (C(N,3) - Col) + (q+1) Col = C(N,3) + q Col .
# Hence Col is determined and
#   T3 := sum_{noniso L} C(|S cap L|,3) = Col - (q+1)(q^2+1) C(m,3) .
# --------------------------------------------------------------------------
planecount3 = sp.expand(N * C(a, 3) + (v - N) * C(b, 3))
Col = sp.expand((planecount3 - C(N, 3)) / q)
T3 = sp.expand(Col - (q + 1) * (q ** 2 + 1) * C(m, 3))
report["L4_plane_count3"] = str(planecount3)
report["L4_Col"] = str(sp.factor(Col))
report["L4_T3"] = str(sp.factor(T3))
report["L4_T3_expanded"] = str(sp.expand(T3))
report["L4_divisibility_Col"] = "checked on grid below"

# closed form of the whole moment vector
report["L4_M3"] = str(sp.factor(sp.expand(6 * T3 + 6 * P2 + M1)))   # sum j^3 n_j

# --------------------------------------------------------------------------
# L5: order-4.  D := #{4-subsets of S spanning all of PG(3,q)} (det != 0).
#   Sum_pi C(t_pi,4) = (#coplanar 4-subsets spanning a plane) + (q+1)(#collinear 4)
#                    = (C(N,4) - D - K4) + (q+1) K4 = C(N,4) - D + q K4
# with K4 := sum_{noniso L} C(|S cap L|,4) + (q+1)(q^2+1) C(m,4).
# So  D = C(N,4) + q K4 - Sum_pi C(t_pi,4)  -- one equation, two unknowns.
# --------------------------------------------------------------------------
planecount4 = sp.expand(N * C(a, 4) + (v - N) * C(b, 4))
report["L5_plane_count4"] = str(planecount4)
K4_iso = sp.expand((q + 1) * (q ** 2 + 1) * C(m, 4))
report["L5_K4_isotropic_part"] = str(K4_iso)

# --------------------------------------------------------------------------
# calibration grid: integrality + non-negativity of every derived quantity
# --------------------------------------------------------------------------
CAL = [(3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (9, 5), (11, 6), (13, 7), (3, 1), (5, 1), (3, 3)]

quantities = {
    "N": N, "P2": P2, "M1": M1, "M2": M2,
    "sigma_in": sigma_in, "sigma_out": sigma_out,
    "meeting_pairs": meet_sum, "skew_pairs": skew_sum, "polar_pair_sum": polar_pair_sum,
    "plane_count3": planecount3, "Col": Col, "T3": T3,
    "plane_count4": planecount4,
}

grid = {}
for (qq, mm) in CAL:
    sub = {q: qq, m: mm}
    row = {}
    for name, expr in quantities.items():
        val = sp.simplify(expr.subs(sub))
        row[name] = int(val)
        assert val == int(val), (name, qq, mm, val)
    h = {}
    for j in range(0, 2 * mm + 1):
        val = ({k: sp.simplify(v.subs(sub)) for k, v in quantities.items()})
    # T3 must be a non-negative integer
    assert row["T3"] >= 0, (qq, mm, row["T3"])
    assert row["Col"] >= 0
    grid[f"q{qq}m{mm}"] = row

report["calibration"] = grid

# integrality grid over all q,m
bad = []
for qq in range(3, 26, 2):
    for mm in range(0, qq + 2):
        sub = {q: qq, m: mm}
        for name, expr in quantities.items():
            val = sp.simplify(expr.subs(sub))
            if val != int(val):
                bad.append((qq, mm, name, str(val)))
report["integrality_failures_all_qm"] = bad

# non-negativity of T3 over the whole grid
neg = []
for qq in range(3, 26, 2):
    for mm in range(0, qq + 2):
        sub = {q: qq, m: mm}
        if sp.simplify(T3.subs(sub)) < 0:
            neg.append((qq, mm, str(sp.simplify(T3.subs(sub)))))
report["T3_negative_points"] = neg

with open("symbolic_second_order.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=1)

print("L1 in S :", L1_in)
print("L1 out S:", L1_out, " global check:", sp.simplify(check_L1))
print("M1 =", M1)
print("P2 =", P2)
print("M2 =", M2)
print("meeting pairs =", meet_sum)
print("skew pairs    =", skew_sum)
print("polar pair sum=", polar_pair_sum)
print("Col =", sp.factor(Col))
print("T3  =", sp.factor(T3))
print("M3  =", sp.factor(sp.expand(6 * T3 + 6 * P2 + M1)))
print("plane_count4 =", planecount4)
print()
print("calibration:")
for k, row in grid.items():
    print(" ", k, {kk: row[kk] for kk in ("N", "P2", "M1", "M2", "T3", "Col")})
print()
print("integrality failures:", bad)
print("T3 negative at:", neg)
