"""Audit part D: exact arithmetic of K1523's numbers (no geometry needed)."""
import json
from math import comb

out = {}
q = 7
# ---------------- Thm L / D at (7,3)
for (qq, m) in [(7, 2), (7, 3), (7, 4), (5, 3)]:
    N = m * (qq * qq + 1)
    v = (qq + 1) * (qq * qq + 1)
    t_in = 1 + (qq + 1) * (m - 1)
    t_out = (qq + 1) * m
    s = N * comb(t_in, 4) + (v - N) * comb(t_out, 4)
    out[f"L_{(qq,m)}"] = {"N": N, "v": v, "t_in": t_in, "t_out": t_out,
                          "sum_planes_C(t,4)": s}
N, v = 150, 400
t_in, t_out = 17, 24
CN4 = comb(N, 4)
out["D_const_m3"] = {"C(150,4)": CN4, "sum_planes": N * comb(t_in, 4) + (v - N) * comb(t_out, 4),
                     "C(N,4)-sum": CN4 - (N * comb(t_in, 4) + (v - N) * comb(t_out, 4)),
                     "claimed_17246775": 17246775}

# ---------------- Thm K at (7,3)
d, e, t = 16, 1200, 400
Nonadj = comb(N, 2) - e
sumC = N * comb(d, 2)
C4min = (sumC - e - Nonadj) * 1
C4max = (sumC - e) // 8 * comb(8, 2)
out["K_m3"] = {"sum": -d, "sum2": 2 * e - d * d, "sum3": 6 * t - d ** 3,
               "nonadj_pairs": Nonadj, "sum_c_over_nonadj": sumC - e,
               "C4_min": C4min, "C4_max": C4max,
               "trA4_min": N * d * d + 2 * sumC + 4 * C4min,
               "trA4_max": N * d * d + 2 * sumC + 4 * C4max,
               "sum4_min": N * d * d + 2 * sumC + 4 * C4min - d ** 4,
               "sum4_max": N * d * d + 2 * sumC + 4 * C4max - d ** 4}
# brute-force check of the C4 min/max combinatorial optimisation
def min_sum_C(sum_c, cnt, cmax=8):
    # minimise sum C(c,2) with sum c = sum_c over cnt entries in [0,cmax]
    base = sum_c // cnt
    rem = sum_c - base * cnt
    vals = [base + 1] * rem + [base] * (cnt - rem)
    return sum(x * (x - 1) // 2 for x in vals)

def max_sum_C(sum_c, cnt, cmax=8):
    full = sum_c // cmax
    rem = sum_c - full * cmax
    return full * comb(cmax, 2) + (comb(rem, 2) if rem else 0)

out["K_m3"]["C4_min_bruteforce"] = min_sum_C(16800, 9975)
out["K_m3"]["C4_max_bruteforce"] = max_sum_C(16800, 9975)

# ---------------- Thm M at (7,3)
NL = q * q * (q * q + 1)
P2 = comb(N, 2) - e
out["M_m3"] = {"NL": NL, "P2": P2, "P2-3NL": P2 - 3 * NL}
vals = {}
for n0 in range(0, 3000):
    for n1 in range(0, 3000):
        n2 = (P2 - 3 * NL) - 9 * n0 - 4 * n1
        if n2 < 0:
            continue
        n3 = NL - 2 * (n0 + n1 + n2)
        if n3 < 0:
            continue
        K4 = 15 * n0 + 5 * n1 + n2
        assert K4 == (P2 - 3 * NL) + 6 * n0 + n1, (K4, n0, n1)
        vals.setdefault(K4, (n0, n1, n2, n3))
out["M_m3"]["n_distinct_K4"] = len(vals)
out["M_m3"]["K4_min"] = min(vals)
out["M_m3"]["K4_max"] = max(vals)
out["M_m3"]["argmin"] = vals[min(vals)]
out["M_m3"]["argmax"] = vals[max(vals)]
out["M_m3"]["n_feasible_solutions"] = int(sum(1 for n0 in range(0, 400) for n1 in range(0, 500)
                                              if (lambda n2, n3: n2 >= 0 and n3 >= 0)(
        (P2 - 3 * NL) - 9 * n0 - 4 * n1, NL - 2 * (n0 + n1 + (P2 - 3 * NL) - 9 * n0 - 4 * n1))))
K4lo, K4hi = min(vals), max(vals)
out["M_m3"]["D_lo"] = 17246775 + 7 * K4lo
out["M_m3"]["D_hi"] = 17246775 + 7 * K4hi
out["M_m3"]["width"] = 7 * (K4hi - K4lo)

# ---------------- Thm N at (7,3)
GPT = comb(N, 3) - 8100
out["N_m3"] = {"GPT": GPT, "4D_const": (N - 24) * GPT,
               "n_in_lo": 77700 + 4 * K4lo, "n_in_hi": 77700 + 4 * K4hi}
for K4 in (K4lo, K4hi):
    D = 17246775 + 7 * K4
    fourD = (N - 24) * GPT + 7 * (77700 + 4 * K4)
    out["N_m3"].setdefault("check", []).append({"K4": K4, "4D_from_D": 4 * D, "4D_from_N": fourD,
                                                "equal": 4 * D == fourD})

# ---------------- (5,3) calibration
q5, m5 = 5, 3
N5 = m5 * (q5 * q5 + 1)
NL5 = q5 * q5 * (q5 * q5 + 1)
nj = {0: 23, 1: 56, 2: 154, 3: 184, 4: 154, 5: 56, 6: 23}
P2_5 = sum(comb(j, 2) * v for j, v in nj.items())
K4_5 = sum(comb(j, 4) * v for j, v in nj.items())
out["calibration_q5"] = {"N": N5, "NL": NL5, "P2": P2_5, "P2-3NL": P2_5 - 3 * NL5,
                         "K4_from_nj": K4_5, "closed_form": (P2_5 - 3 * NL5) + 6 * nj[0] + nj[1],
                         "sum_nj": sum(nj.values()), "symmetry": all(nj[j] == nj[6 - j] for j in range(7))}
# (7,2) calibration: K4 = n0
out["calibration_q7m2"] = {"note": "for m=2 K4 = n0 (only C(j,4) with j>=4 contributes and n4=n0)"}
json.dump(out, open("part_d.json", "w"), indent=1)
print(json.dumps(out, indent=1))
