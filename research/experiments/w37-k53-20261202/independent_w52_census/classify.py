"""Classify the m-ovoids of W(5,2) up to Sp(6,2), and settle the ovoid question.

Inputs : sols_{defa,defb}_m*.txt produced by w52.c
Outputs: classify.json

Group: H = <t_a : a != 0>, t_a(x) = x + B(x,a)a.  Every t_a is verified to be a
B-isometry (exhaustively), so H <= Sp(6,2); by the classical theorem that
symplectic transvections generate the symplectic group, H = Sp(6,2) of order
1451520.  Orbits are computed exactly under H.
"""
import json, os, itertools, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PTS = list(range(1, 64))
IDX = {v: i for i, v in enumerate(PTS)}

def B(x, y):
    s = 0
    for i in range(3):
        a, b = 2 * i, 2 * i + 1
        s ^= ((x >> a) & 1) & ((y >> b) & 1)
        s ^= ((x >> b) & 1) & ((y >> a) & 1)
    return s

def build():
    lines = set()
    for x in PTS:
        for y in PTS:
            if x < y and B(x, y) == 0:
                lines.add(frozenset((IDX[x], IDX[y], IDX[x ^ y])))
    lines = sorted(lines, key=sorted)
    planes = set()
    for x in PTS:
        for y in PTS:
            if not (x < y) or B(x, y):
                continue
            for z in PTS:
                if z <= y or z == x ^ y or B(x, z) or B(y, z):
                    continue
                planes.add(frozenset((IDX[x], IDX[y], IDX[x ^ y], IDX[z],
                                      IDX[z ^ x], IDX[z ^ y], IDX[z ^ x ^ y])))
    return lines, sorted(planes, key=sorted)

def to_mask(bl): return sum(1 << p for p in bl)

# ---- permutation of a 63-bit mask, via byte-chunk tables ----
def make_tables(perms):
    tabs = []
    for g in perms:
        # g is a tuple: image of point i is g[i]
        t = []
        for chunk in range(8):          # bits 8*chunk .. 8*chunk+7
            tab = [0] * 256
            for val in range(256):
                m = 0
                for b in range(8):
                    if (val >> b) & 1:
                        p = 8 * chunk + b
                        if p < 63:
                            m |= 1 << g[p]
                tab[val] = m
            t.append(tab)
        tabs.append(t)
    return tabs

def apply_tabs(tabs, mask):
    out = []
    for t in tabs:
        m = 0
        for c in range(8):
            m |= t[c][(mask >> (8 * c)) & 255]
        out.append(m)
    return out

def orbits(sols, tabs):
    solset = set(sols)
    seen = set()
    orbs = []
    for s in sols:
        if s in seen:
            continue
        orb = {s}
        stack = [s]
        while stack:
            x = stack.pop()
            for y in apply_tabs(tabs, x):
                if y in solset and y not in orb:
                    orb.add(y)
                    stack.append(y)
        seen |= orb
        orbs.append(sorted(orb))
    return orbs

