"""Exact symmetry-restricted hunt for m-ovoids of W(3,q), q = 7.

Idea
----
A union of orbits of a cyclic subgroup of Sp(4,7) is an exactly defined
subfamily: for each random symplectic matrix we compute the induced permutation
of the 400 points, its orbits, and then run a small exact DFS over *subsets of
orbits* subject to the two necessary conditions

    exactly m points on each of the q^2+1 = 50 spread lines,
    total size m(q^2+1),

and finally re-check the full 400-line condition with
geom_from_scratch.validate_ovoid.  So:

  * a hit is a certified m-ovoid (independent verification, no trust in the
    orbit machinery),
  * a miss proves only that this subfamily contains none - it is NOT evidence
    that W(3,7) has no 3-ovoid.

Everything (symplectic Gram-Schmidt, permutations, orbits, DFS) is written from
scratch; nothing is imported from elsewhere in the repository.
"""

import json
import random
import sys

import geom_from_scratch as G

Q = 7


def bform(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % Q


def matvec(M, v):
    return tuple(sum(M[i][k] * v[k] for k in range(4)) % Q for i in range(4))


J = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]


def random_symplectic(rng):
    """Random element of Sp(4,7) by symplectic Gram-Schmidt, with M^T J M = J."""
    while True:
        u1 = tuple(rng.randrange(Q) for _ in range(4))
        u2 = tuple(rng.randrange(Q) for _ in range(4))
        if not any(u1):
            continue
        b = bform(u1, u2)
        if b == 0:
            continue
        w1 = u1
        w2 = tuple((x * pow(b, -1, Q)) % Q for x in u2)      # B(w1,w2) = 1

        def proj(v):
            return tuple((v[k] - bform(v, w2) * w1[k] + bform(v, w1) * w2[k]) % Q
                         for k in range(4))

        w3 = proj(tuple(rng.randrange(Q) for _ in range(4)))
        if not any(w3):
            continue
        w4 = proj(tuple(rng.randrange(Q) for _ in range(4)))
        b34 = bform(w3, w4)
        if b34 == 0:
            continue
        w4 = tuple((x * pow(b34, -1, Q)) % Q for x in w4)
        M = [[w1[i], w2[i], w3[i], w4[i]] for i in range(4)]
        ok = all(
            sum(M[i][a] * J[i][j] * M[j][b]
                for i in range(4) for j in range(4)) % Q == J[a][b] % Q
            for a in range(4) for b in range(4))
        if ok:
            return M


def induced_permutation(M, pts, idx):
    perm = [idx[G.normalise(matvec(M, v), Q)] for v in pts]
    assert len(set(perm)) == len(perm)
    return perm


def orbits_of(perm):
    n = len(perm)
    seen = [False] * n
    orbs = []
    for s in range(n):
        if seen[s]:
            continue
        o, x = [], s
        while not seen[x]:
            seen[x] = True
            o.append(x)
            x = perm[x]
        orbs.append(o)
    return orbs


def order_of(perm, cap=20000):
    n = len(perm)
    cur = list(range(n))
    for k in range(1, cap + 1):
        cur = [perm[x] for x in cur]
        if all(cur[i] == i for i in range(n)):
            return k
    return None


def orbit_union_ovoid(orbits, block_of, nblocks, lines, q, m,
                      node_cap=3000000):
    """Exact DFS for a union of orbits with exactly m points per spread block."""
    counts = []
    for o in orbits:
        c = [0] * nblocks
        for p in o:
            c[block_of[p]] += 1
        counts.append(c)
    k = len(orbits)
    target = m * (q * q + 1)
    need = [m] * nblocks
    take = [False] * k
    nodes = [0]
    chosen = []
    # most "block-focused" orbits first
    order = sorted(range(k), key=lambda i: -sum(1 for x in counts[i] if x))

    # suffix sums of per-orbit maximum contribution to each block, for pruning
    suffix = [None] * (k + 1)
    suffix[k] = [0] * nblocks
    for pos in range(k - 1, -1, -1):
        c = counts[order[pos]]
        suffix[pos] = [suffix[pos + 1][b] + c[b] for b in range(nblocks)]

    def rec(pos, remaining):
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError("node cap")
        if pos == k:
            if remaining == 0 and all(x == 0 for x in need):
                return list(chosen)
            return None
        # prune: deficits can still be met?
        suf = suffix[pos]
        if any(suf[b] < need[b] for b in range(nblocks)):
            return None
        if sum(suf) < remaining:
            return None
        i = order[pos]
        c = counts[i]
        s = sum(c)
        if s <= remaining and all(c[b] <= need[b] for b in range(nblocks)):
            for b in range(nblocks):
                need[b] -= c[b]
            chosen.append(i)
            r = rec(pos + 1, remaining - s)
            if r is not None:
                return r
            chosen.pop()
            for b in range(nblocks):
                need[b] += c[b]
        return rec(pos + 1, remaining)

    try:
        sel = rec(0, target)
    except RuntimeError:
        return None, nodes[0]
    if sel is None:
        return None, nodes[0]
    pts = sorted(p for i in sel for p in orbits[i])
    val = G.validate_ovoid(pts, lines, m, q)
    return (pts if val["is_m_ovoid"] else None), nodes[0]


def setup():
    pts, lines = G.build_isotropic_lines(Q)
    idx = {p: i for i, p in enumerate(pts)}
    inc = G.incidence(len(pts), lines)
    spread, _ = G.build_spread(len(pts), lines, inc, Q)
    block_of = {}
    for bi, li in enumerate(spread):
        for p in lines[li]:
            block_of[p] = bi
    return pts, lines, idx, spread, block_of, len(spread)


def main(m=3, trials=200, seed=20261204, max_orbits=40):
    pts, lines, idx, spread, block_of, nblocks = setup()
    rng = random.Random(seed)
    rows = []
    hits = 0
    for t in range(trials):
        M = random_symplectic(rng)
        perm = induced_permutation(M, pts, idx)
        orbs = orbits_of(perm)
        k = len(orbs)
        if k > max_orbits:
            rows.append({"trial": t, "n_orbits": k, "skipped": "too many orbits"})
            continue
        found, nodes = orbit_union_ovoid(orbs, block_of, nblocks, lines, Q, m)
        rows.append({"trial": t, "order": order_of(perm), "n_orbits": k,
                     "dfs_nodes": nodes, "found": found is not None})
        if found:
            hits += 1
            with open("runs/m%d_symmetric_witness.json" % m, "w",
                      encoding="utf-8") as f:
                json.dump(sorted(found), f)
            print("trial %d: FOUND m=%d ovoid, %d points, orbits %d"
                  % (t, m, len(found), k), flush=True)
        elif t % 10 == 0:
            print("trial %3d: order %-5s orbits %2d dfs_nodes %8d -> none"
                  % (t, rows[-1].get("order"), k, nodes), flush=True)
    with open("runs/symmetry_hunt_m%d.json" % m, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1)
    tested = [r for r in rows if "found" in r]
    print("m=%d: %d trials, %d actually searched, %d hits"
          % (m, len(rows), len(tested), hits))
    return 0 if hits else 1


if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    sys.exit(main(m, trials))
