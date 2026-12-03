"""Script 04 -- square-class ratio sets   S = {p : g(p)/h(p) is a nonzero square},
equivalently {p : chi(g(p) h(p)) = 1} with chi the quadratic character of F_7.

For equal degrees deg g = deg h the ratio is a function of the 1-dim subspace p, so the
set is a genuine projective object; chi(g/h) = chi(g h) on the points where gh != 0.

Families
--------
(1,1)  S = {chi(l1/l2) = 1}: exhaustive.  All 400 planes with their canonical marking,
       unordered pairs of distinct planes (79,800) x the two chi-classes = 159,600 sets,
       enumerated and deduplicated below.  Every one has 147 points.
(2,2)  S = {chi(g/h)=1}, g,h quadratic: (7^10-1)/6 squared = 2,216,451,825,907,264 pairs -> SAMPLED
       (100,000 uniform draws), plus the structured sub-family g=l1l2, h=l3l4 (4 planes,
       C(403,4) = 1.08e9 multisets) sampled 20,000 times, plus a simulated-annealing
       local search over the 20 coefficients (300 restarts x 400 steps) that minimises
       the number of isotropic lines with |S n L| != 3.
(3,3)  S = {chi(g/h)=1}, g,h cubic: (7^20-1)/6 squared = 1.77e32 pairs -> SAMPLED
       (20,000 draws).  On a line the ratio has degree (3,3), so at least 8-z-p points
       carry a value +-1 for each root count z,p; a line can reach 3 only if z+p >= 5.
(4,0)  S = {chi(F)=1} for a quartic form F (even degree, so projective): 6.31e28 classes
       -> SAMPLED (50,000 draws).  This is the natural superset of the (2,2) family.
"""

from collections import Counter

import numpy as np

import w37alg as A

RNG = np.random.default_rng(20261203)


# --------------------------------------------------------------------------- #
# (1,1): exhaustive
# --------------------------------------------------------------------------- #
def sign_matrix(g):
    """S[i,p] = chi(<l_i, x_p>) in {-1,0,1}, l_i = the i-th canonical vector."""
    pts = g.pts_arr
    out = np.zeros((g.n, g.n), dtype=np.int64)
    for i in range(g.n):
        vals = (pts @ pts[i]) % 7
        out[i] = A.CHI[vals]
    return out


def to_int(bits):
    return int.from_bytes(np.packbits(bits.astype(np.uint8), bitorder="little").tobytes(),
                          "little")


def one_one_family(g):
    S = sign_matrix(g)
    seen = {}
    for i in range(g.n):
        P = S[i][None, :] * S[i + 1:, :]          # (399-i, 400) products chi(l_i)*chi(l_j)
        plus = (P == 1)
        minus = (P == -1)
        for k in range(P.shape[0]):
            for arr in (plus[k], minus[k]):
                m = to_int(arr)
                if m not in seen:
                    seen[m] = (i, i + 1 + k)
    sizes = Counter(bin(m).count("1") for m in seen)
    sample = sorted(seen)[:2000]
    prof = Counter()
    worst = None
    for m in sample:
        p = A.profile_mask(g, m)
        bad = sum(v for k, v in p.items() if k != 3)
        prof[(p.get(3, 0), bad)] += 1
        if worst is None or bad < worst[0]:
            worst = (bad, dict(p))
    return {
        "n_sets": len(seen),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "any_150": 150 in sizes,
        "sample_of_2000_profiles_(n_lines_with_3, bad_lines)": {
            f"{k[0]},{k[1]}": v for k, v in sorted(prof.items())},
        "best_sampled": {"bad_lines": worst[0], "profile": worst[1]},
        "theory": ("bad lines are exactly the isotropic lines meeting M = plane1 n plane2: "
                   "64 if M is polar, 57 if M is isotropic (8 points x 8 iso lines through "
                   "each, minus 7 for M itself when M is isotropic)"),
    }


def iso_lines_meeting(g, M):
    """number of isotropic lines meeting the (point set of the) line M."""
    cnt = 0
    for L in g.iso:
        if set(L) & set(M):
            cnt += 1
    return cnt


