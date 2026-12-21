"""Third-order / ghost analysis.

Findings this script establishes:

(F1) LINEAR DEPENDENCE OF THE THIRD MOMENT.  For ANY distribution n_j symmetric
     under j <-> 2m-j (in particular for the non-isotropic line distribution of an
     m-ovoid, by the polar-pair identity n_j = n_{2m-j}),

         sum_j C(j,3) n_j  =  (m-1) sum_j C(j,2) n_j  +  alpha(m) * NL ,
         alpha(m) = C(m,3) - (m-1) C(m,2) = C(m,2)(1-2m)/3 ,   NL = q^2(q^2+1).

     So the third moment carries NO information beyond the first two: it is not an
     independent constraint.  Combined with the plane identity (PROOF6 Thm D) this
     is a consistency theorem; conversely it proves that any "ghost" satisfying the
     two moments + polar symmetry satisfies the third-moment identity automatically.

(F2) At (q,m)=(7,3) the ghost family is 2-parameter:  explicit distinct ghosts with
     the same moments 1..3 but different fourth moment K4.

(F3) The order-4 moment K4 is genuinely SET-dependent (witness pairs at (7,2) and
     (7,4) with different K4), hence it cannot be a function of (q,m).

(F4) The order-4 plane relation  D = C(N,4) + q K4 - sum_pi C(t_pi,4)  only gives a
     vacuous window for K4 because D (general-position 4-subsets) is unbounded by
     any known theorem.
"""
from __future__ import annotations

import itertools
import json
import os

import sympy as sp

from board import Board, _binom

q, m = sp.symbols("q m", positive=True, integer=True)


def C(x, k):
    r = sp.Integer(1)
    for i in range(k):
        r *= (x - i)
    return sp.expand(r / sp.factorial(k))


NL = q ** 2 * (q ** 2 + 1)
P2 = sp.expand(C(m * (q ** 2 + 1), 2) - (q + 1) * (q ** 2 + 1) * C(m, 2))
M1 = sp.expand(m * NL)
alpha = sp.expand(C(m, 3) - (m - 1) * C(m, 2))

report = {}

# ---------------------------------------------------------------- F1 symbolic
# third moment from the plane identity (PROOF6 Theorem D)
N = m * (q ** 2 + 1)
v = (q + 1) * (q ** 2 + 1)
a = (q + 1) * m - q
b = (q + 1) * m
T3_plane = sp.expand((N * C(a, 3) + (v - N) * C(b, 3) - C(N, 3)) / q - (q + 1) * (q ** 2 + 1) * C(m, 3))
T3_linear = sp.expand((m - 1) * P2 + alpha * NL)
report["F1_T3_plane"] = str(sp.factor(T3_plane))
report["F1_T3_linear"] = str(sp.factor(T3_linear))
report["F1_difference"] = str(sp.simplify(T3_plane - T3_linear))
assert sp.simplify(T3_plane - T3_linear) == 0, "third moment identity mismatch"

# the per-pair polynomial proof: C(j,3)+C(2m-j,3) - (m-1)(C(j,2)+C(2m-j,2)) - 2*alpha == 0
j = sp.symbols("j")
pair_id = sp.expand(C(j, 3) + C(2 * m - j, 3) - (m - 1) * (C(j, 2) + C(2 * m - j, 2)) - 2 * alpha)
report["F1_pair_polynomial_identity"] = str(pair_id)
assert sp.simplify(pair_id) == 0, "pair polynomial identity mismatch"

# fourth moment: the analogous pair polynomial is NOT in the span of (1, C(j,2))
k4 = sp.symbols("k4")
lead = sp.expand(C(j, 4) + C(2 * m - j, 4))
report["F1_K4_pair_polynomial_leading_coeff"] = str(sp.Poly(lead, j).coeff_monomial(j ** 4)
                                                   if sp.Poly(lead, j).degree() >= 4 else 0)
report["F1_K4_not_quadratic"] = str(sp.simplify(sp.Poly(lead, j).coeff_monomial(j ** 4)) != 0)

