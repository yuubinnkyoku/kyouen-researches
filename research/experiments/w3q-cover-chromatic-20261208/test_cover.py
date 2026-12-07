"""Validation of colour.colour_exact against exhaustive reference searches.

Rationale: a branch and bound that prunes too much returns a number that looks
like a proof but is only an artefact.  So the solver is compared with a plainly
correct backtracking reference on random graphs, including graphs where the
packing capacity bound alpha is exactly attained (that is where the capacity
prune can go wrong).
"""

import json
import sys

import colour


def ref_alpha(adj, n):
    best = [0]

    def rec(i, cur, used_mask):
        if i == n:
            if bin(cur).count("1") > best[0]:
                best[0] = bin(cur).count("1")
            return
        rec(i + 1, cur, used_mask)
        if not (adj[i] & cur):
            rec(i + 1, cur | (1 << i), used_mask)

    rec(0, 0, 0)
    return best[0]


def ref_chi(adj, n):
    """Smallest k with a proper k-colouring, by plain backtracking."""
    col = [-1] * n

    def feasible(k):
        order = sorted(range(n), key=lambda i: -bin(adj[i]).count("1"))

        def rec(pos):
            if pos == n:
                return True
            v = order[pos]
            forbid = 0
            for j in range(n):
                if col[j] != -1 and (adj[v] >> j) & 1:
                    forbid |= 1 << col[j]
            for c in range(k):
                if (forbid >> c) & 1:
                    continue
                col[v] = c
                if rec(pos + 1):
                    return True
                col[v] = -1
            return False

        ok = rec(0)
        for i in range(n):
            col[i] = -1
        return ok

    for k in range(1, n + 1):
        if feasible(k):
            return k
    return n


def main(trials=300, seed=20261208):
    rng = colour.Rng(seed)
    bad = 0
    rows = []
    for _ in range(trials):
        n = 5 + rng.below(6)
        p1000 = 250 + rng.below(600)
        adj = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if rng.below(1000) < p1000:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        a = ref_alpha(adj, n)
        b = ref_chi(adj, n)
        e, _, exhausted = colour.colour_exact(adj, n, ub=n, alpha=a)
        ok = (e == b) and exhausted
        if not ok:
            bad += 1
            rows.append({"n": n, "alpha": a, "reference": b, "solver": e,
                         "exhausted": exhausted})
    return {"trials": trials, "seed": seed, "mismatches": bad,
            "failures": rows[:20]}


if __name__ == "__main__":
    out = main()
    print(json.dumps(out, indent=2, sort_keys=True))
    sys.exit(1 if out["mismatches"] else 0)
