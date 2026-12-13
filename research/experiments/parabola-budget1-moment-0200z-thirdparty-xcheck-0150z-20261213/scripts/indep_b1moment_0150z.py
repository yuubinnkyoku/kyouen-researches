#!/usr/bin/env python3
# indep_b1moment_0150z.py — independent third-party arithmetic verification of
# K2226 (budget-1 moment lemma) claims, written from the K item text ONLY
# (no code sharing with b1moment.mjs / verify_b1moment.py / sanity_b1.mjs).
import itertools
import json
import sys

res = {}

def safe_saturated(board, T):
    # safe: no 4-subset of T sums to 0 (parabola board: zero-sum quad).
    for q in itertools.combinations(T, 4):
        if sum(q) == 0:
            return False
    outer = [p for p in board if p not in T]
    sums3 = {sum(c) for c in itertools.combinations(T, 3)}
    return all(-p in sums3 for p in outer)

# ---- C1: board(3) ----
board3 = list(range(-3, 4))
found = []
for T in itertools.combinations(board3, 4):
    if safe_saturated(board3, T):
        found.append(T)
# THIRD-PARTY FINDING: the true count is 6, not 3. The published sanity
# (sanity_b1.mjs) stops after 3 finds ("(stopping after 3)" in its own log),
# so K2226 §5's "3件" is an early-stop artifact. The 3 extra sets are the
# negations of the published 3 (board symmetry: T saturated ⟹ −T saturated).
expected6 = sorted([(-3, -2, -1, 3), (-3, -2, 1, 2), (-3, -1, 1, 2),
                    (-3, 1, 2, 3), (-2, -1, 1, 3), (-2, -1, 2, 3)])
c1_ok_sets = sorted(found) == expected6
c1_preds = []
for T in found:
    S = sum(T)
    sq = sum(t * t for t in T)
    outer = [p for p in board3 if p not in T]
    triples = list(itertools.combinations(T, 3))
    unused_sums = set()
    for inj in itertools.permutations(range(len(triples))):
        ok = True
        used = set()
        for i, p in enumerate(outer):
            ti = triples[inj[i]]
            if sum(ti) != -p or inj[i] in used:
                ok = False
                break
            used.add(inj[i])
        if ok:
            u = [j for j in range(len(triples)) if j not in used]
            unused_sums.add(sum(triples[u[0]]))
    c1_preds.append((sorted(T), S, sq, sorted(unused_sums)))
c1_ok_pred = all(len(p[3]) == 1 and p[1] * 2 == p[3][0] for p in c1_preds)
res["C1_board3"] = {
    "n_found": len(found), "sets_match": c1_ok_sets,
    "S_sumsq_unused": c1_preds,
    "expected_count_published": 3, "true_count": 6,
    "pass": bool(c1_ok_sets and c1_ok_pred and sorted((p[1], p[2]) for p in c1_preds) == [(-3, 23), (-2, 18), (-1, 15), (1, 15), (2, 18), (3, 23)] and all(p[2] == 14 + p[1] * p[1] for p in c1_preds)),
}

# ---- C2: (5,7) budget-0 sanity ----
board7 = list(range(-7, 8))
n_sat57 = sum(1 for T in itertools.combinations(board7, 5) if safe_saturated(board7, T))
res["C2_5_7"] = {"subsets": 3003, "saturated_found": n_sat57, "pass": n_sat57 == 0}

# ---- C3: (6,12) complete enumeration ----
board12 = list(range(-12, 13))
n_total = 0
n_sat = 0
for T in itertools.combinations(board12, 6):
    n_total += 1
    if safe_saturated(board12, T):
        n_sat += 1
res["C3_6_12"] = {"subsets": n_total, "saturated_found": n_sat, "pass": n_sat == 0 and n_total == 177100}

# ---- C4: scan k=4..10^4 ----
def C3f(k):
    return k * (k - 1) * (k - 2) // 6

kills = []
survivors = []
for k in range(4, 10001):
    if k % 4 == 1:
        continue
    num = C3f(k) + k - 2
    assert num % 2 == 0, (k, "n_max not integral")
    n = num // 2
    assert 2 * n + 1 - k == C3f(k) - 1
    D = k * k - 5 * k + 8
    kk = k * (k - 3)
    Sbound = (6 * n - 6) // kk  # u is 3 DISTINCT points: max abs sum = 3n-3
    A = 2 * n * (n + 1) * (2 * n + 1)
    B = 2 * (kk * kk // 4 - (k - 2))  # k^2(k-3)^2/4 = (k(k-3))^2/4
    int_only = False
    s_cands = []
    for S in range(-Sbound, Sbound + 1):
        numr = A + 3 * S * S * B
        if numr % (3 * D) != 0:
            continue
        sig = numr // (3 * D)
        int_only = True
        if sig % 2 != abs(S) % 2:
            continue
        if sig < 0:
            continue
        s_cands.append((S, sig))
    if s_cands:
        survivors.append((k, n, s_cands))
    else:
        kills.append((k, "parity" if int_only else "integrality"))

res["C4_scan"] = {
    "boards": len(kills) + len(survivors),
    "kills": len(kills),
    "parity_kills": [k for k, w in kills if w == "parity"],
    "survivor_ks": [k for k, n, s in survivors],
    "pass": len(kills) == 7486 and [k for k, n, s in survivors] == [4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887] and [k for k, w in kills if w == "parity"] == [232],
}

# ---- C5: published tables ----
pub_kills = {6: 12, 7: 20, 10: 64, 14: 188, 15: 234, 18: 416, 20: 579, 22: 780,
             23: 896, 24: 1023, 26: 1312, 27: 1475, 30: 2044, 31: 2262, 32: 2495,
             34: 3008, 35: 3289, 36: 3587, 38: 4236, 39: 4588, 40: 4959, 232: 1027295}
my_kill_ns = {k: (C3f(k) + k - 2) // 2 for k, w in kills}
c5_ok = all(my_kill_ns.get(k) == n for k, n in pub_kills.items())
pub_surv = {4: 3, 8: 31, 11: 87, 12: 115, 16: 287, 19: 493, 28: 1651, 56: 13887,
            143: 238666, 1362: 210084640, 2679: 1600481928, 7887: 40868538490}
surv_map = {k: (n, s) for k, n, s in survivors}
c5_ok = c5_ok and all(surv_map[k][0] == n for k, n in pub_surv.items())
spot = {4: [(0, 14), (1, 15), (-1, 15), (2, 18), (-2, 18), (3, 23), (-3, 23)],
        12: [(0, 22330)], 16: [(0, 172200)], 19: [(3, 586373), (-3, 586373)],
        28: [(1, 9211801), (-1, 9211801)]}
spot_ok = True
for k, expected in spot.items():
    got = sorted(surv_map[k][1]) if k in surv_map else []
    if sorted(expected) != got:
        spot_ok = False
res["C5_tables"] = {"kill_ns_match": bool(c5_ok), "survivor_spot": spot_ok, "pass": bool(c5_ok and spot_ok)}

print(json.dumps(res, indent=1, default=str))
ok = all(res[c]["pass"] for c in ["C1_board3", "C2_5_7", "C3_6_12", "C4_scan", "C5_tables"])
print("K2226-INDEP-" + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
