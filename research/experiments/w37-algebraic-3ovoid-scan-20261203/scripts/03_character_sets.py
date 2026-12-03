"""Script 03 -- character sets  S = {p : chi(g(p)) = 1}  for the quadratic character chi of F_7.

Families
--------
(A) g quadratic (even degree: chi(g(p)) IS a function of the 1-dim subspace p).
    Full family: (7^10-1)/6 = 47,079,208 projective quadratic forms.
    The *set* {chi(Q)=1} depends on Q only up to (GL_4(F_7)-equivalence) o (scaling by
    a constant, whose chi-class matters), because the cardinality |S| is a GL-invariant.
    Every quadratic form over F_7 is diagonalisable, so representatives of all classes are
    the 3^4 = 81 diagonal forms  sum d_i x_i^2  with d_i in {0} u {1,3} (one representative
    of each square class, 0 = absent).  These 81 forms are enumerated below, and 20,000
    random quadratic forms are checked to fall into the same 9 classes.
    => the cardinality obstruction for (A) is EXHAUSTIVE (81 cases, complete by the
       diagonalisability of quadratic forms in odd characteristic).

(B) g cubic (degree 3).  chi(g(lambda x)) = chi(lambda) chi(g(x)), so {chi(g)=1} is NOT a
    projective notion: it depends on the representative chosen for each point.  With the
    canonical representative (first nonzero coordinate = 1) -- the convention requested --
    the family is (7^20-1)/6 = 1.33e16 projective cubics: SAMPLED, 50,000 draws.
"""

from collections import Counter

import numpy as np

import w37alg as A

RNG = np.random.default_rng(20261203)

# the 9 classes of the *sets* {chi(Q)=1} for quadratic Q, keyed by (|S|, |zeros|)
CLASSES = {
    (0, 400): "rank 0 (Q = 0), S empty",
    (343, 57): "rank 1, square coefficient  Q = s*l^2, s a square",
    (0, 57): "rank 1, nonsquare coefficient  Q = n*l^2",
    (196, 8): "rank 2 anisotropic (norm form of F_49)",
    (147, 106): "rank 2 split  Q = l1*l2",
    (147, 57): "rank 3 cone over a conic, one chi-class",
    (196, 57): "rank 3 cone over a conic, other chi-class",
    (168, 64): "rank 4 hyperbolic",
    (175, 50): "rank 4 elliptic",
}


def diagonal_census(g):
    V2 = A.vandermonde(g, 2)[1]
    mono = A.monomials(2)
    diag = [k for k, ex in enumerate(mono) if sum(ex) == 2 and max(ex) == 2]
    assert len(diag) == 4
    hist = Counter()
    repr_ = {}
    for d in np.ndindex(3, 3, 3, 3):
        vals = [0, 1, 3]
        c = np.zeros(len(mono), dtype=np.int64)
        for k, e in enumerate(d):
            c[diag[k]] = vals[e]
        v = A.eval_form(V2, c)
        mask = (A.CHI[v] == 1)
        sz, z = int(mask.sum()), int((v == 0).sum())
        hist[(sz, z)] += 1
        if (sz, z) not in repr_:
            repr_[(sz, z)] = {"diag": [vals[e] for e in d],
                              "profile": A.summarize(A.counts_np(g, mask))}
    per_class = {}
    for (sz, z), n in sorted(hist.items()):
        per_class[f"size={sz},zeros={z}"] = {
            "n_diagonal_forms": n,
            "class": CLASSES.get((sz, z), "UNCLASSIFIED"),
            "representative_diag": repr_[(sz, z)]["diag"],
            "profile": repr_[(sz, z)]["profile"],
        }
    return {
        "n_diagonal_forms": sum(hist.values()),
        "distinct_sizes": sorted({k[0] for k in hist}),
        "any_150": 150 in {k[0] for k in hist},
        "per_class": per_class,
    }


