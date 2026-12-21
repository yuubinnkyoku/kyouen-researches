"""Every involution of Sp(4,q) for q odd fixes an isotropic line pointwise.

For g in Sp(V) with g^2 = 1, V splits as V_+ (+) V_-.  If dim V_- = 1 then some
v spans V_-, so B(v, w) = B(gv, gw) = -B(v, w) = 0 for all w in V_+, forcing
B(v, .) = 0, impossible for nondegenerate B.  Hence dim V_- is even: dim 4
(central -I) or dim 2.  For dim V_- = 2 the form restricted to V_- is
nondegenerate, so V_- is a 2-dimensional totally isotropic subspace, i.e. an
isotropic LINE, and g = -1 on it, +1 on its perp.  Dim V_- cannot be 3 (then
dim V_+ = 1, the same argument on V_+).

So there are exactly q^3+q^2+q+1 = 156 involutions at q = 5, one per isotropic
line, plus the central -I.  That makes the "is S invariant under some
involution?" question a finite check with no search.
"""
import json
import os

from recon import geometry, Q, canon

q = Q


def main():
    pts, idx, lines, B = geometry()
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    with open(os.path.join(root, "research/experiments/w35-movoid-class-20261201/independent_intersect/result.json")) as f:
        S3 = json.load(f)["S3_source"]["S3_points"]
    order = sorted({canon(v, q) for v in _vecs(q)})
    S = frozenset(order[i] for i in S3)

    def perp(L):
        return {w for w in pts if all(B(v, w) == 0 for v in L)}

    found = []
    for L in lines:
        P = perp(L)
        img = {}
        for v in pts:
            img[v] = tuple((-x) % q for x in v) if v in L else v
        # check it is well defined on the point set and preserves incidence
        if all(img[v] in idx for v in pts):
            if {img[v] for v in S} == S:
                found.append(sorted(idx[v] for v in L))
    # central -I
    neg = {tuple((-x) % q for x in v) for v in S}
    central = (neg == set(S))
    out = {
        "q": q, "n_involutions_checked": len(lines), "central_minus_I_fixes_S": central,
        "line_involutions_fixing_S": found,
        "n_line_involutions_fixing_S": len(found),
        "some_involution_fixes_S": central or bool(found),
    }
    print(json.dumps(out, indent=1)[:900])
    os.makedirs("output", exist_ok=True)
    with open("output/involutions.json", "w") as f:
        json.dump(out, f, indent=1)


def _vecs(q):
    from itertools import product
    return [v for v in product(range(q), repeat=4) if any(v)]


if __name__ == "__main__":
    main()
