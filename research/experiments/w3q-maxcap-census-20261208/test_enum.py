"""Validation of enum_max and the packing number of maximum caps.

(1) enum_max against brute force on random graphs (`--graph` mode), for
    several K, so a miscount cannot pass as a census.
(2) The maximum number of pairwise disjoint maximum caps of W(3,q):
    q=2 gives 1 (ovoids pairwise meet, K1826), q=3 is at most floor(40/7)=5,
    q=5 at most floor(156/18)=8.

Run: python test_enum.py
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
    cnt = 0
    for comb in itertools.combinations(range(n), K):
        s = set(comb)
        if all((u, v) in edges or (v, u) in edges for u, v in itertools.combinations(comb, 2)):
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


def random_graph(n, p, rng):
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                edges.append((i, j))
    return edges


def max_disjoint(caps, target):
    """Randomised search for `target` pairwise disjoint caps; returns a family
    or None.  Deterministic seed so the run is reproducible."""
    rng = random.Random(20261208)
    pool = caps[:]
    for _ in range(400000):
        used = 0
        fam = []
        misses = 0
        while len(fam) < target and misses < 3000:
            c = rng.choice(pool)
            if c & used:
                misses += 1
                continue
            fam.append(c)
            used |= c
        if len(fam) == target:
            return fam
    return None


def main():
    rng = random.Random(20261208)
    mism = 0
    cases = 0
    for t in range(60):
        n = rng.randint(6, 18)
        edges = random_graph(n, rng.choice([0.2, 0.4, 0.6, 0.8]), rng)
        for K in range(1, 6):
            a = brute_count(n, edges, K)
            b = engine_count(n, edges, K)
            cases += 1
            if a != b:
                mism += 1
    print(json.dumps({"engine_vs_bruteforce_cases": cases, "mismatches": mism}))

    import struct
    import geom

    # packing numbers
    res = {}
    for q, K in ((2, 5), (3, 7)):
        path = f"caps{K}_q{q}.bin"
        if not os.path.exists(path):
            subprocess.run([ENGINE, "--q", str(q), "--k", str(K), "--out", path], check=True,
                           capture_output=True)
        blob = open(path, "rb").read()
        step = (( {2:1,3:1,5:3}[q] ) * 8)
        caps = []
        for o in range(0, len(blob) - step + 1, step):
            if q <= 3:
                caps.append(struct.unpack_from("<Q", blob, o)[0])
            else:
                w = struct.unpack_from("<3Q", blob, o)
                caps.append(w[0] | (w[1] << 64) | (w[2] << 128))
        bound = ( {2:15, 3:40, 5:156}[q] ) // ({2:5,3:7,5:18}[q])
        fam = max_disjoint(caps, min(bound, 5))
        res[q] = {"caps": len(caps), "upper_bound": bound,
                  "found_family": len(fam) if fam else 0}
    print(json.dumps({"packing": res}, indent=2))
    return 0 if mism == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
