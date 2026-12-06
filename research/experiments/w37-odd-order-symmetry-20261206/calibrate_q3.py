"""Calibrate the Sp(4,q) class filter at q = 3, where the whole group is enumerable.

`classify(3)` enumerates GL(4,3) similarity classes by rational canonical form and
keeps those carrying a non-degenerate invariant alternating form.  Here the same
group is generated explicitly from the 40 transvections (one per projective
direction), its element orders are counted by brute force, and the two sets of
element orders are compared.

This is the check that caught two real bugs: the order multiplier q^ceil(log_q e)
of a Jordan block had been approximated by "q if e >= 2", which is only correct
when e <= q (so it was wrong at q = 3, e = 4, and harmless at q = 7), and the
alternating-form basis was hard-coded modulo 7.
"""

import itertools
import json
import os
from collections import Counter

import sp47 as S

Q = 3
HERE = os.path.dirname(os.path.abspath(__file__))


def transvection(a, J, q=Q):
    Ja = [sum(J[i][l] * a[l] for l in range(4)) % q for i in range(4)]
    return tuple(tuple(((1 if i == j else 0) + a[i] * Ja[j]) % q for j in range(4))
                 for i in range(4))


def projective_directions(q=Q):
    out, seen = [], set()
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        for c in v:
            if c % q:
                inv = pow(c, q - 2, q)
                w = tuple((x * inv) % q for x in v)
                break
        if w not in seen:
            seen.add(w)
            out.append(w)
    return out


def closure(gens, q=Q):
    I = S.mident(4, q)
    seen = {I}
    frontier = [I]
    while frontier:
        nxt = []
        for a in frontier:
            for g in gens:
                b = S.mmul(a, g, q)
                if b not in seen:
                    seen.add(b)
                    nxt.append(b)
        frontier = nxt
    return seen


def main():
    J = S.Jmatrix(Q)
    reps = projective_directions()
    gens = [transvection(a, J) for a in reps]
    assert all(S.is_symplectic(g, J, Q) for g in gens)
    G = closure(gens)
    expected = Q ** 4 * (Q ** 2 - 1) * (Q ** 4 - 1)
    print("projective directions %d, |G| = %d, expected |Sp(4,%d)| = %d"
          % (len(reps), len(G), Q, expected))
    assert len(G) == expected

    I = S.mident(4, Q)

    def order(g):
        P, n = g, 1
        while P != I:
            P = S.mmul(P, g, Q)
            n += 1
        return n

    brute = Counter(order(g) for g in G)
    print("brute-force order spectrum:", dict(sorted(brute.items())))

    cls = S.classify(q=Q, nmax=4)
    kept = [c for c in cls if S.find_nondegenerate_invariant(c["C"], q=Q) is not None]
    pred = sorted({c["order_formula"] for c in kept})
    print("similarity classes %d, meeting Sp(4,%d) %d" % (len(cls), Q, len(kept)))
    print("predicted element orders:", pred)
    print("brute-force element orders:", sorted(brute))

    assert set(pred) == set(brute), (pred, sorted(brute))
    odd_pred = sorted(o for o in pred if o % 2)
    odd_brute = sorted(o for o in brute if o % 2)
    assert odd_pred == odd_brute, (odd_pred, odd_brute)
    print("MATCH: the class filter reproduces the full order spectrum of Sp(4,3)")
    print("odd orders:", odd_brute)

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    json.dump(dict(q=Q, group_order=len(G), classes=len(cls), sp_classes=len(kept),
                   brute_spectrum=dict(sorted(brute.items())), predicted_orders=pred,
                   odd_orders=odd_brute),
              open(os.path.join(HERE, "output", "calibrate_q3.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
