"""Deterministic driver: saturation spectrum of W(5,2) and the rank-3 checks.

Produces output/w52_saturation.json.  Nothing but sorted structures and exact
integers goes in, so two runs must agree byte for byte.

The claim under test is that the smallest saturated partial ovoid of a polar
space does not depend on the rank: the counting floor is q+1 in every rank and
a non-degenerate 2-space attains it.  W(5,2) is the first board where the
rank-2 recipe ("a non-degenerate (n-1)-space") is *not* available, because
every 3-space of a symplectic space is degenerate; the census has to decide
what replaces it.
"""

import itertools
import json
import os

import geom5 as g
import sat


def q_binom(n, k, q):
    num = den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (k - i) - 1
    return num // den


def enumerate_subspaces(pts, d, q):
    """All d-dimensional subspaces of PG(2n-1,q) with their degeneracy."""
    seen = {}
    for comb in itertools.combinations(range(len(pts)), d):
        bas = [pts[i] for i in comb]
        if g.rank(bas, q) != d:
            continue
        sp = g.span_points(bas, q)
        if len(sp) != g.subspace_size(d, q):
            continue
        seen.setdefault(sp, g.is_degenerate(bas, q))
    return seen


def model_report(n, q):
    pts = g.points(n, q)
    lines = g.isotropic_subspaces(n, q, 2, pts)
    planes = g.isotropic_subspaces(n, q, 3, pts) if n >= 3 else []
    adj = g.adjacency_form(n, q, pts)
    adj_inc = g.adjacency_incidence(n, q, pts, lines)
    par = g.srg_parameters(adj, len(pts))
    rep = {
        "n": n,
        "q": q,
        "points": len(pts),
        "lines": len(lines),
        "line_size": sorted({len(l) for l in lines}),
        "isotropic_planes": len(planes),
        "two_models_agree": adj == adj_inc,
        "srg_parameters": list(par) if par else None,
        "line_through_point": None,
        "planes_through_point": None,
        "lines_in_plane": None,
        "planes_on_line": None,
    }
    idx = {v: i for i, v in enumerate(pts)}
    per_line = [0] * len(pts)
    for l in lines:
        for v in l:
            per_line[idx[v]] += 1
    rep["line_through_point"] = sorted(set(per_line))
    if planes:
        per_plane = [0] * len(pts)
        for p in planes:
            for v in p:
                per_plane[idx[v]] += 1
        rep["planes_through_point"] = sorted(set(per_plane))
        rep["lines_in_plane"] = sorted({sum(1 for l in lines if l <= p)
                                        for p in planes})
        rep["planes_on_line"] = sorted({sum(1 for p in planes if l <= p)
                                        for l in lines})
    if par:
        k, lam, mu = par
        rep["spectrum"] = {str(v): m for v, m in
                           sorted(g.srg_spectrum(k, lam, mu, len(pts)).items())}
        # Hoffman bound floor(v * -s / (k - s))
        worst = min(g.srg_spectrum(k, lam, mu, len(pts)))
        rep["hoffman_bound"] = (len(pts) * (-worst)) // (k - worst)
    return rep


