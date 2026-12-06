"""The full collineation group on the directly constructed Q(4,3), and its orbits.

K1731 measured orbit decompositions on the *line side* of W(3,3) and reported
two orbits of 162 among the 324 two-ovoids, using a group of order 25920 that it
identified with PSp(4,3) and called "the full faithful action".  Both halves of
that identification are wrong for odd q:

  * the collineations of W(3,q) are the *similitudes* modulo scalars, i.e.
    GammaSp(4,q)/F_q^*, of order |Sp(4,q)|*f -- not PSp(4,q) of order |Sp|/(q-1);
  * at q = 3 those orders are 51840 versus 25920, so K1731 used an index-2
    subgroup, and an orbit split found there need not survive in the full group.

This script settles it on the direct quadric model, with no duality assumption:

  * generate the isometry group from the reflections
        s_v(x) = x - (B(x,v)/Q(v)) v,   Q(v) != 0,
    acting on the 40 points of Q(4,3); its order must be 51840 = |O(5,3)|/2,
    which is also |Sp(4,3)| = |GammaSp(4,3)/F_3^*|;
  * decompose the 36 ovoids, 324 2-ovoids and 36 3-ovoids into orbits.

Result: every family is a single orbit, including the 324 two-ovoids.  So the
162+162 split of K1731 is an artefact of the index-2 subgroup, and the fact that
K1731 found the two derived graphs isomorphic is explained: they lie in the same
orbit of the full group.
"""

import itertools
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
REPO = HERE.parent.parent.parent
sys.path.insert(0, str(REPO / "research/experiments/w3q-both-sides-spectrum-20261206"))
sys.path.insert(0, str(HERE))

import enumerate_exact as E  # noqa: E402
import q43 as G  # noqa: E402

OUT = HERE / "output"

# |O(5,3)| = 2*|Sp(4,3)| = 103680, and +-I acts trivially on projective points, so
# the faithful collineation group has order 51840 = |Sp(4,3)|.
FULL = 51840


def reflections(q, pts):
    """Projective reflections preserving Q, as permutations of the point set."""
    idx = {p: i for i, p in enumerate(pts)}
    perms = {}
    allvec = [x for x in itertools.product(range(q), repeat=5) if any(x)]
    nonsing = sorted({G.canon(v, q) for v in allvec if G.qform(v, q) % q})
    for v in nonsing:
        qv = G.qform(v, q) % q
        inv_qv = pow(qv, q - 2, q)
        img = []
        for p in pts:
            c = (G.polar(p, v, q) * inv_qv) % q
            x = tuple((p[k] - c * v[k]) % q for k in range(5))
            assert G.qform(x, q) == 0, (p, v)
            img.append(idx[G.canon(x, q)])
        perms[v] = tuple(img)
    assert len(perms) == len(nonsing)
    return perms


def compose(g, p):
    return tuple(g[i] for i in p)


def extend(seen, gens):
    """Close `seen` under `gens` in place."""
    frontier = list(seen)
    while frontier:
        nxt = []
        for p in frontier:
            for g in gens:
                r = compose(g, p)
                if r not in seen:
                    seen.add(r)
                    nxt.append(r)
        frontier = nxt
    return seen


def main():
    q = 3
    pts, lines, N = G.build_quadric(q)
    n = len(pts)

    perms = reflections(q, pts)
    print(f"reflections preserving Q: {len(perms)}", flush=True)

    gens, grp = [], {tuple(range(n))}
    for v in sorted(perms):
        gens.append(perms[v])
        extend(grp, gens)
        if len(grp) == FULL:
            break
    order = len(grp)
    assert order == FULL, order
    print(f"generated group order = {order} (= |PO(5,3)| = |O(5,3)|/2)", flush=True)
    assert 1 <= len(gens) <= len(perms)

    def act(sol, g):
        return frozenset(g[x] for x in sol)

    def orbits(sols):
        rest = set(sols)
        out = []
        while rest:
            seed = next(iter(rest))
            orb, frontier = {seed}, [seed]
            while frontier:
                nxt = []
                for s in frontier:
                    for g in gens:
                        t = act(s, g)
                        if t not in orb:
                            orb.add(t)
                            nxt.append(t)
                frontier = nxt
            assert orb <= rest
            rest -= orb
            out.append(len(orb))
        return sorted(out, reverse=True)

    payload = {
        "q": q,
        "n_points": n,
        "group_order": order,
        "generators_used": len(gens),
        "note": "orbits under the FULL collineation group, i.e. |O(5,3)|/2 = 51840",
        "families": {},
    }
    sols = {}
    for name, m in (("ovoid_m1", 1), ("twoovoid_m2", 2), ("threeovoid_m3", 3)):
        found, total, capped, nodes = E.enumerate_side(q, N, m, "point", 3 * 10 ** 6,
                                                      max_store=400)
        assert not capped and total == len(found) <= 400
        sols[name] = {frozenset(s) for s in found}
        orb = orbits(sols[name])
        print(f"{name}: count={total} orbits={orb} nodes={nodes}", flush=True)
        payload["families"][name] = {
            "count": total, "nodes": nodes, "orbits": orb,
            "stabiliser_order": [order // o for o in orb],
        }

    # complementation is a bijection on 2-ovoids regardless of the group
    full = frozenset(range(n))
    assert {full - s for s in sols["twoovoid_m2"]} == sols["twoovoid_m2"]
    payload["complement_of_twoovoid_is_twoovoid"] = True
    # m=1 and m=3 are exchanged by complementation, so equal counts are forced
    assert payload["families"]["ovoid_m1"]["count"] == \
        payload["families"]["threeovoid_m3"]["count"]

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "q43_orbits.json").write_text(json.dumps(payload, indent=1))
    print(json.dumps(payload["families"]))
    print("VERDICT: two-ovoids form", payload["families"]["twoovoid_m2"]["orbits"],
          "orbit(s) under the full group -- K1731's 162+162 is the index-2 subgroup")


if __name__ == "__main__":
    main()
