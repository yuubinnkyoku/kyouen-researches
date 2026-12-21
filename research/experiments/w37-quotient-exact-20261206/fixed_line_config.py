"""Why the fixed lines of class p3_01 form a complete bipartite K_{2,8}.

This is the machine-checked half of a proof, not a search.  The claim is that
the fixed-point / fixed-line configuration of the surviving order-3 class is
forced by linear algebra on the eigenvalue spaces of g, so it needs no
enumeration of 3-ovoids.

SETTING.  g in GL(4,7) preserves a nondegenerate alternating form B, has order
3, and has eigenvalue-space dimensions (2,1,1) with eigenvalues 1, omega,
omega^2 (omega = 2, the primitive cube root of 1 mod 7).  Write

    E1 = ker(g - 1)       (dim 2),   l1 = P(E1)   the 8 fixed points there
    Ew = ker(g - omega)   (dim 1),   q  = P(Ew)
    Ew2= ker(g - omega^2) (dim 1),   q' = P(Ew2)

The ten fixed points of g in PG(3,7) are exactly l1 u {q, q'}.

STEP 1 (B(E1, Ew + Ew2) = 0).  For u in E1 and v in Ew,
B(u,v) = B(gu, gv) = B(u, omega v) = omega B(u,v), so (1 - omega) B(u,v) = 0
and 1 - omega != 0 in F_7.  Same with omega^2.  Hence E1 + Ew + Ew2 is a
perpendicular direct sum and E1^perp = Ew + Ew2 = <q, q'>.

STEP 2 (B is nondegenerate on E1).  If 0 != u in E1 were perp to E1 then by
step 1 it is perp to Ew and Ew2 too, hence to all of V, hence 0.  So B|E1 is
nondegenerate, and by step 1 so is B on E1^perp = <q, q'>.

STEP 3 (no isotropic line joins two points of l1).  Two points of l1 span E1,
and P(E1) is isotropic iff B|E1 vanishes, which step 2 forbids.  So no two
points of l1 are collinear in W(3,7); and B(q,q') != 0, so q and q' are not
collinear either.

STEP 4 (the fixed lines form K_{2,8}).  Let h_p be the number of fixed lines
through a fixed point p.  The 8 lines through p are permuted by g with orbits
of size 1 or 3, so 8 = h_p + 3j and h_p >= 2 for every fixed point.  Each
fixed line carries exactly 2 fixed points (finite computation: K1734 and K1736
record 10 fixed points and 16 fixed lines, each with two fixed points), so the
fixed lines are the edges of a graph on the 10 fixed points with 16 edges and
minimum degree >= 2.  By step 3 there is no edge inside l1, so every edge is
incident with q or q'; hence d_q + d_q' = 16, and since each of the 8 points of
l1 has degree >= 2 while the degree sum over l1 is 32 - 16 = 16, every p in l1
has degree exactly 2.  Then d_q + d_q' = 16 with each <= 8 gives d_q = d_q' = 8,
and each p in l1 is joined to both q and q' (it has two fixed lines and both
other ends lie in {q, q'}).

CONCLUSION.  The 16 fixed lines are exactly
    { <p, q> : p in l1 }  u  { <p, q'> : p in l1 }.
q and q' each lie on all 8 of their lines; each of the 8 points of the
non-isotropic line l1 lies on exactly 2 of them.  Nothing here depends on a
3-ovoid existing.  The ovoid enters only through K1736's forcing: on a fixed
line with 2 fixed points and m = 3, p = 3 the only admissible f_S <= 2 is 0, so
a g-invariant 3-ovoid contains no fixed point at all.

Output: output/fixed_line_config.json
"""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import quotient as Q  # noqa: E402

OUT = HERE / "output"
Q_ = 7
# the form used by quotient.bilin: B(x, y) = x0 y2 - x2 y0 + x1 y3 - x3 y1
B = [[0] * 4 for _ in range(4)]
B[0][2] = 1
B[2][0] = Q_ - 1
B[1][3] = 1
B[3][1] = Q_ - 1


def bil(u, v):
    return sum(u[i] * B[i][j] * v[j] for i in range(4) for j in range(4)) % Q_


def mul(a, b):
    return [sum(a[4 * i + t] * b[4 * t + j] for t in range(4)) % Q_
            for i in range(4) for j in range(4)]


def reduce_rows(rows):
    """Row-reduce over GF(7) in place; return pivot columns."""
    rows = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c] % Q_), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = pow(rows[r][c], -1, Q_)
        rows[r] = [(x * inv) % Q_ for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % Q_ for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    return rows, piv


def eigenspace(g, lam):
    rows = [[(g[4 * i + j] - (lam if i == j else 0)) % Q_ for j in range(4)]
            for i in range(4)]
    red, piv = reduce_rows(rows)
    basis = []
    for fc in [c for c in range(4) if c not in piv]:
        v = [0] * 4
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-red[i][fc]) % Q_
        basis.append(v)
    return basis


