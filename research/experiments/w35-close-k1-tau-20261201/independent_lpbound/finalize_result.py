"""Curate lpbound_raw.json into result.json (adds verdicts, keeps computed numbers)."""
import json

raw = json.load(open("lpbound_raw.json"))

KNOWN_SRC = {
    "q2": {"K1": "5 = q^2+1 (doily ovoid exists; K1470 ceiling ladder, all ceilings attained)",
           "tau": "5 (K1466/K1470; = |P| - K = 15 - 10 is NOT the route: doily tau=5 recorded directly)"},
    "q3": {"K1": "7 (K1463: largest partial ovoid of W(3,3) is q^2-q+1 = 7; no ovoid of size 10)",
           "tau": "11 (K1465: tau(W(3,3)) = 11, 360 minimum blocking sets)"},
    "q4": {"K1": "17 = q^2+1 (even q: ovoid exists; CIS(W(3,4)) = {0..5}, K1472)",
           "tau": "17 = q^2+1 (even q: an ovoid meets every line once, so tau = q^2+1; K1466)"},
    "q5": {"K1": "in [18,25] (task-provided; K1473: no ovoid, t=1 empty in CIS(W(3,5)) = {0,2,3,4,6})",
           "tau": "in {27,28,29} (task-provided); K1465 cites the classical odd-q bound "
                  "tau > q^2+1+(q-1)/3 = 27.33, i.e. tau >= 28"},
}

records = {}
for key, r in raw.items():
    q = r["q"]
    lpA, th, lpC = r["LP_A"], r["theta"], r["LP_C"]
    # an integral optimum of LP_A exists iff an ovoid of size q^2+1 exists, since LP_A = q^2+1
    integral_optimum_exists = r["alpha_MILP"]["proven"] and abs(r["alpha_MILP"]["value"] - lpA["value"]) < 1e-6
    records[key] = {
        "q": q,
        "field": r["field"],
        "board": {"points": r["checks"]["points"], "lines": r["checks"]["lines"],
                  "points_per_line": r["checks"]["points_per_line"][0],
                  "lines_per_point": r["checks"]["lines_per_point"][0],
                  "collinear_pairs": r["checks"]["collinear_pairs"],
                  "pairs_on_two_lines": r["checks"]["pairs_on_two_lines"],
                  "gq_axioms_verified": r["checks"]["ok"]},
        "collinearity_graph_spectrum": r["theta"]["spectrum"],
        "K1_known": r["K1_known"], "K1_range": r["K1_range"], "K1_source": KNOWN_SRC[key]["K1"],
        "tau_known": r["tau_known"], "tau_range": r["tau_range"], "tau_source": KNOWN_SRC[key]["tau"],
        "bound_A_partial_ovoid_LP": {
            "optimum": lpA["value"], "exact_rational": lpA["exact"], "q2_plus_1": lpA["q2_plus_1"],
            "achieved_by_uniform_x_1_over_q1": lpA["uniform_objective"],
            "dual_certificate": lpA["dual_certificate"],
            "integral_optimum_attained_by_this_vertex": lpA["integral"],
            "integral_optimum_exists": bool(integral_optimum_exists),
            "witness": {"size": lpA.get("witness_set_size"), "valid": lpA.get("witness_valid")},
        },
        "bound_B_lovasz_theta": {
            "theta": th["theta"], "closed_form": "q^2+1 = n(-s)/(k-s)",
            "valency_k": th["k"], "restricted_eigenvalues": [th["r"], th["s"]],
            "primal_certificate": {"X": "(1/n)(I + (J-I-A)/(1+r))",
                                   "objective": th["primal_objective"],
                                   "min_eigenvalue": th["primal_min_eig"],
                                   "max_entry_on_edges": th["primal_max_edge_entry"],
                                   "psd": th["primal_psd"], "trace": th["primal_trace"]},
            "dual_certificate": {"A": "J - (n/(k-s)) A_G", "lambda_max": th["dual_lambda_max"],
                                 "matches_theta": th["dual_ok"]},
            "numeric_sdp_projected_subgradient": {"lambda_max_best": th["numeric_sdp"],
                                                  "gap_to_certified": th["numeric_gap"],
                                                  "iterations": th["numeric_iterations"]},
            "equals_ratio_hoffman_bound": True,
        },
        "bound_C_blocking_LP": {
            "optimum": lpC["value"], "exact_rational": lpC["exact"], "q2_plus_1": lpC["q2_plus_1"],
            "achieved_by_uniform_x_1_over_q1": lpC["uniform_objective"],
            "dual_certificate": lpC["dual_certificate"],
            "integral_optimum_attained_by_this_vertex": lpC["integral"],
            "witness": {"size": lpC.get("witness_set_size"), "valid": lpC.get("witness_valid")},
        },
        "exact_reference_MILP": {
            "max_partial_ovoid": r["alpha_MILP"], "min_blocking_set": r["tau_MILP"],
            "note": "HiGHS MILP, 12 s cap per run; q<=4 proven optimal, q=5 feasible only",
        },
        "tight": r["tight"],
        "closes_K1": r["closes_K1"], "closes_tau": r["closes_tau"],
        "seconds": r["seconds"],
    }

