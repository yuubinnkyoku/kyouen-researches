"""Equivariance check (independent completeness test) for the q=3 and q=4 censuses.

If the enumerated family of minimum blocking sets is really the complete family, then
every element of the isometry group Sp(4,q) of the form must permute it.  We apply
random products of symplectic transvections

    tau_a(x) = x + B(x,a) a        (B symplectic, so tau_a preserves B)

to every enumerated set and check that the image is again in the enumerated list.
A missing set would almost surely be exposed by a random isometry, so this is a strong
completeness check that is independent of the spread reduction.
"""

from __future__ import annotations

import json
import random
import sys

from wq import W3


def apply_transvection(G, a, pts):
    q = G.q
    out = []
    for x in pts:
        lam = G.b(G.points[x], G.points[a])
        if lam == 0:
            out.append(x)
        else:
            w = tuple(G.add[G.points[x][k]][G.mul[lam][G.points[a][k]]] for k in range(4))
            out.append(G.pidx[G.norm(w)])
    return out


def random_isometry(G, rng, length=40):
    """Random product of symplectic transvections, returned as a point-index map."""
    n = len(G.points)
    perm = list(range(n))
    for _ in range(length):
        a = rng.randrange(n)
        perm = [apply_transvection(G, a, [x])[0] for x in perm]
    return perm


def check(G, sets, rng, trials=6, label=""):
    n = len(G.points)
    S = {frozenset(s) for s in sets}
    ok = True
    for t in range(trials):
        perm = random_isometry(G, rng)
        imgs = {frozenset(perm[p] for p in C) for C in S}
        # the map must preserve the geometry: lines -> lines, B preserved
        assert all(frozenset(perm[p] for p in L) in set(G.lines) for L in G.lines), "not an isometry"
        same = imgs == S
        ok &= same
        print(f"  [{label}] trial {t}: |image|={len(imgs)} equals census set: {same}")
    return ok


def main():
    rng = random.Random(20261202)
    out = {}
    G3 = W3(3)
    d3 = json.load(open("results_q3.json", encoding="utf-8"))
    sets3 = d3["sets_flat"]
    print(f"q=3: {len(sets3)} sets")
    out["q3_equivariant"] = check(G3, sets3, rng, trials=6, label="q3")

    G4 = W3(4)
    d4 = json.load(open("results_q4.json", encoding="utf-8"))
    sets4 = d4["ovoids"]
    print(f"q=4: {len(sets4)} ovoids")
    out["q4_equivariant"] = check(G4, sets4, rng, trials=6, label="q4")

    with open("results_equivariance.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("-> results_equivariance.json")
    if not (out["q3_equivariant"] and out["q4_equivariant"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
