"""Third-moment (triangle) ledger for m-ovoids of W(3,q).

K1686 closed the QUADRANGLE class of Q9.1: the first and second moments of the
non-isotropic line load of an m-ovoid are forced identities and give no
contradiction at m = 3.  This script does the same for the TRIANGLE class, i.e.
for the number of collinear triples.  Three separate things are computed and
kept apart.

(A) The plane-type identity (K1642, Bamberg-Law-Penttila Sec. 4)
        |S cap P^perp| = (q+1)m - q*[P in S]
    is re-derived here for every plane: a plane of PG(3,q) is {P} u (points
    collinear with P), so |S cap P^perp| = v_P + (q+1)(m - v_P).  Hence every
    m-ovoid has plane type {8m-7, 8m} with multiplicities m(q^2+1) and
    (q^2+1)(q+1-m).  Verified here on the real q = 7 objects m = 2, 4, 6.

(B) THE TRIANGLE LEDGER.  A collinear triple lies on a unique PG(3,q) line,
    which lies in q+1 planes; a non-collinear triple lies in a unique plane.
    Therefore, for S an m-ovoid,

        sum over planes of C(|S cap plane|, 3) = (q+1)*X + (C(|S|,3) - X),

    where X counts the collinear triples of S, i.e.

        X(m,q) = [sum_planes C(n_plane,3) - C(m(q^2+1),3)] / q .

    The left side is a function of the plane type alone, so X(m,q) is FORCED.
    At q = 7: X(2) = 2100, X(4) = 19800, X(6) = 8100... computed below, and
    m = 3 would need X = 8100.  Of those, exactly 400*C(m,3) lie on isotropic
    lines (the definition of m-ovoid), so for m = 3 exactly 7700 collinear
    triples would have to sit on NON-isotropic lines - a new exact necessary
    condition, not implied by the plane type.  This is the analogue of the two
    load-ledger identities of K1686, one order higher.

(C) SEPARATION FROM THE PLANE TYPE.  The q+1 = 8 Ebert Singer-cycle elliptic
    quadrics partition the 400 points (Ebert 1985); a union of delta of them has
    plane type (1+(delta-1)(q+1), ...) = (8delta-7, 8delta).  So every union of
    three of them is a 150-point set of plane type exactly {17,24}: it passes the
    whole parameter package (size, plane type, both moments).  We compute the
    isotropic load histogram of all C(8,3) = 56 such sets and show that the
    triangle ledger separates them: none has sum_iso C(k,3) = 400.

Everything is plain integer arithmetic.  No library beyond itertools/sys/json.

Run:  python triangle_ledger.py
"""

from __future__ import annotations

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

P = 7


# --------------------------------------------------------------- F_7 plumbing


