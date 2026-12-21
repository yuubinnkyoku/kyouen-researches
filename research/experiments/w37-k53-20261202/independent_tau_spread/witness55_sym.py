"""Transport the known 55-set so that it contains BOTH symmetry-break points.

The model posts x_0 = x_{p1} = 1 (p1 = partner of point 0 on board line 0).
`verify_sym.py` machine-checks that the transvection group is transitive on
ordered collinear pairs, so such a transport exists; here we exhibit it, which
makes the k=55 model with the break *explicitly* feasible (a certificate, not an
argument).
"""
import json
from pathlib import Path

from geom_spread import build, iso_points, transvection_perm

HERE = Path(__file__).resolve().parent
W55 = HERE.parent / "independent_cpsat_tau" / "witness55_known.json"


def main():
    g = build(7)
    n, lines = g["n"], g["lines"]
    p0, p1 = lines[0][0], lines[0][1]
    W = set(json.loads(W55.read_text())["points"])

    def inv(perm):
        r = [0] * n
        for i, v in enumerate(perm):
            r[v] = i
        return r

    best = None
    for u in iso_points(g):
        for a in range(1, 7):
            P = transvection_perm(g, u, a)
            Pi = inv(P)
            if Pi[p0] in W and Pi[p1] in W:
                img = {P[p] for p in W}
                best = (u, a, sorted(img))
                break
        if best:
            break
    if best is None:
        raise SystemExit("no single transvection found")

    u, a, img = best
    cover = [sum(1 for p in L if p in set(img)) for L in lines]
    res = {
        "u": u, "a": a, "size": len(img), "distinct": len(set(img)),
        "all_lines_covered": min(cover) >= 1,
        "load_histogram": {str(k): cover.count(k) for k in sorted(set(cover))},
        "excess": sum(cover) - 400,
        "contains_p0": p0 in img, "contains_p1": p1 in img,
        "p0": p0, "p1": p1,
        "points": img,
    }
    print(json.dumps({k: v for k, v in res.items() if k != "points"}, indent=1))
    (HERE / "witness55_sym.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
