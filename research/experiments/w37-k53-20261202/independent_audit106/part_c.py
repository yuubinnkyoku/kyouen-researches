"""Audit part C: claim 3 (BLP Thm 4.3 numbers on known m-ovoids), claim 4 ghost enumeration,
and the arithmetic of K1523's figures."""
import json, itertools, sys
import numpy as np
from audit_core import W3q

q = 7
w = W3q(q)


def best_partial_spread(w, k, tries=400, seed=0):
    rng = np.random.default_rng(seed)
    best = []
    for t in range(tries):
        order = rng.permutation(w.nlines)
        used = set()
        chosen = []
        for kk in order:
            L = w.lines[kk]
            if used.isdisjoint(L):
                chosen.append(int(kk))
                used.update(L)
                if len(chosen) == k:
                    break
        if len(chosen) > len(best):
            best = chosen
        if len(best) == k:
            break
    return best


out = {}
# how large a partial spread can a randomised greedy reach?
sizes = {}
for k in (30, 50):
    ps = best_partial_spread(w, k, tries=250, seed=7)
    sizes[k] = len(ps)
out["greedy_partial_spread_max"] = sizes

# collect tight sets
tight = {}
L0 = w.lines[0]
tight["line i=1"] = (set(L0), 1)
ps5 = best_partial_spread(w, 5, seed=11)
t5 = {p for k in ps5 for p in w.lines[k]}
tight["5-line ps i=5"] = (t5, 5)
ps15 = best_partial_spread(w, 15, seed=13)
t15 = {p for k in ps15 for p in w.lines[k]}
tight["15-line ps i=15"] = (t15, 15)
tight["complement of 15 ps i=35"] = (set(range(w.n)) - t15, 35)
ps30 = best_partial_spread(w, 30, seed=17)
if len(ps30) >= 30:
    t30 = {p for k in ps30 for p in w.lines[k]}
    tight["30-line ps i=30"] = (t30, 30)
out["tight_set_check"] = {}
for name, (T, i) in tight.items():
    out["tight_set_check"][name] = {"size": len(T), "tight_index": w.tight_index(T), "claimed_i": i}

# ---- claim 3: BLP Thm 4.3  |O cap T| = m*i
b = json.load(open("part_b.json"))
witnesses = {r["label"]: (r["m"], r["N"]) for r in b["witnesses"]}
# recover the actual point sets: re-run the same search deterministically (same seeds)
from part_b import m_ovoid_local_search
ovoids = {}
T2, c2 = m_ovoid_local_search(w, 2, restarts=25, iters=60000, seed=3)
if c2 == 0:
    ovoids["fresh 2-ovoid"] = (set(T2), 2)
T4, c4 = m_ovoid_local_search(w, 4, restarts=25, iters=60000, seed=5)
if c4 == 0:
    ovoids["fresh 4-ovoid"] = (set(T4), 4)

res3 = []
for oname, (O, m) in ovoids.items():
    # verify m-ovoid from scratch
    tr = w.trace(O)
    ok = bool(np.all(tr == m))
    row = {"ovoid": oname, "m": m, "|O|": len(O), "is_m_ovoid": ok, "hits": {}}
    for tname, (T, i) in tight.items():
        inter = len(O & T)
        row["hits"][tname] = {"|O cap T|": inter, "expected m*i": m * i,
                              "PASS": inter == m * i}
    res3.append(row)
out["claim3_thm43"] = res3
# forced numbers for a hypothetical 3-ovoid
out["claim3_forced_m3"] = {f"i={i}": 3 * i for i in (1, 5, 15, 30, 35)}

# ---- claim 4 M: ghost enumeration at (7,3)
NL = q * q * (q * q + 1)
N = 3 * (q * q + 1)
P2 = N * (N - 1) // 2 - (N // 3) * 16    # edges = N*(q+1)(m-1)/2 = 150*16/2 = 1200
P2 = N * (N - 1) // 2 - N * (q + 1) * (3 - 1) // 2
out["ghost_m3"] = {"NL": NL, "N": N, "P2": P2, "P2_minus_3NL": P2 - 3 * NL}
vals = set()
feas = 0
for n0 in range(0, 2000):
    for n1 in range(0, 2000):
        n2 = (P2 - 3 * NL) - 9 * n0 - 4 * n1
        if n2 < 0:
            continue
        n3 = NL - 2 * (n0 + n1 + n2)
        if n3 < 0:
            continue
        K4 = 15 * n0 + 5 * n1 + n2
        assert K4 == (P2 - 3 * NL) + 6 * n0 + n1
        vals.add(K4)
        feas += 1
