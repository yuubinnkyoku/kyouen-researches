"""Round 114 driver: the critical group of the collinearity graph on four boards.

Run with ``DEFECT_BOARDS``-style narrowing for the mutation harness: ``SANDPILE_BOARDS``.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXP, "w3q-link-locality-20261216"))
import links as LK  # noqa: E402
import sandpile as SP  # noqa: E402

BOARDS = tuple(os.environ.get("SANDPILE_BOARDS", "doily|GQ(2,4)|W(3,3)|H(3,4)").split("|"))
PRIME_LIMIT = 97

# Integral homology of the cap complex of the doily, K2011: free ranks (1,0,10,0,0).
PUBLISHED_DOILY_DELTA = [[0, 1, []], [1, 0, []], [2, 10, []], [3, 0, []], [4, 0, []]]


# ------------------------------------------------------------------------------- homology
def homology(levels):
    """Integral homology with the round-114 Smith form; mirrors ``links.homology``'s logic."""
    chain = LK.boundary_chain(levels)
    LK.check_square_zero(chain, "delta")
    out = []
    for k in range(len(levels)):
        above = chain[k + 1] if k + 1 < len(levels) else None
        columns = [list(column) for column in LK.INT.columns(above)] if above else []
        if k == 0:
            kernel = LK.INT.identity(len(levels[0]))
        elif len(levels[k]):
            kernel = LK.INT.kernel_basis(chain[k])
        else:
            kernel = LK.INT.zero(0, 0)
        nullity = len(kernel[0]) if kernel else 0
        if nullity == 0:
            out.append([k, 0, []])
            continue
        if columns:
            coords = LK.INT.solve(kernel, LK.INT.transpose(columns))
            factors = SP.snf(coords)
            out.append([k, nullity - len(factors), [v for v in factors if v > 1]])
        else:
            out.append([k, nullity, []])
    return out