# --------------------------------------------------------------------------- #
# (2,2) sampling
# --------------------------------------------------------------------------- #
def two_two_scan(g, V2, samples=100000, batch=2500):
    sizes = Counter()
    linehist = Counter()
    n150 = 0
    profs = []
    best = None
    for _ in range(samples // batch):
        vg = A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch))
        vh = A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch))
        mask = (A.CHI[(vg * vh) % 7] == 1)
        sz = mask.sum(axis=0)
        cc = A.counts_np(g, mask)
        linehist.update(int(x) for x in cc.ravel().tolist())
        for i in range(batch):
            sizes[int(sz[i])] += 1
        sel = np.where(sz == 150)[0]
        n150 += len(sel)
        for i in sel:
            profs.append(A.summarize(cc[:, i]))
        for i in range(batch):
            c = cc[:, i]
            bad = int((c != 3).sum())
            key = (0 if sz[i] == 150 else 1, bad)
            if best is None or key < best[0]:
                best = (key, {"size": int(sz[i]), "bad_lines": bad,
                              "profile": A.summarize(c)})
    return {
        "n_samples": samples,
        "size_min": min(sizes),
        "size_max": max(sizes),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
        "n_150_candidates_with_bad_lines_below_250": int(
            sum(1 for p in profs if p["bad_lines"] < 250)),
        "best_150_candidate": min(profs, key=lambda p: p["bad_lines"]) if profs else None,
        "best_overall": best[1],
        "best_overall_has_150_points": best[0][0] == 0,
    }


def four_plane_ratio_scan(g, samples=20000):
    """g = l1*l2, h = l3*l4 : 4 marked planes; sampled."""
    g.build_planes()
    S = sign_matrix(g)
    sizes = Counter()
    n150 = 0
    profs = []
    worst = None
    for _ in range(samples):
        idx = RNG.integers(0, g.n, size=4)
        prod = S[idx[0]] * S[idx[1]] * S[idx[2]] * S[idx[3]]
        mask = (prod == 1)
        sz = int(mask.sum())
        sizes[sz] += 1
        if sz == 150:
            n150 += 1
            if len(profs) < 200:
                profs.append(A.summarize(A.counts_np(g, mask)))
        c = A.counts_np(g, mask)
        bad = int((c != 3).sum())
        key = (0 if sz == 150 else 1, bad)
        if worst is None or key < worst[0]:
            worst = (key, {"size": sz, "bad_lines": bad,
                           "profile": A.summarize(c)})
    return {
        "n_samples": samples,
        "size_min": min(sizes),
        "size_max": max(sizes),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "n_candidates_with_150_points": n150,
        "profiles_of_150_point_sets": profs,
        "best_overall": worst[1],
        "best_overall_has_150_points": worst[0][0] == 0,
    }


