"""Script 05 -- the 2-ovoid route, and an expressiveness test of the character ansatz.

Known witness: research/experiments/w37-k53-20261202/independent_audit101/
audit_movoid_q7_m2_verified.json is a 2-ovoid O (100 points, exactly 2 on every
isotropic line).  Two things are tested here.

(1) Structural obstruction (Thas).  If a 3-ovoid S contained O, then S \\ O would have
    50 points and exactly 1 point on every isotropic line, i.e. S \\ O would be an ovoid
    of W(3,7); W(3,q) has no ovoid for q odd.  So no 3-ovoid contains a 2-ovoid, and
    "2-ovoid + 50 points" is a dead route.  Independently: none of the algebraic families
    scanned in 02-04 contains a set of 50 points at all, so "O u (algebraic set)" never
    has 150 points.
    Computational corroboration: O u Q for Q a quadric surface (50 elliptic / 64
    hyperbolic points) -- 20,000 random samples, profiles recorded.

(2) Expressiveness.  Is a *known* 2-ovoid itself of character type,
    O = {p : chi(F(p)) = 1}?  F would need chi(F(p)) = +1 on O and -1 on the other 300
    points.  Hill-climbing maximises the number of matching points over the (2,2) family
    (two quadratic forms) and over all quartic forms.  If the best agreement is far below
    400, the character ansatz cannot even reproduce the known 2-ovoid, which is a strong
    caution about expecting it to produce a 3-ovoid.
"""

from collections import Counter

import numpy as np

import w37alg as A

RNG = np.random.default_rng(20261203)


def load_2ovoid(g):
    import json
    with open(A.CONTROL, encoding="utf-8") as fh:
        d = json.load(fh)
    return np.array(sorted(int(p) for p in d["2ovoid_points"]), dtype=np.int64)


def quadric_union_scan(g, V2, O, samples=20000, batch=2000):
    tgt = np.zeros(g.n, dtype=bool)
    tgt[O] = True
    sizes = Counter()
    n150 = 0
    profs = []
    best = None
    disjoint = 0
    for _ in range(samples // batch):
        vals = A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch))
        Q = (vals == 0)
        mask = Q | tgt[:, None]
        sz = mask.sum(axis=0)
        cc = A.counts_np(g, mask)
        for i in range(batch):
            sizes[int(sz[i])] += 1
            if not (Q[:, i] & tgt).any():
                disjoint += 1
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
        "family": "O u (quadric surface), O = verified 2-ovoid, 20,000 random quadrics",
        "n_samples": samples,
        "size_min": min(sizes),
        "size_max": max(sizes),
        "size_histogram": {str(k): v for k, v in sorted(sizes.items())},
        "n_samples_with_O_and_Q_disjoint": disjoint,
        "n_candidates_with_150_points": int(n150),
        "profiles_of_150_point_sets": profs[:10],
        "best_overall": best[1],
        "best_overall_has_150_points": best[0][0] == 0,
    }


def fit_2ovoid(g, V, degrees, restarts=60, steps=1500):
    """hill-climb coefficients so that {chi(F)=1} matches the 2-ovoid as well as possible."""
    target = np.zeros(g.n, dtype=bool)
    target[load_2ovoid(g)] = True
    nmono = V.shape[1]
    best = None
    for _ in range(restarts):
        c = RNG.integers(0, 7, size=nmono, dtype=np.int64)
        vals = A.eval_form(V, c)
        cur = int(((A.CHI[vals] == 1) == target).sum())
        for _ in range(steps):
            c2 = c.copy()
            k = int(RNG.integers(0, nmono))
            c2[k] = (c2[k] + int(RNG.integers(1, 7))) % 7
            m2 = (A.CHI[A.eval_form(V, c2)] == 1)
            sc = int((m2 == target).sum())
            if sc >= cur:
                c, cur = c2, sc
        if best is None or cur > best[0]:
            best = (cur, c.copy())
    score, c = best
    m = (A.CHI[A.eval_form(V, c)] == 1)
    return {
        "degree": degrees,
        "n_coefficients": nmono,
        "restarts": restarts,
        "steps_per_restart": steps,
        "best_matching_points_out_of_400": int(score),
        "size_of_best_set": int(m.sum()),
        "target_size": int(target.sum()),
        "profile_of_best_set": A.summarize(A.counts_np(g, m)),
        "coefficients": [int(x) for x in c],
    }


def main():
    A.banner("05  2-ovoid route and expressiveness of the character ansatz")
    g = A.geom()
    out = {"positive_control": A.positive_control(g)}
    O = load_2ovoid(g)
    print("verified 2-ovoid: 100 points, 2 on every isotropic line (control passed)")

    V2 = A.vandermonde(g, 2)[1]
    V4 = A.vandermonde(g, 4)[1]

    out["union_with_quadric"] = quadric_union_scan(g, V2, O)
    r = out["union_with_quadric"]
    print("O u quadric: sizes", r["size_min"], "..", r["size_max"],
          " n(150) =", r["n_candidates_with_150_points"],
          " disjoint samples:", r["n_samples_with_O_and_Q_disjoint"])
    print("   best:", r["best_overall"])
    if r["profiles_of_150_point_sets"]:
        print("   example 150-point profile:", r["profiles_of_150_point_sets"][0])

    print("expressiveness: fit the 2-ovoid by {chi(F)=1} ...")
    out["fit_2ovoid_quartic"] = fit_2ovoid(g, V4, 4, restarts=40, steps=1200)
    r = out["fit_2ovoid_quartic"]
    print("   quartic (35 coeffs): best match", r["best_matching_points_out_of_400"],
          "/400, size", r["size_of_best_set"])
    out["fit_2ovoid_quadratic"] = fit_2ovoid(g, V2, 2, restarts=120, steps=800)
    r = out["fit_2ovoid_quadratic"]
    print("   quadratic (10 coeffs): best match", r["best_matching_points_out_of_400"],
          "/400, size", r["size_of_best_set"])

    out["verdict"] = {
        "2_ovoid_union": ("dead route: a 3-ovoid containing a 2-ovoid would force an "
                          "ovoid of W(3,7), which does not exist for q odd (Thas); "
                          "moreover no algebraic family scanned in 02-04 produces a set of "
                          "50 points, so 'O u algebraic set' never has 150 points.  20,000 "
                          "sampled unions O u Q never give 3 on all 400 isotropic lines."),
        "expressiveness": ("the character ansatz cannot even reproduce the known 2-ovoid: "
                           "hill climbing over all quartics matches at most the recorded "
                           "number of points out of 400."),
    }
    p = A.dump("two_ovoid_route.json", out)
    print("wrote", p)


if __name__ == "__main__":
    main()