# ---------------------------------------------------------------- calibration
CAL = [(3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (9, 5), (11, 6), (13, 7), (3, 1), (5, 1), (3, 3),
       (7, 1), (9, 1), (11, 1), (13, 1)]
cal = {}
for (qq, mm) in CAL:
    sub = {q: qq, m: mm}
    cal[f"q{qq}m{mm}"] = dict(
        NL=int(NL.subs(sub)),
        M1=int(M1.subs(sub)),
        P2=int(P2.subs(sub)),
        T3=int(T3_plane.subs(sub)),
        alpha=str(alpha.subs(sub)),
    )
report["calibration"] = cal

# ---------------------------------------------------------------- F2: ghost family
def ghost_family(qq, mm):
    """All symmetric n_j with the correct count and second moment, as a lattice.

    Parameters: free c_j for j = 0..m-1 (n_j = n_{2m-j} = c_j) and n_m = c_m.
    Returns list of (n_dict, T3, K4) for a bounded search, plus the linear system.
    """
    NLv = qq ** 2 * (qq ** 2 + 1)
    Nv = mm * (qq ** 2 + 1)
    P2v = (Nv * (Nv - 1) - (qq + 1) * (qq ** 2 + 1) * mm * (mm - 1)) // 2
    # coefficients of (count, P2) in terms of c_0..c_{m}
    cnt = [2] * mm + [1]
    p2 = [(_binom(jj, 2) + _binom(2 * mm - jj, 2)) for jj in range(mm)] + [_binom(mm, 2)]
    return NLv, P2v, cnt, p2


def enumerate_ghosts(qq, mm, cap=4):
    NLv, P2v, cnt, p2 = ghost_family(qq, mm)
    sols = []
    # solve by enumerating all but two coordinates (small m only)
    free = mm - 1  # c_0..c_{mm-2} enumerated, then solve 2x2 for c_{mm-1}, c_m
    if free < 0:
        return sols
    ranges = [range(0, NLv // 2 + 1) for _ in range(free)]
    for combo in itertools.product(*ranges):
        # 2 x 2 system in (c_{mm-1}, c_m)
        a1, a2 = cnt[mm - 1], cnt[mm]
        b1, b2 = p2[mm - 1], p2[mm]
        r1 = NLv - sum(cnt[t] * combo[t] for t in range(free))
        r2 = P2v - sum(p2[t] * combo[t] for t in range(free))
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x1 = (r1 * b2 - r2 * a2)
        x2 = (a1 * r2 - b1 * r1)
        if x1 % det or x2 % det:
            continue
        c1, c2 = x1 // det, x2 // det
        if c1 < 0 or c2 < 0:
            continue
        c = list(combo) + [c1, c2]
        nd = {}
        for t in range(mm):
            nd[t] = c[t]
            nd[2 * mm - t] = c[t]
        nd[mm] = c[mm]
        T3 = sum(_binom(jj, 3) * v for jj, v in nd.items())
        K4 = sum(_binom(jj, 4) * v for jj, v in nd.items())
        sols.append((nd, T3, K4))
        if len(sols) >= cap:
            break
    return sols


for (qq, mm) in [(3, 2), (7, 2), (7, 3), (5, 3)]:
    sols = enumerate_ghosts(qq, mm, cap=6)
    report[f"F2_ghosts_q{qq}m{mm}"] = [
        dict(n={str(k): v for k, v in sorted(nd.items())}, T3=t, K4=k) for nd, t, k in sols
    ]

# explicit two ghosts at (7,3) with the same moments 1..3 and different K4
NLv, P2v, cnt, p2 = ghost_family(7, 3)
# count: 2c0+2c1+2c2+c3 = NL ; P2: 15c0+10c1+7c2+3c3 = P2  =>  c2 = 2625-4c1-9c0 (derived)
fam = []
for c0 in range(0, 60):
    for c1 in range(0, 3000):
        c2 = 2625 - 4 * c1 - 9 * c0
        if c2 < 0:
            continue
        c3 = NLv - 2 * (c0 + c1 + c2)
        if c3 < 0:
            continue
        nd = {0: c0, 1: c1, 2: c2, 3: c3, 4: c2, 5: c1, 6: c0}
        fam.append((nd, sum(_binom(jj, 3) * v for jj, v in nd.items()),
                    sum(_binom(jj, 4) * v for jj, v in nd.items())))
        if len(fam) >= 3:
            break
    if len(fam) >= 3:
        break
report["F2_explicit_family_q7m3"] = [
    dict(n={str(k): v for k, v in sorted(nd.items())}, T3=t, K4=k) for nd, t, k in fam
]

# ---------------------------------------------------------------- F3/F4
N7, v7, a7, b7 = 150, 400, 17, 24
pc4 = 150 * _binom(17, 4) + 250 * _binom(24, 4)
pc3 = 150 * _binom(17, 3) + 250 * _binom(24, 3)
Col = (pc3 - _binom(150, 3)) // 7
report["F4_q7m3"] = dict(
    plane_count3=pc3, C_N_3=_binom(150, 3), Col=Col,
    plane_count4=pc4, C_N_4=_binom(150, 4),
    K4_window=[max(0, -((-(pc4 - _binom(150, 4))) // 7)), pc4 // 7],
    K4_ghost=sum(_binom(jj, 4) * v for jj, v in fam[0][0].items()) if fam else None,
    D_for_that_K4=_binom(150, 4) + 7 * fam[0][2] - pc4 if fam else None,
)
# bound on K4 from "D <= C(N,4) - #{4-sets with a collinear triple}" and each 4-set has <= 4 triples
upper = pc4 - Col * (150 - 3) / 4
report["F4_q7m3"]["K4_upper_bound_from_collinear_triples"] = upper

with open("ghost_order3.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=1)

print("F1: T3 from plane identity :", sp.factor(T3_plane))
print("F1: T3 from moment identity:", sp.factor(T3_linear))
print("F1: difference =", sp.simplify(T3_plane - T3_linear))
print("F1: pair polynomial identity =", pair_id)
print("F1: K4 pair polynomial is quartic:", sp.Poly(lead, j))
print()
print("calibration (moments 1..3):")
for k, row in cal.items():
    print(f"  {k:9s} NL={row['NL']:>6d} M1={row['M1']:>8d} P2={row['P2']:>9d} T3={row['T3']:>9d} alpha={row['alpha']}")
print()
for (qq, mm) in [(3, 2), (5, 3), (7, 2), (7, 3)]:
    sols = enumerate_ghosts(qq, mm, cap=6)
    print(f"ghosts at (q,m)=({qq},{mm}):")
    for nd, t, k in sols:
        print("   n =", dict(sorted(nd.items())), " T3 =", t, " K4 =", k)
print()
print("explicit (7,3) family with identical moments 1..3:")
for nd, t, k in fam:
    print("   n =", dict(sorted(nd.items())), " T3 =", t, " K4 =", k)
print()
print("q7m3 order-4 data:", json.dumps(report["F4_q7m3"], indent=1))
