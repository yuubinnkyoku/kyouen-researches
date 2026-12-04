"""Calibration on REAL m-ovoids: exact verification of every identity that is
later applied to a hypothetical 3-ovoid of W(3,7).

Witnesses (read-only, stored elsewhere in the repository):
  * (q,m) = (7,2): 100-point 2-ovoid of W(3,7)
        research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json
        key "ovoid_m2"
  * (q,m) = (5,3): 78-point 3-ovoid of W(3,5)   <-- a real 3-ovoid with m = 3
        research/experiments/w35-movoid-class-20261201/independent_intersect/result.json
        key "S3_source" -> "S3_points"

Everything is exact integer arithmetic.  Only this directory is written.

The (5,3) witness is the important calibration: it is an honest 3-ovoid, so all
three-ovoid identities used for (7,3) can be checked verbatim at q = 5.
"""

import itertools
import json
import os

import census4
import geom

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(HERE, "output")

WITNESSES = [
    dict(q=7, m=2,
         path="research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json",
         key=("ovoid_m2",), note="stored 2-ovoid of W(3,7)"),
    dict(q=5, m=3,
         path="research/experiments/w35-movoid-class-20261201/independent_intersect/result.json",
         key=("S3_source", "S3_points"), note="stored 3-ovoid of W(3,5)"),
]