out["ghost_m3"]["n_solutions"] = feas
out["ghost_m3"]["n_distinct_K4"] = len(vals)
out["ghost_m3"]["K4_min"] = min(vals)
out["ghost_m3"]["K4_max"] = max(vals)
out["ghost_m3"]["argmin"] = None
# find argmin / argmax
for n0 in range(0, 400):
    for n1 in range(0, 600):
        n2 = (P2 - 3 * NL) - 9 * n0 - 4 * n1
        if n2 < 0:
            continue
        n3 = NL - 2 * (n0 + n1 + n2)
        if n3 < 0:
            continue
        K4 = 15 * n0 + 5 * n1 + n2
        if K4 == min(vals):
            out["ghost_m3"]["argmin"] = {"n0": n0, "n1": n1, "n2": n2, "n3": n3}
        if K4 == max(vals):
            out["ghost_m3"]["argmax"] = {"n0": n0, "n1": n1, "n2": n2, "n3": n3}

C150_4 = N * (N - 1) * (N - 2) * (N - 3) // 24
sum_planes = 150 * (17 * 16 * 15 * 14 // 24) + 250 * (24 * 23 * 22 * 21 // 24)
out["theoremL_m3"] = {"C(17,4)": 17 * 16 * 15 * 14 // 24, "C(24,4)": 24 * 23 * 22 * 21 // 24,
                      "sum": sum_planes, "claimed": 3013500,
                      "C(N,4)": C150_4,
                      "D_const": C150_4 - sum_planes,
                      "claimed_D_const": 17246775,
                      "D_lo": C150_4 - sum_planes + 7 * min(vals),
                      "D_hi": C150_4 - sum_planes + 7 * max(vals),
                      "claimed_lo": 17268419, "claimed_hi": 17277379}

# ---- Thm K arithmetic for (7,3)
d = 16; e = 1200; t = 400
Nonadj = N * (N - 1) // 2 - e
sumC = N * (d * (d - 1) // 2)
sumC_nonadj = sumC - e * 1
C4min = (sumC_nonadj - Nonadj) * 1        # 16800 = 9975*1 + 6825 -> 6825 pairs with c=2
C4max = (sumC_nonadj // 8) * 28
out["theoremK_m3"] = {
    "d": d, "e": e, "triangles": t,
    "sum": -d, "sum2": 2 * e - d * d, "sum3": 6 * t - d ** 3,
    "nonadj_pairs": Nonadj, "sum_c_over_nonadj": sumC_nonadj,
    "C4_min": C4min, "C4_max": C4max,
    "trA4_min": N * d * d + 2 * sumC + 4 * C4min,
    "trA4_max": N * d * d + 2 * sumC + 4 * C4max,
    "sum4_min": N * d * d + 2 * sumC + 4 * C4min - d ** 4,
    "sum4_max": N * d * d + 2 * sumC + 4 * C4max - d ** 4,
    "claimed": [36164, 244064],
}
# ---- Thm N arithmetic
GPT = N * (N - 1) * (N - 2) // 6 - (400 * 1 + 7700)
n_in_lo = 77700 + 4 * min(vals)
n_in_hi = 77700 + 4 * max(vals)
D_lo = C150_4 - sum_planes + 7 * min(vals)
check_4D = (N - 24) * GPT
out["theoremN_m3"] = {"Col": 8100, "GPT": GPT, "4D_const_126GPT": 126 * GPT,
                      "n_in_lo": n_in_lo, "n_in_hi": n_in_hi,
                      "consistent": (4 * D_lo - 126 * GPT) % 7 == 0 and
                                    (4 * D_lo - 126 * GPT) // 7 == n_in_lo}
print(json.dumps(out, indent=1, default=str))
with open("part_c.json", "w") as f:
    json.dump(out, f, indent=1, default=str)
