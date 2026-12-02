"""Independent verification of the W(5,2) model (Python, written from scratch).

Checks: 63 points / 315 lines / 135 planes, block sizes, 15 lines and 15 planes
through each point, the collinearity graph is srg(63,30,13,15), its spectrum,
the Hoffman bound, that the transvections t_a(x)=x+B(x,a)a are B-isometries
(exhaustively over all a and all pairs), that they act transitively on points,
and it re-verifies every solution file written by w52.c.
"""
import json, os
import numpy as np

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
    return sorted(lines, key=sorted), sorted(planes, key=sorted)


def main():
    lines, planes = build()
    lines_m = [sum(1 << p for p in l) for l in lines]
    planes_m = [sum(1 << p for p in p) for p in planes]
    r = {"n_points": len(PTS), "n_lines": len(lines), "n_planes": len(planes),
         "line_sizes": sorted({len(l) for l in lines}),
         "plane_sizes": sorted({len(p) for p in planes}),
         "lines_per_point": sorted({sum(1 for l in lines if p in l) for p in range(63)}),
         "planes_per_point": sorted({sum(1 for plane in planes if p in plane) for p in range(63)}),
         "points_per_line": 3, "points_per_plane": 7}

    col = [[0] * 63 for _ in range(63)]
    for l in lines:
        a, b, c = sorted(l)
        for u, v in ((a, b), (a, c), (b, c)):
            col[u][v] = col[v][u] = 1
    deg = {sum(x) for x in col}
    lam, mu = set(), set()
    for u in range(63):
        for v in range(u + 1, 63):
            common = sum(1 for w in range(63) if w not in (u, v) and col[u][w] and col[v][w])
            (lam if col[u][v] else mu).add(common)
    r["collinearity_degree"] = sorted(deg)
    r["srg_lambda"], r["srg_mu"] = sorted(lam), sorted(mu)
    A = np.array(col, dtype=float)
    ev = sorted(round(float(x), 6) for x in np.linalg.eigvalsh(A))
    spec = []
    for x in ev:
        if spec and abs(x - spec[-1][0]) < 1e-6:
            spec[-1][1] += 1
        else:
            spec.append([x, 1])
    r["spectrum"] = [[int(round(v)), m] for v, m in spec]
    k, s = r["collinearity_degree"][0], min(v for v, _ in spec)
    r["hoffman_alpha_bound"] = int(63 * (-s) // (k - s))

    # transvections
    def tr(a):
        return [IDX[v ^ (a if B(v, a) else 0)] for v in PTS]

    iso = True
    for a in PTS:
        t = tr(a)
        for u in range(63):
            for v in range(u + 1, 63):
                if B(PTS[t[u]], PTS[t[v]]) != B(PTS[u], PTS[v]):
                    iso = False
    r["transvections_are_isometries"] = iso
    gens = [tr(a) for a in PTS]
    orb, fr = {0}, [0]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                if g[x] not in orb:
                    orb.add(g[x]); nf.append(g[x])
        fr = nf
    r["H_orbit_on_points"] = len(orb)
    r["H_leq_Sp62"] = iso

    # re-verify every dumped solution
    chk = []
    for tag, bm in (("defa", lines_m), ("defb", planes_m)):
        for m in range(8):
            fn = os.path.join(HERE, f"sols_{tag}_m{m}.txt")
            if not os.path.exists(fn):
                continue
            sols = [int(x, 16) for x in open(fn) if x.strip() and not x.startswith("#")]
            bad = sum(1 for S in sols if any(bin(S & b).count("1") != m for b in bm))
            chk.append({"tag": tag, "m": m, "count": len(sols),
                        "set_sizes": sorted({bin(S).count("1") for S in sols}) or None,
                        "all_blocks_exactly_m": bad == 0,
                        "all_distinct": len(set(sols)) == len(sols)})
    r["solution_reverification"] = chk
    json.dump(r, open(os.path.join(HERE, "verify_geom.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
