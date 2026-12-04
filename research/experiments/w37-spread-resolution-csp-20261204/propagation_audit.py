"""Pinpoint where propagation loses a known solution.

Take the propagation-free witness of (q,m), turn it into singleton domains,
and check that (a) propagate() keeps them, (b) fixing one variable at a time
never removes the witness value from another variable's domain.
"""

from __future__ import annotations

import sys

from brute_check import brute
from spread_csp import SpreadCSP


def main(argv):
    q = int(argv[1]) if len(argv) > 1 else 3
    m = int(argv[2]) if len(argv) > 2 else 2
    res = brute(q, m)
    if not res["sat"]:
        print("no witness to test")
        return 1
    sol = res["solution"]
    csp = res["csp"]
    nv = len(csp.spread)

    # (a) singleton domains: propagating the true solution must not wipe out
    sing = [1 << v for v in sol]
    ok = csp.propagate(list(sing))
    print("(a) propagate on the true singleton assignment:", "ok" if ok else "WIPEOUT")

    # (b) incremental: fix var k, propagate, then require the witness value of
    # every other variable to survive.
    bad = None
    for k in range(nv):
        dom = [csp.full] * nv
        dom[k] = 1 << sol[k]
        if not csp.propagate(dom):
            bad = ("wipeout after fixing var", k)
            break
        for j in range(nv):
            if not (dom[j] >> sol[j] & 1):
                bad = ("var %d lost witness value after fixing var %d" % (j, k), k)
                break
        if bad:
            break
    print("(b) incremental soundness:", "ok" if bad is None else bad)

    # (c) which single constraint revision rejects the true assignment?
    sing = [1 << v for v in sol]
    for ci, term in enumerate(csp.cons):
        work = list(sing)
        if not csp._revise(ci, work, []):
            print("(c) constraint %d rejects the true assignment: %s" % (ci, term))
            break
    else:
        print("(c) no single constraint revision rejects the true assignment")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