def floor_report():
    """The counting floor is q+1 for every rank n>=2: v/(k+1) is in (q, q+1)."""
    rows = []
    for q in (2, 3, 4, 5, 7, 8, 9):
        for n in (2, 3, 4, 5):
            v = (q ** (2 * n) - 1) // (q - 1)
            k = q * (q ** (2 * n - 2) - 1) // (q - 1)
            floor = -(-v // (k + 1))
            rows.append({"q": q, "n": n, "v": v, "k": k, "floor": floor,
                         "q_plus_1": q + 1, "equal": floor == q + 1})
    return rows


def main():
    n, q = 3, 2
    pts = g.points(n, q)
    m = len(pts)
    adj = g.adjacency_form(n, q, pts)
    idx = {v: i for i, v in enumerate(pts)}
    out = {"model": model_report(n, q), "floor": floor_report()}

    # --- group-theoretic counts, independent of any search -----------------
    counts = {
        "points": (q ** (2 * n) - 1) // (q - 1),
        "two_spaces": q_binom(2 * n, 2, q),
        "four_spaces": q_binom(2 * n, 4, q),
        "isotropic_lines": None,
        "nondeg_two_spaces": None,
    }
    through = (q ** (2 * n - 2) - 1) // (q - 1)
    counts["isotropic_lines"] = counts["points"] * through // (q + 1)
    counts["nondeg_two_spaces"] = counts["two_spaces"] - counts["isotropic_lines"]
    four = enumerate_subspaces(pts, 4, q)
    counts["four_spaces_enumerated"] = len(four)
    counts["nondeg_four_spaces"] = sum(1 for d in four.values() if not d)
    out["counts"] = counts

    # --- saturation spectrum ----------------------------------------------
    spec = {}
    details = {}
    for k in range(2, 8):
        r = sat.enumerate_maximal_caps(adj, m, k, fix0=True,
                                      node_cap=8_000_000, keep=20_000)
        dec = sat.find_independent_dominating(adj, m, k, node_cap=8_000_000,
                                             fix0=True)
        entry = {"count_all": r["count_all"], "count_fixed": r["count_fixed"],
                "nodes": r["nodes"], "exhausted": r["exhausted"],
                "decision": dec["status"], "decision_nodes": dec["nodes"]}
        if r["exhausted"] and r["count_all"]:
            spec[str(k)] = r["count_all"]
            sig = {}
            ovoid = 0
            fp = {}
            for cap in r["samples"]:
                vecs = [pts[i] for i in cap]
                s = (len(g.basis_of(vecs, q)), g.is_degenerate(vecs, q))
                sig[repr(s)] = sig.get(repr(s), 0) + 1
                if s == (4, False):
                    U = g.span_points(g.basis_of(vecs, q), q)
                    hits = {i: sum(1 for j in cap if (adj[i] >> j) & 1)
                            for i in (idx[v] for v in U)}
                    inside = [h for i, h in hits.items() if i in cap]
                    outside = [h for i, h in hits.items() if i not in cap]
                    if set(inside) == {0} and set(outside) == {q + 1}:
                        ovoid += 1
                r_vec = [sum(1 for j in cap if (adj[i] >> j) & 1)
                         for i in range(m) if i not in cap]
                key = (min(r_vec), max(r_vec),
                       tuple(sorted(set(r_vec))), sum(r_vec))
                fp[repr(key)] = fp.get(repr(key), 0) + 1
            entry["span_signatures"] = dict(sorted(sig.items()))
            entry["ovoid_of_span"] = ovoid
            entry["fingerprints"] = dict(sorted(fp.items()))
        details[str(k)] = entry
    out = {"spectrum": spec}
    out["stratum_details"] = details
    out["maximal_caps_total"] = sum(spec.values())

    # --- second board: W(5,3), where only the bottom stratum is affordable --
    boards = []
    for qq, budget in ((3, 8_000_000),):
        pts3 = g.points(3, qq)
        m3 = len(pts3)
        adj3 = g.adjacency_form(3, qq, pts3)
        lines3 = g.isotropic_subspaces(3, qq, 2, pts3)
        par3 = g.srg_parameters(adj3, m3)
        through3 = (qq ** 4 - 1) // (qq - 1)
        predicted = q_binom(6, 2, qq) - (m3 * through3 // (qq + 1))
        r = sat.enumerate_maximal_caps(adj3, m3, qq + 1, fix0=True,
                                      node_cap=budget, keep=2_000)
        sig = {}
        for cap in r["samples"]:
            vecs = [pts3[i] for i in cap]
            s = repr((len(g.basis_of(vecs, qq)), g.is_degenerate(vecs, qq)))
            sig[s] = sig.get(s, 0) + 1
        dec = sat.find_independent_dominating(adj3, m3, qq, node_cap=budget,
                                             fix0=True)
        boards.append({
            "n": 3,
            "q": qq,
            "points": m3,
            "isotropic_lines": len(lines3),
            "two_models_agree": adj3 == g.adjacency_incidence(3, qq, pts3,
                                                             lines3),
            "srg_parameters": list(par3) if par3 else None,
            "min_size": qq + 1,
            "min_count": r["count_all"],
            "min_exhausted": r["exhausted"],
            "min_nodes": r["nodes"],
            "predicted_nondegenerate_two_spaces": predicted,
            "min_count_matches_prediction": r["count_all"] == predicted,
            "min_span_signatures": dict(sorted(sig.items())),
            "no_smaller_maximal_cap": dec["status"] == "none",
        })
    out["boards"] = boards
    return out


if __name__ == "__main__":
    res = main()
    os.makedirs("output", exist_ok=True)
    text = json.dumps(res, indent=2, sort_keys=True) + "\n"
    with open(os.path.join("output", "w52_saturation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(text[:400])
    print("...")
    print("spectrum:", res["spectrum"], "total:", res["maximal_caps_total"])