table = []
for key in ("q2", "q3", "q4", "q5"):
    x = records[key]
    table.append({
        "q": x["q"],
        "K1_known": x["K1_known"] if x["K1_known"] is not None else "in %s" % x["K1_range"],
        "LP_A": x["bound_A_partial_ovoid_LP"]["optimum"],
        "theta": x["bound_B_lovasz_theta"]["theta"],
        "tau_known": x["tau_known"] if x["tau_known"] is not None else "in %s" % x["tau_range"],
        "LP_C": x["bound_C_blocking_LP"]["optimum"],
        "LP_A_tight_vs_K1": x["tight"]["LP_A_equals_K1"],
        "theta_tight_vs_K1": x["tight"]["theta_equals_K1"],
        "LP_C_tight_vs_tau": x["tight"]["LP_C_equals_tau"],
    })

out = {
    "experiment": "w35-close-k1-tau / independent_lpbound",
    "date": "2026-12-01",
    "question": "Can an LP bound (partial-ovoid relaxation), the Lovasz theta of the "
                "collinearity graph, or the blocking LP close K(1) or tau for W(3,5)?",
    "models": {
        "board": "W(3,q) = GQ(q,q); points = 1-dim subspaces of GF(q)^4, lines = totally "
                 "isotropic 2-spaces for B = x0y1 - x1y0 + x2y3 - x3y2",
        "fields": "prime fields for q=2,3,5; GF(4) = GF(2)[w]/(w^2+w+1) implemented locally",
        "LP_solver": "scipy.optimize.linprog / milp (HiGHS), exact certificate by Fractions",
        "theta": "no third-party SDP solver: exact primal+dual certificates inside the "
                 "3-dimensional commutant span{I,A,J-I-A} (valid by averaging over Aut) plus "
                 "an independent projected-subgradient solve of Lovasz' min-lambda_max form",
    },
    "headline": "For EVERY q, LP_A = theta = LP_C = q^2+1 = (number of points)/(q+1), i.e. all "
                "three bounds coincide with the trivial incidence/Hoffmann counting bound. "
                "They are tight exactly for even q (where an ovoid, i.e. an integral optimum, "
                "exists) and strictly loose for odd q. Therefore no bound in this family can "
                "close K(1) or tau for W(3,5): LP_A = theta = 26 while K(1) is known to lie in "
                "[18,25], and LP_C = 26 while tau is known to be in {27,28,29} (>= 28 by the "
                "classical odd-q bound).",
    "table": table,
    "records": records,
    "closes_q5": {
        "K1": False,
        "tau": False,
        "verdict": "NO — neither K(1) nor tau of W(3,5) is closed by any of the three bounds.",
        "reasons_K1": [
            "LP_A(W(3,5)) = 26 exactly (uniform x = 1/6 is optimal; the dual y_L = 1/6 is feasible "
            "with objective 26), which equals the trivial incidence bound q^2+1 = 26.",
            "theta(W(3,5)) = 26 exactly (= n(-s)/(k-s) with n=156, k=30, s=-6), equal to the "
            "Hoffman/ratio eigenvalue bound; it adds nothing to LP_A.",
            "The best known upper bound recorded for K(1) at q=5 is 25, one below 26, so both "
            "bounds are strictly weaker than the state of the art; the LP gap LP_A - K(1) >= 1 is "
            "structural (LP_A = q^2+1 for all q, and K(1) < q^2+1 whenever no ovoid exists).",
            "For odd q the integrality gap is real: q=3 gives LP_A = theta = 10 versus K(1) = 7.",
        ],
        "reasons_tau": [
            "LP_C(W(3,5)) = 26 exactly (same uniform point; the dual y_p = 1/6 is feasible), "
            "so the LP only re-proves the counting bound tau >= 26.",
            "This is far below the classical odd-q lower bound tau > q^2+1+(q-1)/3 = 27.33 "
            "(tau >= 28) and below the explicit blocking set of size 29 found here.",
            "For odd q the relaxation is fractional at the optimum: q=3 gives LP_C = 10 < tau = 11.",
            "For even q it is tight because the ovoid is a blocking set: q=4 gives LP_C = 17 = tau.",
        ],
        "what_would_be_needed": "cuts that forbid the uniform fractional point (odd-cycle/parity or "
                               "fractional-ovoid cuts), a hierarchy lift (Sherali-Adams / Lasserre), "
                               "or a bound on a different graph (e.g. the collinearity graph of a "
                               "non-isomorphic GQ(5,5), or a weighted theta using the point-line "
                               "geometry) -- plain LP/theta on this board provably saturates at q^2+1.",
    },
    "validation": {
        "gq_axioms_all_q": "points = lines = (q+1)(q^2+1); every line has q+1 points; every point "
                           "on q+1 lines; no pair of points on two lines (checked for q=2,3,4,5)",
        "exact_values_reproduced": {"q=2": "K(1)=5, tau=5", "q=3": "K(1)=7, tau=11",
                                    "q=4": "K(1)=17, tau=17"},
        "independent_recomputation": "HiGHS MILP proved optimality of all q<=4 values, matching "
                                     "K1463 (K(1)=7), K1465 (tau=11), K1466/K1470 (q=2 and q=4)",
        "q5_sanity": "MILP found an explicit partial ovoid of size 18 (= recorded lower bound) and "
                     "an explicit blocking set of size 29 (= recorded upper bound); neither was "
                     "proven optimal inside the 12 s cap, and their LP dual bounds came out at 26.",
        "theta_numeric_agreement": "projected-subgradient SDP agrees with the exact certificate to "
                                   "< 1e-9 on all four boards",
    },
}
json.dump(out, open("result.json", "w"), indent=1)
print("result.json written")
print(json.dumps(table, indent=1))
print("closes_q5:", out["closes_q5"]["K1"], out["closes_q5"]["tau"])
