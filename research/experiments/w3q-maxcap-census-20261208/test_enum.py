"""Validation of enum_max against brute force.

The census of K1827 rests entirely on one exhaustive enumerator, so the
enumerator is checked against independent counting on random graphs: for every
graph and every K the number of K-cliques is compared with
itertools.combinations-based enumeration.

Run: python test_enum.py      (prints JSON, exits 0 when there are no mismatches)
"""
import itertools
import json
import os
import random
import subprocess
import sys
import tempfile

ENGINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enum_max.exe")


def brute_count(n, edges, K):
    es = set(edges)
    es |= {(v, u) for u, v in edges}
    cnt = 0
    for comb in itertools.combinations(range(n), K):
        if all((u, v) in es for u, v in itertools.combinations(comb, 2)):
            cnt += 1
    return cnt


def engine_count(n, edges, K):
    d = tempfile.mkdtemp()
    path = os.path.join(d, "g.txt")
    with open(path, "w", newline="\n") as f:
        f.write(f"{n} {len(edges)}\n")
        for u, v in edges:
            f.write(f"{u} {v}\n")
    out = subprocess.run([ENGINE, "--graph", path, "--k", str(K)], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr)
    return json.loads(out.stdout)["found"]


def main():
    rng = random.Random(7)
    cases = 0
    mism = 0
    detail = []
    for t in range(40):
        n = rng.randint(6, 16)
        p = rng.choice([0.25, 0.5, 0.75])
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < p]
        for K in (1, 2, 3, 4, 5):
            a = brute_count(n, edges, K)
            b = engine_count(n, edges, K)
            cases += 1
            if a != b:
                mism += 1
                detail.append({"n": n, "K": K, "brute": a, "engine": b})
    print(json.dumps({"cases": cases, "mismatches": mism, "detail": detail}, indent=2))
    return 0 if mism == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
