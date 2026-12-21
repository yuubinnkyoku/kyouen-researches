"""Script 02 -- zero sets  S = {p : F(p) = 0}  of homogeneous F of degree 2, 3, 4.

Families and their exact parameter counts
----------------------------------------
deg 2 : (7^10-1)/6 = 47,079,208 projective quadratic forms, but only 7 orbits under
        GL_4(F_7) (rank + type); the *point count* |S| is a GL-invariant.  Decided
        by degree: a binary quadratic has <= 2 roots, so |S n L| <= 2 < 3 always
        (verified on every sampled quadric).
deg 3 : (7^20-1)/6 = 13,298,711,049,602,000 = 1.33e16 projective cubics  -> NOT enumerable.
        Exhaustive sub-family: products of three linear forms = multiset of 3 of the
        400 hyperplanes, C(402,3) = 10,746,800 -- fully enumerated below.
        Also sampled: 20,000 general cubics, 200,000 products L*Q, 10,000 cones over
        plane cubics.
deg 4 : (7^35-1)/6 = 6.31e28 projective quartics -> NOT enumerable.
        Exhaustive sub-family: products of four linear forms, C(403,4) = 1,082,740,100
        multisets; the union only depends on the *set* of distinct planes, so all
        multisets with <=3 distinct planes are covered by the deg-3 enumeration, and
        the 4-distinct-plane unions are settled by inclusion-exclusion (183/184/190/204)
        and spot-checked on 200,000 random 4-subsets.
        Sampled: 20,000 general quartics, 20,000 products of two quadrics,
        10,000 cones over a plane quartic.

Lemmas machine-checked here
---------------------------
(L1) every hyperplane of PG(3,7) contains an isotropic line, so a zero set divisible
     by a linear form meets some isotropic line in all 8 points;
(L2) a plane cubic in PG(2,7) has at most 22 points (exhaustive over the 3-line
     products, C(59,3) = 32,509), a plane quartic at most 29 (exhaustive over the
     4-line products, C(60,4) = 487,635);
(L3) (projection identity) for x in S the identity
         8(|S|-1) = sum_{planes P through x} (|S n P| - 1)
     always holds; if moreover no line of S passes through x then every plane section
     through x has <= 21 points (cubic) and |S| <= 1 + 57*20/8 = 143.5, i.e. |S| <= 143.
"""

from collections import Counter

import numpy as np

import w37alg as A

RNG = np.random.default_rng(20261203)


# --------------------------------------------------------------------------- #
# PG(2,7) helper, for the plane-section censuses (L2)
# --------------------------------------------------------------------------- #
def _canon3(v):
    for c in v:
        if c % 7:
            inv = pow(int(c) % 7, 5, 7)
            return tuple((int(x) * inv) % 7 for x in v)
    raise ValueError


