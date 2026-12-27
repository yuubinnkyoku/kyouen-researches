#!/usr/bin/env python3
"""Lift graph automorphisms of P-N intersection graph to PGL(4,7), test PGSp/PSp.
Also compute element orders/orbits."""
import sys, json, random
from pathlib import Path
from collections import Counter
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
P = list(hint["P"]); N = list(hint["N"])
# geometry uses wplane points; qpts from quotient equals wplane pts presumably
import wplane
pts = wplane.points_lex(7)
assert [tuple(x) for x in qpts] == [tuple(x) for x in pts]
POS = {tuple(p): i for i, p in enumerate(pts)}
q = 7
J = np.array([[0,0,1,0],[0,0,0,1],[6,0,0,0],[0,6,0,0]], dtype=int)

def inv_mod(A):
    n = A.shape[0]
    M = np.concatenate([A % q, np.eye(n, dtype=int)], axis=1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r, c] % q), None)
        if piv is None: return None
        if piv != c: M[[c, piv]] = M[[piv, c]]
        M[c] = (M[c] * pow(int(M[c, c]), -1, q)) % q
        for r in range(n):
            if r != c and M[r, c] % q:
                M[r] = (M[r] - M[r, c] * M[c]) % q
    return M[:, n:] % q

def rank_mod(rows):
    A = np.array(rows, dtype=int) % q
    r = 0
    for c in range(A.shape[1]):
        piv = next((i for i in range(r, A.shape[0]) if A[i, c] % q), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, q)) % q
        for i in range(A.shape[0]):
            if i != r and A[i, c] % q: A[i] = (A[i] - A[i, c] * A[r]) % q
        r += 1
    return r

# edge point map
E = {}
for i, a in enumerate(P):
    for j, b in enumerate(N):
        if meet[a][b]:
            common = set(lines[a]) & set(lines[b]); assert len(common) == 1
            E[(i, j)] = next(iter(common))
supp = sorted(E.values()); assert len(supp) == 200
print("support edge points", len(supp), flush=True)

# choose projective frame from support (deterministic random)
rng = random.Random(142)
frame = None
for _ in range(10000):
    idx = rng.sample(supp, 5)
    X = [np.array(pts[p], dtype=int) for p in idx]
    if rank_mod(X[:4]) != 4: continue
    B = np.array(X[:4], dtype=int).T % q  # columns
    Bi = inv_mod(B)
    if Bi is None: continue
    c = Bi.dot(X[4]) % q
    if all(int(v) % q for v in c):
        frame = idx; break
assert frame is not None
print("frame points", frame, "coords", [pts[p] for p in frame], flush=True)

def solve_lift(amap):
    # amap maps "P{i}"->..., "N{j}"->...
    # induced edge bijection
    pim = {}
    for i in range(25):
        t = amap[f"P{i}"]; assert t[0] == "P"; pim[i] = int(t[1:])
    nim = {}
    for j in range(25):
        t = amap[f"N{j}"]; assert t[0] == "N"; nim[j] = int(t[1:])
    pmap = {}
    for (i, j), p in E.items():
        ti, tj = pim[i], nim[j]
        if (ti, tj) not in E: return None, "non-edge image"
        pmap[p] = E[(ti, tj)]
    # frame images
    X = [np.array(pts[p], dtype=int) for p in frame]
    Y = [np.array(pts[pmap[p]], dtype=int) for p in frame]
    B = np.array(X[:4], dtype=int).T % q
    Ymat = np.array(Y[:4], dtype=int).T % q
    Bi = inv_mod(B); Yi = inv_mod(Ymat)
    c = Bi.dot(X[4]) % q
    d = Yi.dot(Y[4]) % q
    mu = [int(d[i]) * pow(int(c[i]), -1, q) % q for i in range(4)]
    A = (Ymat.dot(np.diag(mu))).dot(Bi) % q
    # verify frame -> images proportional
    for xx, yy in zip(X, Y):
        z = A.dot(xx) % q
        # proportional nonzero
        ok = False
        for lam in range(1, q):
            if (lam * yy % q == z).all(): ok = True; break
        if not ok: return None, "frame mismatch"
    # verify all support points
    for p in supp:
        z = A.dot(np.array(pts[p], dtype=int)) % q
        zi = POS.get(wplane.canon([int(v) % q for v in z], q))
        if zi != pmap[p]: return None, "support mismatch"
    lam = (J.T @ A.T @ J @ A) if False else None
    # multiplier: A^T J A = mu J
    M = A.T.dot(J).dot(A) % q
    mu = None
    for l in range(1, q):
        if (M == l * J % q).all(): mu = l; break
    return {"A": A.tolist(), "multiplier": mu, "pmap": {str(a): b for a, b in sorted(pmap.items())}, "pim": pim, "nim": nim}, "ok"

autos = json.load(open(HERE / "results/aut_hint.json"))
res = {"n_graph_aut": len(autos), "frame": frame, "geometric": [], "failed_reasons": Counter()}
for idx, amap in enumerate(autos):
    out, why = solve_lift(amap)
    if out is None:
        res["failed_reasons"][why] += 1; continue
    out["auto_index"] = idx
    res["geometric"].append(out)
