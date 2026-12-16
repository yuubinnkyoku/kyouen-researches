"""Round 120 driver: certify the local-splitting theorem and the board corollary.

Every spectrum used here is CERTIFIED, never assumed: the driver checks that the claimed
minimal polynomial kills the matrix and that the geometric multiplicities match, which pins
the characteristic polynomial.  Gates are counted; a non-zero failure count is a bug.
"""
import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SP = _load("splitting120", os.path.join(HERE, "splitting.py"))
CO = _load("co120", os.path.join(EXP, "w3q-collinearity-complex-20261216", "collinearity.py"))

GATES = {"passed": 0, "failed": 0, "failures": []}


def gate(name, condition, detail=None):
    if condition:
        GATES["passed"] += 1
    else:
        GATES["failed"] += 1
        GATES["failures"].append({"gate": name, "detail": detail})
    return bool(condition)


# ------------------------------------------------------------------ graph library
def adjacency_from_edges(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def matrix_from_adjacency(adj, n):
    return [[1 if adj[u] >> v & 1 else 0 for v in range(n)] for u in range(n)]


def laplacian_from_adjacency(adj, n):
    degree = [bin(adj[u]).count("1") for u in range(n)]
    return [[degree[u] if u == v else (-1 if adj[u] >> v & 1 else 0) for v in range(n)]
            for u in range(n)]


def complete(n):
    return adjacency_from_edges(n, [(u, v) for u in range(n) for v in range(u + 1, n)])


def cycle(n):
    return adjacency_from_edges(n, [(i, (i + 1) % n) for i in range(n)])


def cube():
    return adjacency_from_edges(8, [(i, i ^ (1 << bit)) for i in range(8) for bit in range(3)])


def petersen():
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges += [(i, i + 5) for i in range(5)]
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return adjacency_from_edges(10, edges)


def complete_bipartite(m, k):
    return adjacency_from_edges(m + k, [(u, m + v) for u in range(m) for v in range(k)])


def adjacency_objects():
    out = []
    for n in (3, 4, 5):
        out.append((f"K{n}", matrix_from_adjacency(complete(n), n), [n - 1, -1], [1, n - 1]))
    out.append(("C4", matrix_from_adjacency(cycle(4), 4), [2, 0, -2], [1, 2, 1]))
    out.append(("C6", matrix_from_adjacency(cycle(6), 6), [2, 1, -1, -2], [1, 2, 2, 1]))
    out.append(("Q3", matrix_from_adjacency(cube(), 8), [3, 1, -1, -3], [1, 3, 3, 1]))
    out.append(("Petersen", matrix_from_adjacency(petersen(), 10), [3, 1, -2], [1, 5, 4]))
    out.append(("K33", matrix_from_adjacency(complete_bipartite(3, 3), 6), [3, 0, -3], [1, 4, 1]))
    return out


def laplacian_objects():
    out = []
    for n in (2, 3, 4, 5):
        out.append((f"K{n}", laplacian_from_adjacency(complete(n), n), [0, n], [1, n - 1]))
    out.append(("C4", laplacian_from_adjacency(cycle(4), 4), [0, 2, 4], [1, 2, 1]))
    out.append(("C6", laplacian_from_adjacency(cycle(6), 6), [0, 1, 3, 4], [1, 2, 2, 1]))
    out.append(("Q3", laplacian_from_adjacency(cube(), 8), [0, 2, 4, 6], [1, 3, 3, 1]))
    out.append(("Petersen", laplacian_from_adjacency(petersen(), 10), [0, 2, 5], [1, 5, 4]))
    return out


POLYNOMIALS = {"x^2+1": [1, 0, 1], "x^2+x+2": [2, 1, 1], "x^3-x+1": [1, -1, 0, 1]}
IDENTITY = [0, 1]
PRIMES = SP.primes_upto(23)


def order_from(values, multiplicities):
    """Order of coker f(A) up to the free summands: prod over eigenvalues where f is nonzero."""
    out = 1
    for value, count in zip(values, multiplicities):
        if value:
            out *= abs(value) ** count
    return out


def factors_of(matrix, eigenvalues, multiplicities, coefficients):
    values = [sum(c * lam ** j for j, c in enumerate(coefficients)) for lam in eigenvalues]
    rank = SP.rank_q(matrix if coefficients == [0, 1] else SP.eval_poly(coefficients, matrix))
    return SP.invariant_factors(matrix if coefficients == [0, 1] else SP.eval_poly(coefficients, matrix),
                               sorted(SP.factorise(order_from(values, multiplicities))), rank)


def cells_for(label, matrix, eigenvalues, multiplicities, coefficients, poly_name, rows):
    certificate = SP.eigenstructure_certificate(matrix, eigenvalues, multiplicities)
    gate(f"certificate {label}", certificate["certified"], {"certificate": certificate})
    image = SP.eval_poly(coefficients, matrix)
    predicted_det = 1
    for lam, count in zip(eigenvalues, multiplicities):
        predicted_det *= sum(c * lam ** j for j, c in enumerate(coefficients)) ** count
    gate(f"det identity {label}", SP.determinant(image) == predicted_det,
         {"actual": SP.determinant(image), "predicted": predicted_det})
    nullity = len(matrix) - SP.rank_q(image)
    values = [sum(c * lam ** j for j, c in enumerate(coefficients))
              for lam in eigenvalues]
    factors = SP.invariant_factors(image, sorted(SP.factorise(order_from(values, multiplicities))),
                                   len(matrix) - nullity)
    for prime in PRIMES:
        cell = SP.classification(matrix, eigenvalues, multiplicities, coefficients, prime,
                                 factors=factors, nullity=nullity)
        gate(f"free rank {label} p={prime}", cell["free_rank_predicted"] == cell["nullity"],
             {"cell": cell})
        if cell["covered"]:
            gate(f"covered {label} p={prime}", cell["agree"], cell)
            gate(f"rank shadow {label} p={prime}",
                 sum(1 for d in factors if d not in (0, 1) and d % prime == 0)
                 == (len(matrix) - nullity) - SP.rank_mod(image, prime),
                 {"prime": prime, "factors": factors})
        row = dict(cell)
        row.update({"object": label, "polynomial": poly_name})
        rows.append(row)
    return factors


def sweep():
    rows = []
    objects = [("adj:" + name, matrix, eigs, mults)
               for name, matrix, eigs, mults in adjacency_objects()]
    for name, matrix, eigenvalues, multiplicities in objects:
        for poly_name, coefficients in POLYNOMIALS.items():
            cells_for(f"{name} [{poly_name}]", matrix, eigenvalues, multiplicities,
                      coefficients, poly_name, rows)
    for name, matrix, eigenvalues, multiplicities in laplacian_objects():
        cells_for(f"lap:{name}", matrix, eigenvalues, multiplicities, IDENTITY, "x", rows)
    return rows


def board_rows():
    out = []
    for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
        board = CO.board(name)
        n, adj, s, t = board["n"], board["adj"], board["s"], board["t"]
        k = s * (t + 1)
        low, high = s * t + 1, (s + 1) * (t + 1)
        n_low = (n * k - high * (n - 1)) // (low - high)
        eigenvalues, multiplicities = [0, low, high], [1, n_low, n - 1 - n_low]
        lap = laplacian_from_adjacency(adj, n)
        certificate = SP.eigenstructure_certificate(lap, eigenvalues, multiplicities)
        gate(f"board certificate {name}", certificate["certified"], certificate)
        disc = SP.discriminant(eigenvalues)
        nullity = n - SP.rank_q(lap)
        factors_all = SP.invariant_factors(
            lap, sorted(SP.factorise(order_from(eigenvalues, multiplicities))), n - nullity)
        factors = [d for d in factors_all if d not in (0, 1)]
        entry = {
            "board": name, "order": [s, t], "points": n,
            "laplacian_eigenvalues": eigenvalues, "multiplicities": multiplicities,
            "discriminant": disc, "discriminant_factors": SP.factorise(disc),
            "critical_invariants": factors, "cells": [],
        }
        for prime in PRIMES:
            cell = SP.classification(lap, eigenvalues, multiplicities, IDENTITY, prime,
                                     factors=factors_all, nullity=nullity)
            entry["cells"].append({key: cell[key] for key in
                                   ("prime", "covered", "predicted", "actual", "agree")})
            if cell["covered"]:
                gate(f"board covered {name} p={prime}", cell["agree"], entry["cells"][-1])
                gate(f"board no-escape {name} p={prime}", not any(cell["predicted"]),
                     entry["cells"][-1])
        for value in eigenvalues[1:]:
            gate(f"board eigenvalue divides discriminant {name} {value}", disc % value == 0,
                 {"value": value, "discriminant": disc})
        out.append(entry)
        print(f"  board done: {name} disc={disc} critical={factors}", flush=True)
    return out


def calibration():
    """Known groups computed from scratch: K_n has sandpile group (Z/n)^{n-2} (n^{n-2} trees)."""
    out = []
    for n in (2, 3, 4, 5):
        lap = laplacian_from_adjacency(complete(n), n)
        factors = [d for d in factors_of(lap, [0, n], [1, n - 1], IDENTITY) if d not in (0, 1)]
        gate(f"calibration K{n} sandpile", factors == [n] * (n - 2),
             {"factors": factors, "n": n})
        out.append({"graph": f"K{n}", "sandpile_invariants": factors})
    for graph, adj, eigs, mults, prime in (
            ("C4", cycle(4), [2, 0, -2], [1, 2, 1], 5),
            ("K5", complete(5), [4, -1], [1, 4], 17),
            ("Q3", cube(), [3, 1, -1, -3], [1, 3, 3, 1], 5)):
        matrix = matrix_from_adjacency(adj, len(eigs) and len(adj))
        cell = SP.classification(matrix, eigs, mults, [1, 0, 1], prime)
        gate(f"calibration {graph} x^2+1 p={prime}", cell["covered"] and cell["agree"], cell)
        out.append({"graph": graph, "polynomial": "x^2+1", "cell": cell})
    return out


def sharpness():
    """At the discriminant the prediction must fail somewhere, or the hypothesis is idle."""
    witnesses = []
    lap = laplacian_from_adjacency(complete(2), 2)
    factors = [d for d in factors_of(lap, [0, 2], [1, 1], IDENTITY) if d not in (0, 1)]
    cell = SP.classification(lap, [0, 2], [1, 1], IDENTITY, 2)
    witnesses.append({"witness": "K2 laplacian", "cell": cell, "critical_invariants": factors})
    gate("sharpness K2", not cell["agree"] and not cell["covered"], cell)

    board = CO.board("doily")
    n, adj = board["n"], board["adj"]
    lap = laplacian_from_adjacency(adj, n)
    factors = [d for d in factors_of(lap, [0, 5, 9], [1, 9, 5], IDENTITY) if d not in (0, 1)]
    for prime in (3, 5):
        cell = SP.classification(lap, [0, 5, 9], [1, 9, 5], IDENTITY, prime)
        witnesses.append({"witness": "doily laplacian", "cell": cell,
                          "critical_invariants": factors})
        gate(f"sharpness doily p={prime}", not cell["covered"], cell)
        if prime == 3:
            gate("sharpness doily disagrees", not cell["agree"], cell)
    return witnesses


def write_readme(artifact):
    gates = artifact["gates"]
    sweep = artifact["sweep"]
    lines = [
        "# The Smith form of f(A) is arithmetic in Z[x]/(m_A)",
        "",
        "Round 120. Generated from `output/splitting.json`; do not edit by hand.",
        "",
        f"Gates: **{gates['passed']} passed, {gates['failed']} failed.**",
        "",
        "## Theorem (local splitting)",
        "",
        "For an integer matrix `A` diagonalisable over `Q` with distinct integer eigenvalues",
        "`lambda_i` of multiplicities `n_i`, and `D = prod_{i<j} (lambda_i - lambda_j)`:",
        "",
        "    coker f(A) (x) Z_(p) = (+)_i ( Z / p^{v_p(f(lambda_i))} Z )^{n_i}    for p not dividing D.",
        "",
        "So away from the discriminant the p-adic exponents of the invariant factors are read",
        "off from `f` at the eigenvalues, with no Smith form at all.",
        "",
        "## Sweep",
        "",
        f"- cells: {sweep['cells']}, covered by the theorem: {sweep['covered']},",
        f"  of which non-vacuous: {sweep['nontrivial']}",
        f"- uncovered cells: {sweep['uncovered']}, disagreements there: "
        f"{sweep['uncovered_disagreements']}",
        "",
        "## Boards",
        "",
        "| board | (s,t) | Laplacian eigenvalues | multiplicities | discriminant | critical group |",
        "|:--|:--|:--|:--|:--|:--|",
    ]
    for entry in artifact["boards"]:
        lines.append(f"| {entry['board']} | {tuple(entry['order'])} | "
                     f"{entry['laplacian_eigenvalues']} | {entry['multiplicities']} | "
                     f"{entry['discriminant']} = {entry['discriminant_factors']} | "
                     f"{entry['critical_invariants']} |")
    lines += [
        "",
        "Every nonzero Laplacian eigenvalue divides the discriminant, so no prime is ever",
        "off the discriminant: the theorem is vacuous for the critical group of a regular",
        "graph. That is the corollary, not a gap.",
        "",
        "## Sharpness",
        "",
        "| witness | prime | covered | predicted | actual |",
        "|:--|:--|:--|:--|:--|",
    ]
    for witness in artifact["sharpness"]:
        cell = witness["cell"]
        lines.append(f"| {witness['witness']} | {cell['prime']} | {cell['covered']} | "
                     f"{cell['predicted']} | {cell['actual']} |")
    lines.append("")
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines))


