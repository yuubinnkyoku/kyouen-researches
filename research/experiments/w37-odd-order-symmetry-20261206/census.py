"""Odd-order symmetry census for a 3-ovoid of W(3,7).

For every Sp(4,7)-similarity class of elements of prime order 3, 5, 7 we build a
representative g in the standard symplectic basis, compute the orbits of <g> on
the 400 points and on the 400 lines, and write the orbit-incidence data so that
`orbsearch` can decide exactly whether a <g>-invariant 3-ovoid exists.

Output: output/classes.json, output/orbinc_<class>_<side>.txt
"""

import itertools
import json
import os

import sp47 as S

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


# ---------------------------------------------------------------- geometry
def normalize(v, q=Q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    return None


def geometry(q=Q):
    pts = sorted({normalize(v, q) for v in itertools.product(range(q), repeat=4)} - {None})
    assert len(pts) == (q ** 4 - 1) // (q - 1), len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a, b in itertools.combinations(range(len(pts)), 2):
        u, v = pts[a], pts[b]
        if S.Bform(u, v, q) == 0:
            span = set()
            for c1 in range(q):
                for c2 in range(q):
                    if c1 or c2:
                        w = tuple((c1 * u[i] + c2 * v[i]) % q for i in range(4))
                        span.add(idx[normalize(w, q)])
            assert len(span) == q + 1
            lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    assert len(lines) == (q ** 4 - 1) // (q - 1), len(lines)
    p_lines = [[] for _ in pts]
    for li, L in enumerate(lines):
        assert len(L) == q + 1
        for p in L:
            p_lines[p].append(li)
    for p in range(len(pts)):
        assert len(p_lines[p]) == q + 1, (p, len(p_lines[p]))
    lindex = {L: i for i, L in enumerate(lines)}
    seen = set()
    for L in lines:
        for pair in itertools.combinations(L, 2):
            assert pair not in seen, ("two lines on a pair", pair)
            seen.add(pair)
    return dict(points=pts, lines=lines, p_lines=[tuple(x) for x in p_lines], lindex=lindex)


def action(g, geom, q=Q):
    """Permutation of the 400 points and of the 400 lines induced by g."""
    pts, lindex = geom["points"], geom["lindex"]
    idx = {p: i for i, p in enumerate(pts)}
    pperm = [idx[normalize(S.mvec(g, p, q), q)] for p in pts]
    lperm = [lindex[tuple(sorted(pperm[p] for p in L))] for L in geom["lines"]]
    return pperm, lperm


def orbits(perm):
    n = len(perm)
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        orb = []
        x = s
        while not seen[x]:
            seen[x] = True
            orb.append(x)
            x = perm[x]
        out.append(sorted(orb))
    assert sum(len(o) for o in out) == n
    return out


def orbit_incidence(orbits_, members, ncols):
    """c[i][l] = |orbit_i cap members[l]| for l < ncols."""
    rows = []
    for orb in orbits_:
        cnt = [0] * ncols
        for x in orb:
            for l in members[x]:
                cnt[l] += 1
        rows.append(cnt)
    return rows


def write_orbinc(path, rows, ncols):
    with open(path, "w") as f:
        f.write(f"{len(rows)} {ncols}\n")
        for r in rows:
            f.write(" ".join(map(str, r)) + "\n")


def jordan_type_of_one_minus(g, q=Q):
    """Jordan type of g - I for a unipotent g (nilpotency ranks)."""
    N = tuple(tuple((g[i][j] - (1 if i == j else 0)) % q for j in range(4)) for i in range(4))
    ranks = []
    P = S.mident(4, q)
    for _ in range(5):
        P = S.mmul(P, N, q)
        ranks.append(sum(1 for r in P for x in r if x))
    return ranks


def main():
    os.makedirs(OUT, exist_ok=True)
    geom = geometry()
    print("geometry: %d points, %d lines" % (len(geom["points"]), len(geom["lines"])))

    cls = S.classify()
    cand = [c for c in cls if c["order_formula"] in (3, 5, 7)]
    target, excluded = [], []
    for c in cand:
        J = S.find_nondegenerate_invariant(c["C"])
        if J is None:
            excluded.append(c)
        else:
            target.append((c, J))
    print("classes of prime order 3, 5, 7: %d, of which in Sp(4,7): %d (excluded %d)"
          % (len(cand), len(target), len(excluded)))

    records = []
    for n, (c, J) in enumerate(sorted(target, key=lambda z: (z[0]["order_formula"], z[0]["charpoly"]))):
        g = S.conjugate_into_standard(c["C"], J)
        assert S.is_symplectic(g), ("not symplectic", c["elementary"])
        p = c["order_formula"]
        assert S.order_of(g) == p, (S.order_of(g), p)
        # symplectic check on the actual points, not just on J
        for pt in geom["points"]:
            for pt2 in geom["points"][:20]:
                assert S.Bform(S.mvec(g, pt), S.mvec(g, pt2)) == S.Bform(pt, pt2)
        pperm, lperm = action(g, geom)
        po, lo = orbits(pperm), orbits(lperm)
        # point side: variables are point orbits, constraints are LINES, so each
        # orbit element p contributes to the lines through p (p_lines).
        # line side: variables are line orbits, constraints are POINTS, so each
        # orbit element L contributes the points lying on L (lines).
        rows_p = orbit_incidence(po, geom["p_lines"], len(geom["lines"]))
        rows_l = orbit_incidence(lo, geom["lines"], len(geom["points"]))
        # decisive check: a singleton point orbit must meet exactly the 8 lines
        # through that point, and a singleton line orbit exactly its 8 points.
        for oi, orb in enumerate(po):
            if len(orb) == 1:
                assert {l for l, v in enumerate(rows_p[oi]) if v} == set(geom["p_lines"][orb[0]])
        for oi, orb in enumerate(lo):
            if len(orb) == 1:
                assert {l for l, v in enumerate(rows_l[oi]) if v} == set(geom["lines"][orb[0]])
        for oi, orb in enumerate(po):
            supp = {l for l, v in enumerate(rows_p[oi]) if v}
            want = set()
            for x in orb:
                want |= set(geom["p_lines"][x])
            assert supp == want
        for oi, orb in enumerate(lo):
            supp = {l for l, v in enumerate(rows_l[oi]) if v}
            want = set()
            for x in orb:
                want |= set(geom["lines"][x])
            assert supp == want
        name = "p%d_%02d" % (p, n)
        write_orbinc(os.path.join(OUT, f"orbinc_{name}_points.txt"), rows_p, len(geom["lines"]))
        write_orbinc(os.path.join(OUT, f"orbinc_{name}_lines.txt"), rows_l, len(geom["points"]))
        rec = dict(
            name=name, order=p, index=n,
            elementary=c["elementary"], charpoly=c["charpoly"],
            matrix=[list(r) for r in g],
            jordan_ranks_of_one_minus=jordan_type_of_one_minus(g),
            point_orbits=len(po), point_orbit_sizes=sorted((len(o) for o in po), reverse=True),
            line_orbits=len(lo), line_orbit_sizes=sorted((len(o) for o in lo), reverse=True),
            invariant_form=[list(r) for r in J],
        )
        records.append(rec)
        print("%s  order %2d  charpoly %s  point orbits %3d %s  line orbits %3d %s"
              % (name, p, c["charpoly"], len(po), sorted(set(len(o) for o in po)),
                 len(lo), sorted(set(len(o) for o in lo))))

    with open(os.path.join(OUT, "classes.json"), "w") as f:
        json.dump(dict(
            q=Q, group_order=276595200,
            all_odd_orders=sorted({c["order_formula"] for c in cls if c["order_formula"] % 2 == 1}),
            excluded_prime_order=[dict(order=c["order_formula"], charpoly=c["charpoly"],
                                       elementary=c["elementary"]) for c in excluded],
            sp_odd_orders=sorted({c["order_formula"] for c in cls
                                  if c["order_formula"] % 2 == 1 and c["order_formula"] > 1
                                  and S.find_nondegenerate_invariant(c["C"]) is not None}),
            classes=records), f, indent=1)
    print("wrote", os.path.join(OUT, "classes.json"))


if __name__ == "__main__":
    main()
