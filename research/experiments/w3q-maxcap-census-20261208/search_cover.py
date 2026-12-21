"""Constructive attack on chi(5).

Lower bound: every colour class of the collinearity graph of W(3,5) is a
partial ovoid, so it has at most mu(5) = 18 points (K1824, exact).  156 points
therefore need at least ceil(156/18) = 9 classes.

Upper bound: search for an explicit 9-partition into caps.  A partition of 156
into 9 caps with each cap <= 18 has total deficit 9*18 - 156 = 6, so the class
sizes are 18 - d_i with sum(d_i) = 6.  Any such partition exists only if
enough maximum caps are disjoint, which is why the census of 18-caps is the
right input.

Search order (most structured first):
   8 classes of 18 + 1 class of 12
   7 classes of 18 + 2 classes summing to 30
   6 classes of 18 + 3 classes summing to 48
The leftover of k maximum caps has 156 - 18k points and must split into 9 - k
caps; for 9-k = 1 that is a single cap test, for 9-k = 2 a bipartiteness test
of the induced collinearity graph, and beyond that a bounded colouring search.

By transitivity of Sp(4,5) on points we may assume the leftover contains
point 0, so only maximum caps avoiding point 0 are used in the first slots.

usage: python search_cover.py <caps18.bin> [restarts]
"""
import random
import struct
import sys

import geom

Q = 5
N = 156
WORDS = 3


def load_caps(path):
    caps = []
    with open(path, "rb") as f:
        blob = f.read()
    step = WORDS * 8
    for off in range(0, len(blob) - step + 1, step):
        w = struct.unpack_from("<3Q", blob, off)
        caps.append(w[0] | (w[1] << 64) | (w[2] << 128))
    return caps


def build_adj():
    _, adj = geom.validate(Q)
    return adj


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def is_cap(adj, S):
    for v in bits(S):
        if adj[v] & S:
            return False
    return True


def split_two(adj, L):
    """Two-colour the induced collinearity graph on L; None if impossible."""
    colour = {}
    for start in bits(L):
        if start in colour:
            continue
        colour[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in bits(adj[u] & L):
                if v in colour:
                    if colour[v] == colour[u]:
                        return None
                else:
                    colour[v] = 1 - colour[u]
                    stack.append(v)
    a = 0
    b = 0
    for v, c in colour.items():
        if c:
            a |= 1 << v
        else:
            b |= 1 << v
    return a, b


def main():
    path = sys.argv[1]
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    caps = load_caps(path)
    adj = build_adj()
    full = (1 << N) - 1
    print(f"loaded {len(caps)} caps")

    # keep only genuine caps avoiding point 0, deduplicated
    pool = []
    seen = set()
    for c in caps:
        if c & 1:
            continue
        if c in seen:
            continue
        if is_cap(adj, c):
            seen.add(c)
            pool.append(c)
    print(f"usable caps avoiding point 0: {len(pool)}")
    if not pool:
        return 1

    rng = random.Random(20261208)
    best_depth = 0
    radii = {}
    for t in range(restarts):
        chosen = []
        used = 0
        target = 8 if t % 3 else 7
        misses = 0
        while len(chosen) < target and misses < 4000:
            c = rng.choice(pool)
            if c & used:
                misses += 1
                continue
            chosen.append(c)
            used |= c
        best_depth = max(best_depth, len(chosen))
        left = full & ~used
        k = len(chosen)
        rest = 9 - k
        if rest == 1:
            if left and is_cap(adj, left):
                print("FOUND 9-colouring with 8 maximum caps and one 12-cap")
                return report(adj, chosen, [left], 9)
        elif rest == 2:
            got = split_two(adj, left)
            if got is not None:
                print(f"FOUND 9-colouring with {k} maximum caps and two caps summing to {bin(left).count('1')}")
                return report(adj, chosen, list(got), 9)
        elif rest == 3:
            for start in bits(left & ~1):
                S = 1
                for v in bits(left):
                    if v == start:
                        continue
                    if not (adj[v] & S):
                        S |= 1 << v
                got = split_two(adj, left & ~S)
                if got is not None and got[0] and got[1]:
                    print("FOUND 9-colouring with 6 maximum caps and three caps summing to 48")
                    return report(adj, chosen, [S, got[0], got[1]], 9)
        if t % 20000 == 0 and t:
            print(f"  restart {t}, best disjoint maximum caps so far {best_depth}", flush=True)
    print(f"no 9-colouring found in {restarts} restarts; best disjoint maximum caps {best_depth}")
    return 0


def report(adj, chosen, rest, k):
    classes = [c for c in chosen] + [c for c in rest if c]
    cover = 0
    for c in classes:
        assert is_cap(adj, c), "class is not a cap"
        assert not (cover & c), "classes overlap"
        cover |= c
    assert cover == (1 << N) - 1, "classes do not cover"
    print(f"verified: {len(classes)} classes, sizes {[bin(c).count('1') for c in classes]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
