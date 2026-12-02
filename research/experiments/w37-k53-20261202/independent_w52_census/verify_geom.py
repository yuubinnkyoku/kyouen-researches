"""Independent verification of the W(5,2) model, written from scratch in Python.

Builds points/lines/planes from B(x,y) = x0y1-x1y0+x2y3-x3y2+x4y5-x5y4 over F_2,
checks the structural counts, the collinearity-graph parameters, the isometry
property of the transvections, and the order of the generated group (Schreier-Sims).

Also re-verifies every solution file produced by w52.c.
"""
import json, os, sys, itertools
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- the geometry ----------
def B(x, y):
    """Alternating form over F_2 on 6-bit vectors (bit i = coordinate i)."""
    s = 0
    for i in range(3):
        a, b = 2 * i, 2 * i + 1
        s ^= ((x >> a) & 1) & ((y >> b) & 1)
        s ^= ((x >> b) & 1) & ((y >> a) & 1)
    return s

PTS = list(range(1, 64))          # 63 nonzero vectors
IDX = {v: i for i, v in enumerate(PTS)}   # vector -> point index 0..62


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
    planes = sorted(planes, key=sorted)
    return lines, planes


def masks(blocks):
    return [sum(1 << p for p in bl) for bl in blocks]


def main():
    lines, planes = build()
    lines_m, planes_m = masks(lines), masks(planes)
    report = {}
    report["n_points"] = len(PTS)
    report["n_lines"] = len(lines)
    report["n_planes"] = len(planes)
    report["line_sizes"] = sorted({len(l) for l in lines})
    report["plane_sizes"] = sorted({len(p) for p in planes})
    # every point on 15 lines / 15 planes
    lpt = [sum(1 for l in lines if p in l) for p in range(63)]
    ppt = [sum(1 for pl in planes if p in pl) for p in range(63)]
    report["lines_per_point"] = sorted(set(lpt))
    report["planes_per_point"] = sorted(set(ppt))
    report["bit62_in_any_line"] = any((m >> 62) & 1 for m in lines_m)
    report["bits_used_lines"] = sorted({b for m in lines_m for b in range(63) if (m >> b) & 1})
    report["bits_used_planes"] = sorted({b for m in planes_m for b in range(63) if (m >> b) & 1})

    # collinearity graph
    col = [[0] * 63 for _ in range(63)]
    for l in lines:
        a, b, c = sorted(l)
        for u, v in ((a, b), (a, c), (b, c)):
            col[u][v] = col[v][u] = 1
    deg = [sum(r) for r in col]
    report["collinearity_degrees"] = sorted(set(deg))
    lam, mu = set(), set()
    for u in range(63):
        for v in range(63):
            if u == v:
                continue
            common = sum(1 for w in range(63) if w != u and w != v and col[u][w] and col[v][w])
            (lam if col[u][v] else mu).add(common)
    report["srg_lambda"] = sorted(lam)
    report["srg_mu"] = sorted(mu)
    report["srg"] = f"srg(63,{deg[0]},{sorted(lam)[0]},{sorted(mu)[0]})"

    # eigenvalues of the adjacency matrix (exact, small integers)
    import numpy as np
    A = np.array(col, dtype=float)
    ev = np.round(np.linalg.eigvalsh(A), 9)
    uniq = []
    for x in sorted(ev):
        if not uniq or abs(x - uniq[-1][0]) > 1e-6:
            uniq.append([x, 1])
        else:
            uniq[-1][1] += 1
    report["spectrum"] = [[int(round(v)), m] for v, m in uniq]
    # Hoffman bound on the independence number: alpha <= v * (-s) / (k - s)
    k = deg[0]
    s = min(v for v, _ in uniq)
    report["hoffman_alpha_bound"] = int(63 * (-s) // (k - s))

    # ---- isometry group: transvections t_a(x) = x + B(x,a) a ----
    def transvection(a):
        return [IDX[(v ^ (a if B(v, a) else 0))] for v in PTS]

    # verify isometry for all a on all pairs (exhaustive)
    iso_ok = True
    for a in PTS:
        t = transvection(a)
        for u in range(63):
            for v in range(u + 1, 63):
                if B(PTS[t[u]], PTS[t[v]]) != B(PTS[u], PTS[v]):
                    iso_ok = False
    report["transvections_are_isometries"] = iso_ok
    gens = [transvection(a) for a in PTS]

    # Schreier-Sims style order computation
    def perm_mul(p, q):        # (p*q)(i) = q(p(i))
        return tuple(q[x] for x in p)

    def order(gens, n):
        # simple stabilizer-chain / Schreier-Sims
        G = [tuple(g) for g in gens]
        ord_total = 1
        base = list(range(n))
        for pt in range(n):
            if not G:
                break
            orb, rep, frontier = {pt}, {pt: tuple(range(n))}, [pt]
            while frontier:
                nf = []
                for x in frontier:
                    for g in G:
                        y = g[x]
                        if y not in orb:
                            orb.add(y)
                            rep[y] = perm_mul(g, rep[x])
                            nf.append(y)
                frontier = nf
            ord_total *= len(orb)
            # Schreier generators of the stabilizer of pt
            newG = []
            inv = {}
            for y in orb:
                inv[rep[y]] = None
            for y in orb:
                for g in G:
                    z = g[y]
                    s = perm_mul(g, rep[y])
                    # w = rep[z]^{-1} * s  stabilizes pt
                    rz = rep[z]
                    rzi = [0] * n
                    for i, im in enumerate(rz):
                        rzi[im] = i
                    w = tuple(rzi[s[i]] for i in range(n))
                    if w != tuple(range(n)) and w not in newG:
                        newG.append(w)
            G = newG
        return ord_total

    report["generated_group_order"] = order(gens, 63)
    report["expected_sp6_2_order"] = 1451520

    # ---- re-verify every dumped solution ----
    checks = []
    for tag, blocks, bm in (("defa", lines, lines_m), ("defb", planes, planes_m)):
        for m in range(0, 8):
            fn = os.path.join(HERE, f"sols_{tag}_m{m}.txt")
            if not os.path.exists(fn):
                continue
            sols = []
            for ln in open(fn):
                ln = ln.strip()
                if not ln or ln.startswith("#"):
                    continue
                sols.append(int(ln, 16))
            bad = 0
            for S in sols:
                for bl in bm:
                    if bin(S & bl).count("1") != m:
                        bad += 1
                        break
            checks.append({"tag": tag, "m": m, "n_solutions": len(sols),
                           "size_set": sorted({bin(S).count("1") for S in sols}) or [None],
                           "all_blocks_meet_exactly_m": bad == 0,
                           "distinct": len(set(sols)) == len(sols)})
    report["solution_verification"] = checks
    with open(os.path.join(HERE, "verify_geom.json"), "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