def random_quadratic_check(g, samples=20000, batch=2000):
    V2 = A.vandermonde(g, 2)[1]
    hist = Counter()
    n150 = 0
    maxabs = 0
    unknown = 0
    prof_by_class = {}
    for _ in range(samples // batch):
        vals = A.eval_form(V2, A.rand_coeffs(RNG, V2.shape[1], batch))
        mask = (A.CHI[vals] == 1)
        sz = mask.sum(axis=0)
        zs = (vals == 0).sum(axis=0)
        cc = A.counts_np(g, mask)
        maxabs = max(maxabs, int(cc.max()))
        for i in range(batch):
            key = (int(sz[i]), int(zs[i]))
            hist[key] += 1
            n150 += (key[0] == 150)
            if key not in CLASSES:
                unknown += 1
            d = prof_by_class.setdefault(key, [10 ** 9, -1, 0, 10 ** 9])
            c = cc[:, i]
            bad = int((c != 3).sum())
            d[0] = min(d[0], bad)
            d[1] = max(d[1], bad)
            d[2] = max(d[2], int(c.max()))
            d[3] = min(d[3], int(c.min()))
    return {
        "n_random_forms": samples,
        "class_histogram": {f"size={k[0]},zeros={k[1]}": v for k, v in sorted(hist.items())},
        "n_unclassified": unknown,
        "n_candidates_with_150_points": int(n150),
        "max_abs_intersection_over_all_lines": maxabs,
        "per_class_bad_lines_min_max_and_intersection_range": {
            f"size={k[0]},zeros={k[1]}": {"n": hist[k], "bad_lines": [v[0], v[1]],
                                          "abs_intersection": [v[3], v[2]]}
            for k, v in sorted(prof_by_class.items())
        },
    }


def cubic_chi_scan(g, samples=50000, batch=2500):
    V3 = A.vandermonde(g, 3)[1]
    sizes = Counter()
    linehist = Counter()
    n150 = 0
    profs = []
    best = None
    for _ in range(samples // batch):
        vals = A.eval_form(V3, A.rand_coeffs(RNG, V3.shape[1], batch))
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
        "profiles_of_150_point_sets": profs,
        "best_candidate": best[1],
        "best_candidate_has_150_points": best[0][0] == 0,
    }


def main():
    A.banner("03  character sets {p : chi(g(p)) = 1}, g quadratic / cubic")
    g = A.geom()
    out = {"positive_control": A.positive_control(g)}

    print("(A) quadratic g: 3^4 = 81 diagonal forms (all classes) ...")
    dq = diagonal_census(g)
    out["quadratic_chi_diagonal_exhaustive"] = dq
    print("   distinct cardinalities:", dq["distinct_sizes"], " any 150:", dq["any_150"])
    for k, v in dq["per_class"].items():
        p = v["profile"]
        print(f"   {k:16s} n={v['n_diagonal_forms']:3d} bad_lines={p['bad_lines']:3d} "
              f"|SnL| in [{p['min']},{p['max']}]  {v['class']}")

    out["quadratic_chi_random_check"] = random_quadratic_check(g)
    r = out["quadratic_chi_random_check"]
    print("   20k random quadratic forms -> classes:", r["class_histogram"],
          " unclassified:", r["n_unclassified"])

    print("(B) cubic g (canonical marking): sampling 50,000 cubic forms ...")
    out["cubic_chi_sampled"] = cubic_chi_scan(g)
    c = out["cubic_chi_sampled"]
    print("   sizes", c["size_min"], "..", c["size_max"], " n(150) =",
          c["n_candidates_with_150_points"], " (family size 1.33e16)")
    print("   line-count histogram:", c["line_count_histogram_all_samples"])
    print("   best candidate:", c["best_candidate"])

    out["verdict"] = {
        "quadratic": ("EXCLUDED. |S| is a GL_4(F_7)-invariant; the 81 diagonal classes "
                      "give |S| in {0,147,168,175,196,343}. 150 never occurs, so no "
                      "quadratic form yields a 150-point chi-set, hence none yields a "
                      "3-ovoid."),
        "cubic": ("NOT excluded, SAMPLED (marking-dependent family) 50,000 of 1.33e16 "
                  "projective cubics. |S| ranges over 128..210; 282/50000 samples have "
                  "|S| = 150, the best of them has 243 of the 400 isotropic lines wrong."),
    }
    p = A.dump("character_sets.json", out)
    print("wrote", p)


if __name__ == "__main__":
    main()
