"""The complete maximal-cap spectrum of the Hermitian quadrangle H(3,4).

Rounds 50-54 built the extremal theory of maximal caps (saturated partial
ovoids) on the symplectic board W(3,q) and on its dual Q(4,q).  Every one of
those boards has order (q,q), so nothing there can separate what is true of a
generalized quadrangle from what is true of a symplectic one.  This driver
crosses over to the other classical rank-2 family, the Hermitian surface
H(3,q^2), whose order is (q^2,q).  At q = 2 the board has 45 points and 27
lines, small enough for a complete census.

Three things are being tested, and they are not all expected to agree.

1.  Extremal interval.  The three moment identities of round 53 hold on any
    GQ(s,t) with mu = t+1 common neighbours for a non-collinear pair.  The
    single defect weight (i-1)(i-t-1) <= 0, where i <= t+1 is the number of
    cap members a point outside the cap sees, turns them into

        (k-(s+1))(k-(st+1)) <= 0,   i.e.   s+1 <= k <= st+1,

    one quadratic with roots exactly s+1 and st+1.  At equality the weight
    vanishes, so all mass sits on i = 1 and i = t+1, and the two remaining
    moments force the profile outright.  This is checked on every cap of every
    census below, and it reproduces De Winter-Thas Thm 4.1 (s+1 lower bound)
    plus the classical ovoid bound st+1 in a single step.  On W(3,q) the same
    statement specialises to K1831's floor q+1 and the ovoid bound q^2+1.

2.  The spectrum itself.  The literature (Giuzzi, arXiv:1210.2600) states that
    the spectrum of cardinalities of complete caps of H(3,q^2) is an open
    problem.  At q = 2 it is settled here.

3.  Literature calibration.  The dual board GQ(2,4) has 27 points; its
    maximal caps are the maximal skew sets of arXiv:2211.16580 Sec. 4.1, which
    reports exactly 216 of size 5 and 72 of size 6.  A census that reproduces
    those two numbers through an independent construction is calibrated, and
    the point side is then new rather than unchecked.

The classical facts are recomputed rather than quoted: H(3,4) has no spread
(equivalently GQ(2,4) has no ovoid), and the ovoids of H(3,4) are exactly the
sets meeting every line once.  Both were measured independently in K1517 and by
De Winter-Thas; here they are positive controls on the geometry.

Everything is written as byte-stable JSON with no timings.
"""

import json
import os

import herm
import sat

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


# ------------------------------------------------------------------ identities


