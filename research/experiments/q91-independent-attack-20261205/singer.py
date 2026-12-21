"""singer.py -- deterministic Singer-cycle computations for W(3,7).

A Singer cycle of W(3,7) has order q^2+1 = 50 and acts semiregularly with 8
orbits of 50 points... in our realisation it is an element of order 50 whose
point orbits are 16 blocks of size 25 (its square has 16 orbits of 25).

This script:
  * finds (deterministically) an element g of order 50 in Sp(4,7),
  * prints its orbit structure,
  * solves the <g>-invariant m-ovoid problem for m = 1..7 with orbsearch,
  * writes the m=2 and m=4 solutions as solution files for verify_solution.py.

Usage: python singer.py
"""
import json
import os
import random
import subprocess

from invariance import (orbits_of, canon, mv, mm, order, rand_elem,
                        is_symplectic, identity, Q)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def find_element(want_order=50, seed=7):
    rng = random.Random(seed)
    while True:
        A = rand_elem(rng, words=16)
        if order(A) == want_order and is_symplectic(A):
            return A


def main():
    geo = json.load(open(os.path.join(HERE, "data", "w3_7.json")))
    pts = [tuple(p) for p in geo["points"]]
    lines = [tuple(L) for L in geo["lines"]]
    idx = {p: i for i, p in enumerate(pts)}
    os.makedirs(OUT, exist_ok=True)

    g = find_element(50)
    assert order(g) == 50 and is_symplectic(g)
    orbs = orbits_of(g, pts, idx)
    print("g =", g)
    print("order", order(g), "K =", len(orbs), "orbit sizes", sorted(len(o) for o in orbs))

    setlines = [set(L) for L in lines]
    tmp = os.path.join(OUT, "_singer_orbinc.txt")
    with open(tmp, "w") as f:
        f.write(f"{len(orbs)} {len(lines)}\n")
        for o in orbs:
            s = set(o)
            f.write(" ".join(str(len(s & L)) for L in setlines) + "\n")

    res = {}
    for m in range(1, 8):
        out = subprocess.run([os.path.join(HERE, "orbsearch"), tmp, str(m), "--list"],
                             capture_output=True, text=True).stdout.strip().splitlines()
        rec = json.loads(out[-1])
        sols = [list(map(int, ln.split()[1:])) for ln in out[:-1] if ln.startswith("SOL")]
        res[m] = rec | dict(sols=sols)
        print(f"m={m}: {rec['solutions']} solutions, {rec['nodes']} nodes, "
              f"complete={rec['complete']}")
        if m in (2, 4) and sols:
            for k, s in enumerate(sols):
                ps = sorted(p for i in s for p in orbs[i])
                path = os.path.join(OUT, f"w37_m{m}_singer{k}.ids")
                open(path, "w").write("\n".join(map(str, ps)))
                json.dump(dict(points=ps, coordinates={str(p): list(pts[p]) for p in ps},
                               source=f"Singer cycle order 50, orbit subset {s}, m={m}"),
                          open(os.path.join(OUT, f"w37_m{m}_singer{k}.json"), "w"))
                print(f"   wrote w37_m{m}_singer{k}.json ({len(ps)} points)")
    json.dump(dict(g=g, orbits=len(orbs), orbit_sizes=sorted(len(o) for o in orbs),
                   results={str(k): v for k, v in res.items()}),
              open(os.path.join(OUT, "singer.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
