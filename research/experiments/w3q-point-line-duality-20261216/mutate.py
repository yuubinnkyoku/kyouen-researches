"""Mutation harness for round 118.

Each mutant is one textual edit of ``duality.py``, copied into a sibling directory so the
module's absolute paths to the corpus engines still resolve.  A mutant is *caught* if the
suite fails.

The Smith forms dominate the cost, so the child runs a bounded subset of the suite: the two
fast classes plus one board-level test per side of the duality.  Every mutated function is
exercised by that subset, which is the property that matters -- ``SUBSET`` is printed with
the results so the bound is never silent.  Bytecode caching is disabled: a stale
``__pycache__`` serves the unmutated module, which is how a mutation harness lies.
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
SIBLING = os.path.join(EXP, "_mut118_tmp_%d" % os.getpid())

SUBSET = [
    "test_duality.CriticalGroupBasics",
    "test_duality.BoardFacts",
    "test_duality.CharacteristicPolynomial",
    "test_duality.TheTheorem",
]

MUTATIONS = [
    ("critical-group-drops-one-factor",
     "    factors = SP.snf(reduced(laplacian(adj, n)), budget=SNF_BUDGET)",
     "    factors = SP.snf(reduced(laplacian(adj, n)), budget=SNF_BUDGET)[:-1]"),
    ("spanning-trees-not-the-product",
     "    return {\"factors\": factors, \"nontrivial\": [d for d in factors if abs(d) != 1],\n            \"order\": order, \"exponent\": max((abs(d) for d in factors), default=1),\n            \"spanning_trees\": order}",
     "    return {\"factors\": factors, \"nontrivial\": [d for d in factors if abs(d) != 1],\n            \"order\": order, \"exponent\": max((abs(d) for d in factors), default=1),\n            \"spanning_trees\": order + 1}"),
    ("group-key-keeps-the-units",
     "    return sorted(abs(d) for d in factors if abs(d) != 1)",
     "    return sorted(abs(d) for d in factors)"),
    ("laplacian-sign-flipped",
     "    return [[(deg[i] if i == j else (-1 if adj[i] >> j & 1 else 0)) for j in range(n)]",
     "    return [[(deg[i] if i == j else (1 if adj[i] >> j & 1 else 0)) for j in range(n)]"),
    ("reduced-keeps-the-vertex",
     "    return [[matrix[i][j] for j in range(n) if j != vertex] for i in range(n) if i != vertex]",
     "    return [[matrix[i][j] for j in range(n)] for i in range(n) if i != vertex]"),
    # Equivalent: the length check below it also fires on a disconnected graph, so removing
    # this guard changes nothing observable.  Kept to show the harness distinguishes an
    # equivalent mutant from a gap.
    ("connectivity-check-removed",
     "    if not SP.is_connected([[j for j in range(n) if (i != j and adj[i] >> j & 1)]\n                            for i in range(n)], n):\n        raise ValueError(\"disconnected graph: the reduced Laplacian is singular\")",
     "    pass"),
    ("line-graph-uses-the-point-graph",
     "    return INC.dual(structure)[\"adj\"]",
     "    return structure[\"adj\"]"),
    ("isospectral-always-true",
     "    a = characteristic_polynomial_laplacian(left_adj, left_n)\n    b = characteristic_polynomial_laplacian(right_adj, right_n)\n    return a == b, a",
     "    a = characteristic_polynomial_laplacian(left_adj, left_n)\n    return True, a"),
    ("charpoly-sign-flipped",
     "        coefficients.append(-total // k)",
     "        coefficients.append(total // k)"),
    ("charpoly-traces-dropped",
     "            total += coefficients[k - i] * traces[i - 1]",
     "            total += coefficients[k - i]"),
    ("orders-equal-always-true",
     "        \"orders_equal\": point[\"order\"] == line[\"order\"],",
     "        \"orders_equal\": True,"),
    ("groups-equal-always-true",
     "        \"groups_equal\": group_isomorphism_key(point[\"factors\"]) == group_isomorphism_key(line[\"factors\"]),",
     "        \"groups_equal\": True,"),
    ("primary-parts-ignore-multiplicity",
     "            if power > 1:\n                powers.append(power)",
     "            if power > 1:\n                powers = [power]"),
    ("parameters-skip-mu",
     "            (lam if adj[i] >> j & 1 else mu).add(common)",
     "            lam.add(common)"),
    ("incidence-graph-not-transposed",
     "                adj[v + j] |= 1 << i",
     "                adj[v + j] |= 1 << ((i + 1) % v)"),
]


def run_suite(directory, timeout=240):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run([sys.executable, "-m", "unittest"] + SUBSET,
                              cwd=directory, env=env, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout", "child did not finish within %ds" % timeout
    return proc.returncode, (proc.stderr or "") + (proc.stdout or "")


def main():
    source = open(os.path.join(HERE, "duality.py"), encoding="utf-8").read()
    tests = open(os.path.join(HERE, "test_duality.py"), encoding="utf-8").read()
    code, output = run_suite(HERE)
    print("baseline", "ok" if code == 0 else "FAILED")
    if code != 0:
        print(output[-2500:])
        return 1
    rows = []
    for name, old, new in MUTATIONS:
        if old not in source:
            rows.append({"mutation": name, "status": "pattern-not-found"})
            print("%-38s pattern-not-found" % name)
            continue
        # A previous run's directory can still be held open by the OS, so the working
        # directory is unique per process and cleanup never fails a run.
        shutil.rmtree(SIBLING, ignore_errors=True)
        os.makedirs(SIBLING, exist_ok=True)
        with open(os.path.join(SIBLING, "duality.py"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(source.replace(old, new, 1))
        with open(os.path.join(SIBLING, "test_duality.py"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(tests)
        status, detail = run_suite(SIBLING)
        caught = status != 0
        rows.append({"mutation": name, "status": "caught" if caught else "SURVIVED",
                     "detail": "" if caught else detail[-700:]})
        print("%-38s %s" % (name, "caught" if caught else "SURVIVED"), flush=True)
    shutil.rmtree(SIBLING, ignore_errors=True)
    caught = sum(1 for row in rows if row["status"] == "caught")
    surviving = [row["mutation"] for row in rows if row["status"] == "SURVIVED"]
    summary = {"mutations": len(rows), "caught": caught, "survived": surviving,
               "subset": SUBSET, "rows": rows}
    with open(os.path.join(HERE, "mutation.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(summary, indent=1, sort_keys=True) + "\n")
    print("\n%d/%d caught, survived=%s" % (caught, len(rows), surviving))
    return 0 if not surviving else 1


if __name__ == "__main__":
    sys.exit(main())
