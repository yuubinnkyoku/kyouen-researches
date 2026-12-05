"""invariance.py -- exhaustive search for m-ovoids invariant under a cyclic group.

For g in Sp(4,7) the orbits of <g> on the 400 points partition them, and every
g-invariant point set is a union of orbits.  So the g-invariant m-ovoids are
exactly the 0/1 solutions of

      sum_{chosen orbits O} |O cap L| = m        for all 400 lines,

a problem with K variables (K = number of orbits).  orbsearch.c solves it
exhaustively and counts nodes, so "0 solutions, complete" is a proof for that
subgroup (up to the correctness of the orbit computation, which we re-verify).

Subgroups are identified by their orbit partition (two elements with the same
partition give the same subproblem).

Usage:
  python invariance.py --sample 500            # survey
  python invariance.py --search --samples 1500 # exhaustive per subgroup
"""

import argparse
import json
import os
import random
import subprocess
import sys
import time

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))
J = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % Q for j in range(4)] for i in range(4)]


def mv(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % Q for i in range(4))


def identity():
    return [[int(i == j) for j in range(4)] for i in range(4)]


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, Q - 2, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero")


def transvection(v, t):
    v = list(v)
    Jv = [sum(J[i][k] * v[k] for k in range(4)) % Q for i in range(4)]
    return [[(int(i == j) + t * v[i] * Jv[j]) % Q for j in range(4)] for i in range(4)]


def is_symplectic(A):
    AT = [[A[j][i] for j in range(4)] for i in range(4)]
    return mm(mm(AT, J), A) == [[x % Q for x in row] for row in J]


def order(A, cap=200):
    I, P = identity(), A
    for k in range(1, cap + 1):
        if P == I:
            return k
        P = mm(P, A)
    return None


def rand_elem(rng, words=14):
    A = identity()
    for _ in range(words):
        v = tuple(rng.randrange(Q) for _ in range(4))
        if not any(v):
            continue
        A = mm(transvection(v, rng.randrange(1, Q)), A)
    return A


def orbits_of(A, pts, idx):
    seen = [False] * len(pts)
    orbs = []
    for s in range(len(pts)):
        if seen[s]:
            continue
        o, v = [], pts[s]
        while True:
            p = idx[canon(v)]
            if seen[p]:
                break
            seen[p] = True
            o.append(p)
            v = mv(A, v)
        orbs.append(tuple(sorted(o)))
    assert sum(len(o) for o in orbs) == len(pts)
    return tuple(sorted(orbs))


def run_orbsearch(orbs, lines, m, tmp, max_nodes=200_000_000):
    K, NL = len(orbs), len(lines)
    setlines = [set(L) for L in lines]
    with open(tmp, "w") as f:
        f.write(f"{K} {NL}\n")
        for o in orbs:
            s = set(o)
            f.write(" ".join(str(len(s & L)) for L in setlines) + "\n")
    out = subprocess.run([os.path.join(HERE, "orbsearch"), tmp, str(m),
                          "--max-nodes", str(max_nodes), "--list"],
                         capture_output=True, text=True).stdout.strip().splitlines()
    rec = json.loads(out[-1])
    sols = [list(map(int, ln.split()[1:])) for ln in out[:-1] if ln.startswith("SOL")]
    return rec, sols


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geom", default=os.path.join(HERE, "data", "w3_7.json"))
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--search", action="store_true")
    ap.add_argument("--samples", type=int, default=1200)
    ap.add_argument("--types", type=int, default=60)
    ap.add_argument("--maxk", type=int, default=140)
    ap.add_argument("--maxnodes", type=int, default=30_000_000)
    ap.add_argument("--ms", default="1,2,3,4,5,6,7")
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--out", default=os.path.join(HERE, "output", "invariance.json"))
    a = ap.parse_args()

    rng = random.Random(a.seed)
    geo = json.load(open(a.geom))
    pts = [tuple(p) for p in geo["points"]]
    lines = [tuple(L) for L in geo["lines"]]
    idx = {p: i for i, p in enumerate(pts)}
    ms = [int(x) for x in a.ms.split(",")]
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    tmp = os.path.join(HERE, "output", "_orbinc.txt")

    if a.sample:
        hist = {}
        for _ in range(a.sample):
            A = rand_elem(rng)
            o = order(A)
            if o is None:
                continue
            orbs = orbits_of(A, pts, idx)
            key = (o, tuple(sorted(len(x) for x in orbs)))
            hist[key] = hist.get(key, 0) + 1
        print(f"{len(hist)} distinct (order, orbit sizes) in {a.sample} samples")
        for (o, sz), c in sorted(hist.items(), key=lambda t: -t[1]):
            print(f"  order {o:3d} K={len(sz):3d} sizes={sz} count={c}")
        return

    assert a.search
    results, seen, tries = [], set(), 0
    out_jsonl = a.out.replace(".json", ".jsonl")
    while len(results) < a.types and tries < a.samples:
        tries += 1
        A = rand_elem(rng)
        orbs = orbits_of(A, pts, idx)
        key = tuple(orbs)
        if key in seen:
            continue
        seen.add(key)
        o = order(A)
        if len(orbs) > a.maxk:
            continue
        t0 = time.time()
        entry = dict(order=o, K=len(orbs), orbit_sizes=sorted(len(x) for x in orbs),
                     matrix=A, m={})
        for m in ms:
            rec, sols = run_orbsearch(orbs, lines, m, tmp, a.maxnodes)
            entry["m"][str(m)] = dict(count=rec["solutions"], nodes=rec["nodes"],
                                      complete=rec["complete"], solutions=sols[:5])
            if sols:
                ps = sorted(p for i in sols[0] for p in orbs[i])
                entry["m"][str(m)]["first_solution_points"] = ps
        entry["seconds"] = round(time.time() - t0, 3)
        results.append(entry)
        with open(out_jsonl, "a") as f:
            f.write(json.dumps(entry) + "\n")
        print(f"order {o:3d} K={len(orbs):3d} sizes={sorted(set(len(x) for x in orbs))} "
              f"({entry['seconds']}s) -> "
              + ", ".join(f"m={m}:{entry['m'][str(m)]['count']}"
                          + ("" if entry['m'][str(m)]['complete'] else "!") for m in ms),
              flush=True)
    json.dump(results, open(a.out, "w"), indent=1)
    print("wrote", a.out, len(results), "subgroups")


if __name__ == "__main__":
    main()
