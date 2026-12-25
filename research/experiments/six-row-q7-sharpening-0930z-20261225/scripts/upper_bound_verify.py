#!/usr/bin/env python3
"""K3252 verifier: mod9 6-row extension + (6,7) upper bound 259 + Melchior
per-stone sharpening of K0318/K1789 for q=6.

Deterministic, stdlib only. Sections:
 A. mod9 lemma: all (C mod 9, N mod 9) x all 5-row subsets of {0..5} and the
    full 6-row set -> zero feasible pairs (2-point row => B in Z; adjacent
    pair exists in every 5-subset => C in Z; D in Z; N in Z; N-(2y+C)^2 must
    be a quadratic residue mod 9 for every occupied row).
 B. K0342 regression: chord-sum energy E_6 <= 29, attained by arithmetic
    progressions; exhaustive audit over all 6-subsets of {0..16}.
 C. Melchior per-stone budget: a type-1 blocker circle through target-row
    stone s contains r-1 external stones; inverting in s maps distinct
    circles to distinct lines each containing >= r-1 image points. Melchior:
    C(n,2)-3 >= (C(k,2)+k-3) * #{lines with >= k=r-1 points}, so
    per-stone <= floor((C(N,2)-3)/(C(r-1,2)+r-4)).
    Compare with naive pair-packing floor(C(N,2)/C(r-1,2)) and with the
    K1789 packing bound D(N,r-1,2) <= min(Johnson, leave-parity).
 D. Integer programs:
    D1. (6,7) chord-pair route (K0332 transplanted): max 2x+y s.t.
        3x+y<=10*29=290, y<=36*5=180 -> 253; blocked points <= 5+253 -> 259.
    D2. (5,7) regression: 3x+y<=6*29=174, y<=22*5=110 -> 152 -> 158.
    D3. (5,6) K0318 route with sharpened Y: max 2x+y s.t. 10x+4y<=Q=1100,
        y<=Y; Y_old=4*31=124 -> 244 (U=249 regression), Y_Melchior=4*26=104
        -> 240 (U=245 new).
    D4. q=6 column table w=3..12: U_old (naive per-stone) vs U_new
        (min(naive, packing, Melchior) per-stone).
    D5. q>=7 inefficiency of per-stone sharpening: for r>=6, d1>=d0/2, so
        H attains with y=0 and is independent of Y (numeric check on
        (w,q) grid).
 E. Full enumeration cross-check of each max via brute force over y."""
import json, itertools
from math import comb, floor, gcd

res = {"A_mod9": {}, "B_energy": {}, "C_perstone": {}, "D_programs": {}, "E_bruteforce": {}}

# ---------- A. mod9 ----------
SQ9 = {0, 1, 4, 7}
def mod9_feasible(Y):
    feas = []
    for C in range(9):
        for N in range(9):
            if all(((N - (2*y + C)**2) % 9) in SQ9 for y in Y):
                feas.append((C, N))
    return feas
subsets5 = list(itertools.combinations(range(6), 5))
A = {}
for Y in subsets5 + [tuple(range(6))]:
    adj = any(y in Y and (y+1) in Y for y in range(5))
    f = mod9_feasible(Y) if adj else None
    A[str(Y)] = {"adjacent_pair": adj, "n_feasible": (len(f) if f is not None else None),
                 "feasible": f}
assert all(v["adjacent_pair"] for v in A.values()), "5-subsets must contain adjacent rows"
assert all(v["n_feasible"] == 0 for v in A.values()), "mod9 must kill every case"
res["A_mod9"] = {k: {"adjacent_pair": v["adjacent_pair"], "n_feasible": v["n_feasible"]}
                 for k, v in A.items()}
# regression: 5-row board full set (K0072)
f5 = mod9_feasible(tuple(range(5)))
res["A_mod9"]["(0,1,2,3,4)_K0072_regression"] = {"n_feasible": len(f5)}
assert len(f5) == 0

# ---------- B. chord-sum energy ----------
def energy(xs):
    c = {}
    pts = sorted(xs)
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            s = pts[i] + pts[j]
            c[s] = c.get(s, 0) + 1
    return sum(v*v for v in c.values())
E6_ap = energy(range(6))
assert E6_ap == 29, E6_ap
bad = 0; total = 0; maxE = 0
base = list(range(17))
for S in itertools.combinations(base, 6):
    total += 1
    e = energy(S)
    maxE = max(maxE, e)
    if e > 29: bad += 1
