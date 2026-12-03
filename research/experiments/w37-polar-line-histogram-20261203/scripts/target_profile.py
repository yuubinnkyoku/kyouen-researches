"""The polar-line profile a hypothetical 3-ovoid of W(3,7) would have to satisfy.

Everything here is a closed form; no search is done.  Relations used (all proved):
  (R1)  sum_j n_j        = #polar lines                     (definition)
  (R2)  sum_j j n_j      = |S| q^2                          (each point is on q^2 polar lines)
  (R3)  sum_j C(j,2) n_j = #non-collinear pairs of S        (a non-collinear pair spans a
                                                             polar line, and conversely)
  (T)   n_j = n_{2m-j}                                      (polar-pair theorem)
"""

import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = 7
V = (Q + 1) * (Q * Q + 1)
ISO = (Q + 1) * (Q * Q + 1)
POL = (Q * Q + 1) * (Q * Q + Q + 1) - ISO
POL_AT_POINT = Q * Q
PERP = Q * Q + Q + 1


def profile(m):
    size = m * (Q * Q + 1)
    return {
        "m": m,
        "size": size,
        "symmetry": f"n_j = n_{{{2 * m}-j}}",
        "max_polar_intersection": min(2 * m, Q + 1),
        "n_j_zero_above": 2 * m,
        "forced_lower_bound_on_every_polar_line": max(0, 2 * m - (Q + 1)),
        "sum_n_j": POL,
        "sum_j_n_j": size * POL_AT_POINT,
        "sum_C2_n_j": size * (size - 1 - (Q + 1) * (m - 1)) // 2,
        "inner_degree_in_S": (Q + 1) * (m - 1),
        "plane_counts": {"p_in_S": (Q + 1) * m - Q, "p_not_in_S": (Q + 1) * m},
    }


def m3_system():
    """The two independent linear relations left after (T) at m=3, plus the target numbers."""
    # n_0..n_3 free with n_4=n_2, n_5=n_1, n_6=n_0, n_7=n_8=0
    # (R1): 2(n0+n1+n2) + n3 = 2450
    # (R3): 15 n0 + 10 n1 + 7 n2 + 3 n3 = 9975   ->  9 n0 + 4 n1 + n2 = 2625
    out = []
    for n0 in range(0, 1226):
        rest = 2625 - 9 * n0
        if rest < 0:
            break
        for n1 in range(0, 1226):
            rem3 = rest - 4 * n1
            if rem3 < 0:
                break
            n2 = rem3
            A = n0 + n1 + n2
            n3 = 2450 - 2 * A
            if n3 >= 0:
                out.append([n0, n1, n2, n3])
    return {
        "equations": [
            "2(n0+n1+n2) + n3 = 2450",
            "9 n0 + 4 n1 + n2 = 2625  (equivalent to the C(j,2) relation; the third moment adds nothing)",
        ],
        "solutions_nonneg_integer": len(out),
        "examples": out[:3] + out[-3:],
        "conclusion": "the polar-pair theorem cuts j<=6 but leaves a non-empty family; no exclusion",
    }


def main():
    rep = {
        "q": Q,
        "points": V,
        "isotropic_lines": ISO,
        "polar_lines": POL,
        "polar_lines_per_point": POL_AT_POINT,
        "profiles": {m: profile(m) for m in range(1, Q + 2)},
        "m3_linear_system": m3_system(),
    }
    out = HERE.parent / "output/target_profile.json"
    out.write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps(rep["profiles"][3], indent=1))
    print(json.dumps(rep["m3_linear_system"], indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
