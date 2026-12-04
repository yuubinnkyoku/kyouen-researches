"""Order-25 orbit test for 3-ovoids of W(3,7).

Round 10 enumerated unions of three orbits of a *Singer cycle of order 50*
(C(8,3) = 56 candidates): every union had plane numbers exactly {17,24} and none
was a 3-ovoid.  A group element of order 25 acts with sixteen orbits of size 25
instead of eight of size 50, so a 25-invariant 3-ovoid would be a union of six
of sixteen orbits -- C(16,6) = 8008 candidates, a strictly finer family whose
members are *not* covered by the order-50 test.

Positive control: a union of four orbits (C(16,4) = 1820) should produce
2-ovoids, since the stored 4-partition exists.
"""

from __future__ import annotations

import itertools
import random
import sys
from typing import List, Sequence, Tuple

from geom import FORMS, Geometry


def bilinear(M, u, v, q):
    s = 0
    for a in range(4):
        for b in range(4):
            s += u[a] * M[a][b] * v[b]
    return s % q


def build_symplectic(rng, q, M) -> List[List[int]]:
    """Random symplectic matrix (as a list of 4 columns in coordinates)."""
    def B(u, v):
        return bilinear(M, u, v, q)

    def rand_vec():
        while True:
            v = tuple(rng.randrange(q) for _ in range(4))
            if any(v):
                return v

    while True:
        v1 = rand_vec()
        cands = [v for v in itertools.product(range(q), repeat=4) if B(v1, v) == 1]
        if not cands:
            continue
        v2 = rng.choice(cands)
        # v3 outside span(v1,v2) and orthogonal to both
        for _ in range(200):
            v3 = rand_vec()
            if B(v1, v3) or B(v2, v3):
                continue
            if any(a for a in v3):
                pass
            # independence check via rank of the 2x3 ... just test span membership
            in_span = False
            for s in range(q):
                for t in range(q):
                    w = tuple((s * v1[i] + t * v2[i]) % q for i in range(4))
                    if w == v3:
                        in_span = True
                        break
                if in_span:
                    break
            if in_span:
                continue
            # v4 with B(v3,v4)=1, B(v1,v4)=B(v2,v4)=0
            for w in itertools.product(range(q), repeat=4):
                if B(v1, w) or B(v2, w) or B(v3, w) != 1:
                    continue
                return [v1, v2, v3, w]
    raise RuntimeError("unreachable")


def mat_mul(A, B, q):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]


def mat_apply(A, v, q):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) % q for i in range(4))


def order_of(A, q, limit=200):
    I = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    cur = [row[:] for row in A]
    for n in range(1, limit):
        if cur == I:
            return n
        cur = mat_mul(cur, A, q)
    return None


def normalise(v, q):
    """Scale to first nonzero coordinate 1 (the labelling used by all_points)."""
    f = next(c for c in v if c)
    iv = pow(f, q - 2, q)
    return tuple((c * iv) % q for c in v)


def orbits_of(A, G, q):
    seen = [False] * len(G.points)
    out = []
    for p in range(len(G.points)):
        if seen[p]:
            continue
        orb = []
        cur = G.points[p]
        while True:
            j = G.index[cur]
            if seen[j]:
                break
            seen[j] = True
            orb.append(j)
            cur = normalise(mat_apply(A, cur, q), q)
        out.append(orb)
    return out


def mask_of(orb):
    m = 0
    for p in orb:
        m |= 1 << p
    return m


def search(q: int, m_orbits: int, count: int, seed: int = 0) -> dict:
    rng = random.Random(seed)
    G = Geometry(q, FORMS["01+23"])
    line_masks = [sum(1 << p for p in L) for L in G.lines]
    target = m_orbits * 25

    tried_elements = 0
    for _ in range(400):
        A = build_symplectic(rng, q, G.M)
        if order_of(A, q) != 25:
            continue
        tried_elements += 1
        orbs = orbits_of(A, G, q)
        if len(orbs) != 16 or any(len(o) != 25 for o in orbs):
            continue
        om = [mask_of(o) for o in orbs]
        hits = []
        tested = 0
        for combo in itertools.combinations(range(16), m_orbits):
            tested += 1
            mask = 0
            for i in combo:
                mask |= om[i]
            assert mask.bit_count() == target
            ok = True
            for lm in line_masks:
                if (mask & lm).bit_count() != m_orbits:
                    ok = False
                    break
            if ok:
                hits.append(list(combo))
        return {"q": q, "m": m_orbits, "element_order": 25, "orbits": 16,
                "tested": tested, "hits": hits, "elements_seen": tried_elements}
    return {"q": q, "m": m_orbits, "error": "no element of order 25 with 16 orbits of 25"}


def main(argv) -> int:
    cases = [(2, 4), (3, 6)]
    for m, k in cases:
        res = search(7, k, 0)
        tag = "m=%d (%d orbits of 25)" % (m, k)
        if "error" in res:
            print(tag, "ERROR", res["error"])
            continue
        print("%s: tested %d unions, %d valid m-ovoid(s)"
              % (tag, res["tested"], len(res["hits"])), flush=True)
        if res["hits"]:
            print("   first hits:", res["hits"][:5])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