print("geometric lifts", len(res["geometric"]), "failed", dict(res["failed_reasons"]), flush=True)
print("multipliers", Counter(g["multiplier"] for g in res["geometric"]), flush=True)
print("failed details", [(g, res["failed_reasons"][g]) for g in res["failed_reasons"]], flush=True)

# group analysis
def matpow(A, k):
    R = np.eye(4, dtype=int); A = np.array(A, dtype=int)
    for _ in range(k): R = R.dot(A) % q
    return R

def proj_order(A):
    I = np.eye(4, dtype=int)
    R = I.copy(); A = np.array(A, dtype=int)
    for k in range(1, 200):
        R = R.dot(A) % q
        # proportional to I?
        # first nonzero entry
        lam = int(R[0,0]) % q
        if lam != 0 and bool((R == (lam * I) % q).all()):
            return k, lam
    return None

geo = res["geometric"]
orders = []
for g in geo:
    o, sc = proj_order(g["A"])
    g["proj_order"] = o; g["proj_scalar"] = sc
    orders.append(o)
res["proj_order_hist"] = {str(k): v for k, v in sorted(Counter(orders).items())}
print("proj orders", res["proj_order_hist"], flush=True)
# action orbits on P, N, S points for each element; and group orbits on P, N
def orb_perm(perm, n=25):
    seen = set(); out = []
    for x in range(n):
        if x in seen: continue
        c = []; y = x
        while y not in seen:
            seen.add(y); c.append(y); y = perm[y]
        out.append(c)
    return sorted(out, key=lambda c: (len(c), c))
res["elements"] = []
for g in geo:
    pim = [g["pim"][i] for i in range(25)]; nim = [g["nim"][j] for j in range(25)]
    res["elements"].append({"proj_order": g["proj_order"], "multiplier": g["multiplier"],
        "P_orbits": [len(c) for c in orb_perm(pim)], "N_orbits": [len(c) for c in orb_perm(nim)]})
# group orbit on P under all geo generated closure
def closure(gens, degree=25):
    # permutations as tuples
    G = {tuple(range(degree))}
    frontier = list(G)
    while frontier:
        p = frontier.pop()
        for gen in gens:
            h = tuple(gen[p[i]] for i in range(degree))
            if h not in G:
                G.add(h); frontier.append(h)
                if len(G) > 200000: raise RuntimeError("huge")
    return G
genp = [(g["pim"][0] for _ in range(1))]
gp = [tuple(g["pim"][i] for i in range(25)) for g in geo]
gn = [tuple(g["nim"][i] for i in range(25)) for g in geo]
GP = closure(gp); GN = closure(gn)
res["P_action_group_order"] = len(GP); res["N_action_group_order"] = len(GN)
res["P_group_orbits"] = [len(c) for c in orb_perm(list(GP)[0] if False else [next(iter(GP))[i] for i in range(25)], 25)] if False else None
# orbit partition on P: take orbit of each under group
def group_orbit_partition(G, n=25):
    seen = set(); parts = []
    for x in range(n):
        if x in seen: continue
        orb = {p[x] for p in G}
        seen |= orb; parts.append(sorted(orb))
    return parts
res["P_point_orbits_under_group"] = group_orbit_partition(GP)
res["N_point_orbits_under_group"] = group_orbit_partition(GN)
# action on support points via pmap
sp = [g["pmap"] for g in geo]
# group orbit on points using first? compute closure on 200 points keyed strings
point_orbit = set()
for p in supp:
    orb = set()
    for gmap in sp:
        orb.add(gmap[str(p)])
    point_orbit |= orb
res["support_point_orbit_size_via_all_group_elements"] = len(point_orbit)
res["P_group_structure_hint"] = {"order": len(GP), "element_order_hist": None}
# group element order hist from permutations gp
def perm_order(p):
    seen=set(); ords=[]
    for x in range(len(p)):
        if x in seen: continue
        c=0;y=x
        while y not in seen: seen.add(y);y=p[y];c+=1
        ords.append(c)
    import math
    return math.lcm(*ords)
res["P_perm_order_hist"] = {str(k): v for k, v in sorted(Counter(perm_order(p) for p in GP).items())}
print("P group", len(GP), "orders", res["P_perm_order_hist"], "P orbits", [len(x) for x in res["P_point_orbits_under_group"]], "N orbits", [len(x) for x in res["N_point_orbits_under_group"]], "support orbit size", len(point_orbit), flush=True)
# Save compact: omit pmap for size? keep maybe 50 elements *200 mapping huge but fine ~1MB
(HERE / "results/stabilizer_hint.json").write_text(json.dumps(res, indent=1))
# save lifted matrices separately for report
(HERE / "results/stabilizer_hint_matrices.json").write_text(json.dumps([{"A": g["A"], "multiplier": g["multiplier"], "proj_order": g["proj_order"], "pim": g["pim"], "nim": g["nim"]} for g in geo]))
print("DONE", flush=True)