def analyse(q, m, S):
    W = geom.W(q)
    S = frozenset(S)
    N = len(S)
    r = (q + 1) * (m - 1)
    res = {"q": q, "m": m, "N": N, "r": r}

    hist = {}
    for L in W.iso:
        k = len(S & L)
        hist[k] = hist.get(k, 0) + 1
    res["iso_line_histogram"] = {str(k): v for k, v in sorted(hist.items())}
    assert list(hist) == [m], "not an m-ovoid"

    # --- local structure of G = W[S] ---
    Slist = sorted(S)
    nb = {v: {u for u in S if u != v and W.adj(v, u)} for v in Slist}
    degs = {len(nb[v]) for v in Slist}
    assert degs == {r}, degs
    lam = set()
    tris = set()
    for u, v in itertools.combinations(Slist, 2):
        if v in nb[u]:
            common = nb[u] & nb[v]
            lam.add(len(common))
            for x in common:
                tris.add(tuple(sorted((u, v, x))))
    res["degrees"] = sorted(degs)
    res["lambda"] = sorted(lam)
    res["n_triangles"] = len(tris)
    assert lam == {m - 2}, lam

    # neighbourhood decomposition: N(x) = (q+1) K_{m-1}
    decomp = set()
    for v in Slist:
        g = sorted(nb[v])
        # components
        seen, comps = set(), []
        for a in g:
            if a in seen:
                continue
            stack, comp = [a], set()
            while stack:
                y = stack.pop()
                if y in comp:
                    continue
                comp.add(y)
                stack.extend(nb[y] & nb[v] - comp)
            seen |= comp
            comps.append(len(comp))
        decomp.add(tuple(sorted(comps)))
    res["neighbourhood_decomposition"] = [list(t) for t in sorted(decomp)]
    assert decomp == {(m - 1,) * (q + 1)}, decomp

    # --- non-isotropic line distribution ---
    nm = W.n_of(S)
    dist = {k: 0 for k in range(2 * m + 1)}
    for L, k in nm.items():
        dist[k] += 1
    res["n_distribution"] = {str(k): v for k, v in dist.items()}
    assert all(nm[L] + nm[W.polar_index[L]] == 2 * m for L in W.noniso)
    res["polar_pair_sum_2m"] = True

    M = {}
    M["n_lines"] = len(W.noniso)
    M["sum_n"] = sum(nm.values())
    M["sum_n2"] = sum(k * k for k in nm.values())
    M["sum_n3"] = sum(k ** 3 for k in nm.values())
    M["sum_n4"] = sum(k ** 4 for k in nm.values())
    M["sum_C2"] = sum(k * (k - 1) // 2 for k in nm.values())
    M["sum_C3"] = sum(k * (k - 1) * (k - 2) // 6 for k in nm.values())
    M["sum_C4"] = sum(k * (k - 1) * (k - 2) * (k - 3) // 24 for k in nm.values())
    M["sum_C5"] = sum(k * (k - 1) * (k - 2) * (k - 3) * (k - 4) // 120 for k in nm.values())
    M["sum_C2_x_dual"] = sum(k * (k - 1) // 2 * (2 * m - k) for k in nm.values())
    M["sum_C2_x_C2_dual"] = sum(k * (k - 1) // 2 * (2 * m - k) * (2 * m - k - 1) // 2
                               for k in nm.values())
    res["moments"] = M

    E = N * r // 2
    NE = N * (N - 1 - r) // 2
    L = len(W.noniso)
    tri = len(tris)
    pred = {
        "edges": E,
        "non_edges": NE,
        "n_lines": L,
        "sum_n": N * q * q,
        "sum_C2": NE,
        "sum_mu": N * (r * (r - 1) // 2 - (q + 1) * ((m - 1) * (m - 2) // 2)),
        "quadrangles_diag_double": M["sum_C2_x_C2_dual"],
        "n_induced_C4": M["sum_C2_x_C2_dual"] // 2,
        "K4_4collinear": M["sum_C4"],
        "N5_5collinear": M["sum_C5"],
        "T3_3collinear_noniso": M["sum_C3"],
        "T3_all_lines": M["sum_C3"] + (q + 1) * (q * q + 1),
    }
    res["predictions"] = pred
    res["checks_moments"] = {
        "sum_C2_eq_non_edges": M["sum_C2"] == NE,
        "sum_mu": M["sum_C2_x_dual"] == pred["sum_mu"],
        "sum_n": M["sum_n"] == N * q * q,
    }

    # --- 4-subset census ---
    cnt = census4.census(S, W.adjmask)
    res["types"] = cnt
    res["total_4sets"] = N * (N - 1) * (N - 2) * (N - 3) // 24
    assert sum(cnt.values()) == res["total_4sets"]
    assert cnt["dense"] == 0, "no K4 / diamond possible"
    # independent formulas (m = 3 only)
    if m == 3:
        pred["paw_formula"] = tri * 3 * (1 + (q + 1) * (m - 1) - m)
        pred["K3K1_formula"] = tri * (q + 1 - m) * q * m
        pred["K13_formula"] = N * (q + 1) * q * (q - 1) // 6 * 2 ** 3
        res["checks_types"] = {
            "C4_eq_half_quadrangles": cnt["C4"] == pred["n_induced_C4"],
            "paw": cnt["paw"] == pred["paw_formula"],
            "K3K1": cnt["K3K1"] == pred["K3K1_formula"],
            "K13": cnt["K13"] == pred["K13_formula"],
        }
        # exact statistics totals
        coef = {
            "s1_e": {"E0": 0, "E1": 1, "P3": 2, "2K2": 2, "P4": 3, "K13": 3, "K3K1": 3, "paw": 4, "C4": 4},
            "s2_Ce2": {"E0": 0, "E1": 0, "P3": 1, "2K2": 1, "P4": 3, "K13": 3, "K3K1": 3, "paw": 6, "C4": 6},
            "s4_ind3": {"E0": 4, "E1": 2, "P3": 1, "2K2": 0, "P4": 0, "K13": 1, "K3K1": 0, "paw": 0, "C4": 0},
            "s5_den": {"E0": 0, "E1": 1, "P3": 2, "2K2": 0, "P4": 1, "K13": 3, "K3K1": 3, "paw": 2, "C4": 0},
            "s6_dnp": {"E0": 3, "E1": 2, "P3": 1, "2K2": 2, "P4": 1, "K13": 0, "K3K1": 0, "paw": 0, "C4": 1},
            "s8_disedge": {"E0": 0, "E1": 0, "P3": 0, "2K2": 1, "P4": 1, "K13": 0, "K3K1": 0, "paw": 1, "C4": 2},
        }
        ind3 = (NE * (N - 2 - 2 * r) + pred["sum_mu"]) // 3
        rhs = {
            "s1_e": E * (N - 2) * (N - 3) // 2,
            "s2_Ce2": N * (r * (r - 1) // 2) * (N - 3) + (E * (E - 1) // 2 - N * (r * (r - 1) // 2)),
            "s4_ind3": ind3 * (N - 3),
            "s5_den": E * (NE - 2 * (N - 1 - r)),
            "s6_dnp": NE * (NE - 1) // 2 - N * ((N - 1 - r) * (N - 2 - r) // 2),
            "s8_disedge": E * (E - 1) // 2 - N * (r * (r - 1) // 2),
        }
        got = {k: sum(v * cnt[t] for t, v in c.items()) for k, c in coef.items()}
        res["statistics"] = {"got": got, "predicted": rhs,
                             "all_match": all(got[k] == rhs[k] for k in rhs)}
        assert res["statistics"]["all_match"]
        # identity K4 = (NE - 3L) + N5  (only meaningful for m=3)
        res["K4_eq_NE_minus_3L_plus_N5"] = (pred["K4_4collinear"] ==
                                            (NE - 3 * L) + pred["N5_5collinear"])
    return res


def main():
    out = []
    for spec in WITNESSES:
        with open(os.path.join(ROOT, spec["path"])) as f:
            x = json.load(f)
        for k in spec["key"]:
            x = x[k]
        res = analyse(spec["q"], spec["m"], set(x))
        res["witness"] = spec["path"]
        res["note"] = spec["note"]
        out.append(res)
        print(json.dumps({k: res[k] for k in
                          ("q", "m", "N", "r", "iso_line_histogram", "degrees", "lambda",
                           "n_triangles", "neighbourhood_decomposition", "n_distribution",
                           "moments", "predictions", "checks_moments", "types")}, indent=1))
        if "checks_types" in res:
            print("checks_types:", res["checks_types"])
            print("statistics match:", res["statistics"]["all_match"])
            print("K4 = NE-3L+N5 :", res["K4_eq_NE_minus_3L_plus_N5"])
        print("----------")
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "calibration.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("written", os.path.join(OUT, "calibration.json"))


if __name__ == "__main__":
    main()
