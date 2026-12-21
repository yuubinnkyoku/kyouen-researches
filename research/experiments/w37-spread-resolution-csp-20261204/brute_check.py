"""Propagation-free exhaustive check of the spread-resolution system.

No cleverness at all: assign the m-subsets of the spread lines in a fixed
order, and test a line constraint as soon as all of its variables are
assigned.  Used as a ground truth against the solver's propagation.
"""

from __future__ import annotations

import sys

from spread_csp import SpreadCSP


def brute(q: int, m: int, form: str = "01+23") -> dict:
    csp = SpreadCSP(q, m, form)
    nv = len(csp.spread)
    nval = csp.nval
    vals = csp.values

    by_last: list[list[tuple[tuple[int, int], ...]]] = [[] for _ in range(nv)]
    for term in csp.cons:
        by_last[max(i for i, _ in term)].append(term)

    assign = [0] * nv
    nodes = 0
    solution = None

    def consistent(terms) -> bool:
        for term in terms:
            c = 0
            for vi, off in term:
                if vals[assign[vi]] >> off & 1:
                    c += 1
            if c != m:
                return False
        return True

    def dfs(k: int) -> bool:
        nonlocal nodes, solution
        if k == nv:
            solution = list(assign)
            return True
        for v in range(nval):
            assign[k] = v
            nodes += 1
            if consistent(by_last[k]):
                if dfs(k + 1):
                    return True
        return False

    ok = dfs(0)
    return {"q": q, "m": m, "sat": ok, "nodes": nodes, "solution": solution, "csp": csp}


def main(argv):
    q = int(argv[1]) if len(argv) > 1 else 3
    m = int(argv[2]) if len(argv) > 2 else 2
    res = brute(q, m)
    print("q=%d m=%d sat=%s nodes=%d" % (q, m, res["sat"], res["nodes"]))
    if res["sat"]:
        csp = res["csp"]
        S = csp.extract([1 << v for v in res["solution"]])
        print("witness size", len(S), "valid", csp.check(S))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