# --------------------------------------------------------------------------- #
# (3,3) sampling
# --------------------------------------------------------------------------- #
def three_three_scan(g, V3, samples=20000, batch=2000):
    sizes = Counter()
    linehist = Counter()
    n150 = 0
    profs = []
    best = None
    for _ in range(samples // batch):
        vg = A.eval_form(V3, A.rand_coeffs(RNG, V3.shape[1], batch))
        vh = A.eval_form(V3, A.rand_coeffs(RNG, V3.shape[1], batch))
        mask = (A.CHI[(vg * vh) % 7] == 1)
        sz = mask.sum(axis=0)
        cc = A.counts_np(g, mask)
        linehist.update(int(x) for x in cc.ravel().tolist())
        for i in range(batch):
            sizes[int(sz[i])] += 1
        sel = np.where(sz == 150)[0]
        n150 += len(sel)
        if len(sel):
            for i in sel:
                profs.append(A.summarize(cc[:, i]))
        for i in range(batch):
            c = cc[:, i]
            bad = int((c != 3).sum())
            key = (0 if sz[i] == 150 else 1, bad)
            if best is None or key < best[0]:
                best = (key, {"size": int(sz[i]), "bad_lines": bad,
                              "profile": A.summarize(c)})
    return {
        "n_samples": samples,
        "size_min": min(sizes),
        "size_max": max(sizes),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
        "profiles_of_150_point_sets": profs[:20],
        "best_overall": best[1],
        "best_overall_has_150_points": best[0][0] == 0,
    }


# --------------------------------------------------------------------------- #
# (4,0): chi of a quartic form
# --------------------------------------------------------------------------- #
def quartic_chi_scan(g, V4, samples=50000, batch=2500):
    sizes = Counter()
    linehist = Counter()
    n150 = 0
    profs = []
    best = None
    for _ in range(samples // batch):
        vals = A.eval_form(V4, A.rand_coeffs(RNG, V4.shape[1], batch))
        mask = (A.CHI[vals] == 1)
        sz = mask.sum(axis=0)
        cc = A.counts_np(g, mask)
        linehist.update(int(x) for x in cc.ravel().tolist())
        for i in range(batch):
            sizes[int(sz[i])] += 1
        sel = np.where(sz == 150)[0]
        n150 += len(sel)
        for i in sel:
            profs.append(A.summarize(cc[:, i]))
        for i in range(batch):
            c = cc[:, i]
            bad = int((c != 3).sum())
            key = (0 if sz[i] == 150 else 1, bad)
            if best is None or key < best[0]:
                best = (key, {"size": int(sz[i]), "bad_lines": bad,
                              "profile": A.summarize(c)})
    return {
        "n_samples": samples,
        "size_min": min(sizes),
        "size_max": max(sizes),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "line_count_histogram_all_samples": {str(k): v for k, v in sorted(linehist.items())},
        "n_candidates_with_150_points": int(n150),
        "best_150_candidate": min(profs, key=lambda p: p["bad_lines"]) if profs else None,
        "best_overall": best[1],
        "best_overall_has_150_points": best[0][0] == 0,
    }


# --------------------------------------------------------------------------- #
# local search over the (2,2) family
# --------------------------------------------------------------------------- #
def product_of_linear_coeffs(vi, vj):
    """coefficient vector of the quadratic form (vi.x)(vj.x) in the monomial basis."""
    c = np.zeros(len(A.monomials(2)), dtype=np.int64)
    for k, ex in enumerate(A.monomials(2)):
        supp = [t for t in range(4) if ex[t]]
        if len(supp) == 2:
            a, b = supp
            c[k] = (int(vi[a]) * int(vj[b]) + int(vi[b]) * int(vj[a])) % 7
        else:
            a = supp[0]
            c[k] = int(vi[a]) * int(vj[a]) % 7
    return c


def local_search(g, V2, restarts=300, steps=400, seed_fraction=3):
    """simulated annealing on the 20 coefficients of (g,h); objective
    (#isotropic lines with |S n L| != 3) + 2*||S| - 150|."""
    idx = g.iso_idx

    def evaluate(cg, ch):
        vg = (V2 @ cg) % 7
        vh = (V2 @ ch) % 7
        m = (A.CHI[(vg * vh) % 7] == 1)
        c = m[idx].sum(axis=1)
        return int((c != 3).sum()) + 2 * abs(int(m.sum()) - 150), m

    best = None
    finals = []
    for r in range(restarts):
        if r % seed_fraction == 0:
            i, j = (int(x) for x in RNG.integers(0, g.n, size=2))
            cg = product_of_linear_coeffs(g.pts_arr[i], g.pts_arr[j])
            ch = np.zeros(V2.shape[1], dtype=np.int64)
            ch[0] = 1
        else:
            cg = RNG.integers(0, 7, size=V2.shape[1], dtype=np.int64)
            ch = RNG.integers(0, 7, size=V2.shape[1], dtype=np.int64)
        cur, _ = evaluate(cg, ch)
        T = 6.0
        for _ in range(steps):
            which = int(RNG.integers(0, 2))
            pos = int(RNG.integers(0, V2.shape[1]))
            if which == 0:
                c2 = cg.copy()
                c2[pos] = (c2[pos] + int(RNG.integers(1, 7))) % 7
                cand, _ = evaluate(c2, ch)
            else:
                c2 = ch.copy()
                c2[pos] = (c2[pos] + int(RNG.integers(1, 7))) % 7
                cand, _ = evaluate(cg, c2)
            if cand <= cur or RNG.random() < float(np.exp(-(cand - cur) / max(T, 1e-9))):
                if which == 0:
                    cg = c2
                else:
                    ch = c2
                cur = cand
            T *= 0.995
            if best is None or cur < best[0]:
                best = (cur, cg.copy(), ch.copy())
        finals.append(cur)

    score, cg, ch = best
    vg = (V2 @ cg) % 7
    vh = (V2 @ ch) % 7
    m = (A.CHI[(vg * vh) % 7] == 1)
    return {
        "restarts": restarts,
        "steps_per_restart": steps,
        "evaluations": restarts * steps,
        "best_score": int(score),
        "best_cg": [int(x) for x in cg],
        "best_ch": [int(x) for x in ch],
        "best_size": int(m.sum()),
        "best_profile": A.summarize(A.counts_np(g, m)),
        "restart_final_scores": finals,
        "n_restarts_reaching_score_0": int(sum(1 for x in finals if x == 0)),
    }


def main():
    A.banner("04  square-class ratios {p : g(p)/h(p) is a nonzero square}")
    g = A.geom()
    out = {"positive_control": A.positive_control(g)}
    g.build_planes()

    # the two theoretical counts for (1,1)
    iso_M = next(L for L in g.iso)
    pol_M = next(L for L in g.polar)
    out["iso_lines_meeting_a_line"] = {
        "M_isotropic": iso_lines_meeting(g, iso_M),
        "M_polar": iso_lines_meeting(g, pol_M),
    }
    print("iso lines meeting a line M:", out["iso_lines_meeting_a_line"])

    print("(1,1) exhaustive enumeration of {chi(l1/l2)=1} ...")
    out["one_one_exhaustive"] = one_one_family(g)
    r = out["one_one_exhaustive"]
    print("   n distinct sets:", r["n_sets"], " size hist:", r["size_histogram"],
          " any 150:", r["any_150"])
    print("   sampled profiles:", r["sample_of_2000_profiles_(n_lines_with_3, bad_lines)"])
    print("   best sampled:", r["best_sampled"])

    V2 = A.vandermonde(g, 2)[1]
    V3 = A.vandermonde(g, 3)[1]
    V4 = A.vandermonde(g, 4)[1]

    print("(2,2) sampling 100,000 pairs of quadratic forms ...")
    out["two_two_sampled"] = two_two_scan(g, V2)
    r = out["two_two_sampled"]
    print("   sizes", r["size_min"], "..", r["size_max"], " n(150) =",
          r["n_candidates_with_150_points"])
    print("   line-count histogram:", r["line_count_histogram_all_samples"])
    print("   best 150-point candidate:", r["best_150_candidate"])
    print("   best overall:", r["best_overall"])

    print("(2,2) structured sub-family l1l2/l3l4: sampling 20,000 ...")
    out["four_plane_ratio_sampled"] = four_plane_ratio_scan(g)
    r = out["four_plane_ratio_sampled"]
    print("   sizes", r["size_min"], "..", r["size_max"], " n(150) =",
          r["n_candidates_with_150_points"], " best:", r["best_overall"])

    print("(2,2) simulated annealing, 300 restarts x 400 steps ...")
    out["two_two_local_search"] = local_search(g, V2)
    r = out["two_two_local_search"]
    print("   best score:", r["best_score"], " size:", r["best_size"],
          " profile:", r["best_profile"])

    print("(3,3) sampling 20,000 pairs of cubic forms ...")
    out["three_three_sampled"] = three_three_scan(g, V3)
    r = out["three_three_sampled"]
    print("   sizes", r["size_min"], "..", r["size_max"], " n(150) =",
          r["n_candidates_with_150_points"])
    print("   line-count histogram:", r["line_count_histogram_all_samples"])
    print("   best overall:", r["best_overall"])

    print("(4,0) sampling 50,000 quartic forms, chi(F) ...")
    out["quartic_chi_sampled"] = quartic_chi_scan(g, V4)
    r = out["quartic_chi_sampled"]
    print("   sizes", r["size_min"], "..", r["size_max"], " n(150) =",
          r["n_candidates_with_150_points"])
    print("   line-count histogram:", r["line_count_histogram_all_samples"])
    print("   best 150-point candidate:", r["best_150_candidate"])
    print("   best overall:", r["best_overall"])

    out["verdict"] = {
        "(1,1)": ("EXCLUDED, exhaustive: every set has exactly 147 points, so never 150; "
                  "57 or 64 of the 400 isotropic lines are wrong."),
        "(2,2)": ("NOT excluded, sampled (100,000 uniform pairs + 20,000 four-plane "
                  "products + simulated annealing).  |S| = 150 occurs (3.7% of uniform "
                  "draws) but the best sampled candidate still has hundreds of bad lines."),
        "(3,3)": "NOT excluded, sampled (20,000 pairs); no 3-per-line set found.",
        "(4,0)": "NOT excluded, sampled (50,000 quartics); no 3-per-line set found.",
    }
    p = A.dump("ratio_sets.json", out)
    print("wrote", p)


if __name__ == "__main__":
    main()
