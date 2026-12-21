"""Round 120, second thread: the spread complex of W(3,q) is linear only at q = 2.

Facets of the spread complex are the spreads of ``W(3,q)`` (``q**2 + 1`` pairwise skew lines
covering every point).  Round 119's criterion applies to a complex whose facets pairwise share
at most one point; here the facets are sets of LINES, so the criterion needs the spreads to
pairwise share at most one line.  This script measures that.

The double count is unconditional: if some line lies in ``m`` spreads and there are ``S``
spreads, then ``sum over lines C(m,2) = sum over pairs |S cap T|``; a linear complex would
have the right-hand side at most ``C(S,2)``.
"""
import hashlib
import importlib.util
import itertools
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


CO = _load("co120s", os.path.join(EXP, "w3q-collinearity-complex-20261216", "collinearity.py"))
LK = CO.LK

GATES = {"passed": 0, "failed": 0, "failures": []}


def gate(name, condition, detail=None):
    if condition:
        GATES["passed"] += 1
    else:
        GATES["failed"] += 1
        GATES["failures"].append({"gate": name, "detail": detail})


def spreads_of(lines, n):
    """Every partition of the ``n`` points into lines, by exact cover on the smallest point."""
    through = [[] for _ in range(n)]
    for index, line in enumerate(lines):
        for point in LK.bits(line):
            through[point].append(index)
    full = (1 << n) - 1
    found = []

    def walk(covered, chosen):
        if covered == full:
            found.append(tuple(sorted(chosen)))
            return
        point = next(p for p in range(n) if not covered >> p & 1)
        for index in through[point]:
            if not lines[index] & covered:
                chosen.append(index)
                walk(covered | lines[index], chosen)
                chosen.pop()

    walk(0, [])
    return found


def census(q):
    board = CO.symplectic_board(q)
    n, adj, s, t = board["n"], board["adj"], board["s"], board["t"]
    gate(f"q={q} order", (s, t) == (q, q), {"order": [s, t]})
    check = CO.srg_check(adj, n, s, t)
    gate(f"q={q} gq axioms", check["bad_lambda"] == 0 and check["bad_mu"] == 0
         and check["degree_uniform"], check)
    lines = CO.lines_of(adj, n, s)
    gate(f"q={q} line count", len(lines) == (t + 1) * (s * t + 1),
         {"lines": len(lines), "formula": (t + 1) * (s * t + 1)})
    found = spreads_of(lines, n)
    gate(f"q={q} spread count", len(found) == q * q * (q * q - 1) // 2,
         {"spreads": len(found), "formula": q * q * (q * q - 1) // 2})
    spread_size = sorted({len(item) for item in found})
    gate(f"q={q} spread size", spread_size == [s * t + 1], spread_size)
    # every spread really partitions the point set
    for item in found[:20]:
        mask = 0
        for index in item:
            assert not lines[index] & mask
            mask |= lines[index]
        gate(f"q={q} spread partitions", mask == (1 << n) - 1)
    # line multiplicity
    through = {}
    for item in found:
        for index in item:
            through[index] = through.get(index, 0) + 1
    multiplicities = sorted(set(through.values()))
    left = sum(m * (m - 1) // 2 for m in through.values())
    right = 0
    distribution = {}
    for a, b in itertools.combinations(range(len(found)), 2):
        common = len(set(found[a]) & set(found[b]))
        right += common
        distribution[common] = distribution.get(common, 0) + 1
    gate(f"q={q} double count", left == right, {"left": left, "right": right})
    gate(f"q={q} intersections are 1 or q+1", set(distribution) <= {1, q + 1},
         {"distribution": distribution})
    linear = set(distribution) <= {1}
    gate(f"q={q} linear iff q=2", linear == (q == 2), {"linear": linear, "q": q})
    return {
        "q": q, "points": n, "lines": len(lines), "spreads": len(found),
        "spread_size": spread_size[0] if spread_size else None,
        "line_multiplicity": multiplicities,
        "intersection_distribution": {str(k): v for k, v in sorted(distribution.items())},
        "max_shared_lines": max(distribution) if distribution else None,
        "double_count_left": left, "double_count_right": right,
        "pairs": len(found) * (len(found) - 1) // 2,
        "linear": linear,
    }


def main():
    rows = [census(q) for q in (2, 3, 5)]
    for row in rows:
        print(f"q={row['q']}: {row['spreads']} spreads of {row['spread_size']} lines, "
              f"intersections {row['intersection_distribution']}, linear={row['linear']}",
              flush=True)
    artifact = {"gates": {"passed": GATES["passed"], "failed": GATES["failed"],
                          "failures": GATES["failures"]}, "rows": rows}
    text = json.dumps(artifact, indent=1, sort_keys=True)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "spreads.json"), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(text + "\n")
    digest = hashlib.sha256((text + "\n").encode("utf-8")).hexdigest()
    print(f"gates: {GATES['passed']} passed, {GATES['failed']} failed")
    for failure in GATES["failures"][:6]:
        print("  FAIL", failure["gate"], str(failure["detail"])[:200])
    print(f"sha256: {digest}")

    # idempotent section in the generated README
    path = os.path.join(HERE, "README.md")
    base = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    marker_start, marker_end = "<!-- spreads:begin -->", "<!-- spreads:end -->"
    if marker_start in base:
        base = base[:base.index(marker_start)].rstrip() + "\n"
    lines = [marker_start, "", "## The spread complex is linear only at q = 2", "",
             "| q | points | lines | spreads | size | intersections (shared -> pairs) | linear |",
             "|:--|:--|:--|:--|:--|:--|:--|"]
    for row in rows:
        lines.append(f"| {row['q']} | {row['points']} | {row['lines']} | {row['spreads']} | "
                     f"{row['spread_size']} | {row['intersection_distribution']} | "
                     f"{row['linear']} |")
    lines += ["", "Facets of the spread complex are sets of lines, so linearity asks whether two",
              "spreads share at most one line. They do only at q = 2. The double count",
              "`sum over lines C(m,2) = sum over pairs |S cap T|` makes the failure unconditional.",
              "", marker_end, ""]
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(base + "\n".join(lines))
    return GATES["failed"]


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