def moment_identities(s, t, k, prof):
    """All four identities for a maximal k-cap of a GQ(s,t), as (got, want)."""
    v = (s + 1) * (s * t + 1)
    got = {
        "sum_n": sum(prof),
        "sum_tn": sum(i * c for i, c in enumerate(prof)),
        "sum_c2n": sum(i * (i - 1) // 2 * c for i, c in enumerate(prof)),
        "defect": sum((i - 1) * (i - t - 1) * c for i, c in enumerate(prof)),
    }
    want = {
        "sum_n": v - k,
        "sum_tn": k * s * (t + 1),
        "sum_c2n": (t + 1) * k * (k - 1) // 2,
        # the algebra of the quadratic, evaluated independently
        "defect": (t + 1) * (k - (s + 1)) * (k - (s * t + 1)),
    }
    return got, want


def check_cap(adj, n, s, t, mask):
    """Every identity plus maximality, for one cap."""
    assert sat.is_cap(adj, mask), "not a cap"
    assert sat.is_maximal(adj, n, mask), "not maximal"
    k = mask.bit_count()
    prof = sat.profile(adj, n, mask)
    got, want = moment_identities(s, t, k, prof)
    assert got == want, (k, got, want)
    # i <= t+1 is what makes the defect weight non-positive
    assert max([i for i, c in enumerate(prof) if c] or [0]) <= t + 1, "i > t+1"
    # at the ends of the interval the defect weight vanishes, so all mass sits
    # on i = 1 or i = t+1, and the two remaining moments force both counts.
    v = (s + 1) * (s * t + 1)
    if k == s + 1 or k == s * t + 1:
        assert all(c == 0 for i, c in enumerate(prof) if 1 < i < t + 1), "mass inside"
        assert prof[t + 1] == s * (s + 1) // t if k == s + 1 else prof[t + 1] == v - k
        assert prof[1] == (v - k) - prof[t + 1], "n_1 mismatch"
    return k, tuple(prof[: t + 2])


def census(adj, n, s, t):
    """Complete maximal-cap census: counts by size, one profile per size."""
    spec = sat.saturation_spectrum(adj, n)
    counts, profiles, verified = {}, {}, 0
    for k in sorted(spec):
        masks = spec[k]
        counts[str(k)] = len(masks)
        seen = {}
        for m in masks:
            kk, prof = check_cap(adj, n, s, t, m)
            assert kk == k
            seen[prof] = seen.get(prof, 0) + 1
            verified += 1
        profiles[str(k)] = {
            "distinct": len(seen),
            "profile": [list(seen)[0], seen[list(seen)[0]]] if len(seen) == 1 else
                       sorted([[list(p), c] for p, c in seen.items()]),
        }
    return {"counts": counts, "profiles": profiles, "verified": verified,
            "sizes": sorted(int(k) for k in counts)}


# --------------------------------------------------------------- plane sections


def plane_census(B):
    """Planes of PG(3,q^2) by the size of their section with H(3,q^2)."""
    F, q = B["F"], B["q"]
    pts = B["pts"]
    n = len(pts)
    qq = q * q

    def dot(u, v):
        acc = 0
        for i in range(4):
            acc = F.add[acc][F.mul[u[i]][v[i]]]
        return acc

    covecs, seen = [], set()
    for a in range(qq):
        for b in range(qq):
            for c in range(qq):
                for d in range(qq):
                    v = (a, b, c, d)
                    if not any(v):
                        continue
                    nz = next(x for x in v if x)
                    sc = F.inv[nz]
                    cv = tuple(F.mul[sc][x] for x in v)
                    if cv not in seen:
                        seen.add(cv)
                        covecs.append(cv)
    hist, sections = {}, []
    for cv in covecs:
        on = frozenset(i for i in range(n) if dot(cv, pts[i]) == 0)
        hist[len(on)] = hist.get(len(on), 0) + 1
        if len(on) == q ** 3 + 1:
            sections.append(on)
    return {"num_planes": len(covecs), "section_size_histogram":
            {str(k): hist[k] for k in sorted(hist)},
            "hermitian_planes": len(sections), "sections": sections}


def spread_census(B):
    """Number of spreads of H(3,q^2): partitions of the points into q+1 lines."""
    lines = [frozenset(L) for L in B["lines"]]
    q = B["q"]
    n = len(B["pts"])
    need = n // (q * q + 1)   # points / points-per-line
    full = (1 << n) - 1
    found = [0]

    def rec(pts_covered, start, used_lines):
        if pts_covered == full:
            found[0] += 1
            return
        if used_lines == need:
            return
        for li in range(start, len(lines)):
            L = lines[li]
            mask = 0
            for p in L:
                mask |= 1 << p
            if mask & pts_covered:
                continue
            rec(pts_covered | mask, li + 1, used_lines + 1)

    rec(0, 0, 0)
    return {"lines": len(lines), "spreads": found[0], "spread_size": need}


def ovoid_structure(B, spec, planes):
    """Split the top stratum: planar ovoids are exactly the Hermitian sections."""
    F, pts, n = B["F"], B["pts"], len(B["pts"])

    def rank(rows):
        rows = [list(r) for r in rows]
        r = 0
        for c in range(4):
            piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            inv = F.inv[rows[r][c]]
            rows[r] = [F.mul[inv][x] for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c]:
                    f = rows[i][c]
                    rows[i] = [F.add[rows[i][j]][F.mul[f][rows[r][j]]]
                               for j in range(4)]
            r += 1
        return r

    top = max(int(k) for k in spec)
    masks = spec[top]
    dims, planar, ovoid_like, not_ovoid = {}, 0, 0, []
    sections = set(planes["sections"])
    for m in masks:
        idx = [i for i in range(n) if (m >> i) & 1]
        d = rank([pts[i] for i in idx])
        dims[d] = dims.get(d, 0) + 1
        if frozenset(idx) in sections:
            planar += 1
        # ovoid: meets every line exactly once
        hits = [sum(1 for i in L if (m >> i) & 1) for L in B["lines"]]
        if set(hits) == {1}:
            ovoid_like += 1
        else:
            not_ovoid.append(idx)
    return {"size": top, "count": len(masks), "span_dim_histogram":
            {str(k): dims[k] for k in sorted(dims)},
            "in_hermitian_plane_section": planar,
            "not_in_any_section": len(masks) - planar,
            "meet_every_line_once": ovoid_like,
            "not_ovoids": len(not_ovoid)}


# ------------------------------------------------------- the counting floor


def moment_floor(q, k_hi):
    """k with a non-negative integer profile, solving the three lowest n_i."""
    s, t = q * q, q
    v = (s + 1) * (s * t + 1)
    m = t + 1
    rows = []
    for k in range(1, k_hi + 1):
        A, Bq, C3 = v - k, k * s * (t + 1), (t + 1) * k * (k - 1) // 2
        free = list(range(4, m + 1))
        hit = []

        def rec(pos, S0, S1, S2, acc):
            if hit:
                return
            if pos == len(free):
                a, b, c = A - S0, Bq - S1, C3 - S2
                n3 = c - (b - a)
                n2 = (b - a) - 2 * n3
                n1 = a - n2 - n3
                if n1 >= 0 and n2 >= 0 and n3 >= 0:
                    hit.append([n1, n2, n3] + acc)
                return
            i = free[pos]
            cap = min(A - S0, (Bq - S1) // i, (C3 - S2) // (i * (i - 1) // 2))
            for ni in range(0, max(0, cap) + 1):
                if hit:
                    return
                rec(pos + 1, S0 + ni, S1 + i * ni,
                    S2 + i * (i - 1) // 2 * ni, acc + [ni])

        rec(0, 0, 0, 0, [])
        rows.append({"k": k, "feasible": bool(hit), "profile": hit[0] if hit else None})
    first = next((r["k"] for r in rows if r["feasible"]), None)
    return {"q": q, "s": s, "t": t, "v": v, "s_plus_1": s + 1,
            "st_plus_1": s * t + 1, "rows": rows, "first_feasible": first}


def doily():
    """Kneser graph K(6,2): the point graph of GQ(2,2), 15 vertices."""
    verts = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    n = len(verts)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if not (set(verts[i]) & set(verts[j])):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    assert {bin(a).count("1") for a in adj} == {6}, "doily point graph is SRG(15,6,1,3)"
    return adj, n


# ---------------------------------------------------------------------- driver


def main():
    out = {}

    B = herm.build(2)
    n_pt, n_ln = len(B["pts"]), len(B["lines"])
    out["board"] = {
        "q": 2, "s": 4, "t": 2, "points": n_pt, "lines": n_ln,
        "point_graph": [n_pt, 12, 3, 3], "dual_point_graph": [n_ln, 10, 1, 5],
        "perp_union_collinear": herm.perp_union(2, B),
        "perp_union_formula": 2 * 8 + 4 + 1,
    }

    pc = census(B["adj"], n_pt, 4, 2)
    lc = census(B["ladj"], n_ln, 2, 4)     # dual GQ(2,4): s=2, t=4
    out["point_side"] = {"name": "H(3,4)", **pc}
    out["line_side"] = {"name": "GQ(2,4) = maximal partial spreads of H(3,4)",
                        **lc}

    planes = plane_census(B)
    out["planes"] = {k: v for k, v in planes.items() if k != "sections"}
    out["ovoids"] = ovoid_structure(B, sat.saturation_spectrum(B["adj"], n_pt),
                                    planes)
    out["spreads"] = spread_census(B)

    spec = sat.saturation_spectrum(B["adj"], n_pt)
    out["literature"] = {
        # arXiv:2211.16580 Sec. 4.1, q=2 exhaustive
        "dual_reported": {"5": 216, "6": 72},
        "dual_measured": {k: v for k, v in lc["counts"].items()},
        # Giuzzi arXiv:1210.2600: complete caps of H(3,q^2) have q^2+1 <= |C|
        # <= q^3+1, and the spectrum of cardinalities is open.
        "spectrum_interval": [4 + 1, 4 * 2 + 1],
        "spectrum_measured": pc["sizes"],
    }

    out["doily"] = {"name": "GQ(2,2) point graph K(6,2)", **census(
        doily()[0], doily()[1], 2, 2)}

    out["moment_floor"] = [moment_floor(q, (q * q + 1) + 2) for q in (2, 3, 4)]
    out["forced_profiles"] = {
        str(m["q"]): {"s_plus_1": m["s_plus_1"],
                      "profile": m["rows"][m["s_plus_1"] - 1]["profile"],
                      "st_plus_1": m["st_plus_1"],
                      "ovoid_profile": m["rows"][m["st_plus_1"] - 1]["profile"]}
        for m in out["moment_floor"] if len(m["rows"]) >= m["st_plus_1"]}

    # interval check for every board measured here
    checks = []
    for tag, c, s, t in (("H(3,4)", pc, 4, 2), ("GQ(2,4)", lc, 2, 4),
                         ("GQ(2,2)", out["doily"], 2, 2)):
        lo, hi = s + 1, s * t + 1
        checks.append({"board": tag, "interval": [lo, hi], "sizes": c["sizes"],
                       "inside": all(lo <= k <= hi for k in c["sizes"])})
    out["interval_checks"] = checks

    path = os.path.join(OUT, "h34.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(out, indent=2, sort_keys=True)[:2000])
    print("...")
    print("wrote", path)


if __name__ == "__main__":
    main()