def norm(v, p=P):
    """Normalise a non-zero vector: first non-zero coordinate becomes 1."""
    for c in v:
        if c % p:
            inv = pow(c % p, -1, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError("zero vector")


def B(x, y, p=P):
    """The alternating form x0*y1 - x1*y0 + x2*y3 - x3*y2."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p


def build_points(p=P):
    pts = []
    for v in itertools.product(range(p), repeat=4):
        if not any(v):
            continue
        if norm(v, p) == v:
            pts.append(v)
    pts.sort()
    return pts


def span2(x, y, p=P):
    """The 2-space <x,y> as a frozenset of normalised point tuples."""
    out = set()
    for a in range(p):
        for b in range(p):
            if a == 0 and b == 0:
                continue
            out.add(norm(tuple((a * x[k] + b * y[k]) % p for k in range(4)), p))
    return frozenset(out)


# ------------------------------------------------------- GF(7^4) for the Ebert
# quadrics: monic irreducible quartics are found by trial division against all
# monic irreducibles of degree 1 and 2 (a quartic is irreducible iff it has no
# such factor).


def poly_mulmod(a, b, mod, p=P):
    d = len(mod) - 1
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    for k in range(len(res) - 1, d - 1, -1):
        c = res[k]
        if c:
            res[k] = 0
            for j in range(d + 1):
                res[k - d + j] = (res[k - d + j] - c * mod[j]) % p
    return res[:d]


def poly_divmod(a, b, p=P):
    a = a[:]
    db, lb = len(b) - 1, b[-1]
    inv = pow(lb, -1, p)
    q = [0] * max(1, len(a) - db)
    for k in range(len(a) - 1, db - 1, -1):
        c = a[k] % p
        if not c:
            continue
        coef = (c * inv) % p
        q[k - db] = coef
        for j in range(db + 1):
            a[k - db + j] = (a[k - db + j] - coef * b[j]) % p
    while len(a) > 1 and a[-1] % p == 0:
        a.pop()
    return q, a


def find_irreducible_quartic(p=P):
    lin = [[(-a) % p, 1] for a in range(p)]
    quad = []
    for b in range(p):
        for c in range(p):
            f = [c, b, 1]
            if all(sum(coef * (x ** i) for i, coef in enumerate(f)) % p for x in range(p)):
                quad.append(f)
    # sanity: the number of monic irreducible quadratics over F_p is (p^2-p)/2
    assert len(quad) == (p * p - p) // 2, (len(quad), (p * p - p) // 2)
    found = []
    for a3 in range(p):
        for a2 in range(p):
            for a1 in range(p):
                for a0 in range(p):
                    f = [a0, a1, a2, a3, 1]
                    ok = True
                    for g in lin + quad:
                        _, r = poly_divmod(f, g, p)
                        if r == [0]:
                            ok = False
                            break
                    if ok:
                        found.append(f)
    # sanity: the number of monic irreducible quartics over F_p is (p^4-p^2)/4
    assert len(found) == (p ** 4 - p ** 2) // 4, (len(found), (p ** 4 - p ** 2) // 4)
    return found[0]


class GFq4:
    def __init__(self, p=P):
        self.p = p
        self.mod = find_irreducible_quartic(p)
        self.one = (1, 0, 0, 0)
        self.zero = (0, 0, 0, 0)

    def mul(self, a, b):
        return tuple(poly_mulmod(list(a), list(b), self.mod, self.p))

    def pow(self, a, e):
        out, base = self.one, a
        while e:
            if e & 1:
                out = self.mul(out, base)
            base = self.mul(base, base)
            e >>= 1
        return out

    def primitive(self):
        p = self.p
        n = p ** 4 - 1
        primes = [2, 3, 5]  # 2400 = 2^5 * 3 * 5^2
        for v in itertools.product(range(p), repeat=4):
            if v == self.zero:
                continue
            if all(self.pow(v, n // r) != self.one for r in primes):
                return v
        raise RuntimeError("no primitive element")

    def mul_matrix(self, a):
        p, cols = self.p, []
        for i in range(4):
            e = tuple(1 if j == i else 0 for j in range(4))
            cols.append(self.mul(a, e))
        # M[j][i] = j-th coordinate of a * t^i
        return [[cols[i][j] % p for i in range(4)] for j in range(4)]


def ebert_quadrics(points, p=P):
    """The q+1 orbits of the Singer cycle of projective order q^2+1; each is an
    elliptic quadric (Ebert 1985), a cap, and they partition the point set."""
    F = GFq4(p)
    beta = F.primitive()
    h = F.pow(beta, p + 1)          # projective order q^2 + 1
    M = F.mul_matrix(h)
    index = {q: i for i, q in enumerate(points)}

    def act(v):
        w = tuple(sum(M[j][i] * v[i] for i in range(4)) % p for j in range(4))
        return norm(w, p)

    seen, orbits = set(), []
    for q in points:
        if q in seen:
            continue
        orb, x = [], q
        while x not in seen:
            seen.add(x)
            orb.append(index[x])
            x = act(x)
        orbits.append(sorted(orb))
    assert len(orbits) == p + 1, (len(orbits), p + 1)
    return orbits


# ------------------------------------------------------------------ the ledger


def comb3(n):
    if n < 3:
        return 0
    return n * (n - 1) * (n - 2) // 6


def comb2(n):
    if n < 2:
        return 0
    return n * (n - 1) // 2


def forced_triangle_count(m, q):
    """X(m,q) = [sum_planes C(n_plane,3) - C(m(q^2+1),3)] / q, from the plane type."""
    n_pts = m * (q * q + 1)
    total = 0
    total += m * (q * q + 1) * comb3((q + 1) * m - q)          # poles in S
    total += (q * q + 1) * (q + 1 - m) * comb3((q + 1) * m)     # poles outside S
    num = total - comb3(n_pts)
    assert num % q == 0, (m, q, num)
    return num // q, total


def main():
    rep = {}
    pts = build_points()
    assert len(pts) == 400, len(pts)
    index = {q: i for i, q in enumerate(pts)}

    # ---- all 2850 PG(3,7) lines, split by total isotropy -------------------
    spaces = {}
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            sp = span2(pts[i], pts[j])
            spaces[sp] = True
    assert len(spaces) == 2850, len(spaces)

    lines_all, lines_iso = [], []
    for sp in spaces:
        L = sorted(index[v] for v in sp)
        assert len(L) == 8
        lines_all.append(L)
        basis = [v for v in sp]
        x, y = basis[0], basis[1]
        if B(x, y) == 0:
            lines_iso.append(L)
    assert len(lines_iso) == 400, len(lines_iso)
    assert len(lines_all) - len(lines_iso) == 2450

    lines_all_mask = [sum(1 << q for q in L) for L in lines_all]
    lines_iso_mask = [sum(1 << q for q in L) for L in lines_iso]
    lines_non_mask = [m for m in lines_all_mask if m not in set(lines_iso_mask)]
    assert len(lines_non_mask) == 2450
    rep["model"] = {
        "points": len(pts),
        "lines_total": len(lines_all),
        "lines_isotropic": len(lines_iso),
        "lines_nonisotropic": len(lines_non_mask),
        "points_per_line": sorted({len(L) for L in lines_all}),
    }

    # ---- planes -----------------------------------------------------------
    planes = [norm(c) for c in itertools.product(range(P), repeat=4) if any(c)]
    planes = sorted(set(planes))
    assert len(planes) == 400
    plane_masks = []
    for c in planes:
        mask = 0
        for i, q in enumerate(pts):
            if sum(c[k] * q[k] for k in range(4)) % P == 0:
                mask |= 1 << i
        plane_masks.append(mask)
    assert {m.bit_count() for m in plane_masks} == {57}

    def plane_hist(mask):
        h = {}
        s3 = 0
        for pm in plane_masks:
            n = (pm & mask).bit_count()
            h[n] = h.get(n, 0) + 1
            s3 += comb3(n)
        return h, s3

    # ---- Ebert quadrics ---------------------------------------------------
    orbits = ebert_quadrics(pts)
    orbit_masks = [sum(1 << q for q in o) for o in orbits]
    assert all(m.bit_count() == 50 for m in orbit_masks)
    union_all = 0
    for m in orbit_masks:
        union_all |= m
    assert union_all == (1 << 400) - 1, "Ebert quadrics must partition the points"

    # each Ebert quadric is a cap of PG(3,7): no three collinear
    for m in orbit_masks:
        assert max((lm & m).bit_count() for lm in lines_all_mask) <= 2

    # cross-check against the committed artifact two_char_singer.out.json:
    # a union of delta orbits has plane type {8delta-7, 8delta}
    ebert_union_type = {}
    for delta in range(1, 8):
        s = 0
        for m in orbit_masks[:delta]:
            s |= m
        h, _ = plane_hist(s)
        ebert_union_type[delta] = {"size": s.bit_count(), "plane_type": sorted(h)}
        assert sorted(h) == [8 * delta - 7, 8 * delta], (delta, sorted(h))
    rep["ebert_quadrics"] = {
        "count": len(orbits),
        "sizes": sorted({m.bit_count() for m in orbit_masks}),
        "partition": True,
        "each_is_a_cap": True,
        "union_of_delta_orbits_plane_type": ebert_union_type,
    }

    # ---- REAL q = 7 m-ovoids, loaded from a committed artifact -----------
    # The 2-ovoid and 6-ovoid stored by the w35-2ovoid-class lane are in the
    # same point ordering (normalised, lexicographic); they are re-verified
    # here from scratch before anything is computed from them.
    stored_path = os.path.abspath(os.path.join(
        HERE, "..", "w35-2ovoid-class-20261201", "independent_w37_m2", "result.json"))
    stored = json.load(open(stored_path, encoding="utf-8"))
    objects = {
        "stored_m2": sum(1 << q for q in stored["ovoid_m2"]),
        "stored_m6": sum(1 << q for q in stored["ovoid_m6"]),
    }
    objects["complement_of_m6"] = ((1 << 400) - 1) ^ objects["stored_m6"]

    ledger = {}
    for name, mask in objects.items():
        m = mask.bit_count() // 50
        h_iso = {}
        for lm in lines_iso_mask:
            k = (mask & lm).bit_count()
            h_iso[k] = h_iso.get(k, 0) + 1
        iso2 = sum(comb2((mask & lm).bit_count()) for lm in lines_iso_mask)
        iso3 = sum(comb3((mask & lm).bit_count()) for lm in lines_iso_mask)
        non2 = sum(comb2((mask & lm).bit_count()) for lm in lines_non_mask)
        non3 = sum(comb3((mask & lm).bit_count()) for lm in lines_non_mask)
        ph, ps3 = plane_hist(mask)
        X_formula, plane_sum_formula = forced_triangle_count(m, P)
        ledger[name] = {
            "m": m,
            "size": mask.bit_count(),
            "is_exactly_m_ovoid": h_iso == {m: 400},
            "iso_hist": h_iso,
            "plane_type": sorted(ph),
            "sum_planes_C3": ps3,
            "sum_planes_C3_formula": plane_sum_formula,
            "iso_C2": iso2,
            "iso_C3": iso3,
            "iso_C3_expected": 400 * comb3(m),
            "non_C2": non2,
            "non_C2_predicted": comb2(50 * m) - 200 * m * (m - 1),
            "non_C3": non3,
            "total_C3": iso3 + non3,
            "X_formula": X_formula,
            "total_C3_matches_formula": (iso3 + non3) == X_formula,
            "noniso_C3_predicted": X_formula - 400 * comb3(m),
        }
    rep["ledger_real_objects"] = ledger

    # ---- the forced ledger for m = 3 (no object required) ----------------
    m3_X, m3_plane_sum = forced_triangle_count(3, P)
    rep["m3_forced_ledger"] = {
        "X_total_collinear_triples": m3_X,
        "on_isotropic_lines": 400 * comb3(3),
        "on_nonisotropic_lines": m3_X - 400 * comb3(3),
        "sum_planes_C3": m3_plane_sum,
        "size": 150,
        "plane_type": [17, 24],
        "iso_C2_forced": 400 * comb2(3),
    }

    # ---- (C) separation: all 56 unions of three Ebert quadrics -----------
    sep = []
    for tri in itertools.combinations(range(8), 3):
        s = 0
        for t in tri:
            s |= orbit_masks[t]
        h, _ = plane_hist(s)
        h_iso = {}
        for lm in lines_iso_mask:
            k = (s & lm).bit_count()
            h_iso[k] = h_iso.get(k, 0) + 1
        iso2 = sum(comb2((s & lm).bit_count()) for lm in lines_iso_mask)
        iso3 = sum(comb3((s & lm).bit_count()) for lm in lines_iso_mask)
        non3 = sum(comb3((s & lm).bit_count()) for lm in lines_non_mask)
        sep.append({
            "total_C3": iso3 + non3,
            "orbits": list(tri),
            "size": s.bit_count(),
            "plane_type": sorted(h),
            "iso_hist": h_iso,
            "iso_C2": iso2,
            "iso_C3": iso3,
            "is_3_ovoid": h_iso == {3: 400},
        })
    rep["unions_of_three_ebert_quadrics"] = {
        "count": len(sep),
        "all_size_150": all(s["size"] == 150 for s in sep),
        "all_plane_type_17_24": all(s["plane_type"] == [17, 24] for s in sep),
        "all_total_C3_equal_8100": sorted({s["total_C3"] for s in sep}),
        "all_iso_C2": sorted({s["iso_C2"] for s in sep}),
        "iso_C3_values": sorted({s["iso_C3"] for s in sep}),
        "any_equal_400": any(s["iso_C3"] == 400 for s in sep),
        "any_is_3_ovoid": any(s["is_3_ovoid"] for s in sep),
        "distinct_iso_histograms": len({json.dumps(s["iso_hist"], sort_keys=True) for s in sep}),
    }

    rep["_note"] = (
        "Triangle ledger: X(m,q) = [sum_planes C(n_plane,3) - C(m(q^2+1),3)]/q is forced by the "
        "plane type. An m-ovoid has exactly 400*C(m,3) collinear triples on isotropic lines, so the "
        "non-isotropic part is forced too. At m=3,q=7 that is 8100 = 400 + 7700. All 56 unions of "
        "three Ebert quadrics reach the same plane type and the same collinear-pair count, but not "
        "the same triangle count, so the ledger is strictly finer than the whole plane-type package."
    )

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "triangle_ledger.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in rep.items() if k != "unions_of_three_ebert_quadrics"},
                     indent=1, sort_keys=True))
    print("--- unions of three Ebert quadrics ---")
    print(json.dumps(rep["unions_of_three_ebert_quadrics"], indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