def main():
    rows = sweep()
    covered = [row for row in rows if row["covered"]]
    nontrivial = [row for row in covered if row["nontrivial"]]
    uncovered = [row for row in rows if not row["covered"]]
    disagreements = [row for row in uncovered if not row["agree"]]
    gate("sweep has covered cells", len(covered) > 0, {"covered": len(covered)})
    gate("sweep has non-vacuous cells", len(nontrivial) >= 4, {"nontrivial": len(nontrivial)})
    gate("hypothesis has content", len(disagreements) > 0, {"n": len(disagreements)})

    boards = board_rows()
    calibration_rows = calibration()
    witnesses = sharpness()

    artifact = {
        "theorem": ("coker f(A) (x) Z_(p) = (+)_i (Z/p^{v_p(f(lambda_i))}Z)^{n_i} "
                    "for p not dividing disc"),
        "gates": {"passed": GATES["passed"], "failed": GATES["failed"],
                  "failures": GATES["failures"]},
        "sweep": {"cells": len(rows), "covered": len(covered), "nontrivial": len(nontrivial),
                  "uncovered": len(uncovered),
                  "uncovered_disagreements": len(disagreements)},
        "rows": rows,
        "boards": boards,
        "calibration": calibration_rows,
        "sharpness": witnesses,
    }
    text = json.dumps(artifact, indent=1, sort_keys=True)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "splitting.json"), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(text + "\n")
    digest = hashlib.sha256((text + "\n").encode("utf-8")).hexdigest()
    write_readme(artifact)
    print(f"gates: {GATES['passed']} passed, {GATES['failed']} failed")
    for failure in GATES["failures"][:6]:
        print("  FAIL", failure["gate"], str(failure["detail"])[:240])
    print(f"sweep: {len(rows)} cells, {len(covered)} covered, {len(nontrivial)} non-vacuous, "
          f"{len(uncovered)} uncovered, {len(disagreements)} disagreements at the discriminant")
    print(f"sha256: {digest}")
    return GATES["failed"]


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