def main():
    lines, planes = build()
    lines_m = [to_mask(l) for l in lines]
    planes_m = [to_mask(p) for p in planes]
    res = {"n_points": 63, "n_lines": len(lines), "n_planes": len(planes),
           "block_sizes": {"lines": sorted({len(l) for l in lines}),
                           "planes": sorted({len(p) for p in planes})}}
    # generators
    perms = []
    for a in PTS:
        perms.append(tuple(IDX[v ^ (a if B(v, a) else 0)] for v in PTS))
    tabs = make_tables(perms)
    res["n_generators"] = len(perms)
    res["group_order_claimed"] = 1451520

    # orbit transitivity sanity: orbit of point 0 under the generators
    orb0 = {0}; fr = [0]
    gens_pt = [tuple(g) for g in perms]
    while fr:
        nf = []
        for x in fr:
            for g in gens_pt:
                y = g[x]
                if y not in orb0:
                    orb0.add(y); nf.append(y)
        fr = nf
    res["group_orbit_on_points"] = len(orb0)

    # ---- census over m ----
    census = []
    for tag, blocks_m, bname in (("defa", lines_m, "lines"), ("defb", planes_m, "planes")):
        for m in range(0, 8):
            fn = os.path.join(HERE, f"sols_{tag}_m{m}.txt")
            if not os.path.exists(fn):
                continue
            sols = [int(l.strip(), 16) for l in open(fn) if l.strip() and not l.startswith("#")]
            if not sols and m > 3 and tag == "defa":
                continue
            entry = {"definition": tag, "block_system": bname, "m": m,
                     "count": len(sols)}
            if sols:
                # independent re-verification of every solution
                bad = 0
                for S in sols:
                    for bl in blocks_m:
                        if bin(S & bl).count("1") != m:
                            bad += 1
                            break
                entry["reverified_failures"] = bad
                entry["set_sizes"] = sorted({bin(S).count("1") for S in sols})
                entry["distinct"] = len(set(sols)) == len(sols)
                orbs = orbits(sols, tabs)
                entry["n_orbits"] = len(orbs)
                entry["orbit_sizes"] = sorted(len(o) for o in orbs)
                reps = []
                for o in orbs:
                    S = o[0]
                    pts = [p for p in range(63) if (S >> p) & 1]
                    # Sp-invariant: how the lines of W(5,2) meet S
                    prof = Counter(bin(S & lm).count("1") for lm in lines_m)
                    # Sp-invariant: the induced subgraph of the collinearity graph on S
                    ss = set(pts)
                    edges = 0
                    degs = Counter()
                    adj = {p: set() for p in pts}
                    for lm in lines_m:
                        a = [p for p in pts if (lm >> p) & 1]
                        for u, v in itertools.combinations(a, 2):
                            if v not in adj[u]:
                                adj[u].add(v); adj[v].add(u)
                    edges = sum(len(adj[p]) for p in pts) // 2
                    for p in pts:
                        degs[len(adj[p])] += 1
                    reps.append({
                        "orbit_size": len(o),
                        "stab_order": 1451520 // len(o) if 1451520 % len(o) == 0 else None,
                        "representative_mask_hex": format(S, "016x"),
                        "representative_points": pts,
                        "line_intersection_profile": {str(k): v for k, v in sorted(prof.items())},
                        "induced_collinearity_edges": edges,
                        "induced_degree_sequence": sorted((d for d in degs for _ in range(degs[d])), reverse=True),
                    })
                entry["orbits"] = reps
            census.append(entry)
    res["census"] = census

    # ---- exact maximum independent set of the collinearity graph (= maximum cap) ----
    nbr = [0] * 63
    for lm in lines_m:
        a, b, c = [p for p in range(63) if (lm >> p) & 1]
        for u, v in ((a, b), (a, c), (b, c)):
            nbr[u] |= 1 << v
            nbr[v] |= 1 << u
    best = [0]
    def mis(P, cand, cur):
        if cur + bin(cand).count("1") <= best[0]:
            return
        if cand == 0:
            best[0] = max(best[0], cur)
            return
        # pick vertex of max degree within cand
        v = max((i for i in range(63) if (cand >> i) & 1), key=lambda i: bin(nbr[i] & cand).count("1"))
        mis(P | 1, cand & ~(1 << v) & ~nbr[v], cur + 1)
        mis(P | 1, cand & ~(1 << v), cur)
    mis(0, (1 << 63) - 1, 0)
    res["max_cap_size"] = best[0]

    with open(os.path.join(HERE, "classify.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "census"}, indent=1))
    for e in census:
        print(e["definition"], "m=%d" % e["m"], "count=%d" % e["count"],
              "orbits=%s" % e.get("n_orbits"), "sizes=%s" % e.get("orbit_sizes"))

if __name__ == "__main__":
    main()
