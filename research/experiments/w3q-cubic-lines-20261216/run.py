"""Round 124: the 27 lines of a cubic surface as the board GQ(2,4).

Run: python run.py   ->   output/model.json
"""

import hashlib
import itertools
import json
import os
import random
import sys
import time

import caps
import cubic
import fermat
import pg2
import srg40

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

FIELDS = [
    ("GF(4)", 2, 2, (1, 1, 1)),
    ("GF(7)", 7, 1, None),
    ("GF(8)", 2, 3, (1, 1, 0, 1)),
    ("GF(9)", 3, 2, (1, 0, 1)),
    ("GF(11)", 11, 1, None),
]

gates = []


def gate(name, ok, detail=""):
    gates.append({"name": name, "ok": bool(ok), "detail": detail})
    return ok


def main():
    del gates[:]
    t0 = time.time()
    model = {"boards": {}, "classical": {}, "tangency": {}, "positivity": {},
             "separation": {}, "gates": gates}

    # -- plane geometry calibration --------------------------------------
    F4 = pg2.GF(2, 2, mod=(1, 1, 1))
    gate("gf4-tables", all(F4.mul(a, F4.inv(a)) == 1 for a in range(1, 4)))
    pts4, lines4, inc4 = pg2.pg2(F4)
    gate("pg24-shape", len(pts4) == 21 and len(lines4) == 21
         and all(len(m) == 5 for m in inc4.values()),
         "points=%d lines=%d" % (len(pts4), len(lines4)))

    # -- conics have q+1 points in every field ---------------------------
    conic_sizes = {}
    for tag, p, m, mod in FIELDS:
        F = pg2.GF(p, m, mod=mod)
        pts, _, inc = pg2.pg2(F)
        rng = random.Random(7)
        S = cubic.random_general_position(F, rng)
        others = [S[j] for j in range(5)]
        zeros, _ = pg2.conic_through(F, pts, others)
        conic_sizes[tag] = (len(zeros), F.q + 1)
        gate("conic-size-%s" % tag, len(zeros) == F.q + 1,
             "%d vs q+1=%d" % (len(zeros), F.q + 1))
    model["conic_sizes"] = conic_sizes

    # -- the six-point blow-up in every field ----------------------------
    graphs = {}
    for tag, p, m, mod in FIELDS:
        F = pg2.GF(p, m, mod=mod)
        names, meet, aux = cubic.build(F)
        A = cubic.adjacency_from_meet(meet)
        params, why = cubic.srgb_params(A)
        graphs[tag] = A
        dis, tot, cases = cubic.tangency_census(aux, names, meet)
        degrees = sorted({sum(1 for x in r if x) for r in A})
        model["boards"][tag] = {
            "six": list(aux["six"]),
            "params": list(params) if params else None,
            "degrees": degrees,
            "tangency_disagreements": dis,
            "plane_pairs": tot,
            "tangency_pairs": [list(c[:2]) for c in cases],
        }
        gate("blowup-%s-is-srg27-10-1-5" % tag, params == (27, 10, 1, 5),
             str(params) + " " + str(why or ""))
        gate("blowup-%s-nonzero-incidence" % tag,
             set(meet[a][b] for a in range(27) for b in range(a + 1, 27)) <= {0, 1})

    # all five realisations are the same graph
    base = graphs["GF(4)"]
    for tag in graphs:
        if tag == "GF(4)":
            continue
        iso = cubic.find_isomorphism(base, graphs[tag])
        gate("same-graph-%s" % tag, iso is not None)
        # the isomorphism must exist; the graph is independent of the field

    # -- identification with GQ(2,4) -------------------------------------
    iso_pts, H = cubic.h34_graph(F4)
    gate("h34-points", len(iso_pts) == 45, "%d" % len(iso_pts))
    h34params, _ = cubic.srgb_params(H)
    gate("h34-srg", h34params == (45, 12, 3, 3), str(h34params))
    lines27, B = cubic.dual_graph(H, 5)
    gate("dual-has-27-points", len(lines27) == 27, "%d" % len(lines27))
    dualparams, _ = cubic.srgb_params(B)
    gate("dual-srg", dualparams == (27, 10, 1, 5), str(dualparams))
    bridge = cubic.find_isomorphism(base, B)
    gate("blowup-isomorphic-to-GQ24", bridge is not None)

    # -- classical counts -------------------------------------------------
    adj = [{b for b in range(27) if base[a][b]} for a in range(27)]
    tri = [t for t in itertools.combinations(range(27), 3)
           if all(b in adj[a] for a, b in itertools.combinations(t, 2))]
    quad = [q for q in itertools.combinations(range(27), 4)
            if all(b in adj[a] for a, b in itertools.combinations(q, 2))]
    spectrum, indep_sets = caps.cap_counts(base)
    n_six, n_double = caps.num_sixers_and_double_sixes(base)
    model["classical"] = {
        "lines": 27,
        "tritangent_planes": len(tri),
        "four_cliques": len(quad),
        "cap_spectrum": spectrum,
        "sixers": n_six,
        "double_sixes": n_double,
    }
    gate("tritangent-planes-45", len(tri) == 45, "%d" % len(tri))
    gate("no-four-mutually-meeting", len(quad) == 0)
    gate("cap-spectrum", spectrum == [1, 27, 216, 720, 1080, 648, 72], str(spectrum))
    gate("c2-is-sqrt-pairs", spectrum[2] == 27 * 16 // 2, "%d" % spectrum[2])
    gate("sixers-72", n_six == 72, "%d" % n_six)

    # the (5,...,5) relation is a perfect matching, giving 36 double sixes
    six = []
    for S in itertools.combinations(range(27), 6):
        if all(b not in adj[a] for a, b in itertools.combinations(S, 2)):
            six.append(frozenset(S))
    partners = {}
    for a, S in enumerate(six):
        ps = []
        for b, T in enumerate(six):
            if a == b or S & T:
                continue
            if all(len(adj[v] & T) == 5 for v in S) and all(len(adj[v] & S) == 5 for v in T):
                ps.append(b)
        partners[a] = ps
    gate("sixer-partner-unique", all(len(v) == 1 for v in partners.values()),
         "%d sixers" % len(six))
    matching_edges = sum(len(v) for v in partners.values()) // 2
    gate("double-sixes-36", matching_edges == 36, "%d" % matching_edges)
    model["section_edges"] = {str(k): v for k, v in list(partners.items())[:5]}

    # chi = 1 - Z(-1) reproduces the published 27
    z_at_minus_one = caps.euler_from_poly(spectrum)
    chi = 1 - z_at_minus_one
    model["euler"] = {"z_at_minus_one": z_at_minus_one, "chi": chi}
    gate("euler-27", chi == 27, "chi=%d" % chi)

    # -- positivity -------------------------------------------------------
    ok_lc, ratios = caps.log_concavity(spectrum)
    nreal = caps.num_real_roots(spectrum)
    roots = _poly_roots(spectrum)
    fact = caps.factor_over_q(spectrum)
    model["positivity"] = {
        "degree": len(spectrum) - 1,
        "log_concave": ok_lc,
        "min_ratio": str(min(ratios)),
        "real_roots": nreal,
        "range": [min(roots), max(roots)] if roots else None,
        "irreducible_over_Q_via_sympy": _sympy_irreducible(spectrum),
        "has_rational_root": any(isinstance(f[0], list) and len(f[0]) == 2 for f in fact),
    }
    gate("six-real-roots", nreal == 6, "%d" % nreal)
    gate("all-roots-negative", roots and max(roots) < 0)
    gate("log-concave", ok_lc)

    # -- tangency census varies with the field ----------------------------
    counts = {tag: model["boards"][tag]["tangency_disagreements"] for tag in model["boards"]}
    model["tangency"] = counts
    gate("tangency-q4-is-30", counts["GF(4)"] == 30, str(counts))
    gate("tangency-not-constant-across-fields",
         len(set(counts.values())) > 1, str(sorted(set(counts.values()))))
    # every disagreement is an L-C pair, never L-L: the plane rule is exact on
    # line-line intersections in every field
    for tag, p, m, mod in FIELDS:
        F = pg2.GF(p, m, mod=mod)
        names, meet, aux = cubic.build(F)
        bad = [c for c in cubic.tangency_census(aux, names, meet)[2]
               if c[0][0] == "L" and c[1][0] == "L"]
        gate("no-line-line-disagreement-%s" % tag, not bad, str(bad[:3]))

    # -- the same board from an explicit cubic equation -------------------
    ferm = {}
    for tag, p, m, mod in (("GF(4)", 2, 2, (1, 1, 1)), ("GF(7)", 7, 1, None),
                           ("GF(5)", 5, 1, None)):
        F = pg2.GF(p, m, mod=mod)
        p3, l3 = fermat.pg3_lines(F)
        mons = fermat.monomials()
        coe = fermat.fermat_coeffs(mons)
        on = fermat.lines_on(F, coe, mons, l3)
        Af = fermat.graph_from_lines(on) if on else []
        adjf = [{b for b in range(len(on)) if Af[a][b]} for a in range(len(on))] if on else []
        tri_f = sum(1 for t in itertools.combinations(range(len(on)), 3)
                    if all(b in adjf[a] for a, b in itertools.combinations(t, 2))) if on else 0
        params_f = cubic.srgb_params(Af)[0] if on else None
        ferm[tag] = {"points": len(p3), "lines": len(l3), "on_surface": len(on),
                     "tritangent": tri_f, "params": list(params_f) if params_f else None}
        if on and tag in ("GF(4)", "GF(7)"):
            gate("fermat-%s-27-lines" % tag, len(on) == 27, "%d" % len(on))
            gate("fermat-%s-srg" % tag, params_f == (27, 10, 1, 5), str(params_f))
            gate("fermat-%s-tritangent-45" % tag, tri_f == 45, "%d" % tri_f)
    model["fermat"] = ferm
    # the recorded search failure in w37-k53-20261202 found only 12 lines; one
    # explicit form has all 27, so the negative was a budget artefact
    gate("refutes-recorded-best-12", ferm["GF(4)"]["on_surface"] == 27,
         "w37-k53-20261202/independent_other_gq/out_GQ24.json says best 12")
    gate("fermat-GF(5)-needs-cube-roots", ferm["GF(5)"]["on_surface"] == 3,
         "%d lines over F_5" % ferm["GF(5)"]["on_surface"])
    Iso = cubic.find_isomorphism(A, fermat.graph_from_lines(
        fermat.lines_on(pg2.GF(2, 2, mod=(1, 1, 1)), fermat.fermat_coeffs(fermat.monomials()),
                        fermat.monomials(),
                        fermat.pg3_lines(pg2.GF(2, 2, mod=(1, 1, 1)))[1])))
    gate("fermat-model-isomorphic-to-blowup", Iso is not None)

    # -- maximal caps: agreement with the corpus ------------------------
    five_caps = [S for S in indep_sets if len(S) == 5]
    maximal_five = 0
    for S in five_caps:
        ext = True
        for v in range(27):
            if v in S or any(v in adj[u] for u in S):
                continue
            ext = False
            break
        if ext:
            maximal_five += 1
    model["maximal_five_caps"] = maximal_five
    gate("maximal-five-caps-216", maximal_five == 216, "%d" % maximal_five)
    gate("fives-minus-maximal-equals-6x-sixers",
         len(five_caps) - maximal_five == 6 * n_six,
         "%d - %d" % (len(five_caps), maximal_five))

    # -- small-field obstruction -----------------------------------------
    F5 = pg2.GF(5)
    p5, _, inc5 = pg2.pg2(F5)
    coll5 = set()
    for _, mem in inc5.items():
        for t in itertools.combinations(mem, 3):
            coll5.add(tuple(sorted(t)))
    n_arc, n_conic = 0, 0
    for S in itertools.combinations(range(len(p5)), 6):
        if any(tuple(sorted(t)) in coll5 for t in itertools.combinations(S, 3)):
            continue
        n_arc += 1
        if cubic.on_a_conic(F5, p5, S):
            n_conic += 1
    model["no_general_position_over_F5"] = {"six_arcs": n_arc, "on_a_conic": n_conic}
    gate("F5-every-six-arc-is-a-conic", n_arc == n_conic and n_arc > 0,
         "%d/%d" % (n_conic, n_arc))

    # -- separation of the cospectral pair -------------------------------
    F3 = pg2.GF(3)
    wpts, WA = srg40.w33(F3)
    qpts, QA = srg40.q43(F3)
    wparams, _ = cubic.srgb_params(WA)
    qparams, _ = cubic.srgb_params(QA)
    gate("w33-srg", wparams == (40, 12, 2, 4) and len(wpts) == 40, str(wparams))
    gate("q43-srg", qparams == (40, 12, 2, 4) and len(qpts) == 40, str(qparams))
    cw, _ = caps.cap_counts(WA)
    cq, _ = caps.cap_counts(QA)
    sep, sep_vals = None, None
    for k in range(1, min(len(cw), len(cq), 8)):
        if cw[k] != cq[k]:
            sep, sep_vals = k, [cw[k], cq[k]]
            break
    model["separation"] = {
        "W(3,3)": cw[1:8],
        "Q(4,3)": cq[1:8],
        "index": sep,
        "values": sep_vals,
    }
    gate("separation-at-6", sep == 6, "index=%s values=%s" % (sep, sep_vals))
    gate("agree-through-5", cw[1:6] == cq[1:6], str(cw[1:6]))

    elapsed = round(time.time() - t0, 2)
    model["gates_failed"] = sum(1 for g in gates if not g["ok"])
    model["gate_count"] = len(gates)
    # The digest covers exactly what goes into model.json, and the wall clock
    # stays out of that file: a runtime field inside the artifact makes
    # `git diff --exit-code` useless as a reproducibility gate.
    blob = json.dumps(model, sort_keys=True, ensure_ascii=False)
    model["digest"] = hashlib.sha256(blob.encode("utf-8")).hexdigest()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=2, sort_keys=True, ensure_ascii=False)
        fh.write("\n")
    with open(os.path.join(OUT, "timing.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"elapsed_seconds": elapsed, "digest": model["digest"]},
                  fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("gates %d failed %d digest %s (%.2fs)"
          % (len(gates), model["gates_failed"], model["digest"][:16], elapsed))
    for g in gates:
        if not g["ok"]:
            print("  FAILED", g["name"], g["detail"])
    return 0 if model["gates_failed"] == 0 else 1


def _poly_roots(coeffs):
    try:
        import numpy as np
    except Exception:
        return []
    p = np.array([float(c) for c in reversed(coeffs)])
    r = np.roots(p)
    if max(abs(x.imag) for x in r) > 1e-8:
        return []
    return sorted(float(x.real) for x in r)


def _sympy_irreducible(coeffs):
    try:
        import sympy as sp
    except Exception:
        return None
    x = sp.symbols("x")
    p = sum(int(c) * x ** k for k, c in enumerate(coeffs))
    return len(sp.factor_list(p)[1]) == 1


if __name__ == "__main__":
    sys.exit(main())
