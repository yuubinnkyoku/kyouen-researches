"""Cross-check cap_exact's branch and bound against brute force.

cap_exact is a branch and bound with a greedy-colouring bound.  A bug in that
bound (or in the bitset intersection) would silently under-report, and an
under-report looks exactly like a proof.  So the solver is exercised on random
graphs where the maximum clique is computed independently by brute force over
all vertex subsets.  Fixed seed: the test is reproducible.
"""
import json
import os
import random
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER = os.path.join(HERE, "cap_exact")


def brute_force_omega(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = 0
    for subset in range(1 << n):
        if subset.bit_count() <= best:
            continue
        ok = True
        m = subset
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            if (adj[v] & subset) != (subset & ~b):
                ok = False
                break
        if ok:
            best = subset.bit_count()
    return best


def run_solver(n, edges, tmpdir):
    path = os.path.join(tmpdir, "g.txt")
    with open(path, "w", newline="\n") as f:
        f.write("%d %d\n" % (n, len(edges)))
        for u, v in edges:
            f.write("%d %d\n" % (u, v))
    out = subprocess.run([SOLVER, "--graph", path], capture_output=True, text=True)
    return json.loads(out.stdout)


def main():
    rng = random.Random(20261208)
    cases = 0
    mismatches = []
    tmpdir_ctx = tempfile.TemporaryDirectory()
    tmpdir = tmpdir_ctx.name
    for _ in range(240):
        n = rng.randint(6, 18)
        p = rng.choice([0.2, 0.4, 0.6, 0.8, 0.9])
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p]
        want = brute_force_omega(n, edges)
        got = run_solver(n, edges, tmpdir)
        cases += 1
        if not got.get("complete") or got["omega"] != want:
            mismatches.append({"n": n, "p": p, "brute": want, "solver": got})
    tmpdir_ctx.cleanup()
    print(json.dumps({"cases": cases, "mismatches": len(mismatches),
                      "detail": mismatches[:3], "seed": 20261208}, sort_keys=True))
    return 0 if not mismatches else 1


if __name__ == "__main__":
    sys.exit(main())