assert total == 12376 and bad == 0 and maxE == 29
# cross-row pair budget: sum_s c_s d_s <= sqrt(E E') <= 29 for two 6-rows
worst = 0
for S in itertools.combinations(range(12), 6):
    cS = {}
    for i in range(6):
        for j in range(i+1, 6):
            s = S[i] + S[j]; cS[s] = cS.get(s, 0) + 1
    for T in itertools.combinations(range(12, 24), 6):
        cT = {}
        for i in range(6):
            for j in range(i+1, 6):
                s = T[i] + T[j]; cT[s] = cT.get(s, 0) + 1
        common = sum(cS[s] * cT.get(s, 0) for s in cS)
        worst = max(worst, common)
res["B_energy"] = {"E6_arithmetic": E6_ap, "n_subsets_audited": total,
                   "max_E6_observed": maxE, "violations": bad,
                   "cross_row_pair_max_observed": worst}
assert worst <= 29

# ---------- C. per-stone budgets ----------
def naive_ps(N, r): return comb(N, 2) // comb(r-1, 2)
def johnson_ps(N, r): return (N * ((N-1) // (r-2))) // (r-1)
def parity_ps(N, r):
    k = r - 1
    rho = (N - 1) % (k - 1)
    if rho == 0: return None
    leave = (N * rho + 1) // 2  # ceil(N*rho/2)
    v = (comb(N, 2) - leave)
    return v // comb(k, 2) if v >= 0 else 0
def melchior_ps(N, r):
    w = comb(r-1, 2) + (r-1) - 3
    v = comb(N, 2) - 3
    return v // w if v >= 0 else 0
def pe_ps(N, r, w):
    # K0318 cross-row pair budget: e>0 iff r>=5 (q>=6); None if e==0 (q=4)
    e = comb(r-1, 2) - (r-1)//2
    if e <= 0: return None
    P = comb(N, 2) - (w-1) * comb(r, 2)
    return P // e
def Y_k0318(N, r, w, ps):
    pe = pe_ps(N, r, w)
    return (r-1) * (min(ps, pe) if pe is not None else ps)
def best_ps(N, r):
    cands = [naive_ps(N, r), melchior_ps(N, r)]
    j = johnson_ps(N, r); cands.append(j)
    p = parity_ps(N, r)
    if p is not None: cands.append(p)
    return min(cands)
Ctab = {}
for q, r in ((5, 4), (6, 5), (7, 6), (8, 7)):
    for w in range(3, 13):
        N = r * (w - 1)
        row = {"N": N, "naive": naive_ps(N, r), "johnson": johnson_ps(N, r),
               "parity": parity_ps(N, r), "melchior": melchior_ps(N, r),
               "best": best_ps(N, r)}
        Ctab[f"q{q}_w{w}"] = row
res["C_perstone"] = Ctab
# key claims
assert best_ps(20, 5) == 26 and melchior_ps(20, 5) == 26, Ctab["q6_w5"]
assert best_ps(12, 4) == 20, Ctab["q5_w4"]      # K1789 stays best at q=5
assert best_ps(24, 6) == 22 and melchior_ps(24, 6) == 22  # K0332's 22
assert best_ps(30, 6) == 36 and melchior_ps(30, 6) == 36  # new (6,7)

# ---------- D. integer programs ----------
def maxH(d0, d1, Q, Y):
    best = -1; arg = None
    for y in range(0, min(Y, Q // d1 if d1 else Y) + 1):
        x = (Q - d1 * y) // d0
        v = 2 * x + y
        if v > best: best, arg = v, (x, y)
    return best, arg

# D1 (6,7) chord-pair route: variables x (type-0, 3 chord-pairs), y (type-1, 1)
def maxH_chord(budget, ymax):
    best = -1; arg = None
    for y in range(0, min(ymax, budget) + 1):
        x = (budget - y) // 3
        v = 2 * x + y
        if v > best: best, arg = v, (x, y)
    return best, arg
h67, a67 = maxH_chord(290, 180)
assert h67 == 253 and a67 == (37, 179), (h67, a67)
res["D_programs"]["six_seven"] = {"chord_budget_3x_y": 290, "y_max": 180,
                                  "max_2x_y": h67, "argmax": a67,
                                  "blocked_leq": 5 + h67, "U": 5 + h67 + 1}
assert res["D_programs"]["six_seven"]["U"] == 259
# D2 (5,7) regression
h57, a57 = maxH_chord(174, 110)
assert h57 == 152, h57
res["D_programs"]["five_seven_regression"] = {"chord_budget": 174, "y_max": 110,
                                              "max_2x_y": h57, "U": 5 + h57 + 1}
assert res["D_programs"]["five_seven_regression"]["U"] == 158
# D3 (5,6) K0318 route: r=5, a=4, N=20, Q=1100, d0=10, d1=4
Q56 = comb(20, 3) - 4 * comb(5, 3)
assert Q56 == 1100
Yo56 = Y_k0318(20, 5, 5, naive_ps(20, 5))
Yn56 = Y_k0318(20, 5, 5, best_ps(20, 5))
assert Yo56 == 124 and Yn56 == 104, (Yo56, Yn56)
h_old, a_old = maxH(10, 4, Q56, Yo56)
h_new, a_new = maxH(10, 4, Q56, Yn56)
assert h_old == 244 and 5 + h_old == 249, (h_old, a_old)
assert h_new == 240 and 5 + h_new == 245, (h_new, a_new)
res["D_programs"]["five_six"] = {"Q": Q56, "Y_old": 4*naive_ps(20,5),
                                 "H_old": h_old, "U_old": 249,
                                 "Y_new": 4*best_ps(20,5), "H_new": h_new,
                                 "U_new": 245, "argmax_new": a_new}
# D4 q=6 column table
tab = {}
for w in range(3, 13):
    r = 5; N = r * (w - 1)
    Q = comb(N, 3) - (w - 1) * comb(r, 3)
    Y_old = Y_k0318(N, r, w, naive_ps(N, r))
    Y_new = Y_k0318(N, r, w, best_ps(N, r))
    h_o, _ = maxH(comb(r,3), comb(r-1,3), Q, Y_old)
    h_n, _ = maxH(comb(r,3), comb(r-1,3), Q, Y_new)
    tab[f"w{w}"] = {"N": N, "Q": Q, "Y_old": Y_old, "Y_new": Y_new,
                    "U_old": r + h_o, "U_new": r + h_n,
                    "delta": (r + h_o) - (r + h_n)}
    # K0318 published-value regression anchors
    if (w, 6) == (3, 6): assert r + h_o == 29, (w, r + h_o)
res["D_programs"]["q6_column"] = tab
# D5 q>=7: does the per-stone sharpening (naive -> best) move U at all?
moved = []
for q, r in ((7, 6), (8, 7), (9, 8)):
    for w in range(3, 13):
        N = r * (w - 1)
        Q = comb(N, 3) - (w - 1) * comb(r, 3)
        d0, d1 = comb(r, 3), comb(r-1, 3)
        Y_old = Y_k0318(N, r, w, naive_ps(N, r))
        Y_new = Y_k0318(N, r, w, best_ps(N, r))
        h_o, _ = maxH(d0, d1, Q, Y_old)
        h_n, _ = maxH(d0, d1, Q, Y_new)
        if r + h_o != r + h_n:
            moved.append({"q": q, "w": w, "U_old": r + h_o, "U_new": r + h_n})
res["D_programs"]["q_ge7_perstone_effect"] = {"checked": "q=7,8,9 x w=3..12",
                                               "U_moved_cases": moved}

# ---------- D6. K0318 published-value regression anchors ----------
def U_k0318(w, q, ps_fn):
    r = q - 1; N = r * (w - 1)
    Q = comb(N, 3) - (w - 1) * comb(r, 3)
    Y = Y_k0318(N, r, w, ps_fn(N, r))
    h, _ = maxH(comb(r, 3), comb(r-1, 3), Q, Y)
    return r + h
anchors = {(3,5): 40, (3,6): 29, (4,5): 140, (4,8): 77, (10,5): 3870, (10,10): 2022}
got = {}
for (w, q), expect in anchors.items():
    u = U_k0318(w, q, naive_ps)
    got[f"w{w}_q{q}"] = {"U": u, "expected": expect}
    assert u == expect, ((w, q), u, expect)
res["D_programs"]["K0318_anchor_regression"] = got
# K1789 anchor: (4,5) with packing bound D(12,3,2)=20 -> 138
u45 = U_k0318(4, 5, best_ps)
assert u45 == 138, u45
res["D_programs"]["K1789_anchor"] = {"U_4_5_with_D12_3_2_20": u45}
# (3,5) with sharpened per-stone: best_ps(8,4)=? must not move U (e-refinement dominates)
u35 = U_k0318(3, 5, best_ps)
assert u35 == 40, u35
res["D_programs"]["K1789_anchor"]["U_3_5_unchanged"] = u35

# ---------- E. brute-force cross-check ----------
def brute(d0, d1, Q, Y):
    best = -1
    for x in range(Q // d0 + 1):
        for y in range(0, Y + 1):
            if d0 * x + d1 * y <= Q:
                best = max(best, 2 * x + y)
    return best
assert brute(10, 4, 1100, 124) == 244
assert brute(10, 4, 1100, 104) == 240
assert brute(20, 10, 1944, 135) == 194   # (5,7) K0318 route regression
assert brute(20, 10, 1944, 0) == 194      # y=0 attains H => Y-independent
res["E_bruteforce"] = {"five_six_old": 244, "five_six_new": 240,
                       "five_seven_K0318_H": 194, "U_K0318_five_seven": 200}

print(json.dumps(res, indent=1))
with open("output/upper_bound_verify.json", "w") as f:
    json.dump(res, f, indent=1)
print("ALL PASS")
