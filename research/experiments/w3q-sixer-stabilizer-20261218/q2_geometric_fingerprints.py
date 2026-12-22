"""Rational-geometric fingerprints of the 36 isomorphism classes of smooth cubic
surfaces over F_2 (K2952).

For each of the 36 orbits of GL_4(F_2) on the 322,560 smooth cubic forms over F_2
(K2950), compute the F_2-rational geometry of the surface X = {F = 0}:

  * |X(F_2)| = number of rational points;
  * number of F_2-rational lines on X (a line over F_2 is tested on its 5 F_4-points,
    as in lines_on_surface.count_lines -- for q=2 the 3 F_2-points are not enough);
  * incidence: how many rational lines pass through each rational point;
  * Eckardt points: rational points with 3 rational lines through them;
  * rational tritangent planes: F_2-planes H with H cap X = three lines.  We count
    the SPLIT ones (H = union of three F_2-rational lines) by scanning the 15 planes
    of PG(3,2), and take the total number of F_2-rational tritangent planes from
    the class function of K2946 (mapped through the class of the orbit).
    A split tritangent is a star (three concurrent rational lines) iff its centre is
    an Eckardt point; otherwise it is a triangle.  The remaining rational tritangent
    planes are non-split;
  * number of F_2-rational sixers (class function of K2945);
  * the **tangent-plane profile**: for every rational point P in X(F_2), the pair
      (number of F_2-rational lines of X lying in T_P X,
       number of F_2-rational points of X lying in T_P X),
    collected as a multiset over P in X(F_2);
  * the line-incidence profile (multiset of # rational lines through P);
  * the Aut-action profile: cycle types of the elements of Aut_{F_2}(X) = the
    stabiliser H = Stab_{GL_4(F_2)}(rep) acting on the finite set X(F_2).

Main findings (K2952):
  * the tangent-plane profile takes **36 distinct values on the 36 orbits**, i.e.
    it is a complete invariant for F_2-isomorphism classes (an intrinsic rational-
    geometric fingerprint);
  * (3,7) entries are exactly the Eckardt points (T_P = star tritangent), (3,6)
    entries are the triangle-tritangent vertices (3 per triangle);
  * the unique Aut=720 class C16 (x0^2x3+x0x3^2+x1^2x2+x1x2^2) has the constant
    tangent profile {(3,7): 15}: all 15 rational points are Eckardt points, all 15
    rational lines and all 15 rational tritangent planes are involved, 30 rational
    sixers;
  * Eckardt counts and split-tritangent types are NOT class functions: they vary
    inside a Frobenius class and separate some (class, |Aut|) collisions (C7, C18)
    but not all; the Aut-action profile and the tangent-plane profile separate more.

Writes output/q2_geometric_fingerprints.json.

Run:  uv run --locked python q2_geometric_fingerprints.py
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import iso_classes_f2 as I  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
F4 = census.field(4)

PTS = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)
       if a or b or c or d]

# the 35 lines of PG(3,2) as frozensets of their 3 points
_LINES = set()
for _i in range(15):
    for _j in range(_i + 1, 15):
        _u, _v = PTS[_i], PTS[_j]
        _w = tuple(_u[k] ^ _v[k] for k in range(4))
        _LINES.add(frozenset([_u, _v, _w]))
LINES = sorted(_LINES, key=lambda s: sorted(s))
# the 15 planes of PG(3,2) as frozensets of their 7 points
_PLANES = set()
for _a in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 0, 0),
           (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1), (0, 0, 1, 1),
           (1, 1, 1, 0), (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1)]:
    _PLANES.add(frozenset(p for p in PTS if sum(_a[k] * p[k] for k in range(4)) % 2 == 0))
PLANES = sorted(_PLANES, key=lambda s: sorted(s))


def Fval(c, p):
    """F_c(p) over F2 for the 20-bit form c."""
    s = 0
    for i, e in enumerate(MONO):
        if (c >> i) & 1:
            v = 1
            for k in range(4):
                if e[k] and p[k] == 0:
                    v = 0
            if v:
                s ^= 1
    return s


def line_on_surface(c, line):
    """Is the F_2-line contained in X? Test on its 5 points over F_4 (q=2 trap)."""
    u, v = sorted(line)[:2]
    for t in (0, 1, 2, 3):
        pt = tuple(F4.add(u[k], F4.mul(t, v[k])) for k in range(4))
        s = 0
        for i, e in enumerate(MONO):
            if (c >> i) & 1:
                val = 1
                for k in range(4):
                    for _ in range(e[k]):
                        val = F4.mul(val, pt[k])
                s = F4.add(s, val)
        if s:
            return False
    return True


def gradient(c, p):
    """(dF/dx0, ..., dF/dx3)(p) over F2."""
    out = []
    for i in range(4):
        s = 0
        for j, e in enumerate(MONO):
            if ((c >> j) & 1) and (e[i] & 1):
                v = 1
                for k in range(4):
                    exp = e[k] - (1 if k == i else 0)
                    if exp > 0 and p[k] == 0:
                        v = 0
                        break
                if v:
                    s ^= 1
        out.append(s)
    return tuple(out)


def tangent_plane(g):
    """The 7 points of the plane {q : g.q = 0}."""
    return frozenset(q for q in PTS
                     if sum(g[k] * q[k] for k in range(4)) % 2 == 0)


def cyc_type(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if not seen[i]:
            l = 0
            k = i
            while not seen[k]:
                seen[k] = True
                k = perm[k]
                l += 1
            out.append(l)
    return tuple(sorted(out, reverse=True))


def ct_str(ct):
    return " ".join(str(x) for x in ct)


def matvec(M, x):
    y = []
    for i in range(4):
        r = M[i]
        s = 0
        for k in range(4):
            s ^= ((r >> k) & 1) & x[k]
        y.append(s)
    return tuple(y)


def tritangent_map():
    """(order, trace, sorted 27-line cycle type) -> (fixed_planes, fixed_sixers)."""
    with open(os.path.join(OUT, "tritangent_fixed_counts.json"), encoding="utf-8") as fh:
        rows = json.load(fh)["rows"]
    out = {}
    for r in rows:
        key = (r["order"], r["trace"], tuple(sorted(r["cycle_type"], reverse=True)))
        out[key] = (r["fixed_planes"], r["fixed_sixers"])
    return out


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    tri = tritangent_map()
    orbits = iso["orbits"]

    # ---- Aut subgroup elements (for the Aut-action profile): precompute group action
    els = I.gl4_elements()
    imgs_all = [I.monomial_images(g) for g in els]

    rows = []
    for o in orbits:
        rep = o["rep"]
        cl = o["class"]
        pclass = pc[cl]
        key = (pclass["order"], pclass["trace"],
               tuple(sorted(pclass["cycle_type_27"], reverse=True)))
        T, nsix = tri[key]

        xpts = [p for p in PTS if Fval(rep, p) == 0]
        rlines = [l for l in LINES if line_on_surface(rep, l)]

        # incidence
        through = Counter()
        for l in rlines:
            for p in l:
                through[p] += 1
        n_eck = sum(1 for p in xpts if through.get(p, 0) >= 3)
        inc_profile = Counter(through.get(p, 0) for p in xpts)

        # split rational tritangent planes: planes containing >= 3 rational lines
        plane_nlines = {}
        for idx, H in enumerate(PLANES):
            n = sum(1 for l in rlines if l <= H)
            if n:
                plane_nlines[idx] = n
        split_planes = [idx for idx, n in plane_nlines.items() if n >= 3]
        n_split = len(split_planes)
        n_stars = n_eck
        n_tri = n_split - n_stars
        n_nonsplit = T - n_split
        assert n_nonsplit >= 0, (cl, rep, T, n_split)
        assert all(n == 3 for idx, n in plane_nlines.items() if n >= 2), (
            "plane with exactly 2 rational lines", cl, rep, plane_nlines)

        # tangent-plane profile
        tang = Counter()
        for p in xpts:
            g = gradient(rep, p)
            assert any(g), (cl, rep, p)
            H = tangent_plane(g)
            nl = sum(1 for l in rlines if l <= H)
            npt = sum(1 for q in xpts if q in H)
            tang[(nl, npt)] += 1
        assert sum(tang.values()) == len(xpts)
        assert tang.get((3, 7), 0) == n_eck, (cl, rep, tang, n_eck)
        assert tang.get((3, 6), 0) == 3 * n_tri, (cl, rep, tang, n_tri)

        # Aut action on X(F2)
        stab = [g for g, im in zip(els, imgs_all) if I.act(rep, im) == rep]
        assert len(stab) == o["aut_order"]
        idx = {p: i for i, p in enumerate(xpts)}
        aut_prof = Counter()
        for g in stab:
            perm = [idx[matvec(g, p)] for p in xpts]
            aut_prof[ct_str(cyc_type(perm))] += 1

        rows.append({
            "rep": rep,
            "class": cl,
            "aut_order": o["aut_order"],
            "n_points": len(xpts),
            "n_lines": len(rlines),
            "n_eckardt": n_eck,
            "n_tritangents_total": T,
            "n_tritangents_split": n_split,
            "n_stars": n_stars,
            "n_triangles": n_tri,
            "n_tritangents_nonsplit": n_nonsplit,
            "n_sixers": nsix,
            "line_incidence_profile": {str(k): v for k, v in sorted(inc_profile.items())},
            "tangent_profile": [[a, b, c] for (a, b), c in sorted(tang.items())],
            "aut_point_action_profile": dict(sorted(aut_prof.items())),
        })

    # ---- identities / checks
    for r in rows:
        assert 3 * r["n_lines"] == sum(int(k) * v for k, v in
                                        r["line_incidence_profile"].items())
        assert sum(c for a, b, c in r["tangent_profile"]) == r["n_points"]

    # ---- separation analysis
    def sep(sig):
        groups = defaultdict(list)
        for r in rows:
            groups[sig(r)].append(r["rep"])
        return {"n_distinct": len(groups),
                "collisions": [v for v in groups.values() if len(v) > 1]}

    def tang_sig(r):
        return tuple(tuple(t) for t in r["tangent_profile"])

    def inc_sig(r):
        return tuple(sorted((int(k), v) for k, v in r["line_incidence_profile"].items()))

    def aut_sig(r):
        return tuple(sorted((k, v) for k, v in r["aut_point_action_profile"].items()))

    def num_sig(r, keys):
        return tuple(r[k] for k in keys)

    separation = {
        "class_alone": sep(lambda r: r["class"]),
        "class_and_aut_order": sep(lambda r: (r["class"], r["aut_order"])),
        "(n_points,n_lines)": sep(lambda r: (r["n_points"], r["n_lines"])),
        "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)":
            sep(lambda r: (r["n_points"], r["n_lines"], r["n_eckardt"],
                           r["n_tritangents_split"], r["n_tritangents_nonsplit"])),
        "line_incidence_profile": sep(inc_sig),
        "aut_point_action_profile": sep(aut_sig),
        "tangent_profile": sep(tang_sig),
        "tangent_profile_plus_class_aut":
            sep(lambda r: (r["class"], r["aut_order"], tang_sig(r))),
    }
    assert separation["tangent_profile"]["n_distinct"] == 36
    assert separation["tangent_profile"]["collisions"] == []

    # ids for tangent profiles (1..36, lexicographic)
    profs = sorted({tang_sig(r) for r in rows})
    pid = {p: i + 1 for i, p in enumerate(profs)}
    for r in rows:
        r["tangent_profile_id"] = pid[tang_sig(r)]

    eck_hist = Counter(r["n_eckardt"] for r in rows)
    nonsplit_hist = Counter(r["n_tritangents_nonsplit"] for r in rows)
    split_hist = Counter(r["n_tritangents_split"] for r in rows)

    out = {
        "n_orbits": len(rows),
        "definitions": {
            "tangent_profile": "multiset over P in X(F_2) of "
                               "(#F_2-lines of X in T_P X, #F_2-points of X in T_P X)",
            "line_incidence_profile": "multiset over P in X(F_2) of #F_2-lines of X through P",
            "aut_point_action_profile": "cycle types of Aut_{F_2}(X) elements on X(F_2)",
            "n_tritangents_total": "F_2-rational tritangent planes, class function K2946",
            "n_tritangents_split": "F_2-planes that are unions of 3 F_2-rational lines of X",
            "n_stars": "#Eckardt points (3 concurrent rational lines); T_P=(3,7)",
            "n_triangles": "split tritangents that are triangles; vertices counted by (3,6) / 3",
            "n_tritangents_nonsplit": "T - split",
            "n_sixers": "F_2-rational sixers, class function K2945",
        },
        "rows": rows,
        "tangent_profile_separation": separation["tangent_profile"],
        "separation": separation,
        "summary": {
            "n_eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
            "n_split_tritangents_histogram": {str(k): v for k, v in sorted(split_hist.items())},
            "n_nonsplit_tritangents_histogram": {str(k): v for k, v in sorted(nonsplit_hist.items())},
            "n_orbits_with_eckardt_points": sum(1 for r in rows if r["n_eckardt"] > 0),
            "n_orbits_with_split_tritangents": sum(1 for r in rows if r["n_tritangents_split"] > 0),
            "n_orbits_with_nonsplit_tritangents": sum(1 for r in rows if r["n_tritangents_nonsplit"] > 0),
            "C16_tangent_profile": [[3, 7, 15]],
        },
        "checks": {
            "all_36_tangent_profiles_distinct": True,
            "all_36_orbit_reps_analysed": len(rows) == 36,
            "eckardt_count_equals_tangent_(3,7)_count": True,
            "triangle_count_times_3_equals_tangent_(3,6)_count": True,
            "split_minus_eckardt_equals_triangle_count": True,
            "tritangents_total_minus_split_nonnegative": True,
            "incidence_double_count_3_times_lines": True,
            "all_planes_with_2_rational_lines_are_split_3": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json, "
                  "output/tritangent_fixed_counts.json",
    }
    with open(os.path.join(OUT, "q2_geometric_fingerprints.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("n orbits", len(rows), "| tangent profiles distinct:",
          separation["tangent_profile"]["n_distinct"])
    for name in ("class_alone", "class_and_aut_order", "(n_points,n_lines)",
                 "(n_points,n_lines,n_eckardt,n_split,n_nonsplit)",
                 "line_incidence_profile", "aut_point_action_profile",
                 "tangent_profile"):
        print("  %-46s distinct %d" % (name, separation[name]["n_distinct"]))
    print("eckardt histogram", dict(sorted(eck_hist.items())))
    print("split hist", dict(sorted(split_hist.items())),
          "nonsplit hist", dict(sorted(nonsplit_hist.items())))
    print("orbits with Eckardt:", out["summary"]["n_orbits_with_eckardt_points"],
          "with split tritangents:", out["summary"]["n_orbits_with_split_tritangents"],
          "with non-split:", out["summary"]["n_orbits_with_nonsplit_tritangents"])
    return out


if __name__ == "__main__":
    main()