def span_points(basis):
    """All nonzero vectors of the F_7-span, one per projective point."""
    from itertools import product as _prod
    seen, out = set(), []
    for co in _prod(range(Q_), repeat=len(basis)):
        if not any(co):
            continue
        v = [sum(co[k] * basis[k][i] for k in range(len(basis))) % Q_
             for i in range(4)]
        c = Q.canon(v, Q_)
        if c not in seen:
            seen.add(c)
            out.append(v)
    return out


def rank(vectors):
    return len(reduce_rows(vectors)[1]) if vectors else 0


def main():
    OUT.mkdir(exist_ok=True)
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for row in rows:
            reps[row["name"]] = [x for r2 in row["matrix"] for x in r2]

    res = {}
    for name in ("p3_01", "p3_00"):
        g = reps[name]
        pts, lines = Q.geometry(Q_)
        pos = {p: i for i, p in enumerate(pts)}
        li_ = {s: i for i, s in enumerate(lines)}
        pp, lp = Q.action(g, pts, lines, pos, li_, Q_)
        gt = [g[4 * j + i] for i in range(4) for j in range(4)]

        omega = 2
        assert pow(omega, 3, 7) == 1 and omega != 1
        E1, Ew, Ew2 = eigenspace(g, 1), eigenspace(g, omega), eigenspace(g, 4)

        Bf = [B[i][j] for i in range(4) for j in range(4)]
        gram = [[bil(u, v) for v in E1] for u in E1] if E1 else []
        r = {"name": name, "form_preserved": mul(mul(gt, Bf), g) == Bf,
             "signature": [len(E1), len(Ew), len(Ew2)],
             "E1_nondegenerate": (rank(gram) == len(E1)) if E1 else None,
             "E1_perp_Ew_Ew2": all(bil(u, v) == 0 for u in E1 for v in Ew + Ew2),
             "B_q_qprime": bil(Ew[0], Ew2[0]) if Ew and Ew2 else None,
             "B_Ew_zero": bil(Ew[0], Ew[0]) if Ew else None}

        fixp = [i for i in range(len(pts)) if pp[i] == i]
        fixl = [li for li in range(len(lines)) if lp[li] == li]
        deg = Counter()
        for li in fixl:
            for x in lines[li]:
                if pp[x] == x:
                    deg[x] += 1
        r["fixed_points"] = len(fixp)
        r["fixed_lines"] = len(fixl)
        r["degrees"] = {str(k): v for k, v in sorted(Counter(deg[x] for x in fixp).items())}
        r["every_fixed_line_has_2_fixed_points"] = all(
            sum(1 for x in lines[li] if pp[x] == x) == 2 for li in fixl)

        if sorted(Counter(deg[x] for x in fixp).items()) == [(2, 8), (8, 2)]:
            centres = [x for x in fixp if deg[x] == 8]
            leaves = [x for x in fixp if deg[x] == 2]
            edges = {tuple(sorted(x for x in lines[li] if pp[x] == x))
                     for li in fixl}
            collinear = lambda a, b: any(
                a in lines[li] and b in lines[li] for li in range(len(lines)))
            r["centres_noncollinear"] = not collinear(*centres)
            r["leaves_pairwise_noncollinear"] = not any(
                collinear(a, b) for a, b in combinations(leaves, 2))
            r["edges_are_centre_leaf"] = all(
                (a in centres) != (b in centres) for a, b in edges)
            r["K28"] = (len(edges) == 16
                        and r["centres_noncollinear"]
                        and r["leaves_pairwise_noncollinear"]
                        and r["edges_are_centre_leaf"])
            if len(E1) == 2:
                l1 = {pos[Q.canon(v, Q_)] for v in span_points(E1)}
                r["leaves_are_P_of_E1"] = l1 == set(leaves)
                r["centres_are_q_qprime"] = set(centres) == {
                    pos[Q.canon(Ew[0], Q_)], pos[Q.canon(Ew2[0], Q_)]}
        res[name] = r
        print(f"[{name}] signature={r['signature']} "
              f"fixed={r['fixed_points']}p/{r['fixed_lines']}l "
              f"degrees={r['degrees']} form_preserved={r['form_preserved']}")
        if "K28" in r:
            print(f"    K28={r['K28']} centres_noncollinear="
                  f"{r['centres_noncollinear']} leaves_pairwise_noncollinear="
                  f"{r['leaves_pairwise_noncollinear']} "
                  f"edges_are_centre_leaf={r['edges_are_centre_leaf']} "
                  f"leaves=PE1:{r['leaves_are_P_of_E1']} "
                  f"centres=qq':{r['centres_are_q_qprime']}")
        print(f"    E1_nondegenerate={r['E1_nondegenerate']} "
              f"E1_perp(Ew+Ew2)={r['E1_perp_Ew_Ew2']} B(q,q')={r['B_q_qprime']}")
    json.dump(res, open(OUT / "fixed_line_config.json", "w"), indent=1)
    return res


if __name__ == "__main__":
    main()