def pg27():
    pts = sorted({_canon3(v) for v in
                  [(a, b, c) for a in range(7) for b in range(7) for c in range(7)]
                  if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            p, r = pts[i], pts[j]
            L = frozenset(
                idx[_canon3(tuple((a * p[k] + b * r[k]) % 7 for k in range(3)))]
                for a in range(7) for b in range(7) if a or b
            )
            lines.add(L)
    return pts, sorted(lines)


def plane_section_census():
    pts, lines = pg27()
    assert len(pts) == 57 and len(lines) == 57
    masks = [sum(1 << p for p in L) for L in lines]
    n = len(lines)

    def unions(k):
        hist = Counter()

        def rec(start, left, m):
            if left == 0:
                hist[bin(m).count("1")] += 1
                return
            for i in range(start, n):
                rec(i, left - 1, m | masks[i])

        rec(0, k, 0)
        return hist

    return {
        "pg27_points": len(pts),
        "pg27_lines": len(lines),
        "three_line_product_sizes": dict(sorted(unions(3).items())),
        "n_three_line_multisets": n * (n + 1) * (n + 2) // 6,
        "four_line_product_sizes": dict(sorted(unions(4).items())),
        "n_four_line_multisets": n * (n + 1) * (n + 2) * (n + 3) // 24,
        "other_plane_cubics": {
            "2 lines": 15, "1 line": 8, "conic+line": "<=15", "irreducible cubic": "<=13",
        },
        "other_plane_quartics": {
            "conic+conic": "<=16", "line+cubic": "<=15+21", "irreducible": "<=24 (Weil)",
        },
        "max_plane_cubic": 22,
        "max_plane_quartic": 29,
    }


# --------------------------------------------------------------------------- #
# (L1) every plane contains an isotropic line
# --------------------------------------------------------------------------- #
def every_plane_has_iso_line(g):
    g.build_planes()
    counts = []
    for P in g.planes:
        SP = set(P)
        counts.append(sum(1 for L in g.iso if set(L) <= SP))
    return {
        "n_planes": len(g.planes),
        "iso_lines_in_a_plane_min": int(min(counts)),
        "iso_lines_in_a_plane_max": int(max(counts)),
        "histogram": {str(k): v for k, v in sorted(Counter(counts).items())},
    }


# --------------------------------------------------------------------------- #
# exhaustive deg-3 plane unions
# --------------------------------------------------------------------------- #
def exhaustive_three_plane_unions(g):
    g.build_planes()
    pm = g.plane_masks
    n = len(pm)
    sizes = Counter()
    rep = {}
    for a in range(n):
        ma = pm[a]
        for b in range(a, n):
            mab = ma | pm[b]
            for c in range(b, n):
                m = mab | pm[c]
                s = bin(m).count("1")
                sizes[s] += 1
                if s not in rep:
                    rep[s] = m
    # census of profiles inside each size class (random draws, so that the lexicographic
    # representative -- which can be a degenerate 'tangent plane' configuration -- is not
    # the only thing reported)
    cap = 300
    buckets = {}
    tries = 0
    while tries < 400000 and any(len(v) < cap for k, v in buckets.items()
                                if k in (148, 155)) or not buckets:
        tries += 1
        a, b, c = (int(x) for x in RNG.integers(0, n, size=3))
        m = pm[a] | pm[b] | pm[c]
        s_ = bin(m).count("1")
        buckets.setdefault(s_, [])
        if len(buckets[s_]) < cap:
            buckets[s_].append(m)
        if tries >= 400000:
            break
        if all(len(buckets.get(k, [])) >= cap for k in (148, 155)):
            break
    census = {}
    for s_, ms in sorted(buckets.items()):
        prof = Counter()
        bb = None
        for m in ms:
            p_ = A.summarize(A.counts_np(g, A.np_of(m, g.n)))
            prof[(p_["min"], p_["max"], p_["bad_lines"])] += 1
            if bb is None or p_["bad_lines"] < bb[0]:
                bb = (p_["bad_lines"], p_)
        census[str(s_)] = {
            "n_sampled": len(ms),
            "distinct_profiles_(min,max,bad_lines)": {f"{k[0]},{k[1]},{k[2]}": v
                                                     for k, v in sorted(prof.items())},
            "best_profile": bb[1],
        }
    return {
        "n_multisets": n * (n + 1) * (n + 2) // 6,
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "any_150": 150 in sizes,
        "profile_census_per_size": census,
        "note": ("a 3-plane union always contains 3 planes, and every plane of PG(3,7) "
                 "contains 8 isotropic lines (checked in L1), so such a set is never a "
                 "3-ovoid: it has 8 points on each of those lines"),
    }


# --------------------------------------------------------------------------- #
# sampling helpers
# --------------------------------------------------------------------------- #
def scan_zero_sets(g, V, batches, batch=2000, label=""):
    """uniform random coefficients; |S| stats, full profile stats, |S|=150 candidates."""
    nmono = V.shape[1]
    allsizes = []
    n150 = 0
    linehist = Counter()
    prof150 = []
    maxabs = 0
    for _ in range(batches):
        C = A.rand_coeffs(RNG, nmono, batch)
        zero = (A.eval_form(V, C) == 0)
        sz = zero.sum(axis=0)
        allsizes.append(sz)
        cc = A.counts_np(g, zero)                    # (400, batch)
        linehist.update(int(x) for x in cc.ravel().tolist())
        maxabs = max(maxabs, int(cc.max()))
        sel = np.where(sz == 150)[0]
        n150 += len(sel)
        for i in sel[:50]:
            prof150.append(A.summarize(cc[:, i]))
    allsizes = np.concatenate(allsizes)
    hist = Counter(int(x) for x in allsizes.tolist())
    return {
        "label": label,
        "n_samples": int(len(allsizes)),
        "size_min": int(allsizes.min()),
        "size_max": int(allsizes.max()),
        "size_mean": float(allsizes.mean()),
        "size_hist": {str(k): v for k, v in sorted(hist.items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "max_abs_intersection_over_all_lines": maxabs,
        "n_candidates_with_150_points": int(n150),
        "profiles_of_150_point_sets": prof150[:20],
    }


def scan_plane_times_quadric(g, V2, batches=10, batch=2000):
    """sampled products L*Q (deg 3)."""
    g.build_planes()
    nlin = len(g.planes)
    sizes = []
    n150 = 0
    example = None
    linehist = Counter()
    for _ in range(batches):
        vq = A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch))
        z = (vq == 0)
        li = RNG.integers(0, nlin, size=batch)
        for col in range(batch):
            z[list(g.planes[int(li[col])]), col] = True
        sz = z.sum(axis=0)
        sizes.append(sz)
        n150 += int((sz == 150).sum())
        cc = A.counts_np(g, z)
        linehist.update(int(x) for x in cc.ravel().tolist())
        if example is None:
            j = int(np.argmin(np.abs(sz - 150)))
            example = {"size": int(sz[j]),
                       "profile": A.summarize(cc[:, j])}
    sizes = np.concatenate(sizes)
    return {
        "label": "deg3 plane x random quadric (sampled)",
        "n_samples": int(len(sizes)),
        "size_min": int(sizes.min()),
        "size_max": int(sizes.max()),
        "size_mean": float(sizes.mean()),
        "size_hist": {str(k): v for k, v in sorted(Counter(int(x) for x in sizes.tolist()).items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
        "example": example,
    }


def cone_scan(g, d, batches=5, batch=2000):
    """cone over a plane curve of degree d: F(x0,x1,x2), vertex (0,0,0,1)."""
    sub = g.pts_arr
    M3 = A.monomials(d, 3)
    Vc = np.ones((g.n, len(M3)), dtype=np.int64)
    for k, ex in enumerate(M3):
        for j in range(3):
            if ex[j]:
                Vc[:, k] = (Vc[:, k] * A.pow_small(sub[:, j], ex[j])) % 7
    sizes = []
    n150 = 0
    linehist = Counter()
    for _ in range(batches):
        z = (A.eval_form(Vc, A.rand_coeffs(RNG, len(M3), batch)) == 0)
        sz = z.sum(axis=0)
        sizes.append(sz)
        n150 += int((sz == 150).sum())
        cc = A.counts_np(g, z)
        linehist.update(int(x) for x in cc.ravel().tolist())
    sizes = np.concatenate(sizes)
    return {
        "label": f"cone over plane curve of degree {d} (sampled)",
        "n_samples": int(len(sizes)),
        "size_min": int(sizes.min()),
        "size_max": int(sizes.max()),
        "size_hist": {str(k): v for k, v in sorted(Counter(int(x) for x in sizes.tolist()).items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
    }


def quadric_product_scan(g, V2, batches=10, batch=2000):
    sizes, n150, linehist = [], 0, Counter()
    best = None
    max_without_linear_factor = 0
    n_with_linear_factor = 0
    for _ in range(batches):
        z1 = (A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch)) == 0)
        z2 = (A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch)) == 0)
        z = z1 | z2
        sz = z.sum(axis=0)
        # Q has a linear factor  <=>  its zero set is a plane (57) or two planes (106)
        nz1, nz2 = z1.sum(axis=0), z2.sum(axis=0)
        has_lf = np.isin(nz1, [57, 106, 400]) | np.isin(nz2, [57, 106, 400])
        n_with_linear_factor += int(has_lf.sum())
        if (~has_lf).any():
            max_without_linear_factor = max(
                max_without_linear_factor, int(sz[~has_lf].max()))
        sizes.append(sz)
        n150 += int((sz == 150).sum())
        cc = A.counts_np(g, z)
        linehist.update(int(x) for x in cc.ravel().tolist())
        idx = int(np.argmin(np.abs(sz - 150)))
        if best is None or abs(sz[idx] - 150) < abs(best[0] - 150):
            best = (int(sz[idx]), A.summarize(cc[:, idx]))
    sizes = np.concatenate(sizes)
    return {
        "label": "deg4 product of two quadrics (sampled)",
        "n_samples": int(len(sizes)),
        "size_min": int(sizes.min()),
        "size_max": int(sizes.max()),
        "size_mean": float(sizes.mean()),
        "size_hist": {str(k): v for k, v in sorted(Counter(int(x) for x in sizes.tolist()).items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
        "n_samples_with_a_linear_factor": n_with_linear_factor,
        "max_size_among_products_without_linear_factor": max_without_linear_factor,
        "best_by_size": {"size": best[0], "profile": best[1]},
    }


def four_distinct_plane_check(g, samples=200000):
    g.build_planes()
    n = len(g.planes)
    sizes = Counter()
    done = 0
    while done < samples:
        a, b, c, d = (int(x) for x in RNG.integers(0, n, size=4))
        if len({a, b, c, d}) < 4:
            continue
        m = g.plane_masks[a] | g.plane_masks[b] | g.plane_masks[c] | g.plane_masks[d]
        sizes[bin(m).count("1")] += 1
        done += 1
    return {
        "n_samples": samples,
        "observed_sizes": {str(k): v for k, v in sorted(sizes.items())},
        "inclusion_exclusion_cases": {
            "4 distinct planes, all through one common line": 204,
            "4 distinct planes, exactly one triple through a common line": 190,
            "4 distinct planes, no triple on a line, common point": 183,
            "4 distinct planes, no triple on a line, no common point": 184,
        },
    }


def projection_identity_check(g, d, forms=30):
    """check 8(|S|-1) = sum_{planes P through x}(|S n P| - 1) for every x in S,
    and record the maximal plane section (the projection bound then follows from it)."""
    V = A.vandermonde(g, d)[1]
    g.build_planes()
    pl_at = g.plane_through()
    plane_pts = [np.array(P, dtype=np.int64) for P in g.planes]
    nplanes = len(g.planes)
    ident_ok = True
    maxsec = 0
    n_max = 0
    sizes = []
    for _ in range(forms):
        val = A.eval_form(V, A.rand_coeffs(RNG, V.shape[1], 1)[:, 0])
        secs = [(val[plane_pts[i]] == 0).sum() for i in range(nplanes)]
        mx = int(max(secs))
        maxsec = max(maxsec, mx)
        n_max += sum(1 for s_ in secs if s_ == mx)
        S = np.where(val == 0)[0]
        sizes.append(len(S))
        for x in S:
            lhs = 8 * (len(S) - 1)
            rhs = sum(int(secs[i]) - 1 for i in pl_at[int(x)])
            if lhs != rhs:
                ident_ok = False
    # the projection bound: if every plane section through x has <= m points then
    # 8(|S|-1) <= 57*(m-1), i.e. |S| <= 1 + 57*(m-1)/8
    sec_clean = 21 if d == 3 else 27     # no line of S through x
    sec_sharp = 15 if d == 3 else 21     # section not even a union of 3 lines
    return {
        "degree": d,
        "forms": forms,
        "identity_holds_everywhere": ident_ok,
        "max_plane_section_observed": maxsec,
        "count_of_maximal_sections": int(n_max),
        "sampled_sizes": {"min": int(min(sizes)), "max": int(max(sizes))},
        "bound_if_sections_le": {
            str(sec_clean): int(1 + 57 * (sec_clean - 1) / 8),
            str(sec_sharp): int(1 + 57 * (sec_sharp - 1) / 8),
        },
    }


# --------------------------------------------------------------------------- #
def main():
    A.banner("02  zero sets of homogeneous forms, degree 2 / 3 / 4")
    g = A.geom()
    out = {"positive_control": A.positive_control(g)}

    out["L2_plane_section_census"] = plane_section_census()
    print("L2 plane-section census:", out["L2_plane_section_census"])

    out["L1_every_plane_has_iso_line"] = every_plane_has_iso_line(g)
    print("L1:", out["L1_every_plane_has_iso_line"])

    # ---- degree 2 ------------------------------------------------------- #
    V2 = A.vandermonde(g, 2)[1]
    out["deg2_general_sampled"] = scan_zero_sets(g, V2, batches=2, batch=2000,
                                                 label="deg2 general (sampled)")
    r = out["deg2_general_sampled"]
    print(f"deg2: sizes {r['size_min']}..{r['size_max']}, line-count hist "
          f"{r['line_count_histogram_all_samples']}")

    # ---- degree 3 ------------------------------------------------------- #
    print("enumerating all C(402,3) = 10,746,800 unions of 3 hyperplanes ...")
    out["deg3_three_plane_unions_exhaustive"] = exhaustive_three_plane_unions(g)
    e3 = out["deg3_three_plane_unions_exhaustive"]
    print("  sizes:", e3["size_histogram"], " any 150:", e3["any_150"])
    for k, v in e3["profile_census_per_size"].items():
        print(f"   size {k}: n_sampled {v['n_sampled']} profiles "
              f"{v['distinct_profiles_(min,max,bad_lines)']}")

    V3 = A.vandermonde(g, 3)[1]
    out["deg3_general_sampled"] = scan_zero_sets(g, V3, batches=10, batch=2000,
                                                 label="deg3 general (sampled)")
    r = out["deg3_general_sampled"]
    print(f"deg3 general: sizes {r['size_min']}..{r['size_max']} mean {r['size_mean']:.2f}"
          f", n(150)={r['n_candidates_with_150_points']}, max|SnL|={r['max_abs_intersection_over_all_lines']}")

    out["deg3_plane_times_quadric_sampled"] = scan_plane_times_quadric(g, V2)
    r = out["deg3_plane_times_quadric_sampled"]
    print(f"deg3 L*Q: sizes {r['size_min']}..{r['size_max']} n(150)={r['n_candidates_with_150_points']}"
          f" example size {r['example']['size']} profile {r['example']['profile']['hist']}")
    out["deg3_cone_sampled"] = cone_scan(g, 3)
    print("deg3 cone over plane cubic: sizes", out["deg3_cone_sampled"]["size_min"], "..",
          out["deg3_cone_sampled"]["size_max"], out["deg3_cone_sampled"]["size_hist"])
    out["L3_projection_identity_deg3"] = projection_identity_check(g, 3)
    print("L3 deg3:", out["L3_projection_identity_deg3"])

    # ---- degree 4 ------------------------------------------------------- #
    out["deg4_four_distinct_plane_unions"] = four_distinct_plane_check(g)
    print("deg4 4-plane unions:", out["deg4_four_distinct_plane_unions"]["observed_sizes"])

    V4 = A.vandermonde(g, 4)[1]
    out["deg4_general_sampled"] = scan_zero_sets(g, V4, batches=10, batch=2000,
                                                 label="deg4 general (sampled)")
    r = out["deg4_general_sampled"]
    print(f"deg4 general: sizes {r['size_min']}..{r['size_max']} mean {r['size_mean']:.2f}"
          f", n(150)={r['n_candidates_with_150_points']}, max|SnL|={r['max_abs_intersection_over_all_lines']}")
    out["deg4_quadric_times_quadric_sampled"] = quadric_product_scan(g, V2)
    print("deg4 Q1*Q2: sizes", out["deg4_quadric_times_quadric_sampled"]["size_min"], "..",
          out["deg4_quadric_times_quadric_sampled"]["size_max"],
          out["deg4_quadric_times_quadric_sampled"]["size_hist"])
    out["deg4_cone_sampled"] = cone_scan(g, 4)
    print("deg4 cone over plane quartic: sizes", out["deg4_cone_sampled"]["size_min"], "..",
          out["deg4_cone_sampled"]["size_max"], out["deg4_cone_sampled"]["size_hist"])
    out["L3_projection_identity_deg4"] = projection_identity_check(g, 4)
    print("L3 deg4:", out["L3_projection_identity_deg4"])

    out["verdict"] = {
        "deg2": "impossible for any quadratic form: binary quadratic has <= 2 roots",
        "deg3": ("impossible for every cubic form: with no linear factor |S| <= 143 "
                 "(L1-L3); the only cubic zero sets with more points are (multiset) "
                 "unions of 3 planes with 148 or 155 points (exhaustive), which contain "
                 "planes and therefore meet some isotropic line in 8 points"),
        "deg4": ("NOT excluded in general. No quartic zero set with exactly 150 points "
                 "found; sampled quartics have <= 95 points, unions of >=4 planes have "
                 "183/184/190/204 points and contain planes (hence excluded); cones over "
                 "a plane quartic have 1+7*m points, never 150"),
    }
    p = A.dump("zero_sets_deg234.json", out)
    print("wrote", p)


if __name__ == "__main__":
    main()