# ---------------------------------------------------------------------------------- graphs
def graph_block(nbr, n, elements, primes):
    """Everything measured for one graph on one board."""
    block = {"n": n, "connected": SP.is_connected(nbr, n)}
    if not block["connected"]:
        return block
    params = SP.srg_parameters(nbr, n)
    block["srg"] = None if params is None else {"k": params[0], "lambda": params[1],
                                               "mu": params[2]}
    if params is None:
        return block
    matrix = SP.laplacian_from(nbr, n)
    adjacency = SP.adjacency_matrix(nbr, n)
    rows, group = SP.dictionary_scan(matrix, n, params[0], adjacency, primes)
    block["critical_group"] = group
    block["dictionary"] = rows
    block["dictionary_agrees"] = all(row["agree"] for row in rows)
    block["support_primes"] = [p for p in primes if group["order"] % p == 0]

    # gate 1: the determinant of the reduced Laplacian
    by_det = SP.spanning_trees_by_determinant(matrix)
    block["trees_by_determinant"] = by_det
    block["order_matches_determinant"] = by_det == group["order"]

    # gate 2: the spectral tree count, from the SRG eigenvalues
    if block["srg"] is not None:
        k, lam, mu = params
        r, s = SP.srg_eigenvalues(k, lam, mu)
        m_r, m_s = SP.srg_multiplicities(k, r, s, n)
        block["eigenvalues"] = {"r": r, "s": s, "m_r": m_r, "m_s": m_s}
        block["spectrum_annihilator"] = SP.annihilates_spectrum(nbr, n, k, r, s)
        by_spectrum = SP.spanning_trees_by_spectrum(k, r, s, n, m_r, m_s)
        block["trees_by_spectrum"] = by_spectrum
        block["order_matches_spectrum"] = by_spectrum == group["order"]
        parameter_primes = set()
        for value in (k - r, k - s, n):
            parameter_primes |= set(SP.factorise(abs(value))) if value else set()
        block["support_primes_within_parameters"] = set(map(str, block["support_primes"])) <= set(parameter_primes)

    # gate 3: Kirchhoff -- every cofactor equals the tree count.  Bareiss entries grow to
    # the size of the determinant, so the wide boards are sampled rather than swept.
    sampled = list(range(n)) if n <= 27 else sorted({0, 1, n // 2, n - 2, n - 1})
    cofactors = [abs(SP.det_bareiss(SP.reduced(matrix, v))) for v in sampled]
    block["cofactor_sample"] = sampled
    block["all_cofactors_equal"] = set(cofactors) == {by_det}

    # gate 4 (small boards only): the Smith form really does not depend on the vertex
    if n <= 27:
        base = group["invariant_factors"]
        block["deleted_vertex_snf_agreement"] = all(
            SP.snf_robust(SP.reduced(matrix, v)) == base for v in range(n))
    return block


def analyse(name):
    loaded = LK.L.load_board(name)
    n = loaded["n"]
    nbr = SP.neighbours(loaded["adj"], n)
    group = LK.C.board_group(name)
    elements = group["elements"]
    primes = SP.primes_upto(PRIME_LIMIT)
    ordered = SP.pair_orbits(elements, n, ordered=True)
    unordered = SP.pair_orbits(elements, n, ordered=False)
    out = {"n": n,
           "alpha": loaded["alpha"],
           "group_order": len(elements),
           "group_label": group["label"],
           "ordered_pair_orbits": len(ordered),
           "unordered_pair_orbits": len(unordered),
           "ordered_orbit_sizes": ordered,
           "unordered_orbit_sizes": unordered,
           "two_transitive": len(ordered) == 1,
           "two_homogeneous": len(unordered) == 1,
           "graphs": {}}
    out["graphs"]["collinearity"] = graph_block(nbr, n, elements, primes)
    out["graphs"]["non_collinearity"] = graph_block(SP.complement(nbr, n), n, elements, primes)
    return out


# ------------------------------------------------------------------------------ witnesses
def witnesses(primes):
    """Known answers and the homotopy separation."""
    cyc = {}
    for n in (4, 5, 6):
        nbr = [{v for v in range(n) if (v - 1) % n == w or (v + 1) % n == w} for w in range(n)]
        matrix = SP.laplacian_from(nbr, n)
        cyc[str(n)] = SP.critical_group(matrix, n)
    complete = {}
    for n in (4, 5, 6):
        nbr = [{w for w in range(n) if w != v} for v in range(n)]
        matrix = SP.laplacian_from(nbr, n)
        complete[str(n)] = SP.critical_group(matrix, n)
    # a connected non-regular graph: the dictionary must fail, and does
    path_nbr = [{w for w in (v - 1, v + 1) if 0 <= w < 5} for v in range(5)]
    path_matrix = SP.laplacian_from(path_nbr, 5)
    path_adjacency = SP.adjacency_matrix(path_nbr, 5)
    path_rows, path_group = SP.dictionary_scan(path_matrix, 5, 2, path_adjacency, primes)
    return {"cycle": cyc, "complete": complete,
            "cycle_witness": {
                "C5_order": cyc["5"]["order"], "C6_order": cyc["6"]["order"],
                "free_ranks": [[0, 1, []], [1, 1, []]],
                "same_homotopy_type": True,
                "comment": ("C_5 and C_6 are connected, each is the clique complex of its own "
                            "1-skeleton, and both are homotopy circles; the critical groups "
                            "of those 1-skeletons are Z/5 and Z/6.  C_4 is not usable here: "
                            "its complement is two disjoint edges, so its cap complex is not "
                            "a circle under the corpus convention.")},
            "nonregular_control": {
                "graph": "path P5",
                "critical_group": path_group,
                "dictionary_agrees": all(row["agree"] for row in path_rows),
                "failing_primes": [row["prime"] for row in path_rows if not row["agree"]]}}


def isospectral(primes):
    """``W(3,3)`` and ``Q(4,3)``: same srg(40,12,2,4) parameters, same spectrum, different K.

    ``Q(4,3)`` is the dual quadrangle of ``W(3,3)``, so its point graph is the *line* graph of
    ``W(3,3)`` -- the ``ladj`` the corpus already stores.  Both point graphs are
    srg(40,12,2,4), so every parameter-determined invariant agrees; the question is whether
    the critical group does.
    """
    loaded = LK.L.load_board("W(3,3)")
    n = loaded["n"]
    out = {}
    for label, adj in (("W(3,3)", loaded["adj"]), ("Q(4,3)", loaded["ladj"])):
        block = graph_block(SP.neighbours(adj, n), n, None, primes)
        block["role"] = "point graph of " + label
        out[label] = block
    left = out["W(3,3)"]["critical_group"]
    right = out["Q(4,3)"]["critical_group"]
    same_parameters = (out["W(3,3)"]["srg"] == out["Q(4,3)"]["srg"])
    same_order = left["order"] == right["order"]

    def sylow(group, p):
        return sorted(p ** _valuation(value, p) for value in group["invariant_factors"]
                      if value % p == 0)
    out["comparison"] = {
        "same_srg_parameters": same_parameters,
        "same_order": same_order,
        "same_eigenvalues": out["W(3,3)"].get("eigenvalues") == out["Q(4,3)"].get("eigenvalues"),
        "same_group": left["invariant_factors"] == right["invariant_factors"],
        "two_part": {"W(3,3)": sylow(left, 2), "Q(4,3)": sylow(right, 2)},
        "five_part": {"W(3,3)": sylow(left, 5), "Q(4,3)": sylow(right, 5)},
    }
    out["comparison"]["two_parts_differ"] = (
        out["comparison"]["two_part"]["W(3,3)"] != out["comparison"]["two_part"]["Q(4,3)"])
    out["comparison"]["five_parts_differ"] = (
        out["comparison"]["five_part"]["W(3,3)"] != out["comparison"]["five_part"]["Q(4,3)"])
    return out


def _valuation(value, p):
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return exponent


def main():
    primes = SP.primes_upto(PRIME_LIMIT)
    data = {"prime_limit": PRIME_LIMIT, "boards": {}}
    for name in BOARDS:
        data["boards"][name] = analyse(name)

    # the published doily homology, re-derived with the round-114 Smith form
    doily = LK.board_faces("doily")
    measured = homology(doily["delta"])
    data["doily_delta_homology"] = {
        "measured": measured,
        "published": PUBLISHED_DOILY_DELTA,
        "agrees": measured == PUBLISHED_DOILY_DELTA}

    data["witnesses"] = witnesses(primes)
    data["isospectral"] = isospectral(primes)

    gates = {
        "all_dictionary_identities": all(
            b["graphs"][g].get("dictionary_agrees", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_orders_match_determinant": all(
            b["graphs"][g].get("order_matches_determinant", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_orders_match_spectrum": all(
            b["graphs"][g].get("order_matches_spectrum", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_spectrum_annihilators": all(
            b["graphs"][g].get("spectrum_annihilator", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_cofactors_equal": all(
            b["graphs"][g].get("all_cofactors_equal", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_deleted_vertex_snf_agreement": all(
            b["graphs"][g].get("deleted_vertex_snf_agreement", True)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "all_support_within_parameters": all(
            b["graphs"][g].get("support_primes_within_parameters", False)
            for b in data["boards"].values() for g in ("collinearity", "non_collinearity")),
        "doily_delta_homology_matches_K2011": data["doily_delta_homology"]["agrees"],
        "witness_cycles_differ": (data["witnesses"]["cycle_witness"]["C5_order"] == 5
                                 and data["witnesses"]["cycle_witness"]["C6_order"] == 6),
        "nonregular_control_fails": not data["witnesses"]["nonregular_control"]["dictionary_agrees"],
        "isospectral_parameters_agree": data["isospectral"]["comparison"]["same_srg_parameters"],
        "isospectral_orders_agree": data["isospectral"]["comparison"]["same_order"],
        "isospectral_groups_differ": not data["isospectral"]["comparison"]["same_group"],
        "isospectral_two_parts_differ": data["isospectral"]["comparison"]["two_parts_differ"],
    }
    gates["all"] = all(gates.values())
    data["gates"] = gates
    if not gates["all"]:
        raise SystemExit("gate failed: " + repr({k: v for k, v in gates.items() if not v}))

    path = os.path.join(HERE, "output", "sandpile.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SP.canonical(data))
        handle.write("\n")
    return data


if __name__ == "__main__":
    main()
