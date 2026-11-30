"""Scratch: identify whether Q(4,3) or its dual is W(3,3).

Builds three graphs:
  W  = naive W(3,3): points are 1-dim subspaces of F_3^4, adjacent iff
       symplectic B=0.
  Q  = parabolic quadric Q(4,3): points are isotropic 1-dim subspaces of
       F_3^5 for Q0=x0*x1+x2*x3+x4^2, adjacent iff polar B=0.
  QD = dual of Q: points are the 40 lines of Q, adjacent iff they meet.

Then tests graph isomorphism by joint colour refinement + backtracking.
This script only diagnoses the model; no enumeration yet.
"""
import itertools

P = 3


def canon(v):
    for x in v:
        x %= P
        if x == 1:
            return tuple(y % P for y in v)
        if x == 2:
            return tuple((2 * y) % P for y in v)
    raise ValueError("zero")


def bits(mask):
    while mask:
        b = mask & -mask
        mask ^= b
        yield b.bit_length() - 1


# ---------------- naive W(3,3) ----------------
def bW(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


def vadd(x, y):
    return tuple((a + b) % P for a, b in zip(x, y))


def vscale(c, x):
    return tuple((c * a) % P for a in x)


def build_W():
    pts = sorted({canon(v) for v in itertools.product(range(P), repeat=4)
                  if any(v)})
    assert len(pts) == 40
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(40):
        for j in range(i + 1, 40):
            if bW(pts[i], pts[j]) == 0:
                span = {idx[canon(pts[i])], idx[canon(pts[j])],
                        idx[canon(vadd(pts[i], pts[j]))],
                        idx[canon(vadd(pts[i], vscale(2, pts[j])))]}
                assert len(span) == 4
                lines.add(frozenset(span))
    adj = [0] * 40
    for i in range(40):
        m = 0
        for j in range(40):
            if i != j and bW(pts[i], pts[j]) == 0:
                m |= 1 << j
        adj[i] = m
    return pts, sorted(lines, key=lambda s: sorted(s)), adj


# ---------------- Q(4,3) and its dual ----------------
def Qf(x):
    return (x[0] * x[1] + x[2] * x[3] + x[4] * x[4]) % P


def bQ(x, y):
    return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]
            + 2 * x[4] * y[4]) % P


def build_Q():
    pts = sorted({canon(v) for v in itertools.product(range(P), repeat=5)
                  if any(v) and Qf(v) == 0})
    assert len(pts) == 40, len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    # lines: spans of two isotropic points whose span is totally singular
    lines = set()
    for i in range(40):
        for j in range(i + 1, 40):
            if bQ(pts[i], pts[j]) != 0:
                continue
            span = set()
            for a in range(P):
                for b in range(P):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * pts[i][k] + b * pts[j][k]) % P
                              for k in range(5))
                    assert Qf(w) == 0
                    span.add(idx[canon(w)])
            assert len(span) == 4, span
            lines.add(frozenset(span))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 40, len(lines)
    # Q point graph
    adjQ = [0] * 40
    for i in range(40):
        m = 0
        for j in range(40):
            if i != j and bQ(pts[i], pts[j]) == 0:
                m |= 1 << j
        adjQ[i] = m
    # dual graph: vertices = lines; adjacency = nonempty intersection
    line_sets = [set(L) for L in lines]
    adjD = [0] * 40
    for i in range(40):
        m = 0
        for j in range(40):
            if i != j and (line_sets[i] & line_sets[j]):
                m |= 1 << j
        adjD[i] = m
    return pts, lines, adjQ, adjD


def degrees(adj):
    return sorted({m.bit_count() for m in adj})


def srg_check(adj, v=40, k=12, lam=2, mu=4):
    ok = True
    deg_ok = all(m.bit_count() == k for m in adj)
    lam_ok = True
    mu_ok = True
    for i in range(v):
        nbrs = list(bits(adj[i]))
        for j in nbrs:
            if (adj[i] & adj[j]).bit_count() != lam:
                lam_ok = False
        non = [j for j in range(v) if j != i and not ((adj[i] >> j) & 1)]
        for j in non:
            if (adj[i] & adj[j]).bit_count() != mu:
                mu_ok = False
    return deg_ok, lam_ok, mu_ok


# ---------------- isomorphism with joint refinement ----------------
def refine(adjA, cA, adjB, cB):
    n = len(adjA)
    while True:
        sigsA = []
        sigsB = []
        for v in range(n):
            sigsA.append((cA[v], tuple(sorted(cA[u] for u in bits(adjA[v])))))
            sigsB.append((cB[v], tuple(sorted(cB[u] for u in bits(adjB[v])))))
        uniq = {}
        newA = []
        newB = []
        for s in sigsA + sigsB:
            if s not in uniq:
                uniq[s] = len(uniq)
        newA = [uniq[s] for s in sigsA]
        newB = [uniq[s] for s in sigsB]
        if len(set(newA)) == len(set(cA)) and len(set(newB)) == len(set(cB)):
            # stable iff partition unchanged; with IDs remapped this is
            # equivalent to the multiset of class sizes being unchanged
            # and no split happened.
            sizesA = sorted((sum(1 for x in newA if x == c) for c in set(newA)))
            sizesB = sorted((sum(1 for x in newB if x == c) for c in set(newB)))
            oldA = sorted((sum(1 for x in cA if x == c) for c in set(cA)))
            oldB = sorted((sum(1 for x in cB if x == c) for c in set(cB)))
            if sizesA == oldA and sizesB == oldB:
                # also verify every old class maps into one new class
                if all(newA[i] == newA[j] for i in range(n) for j in range(n)
                       if cA[i] == cA[j]) and \
                   all(newB[i] == newB[j] for i in range(n) for j in range(n)
                       if cB[i] == cB[j]):
                    cA[:] = newA
                    cB[:] = newB
                    return cA, cB
        cA[:] = newA
        cB[:] = newB


def class_sizes(c):
    from collections import Counter
    return sorted(Counter(c).values())


def iso(adjA, adjB, find=False):
    n = len(adjA)
    cA = [0] * n
    cB = [0] * n
    refine(adjA, cA, adjB, cB)
    if class_sizes(cA) != class_sizes(cB):
        return None
    if len(set(cA)) == n:
        mapping = {}
        for v in range(n):
            mapping[v] = next(u for u in range(n) if cB[u] == cA[v])
        return mapping

    from collections import defaultdict
    clsA = defaultdict(list)
    clsB = defaultdict(list)
    for i, c in enumerate(cA):
        clsA[c].append(i)
    for i, c in enumerate(cB):
        clsB[c].append(i)
    # smallest non-singleton class
    cand_colors = [c for c in clsA if len(clsA[c]) > 1]
    col = min(cand_colors, key=lambda c: len(clsA[c]))
    a = clsA[col][0]
    for b in clsB[col]:
        # individualize a<->b with fresh colour id
        fresh = max(max(cA), max(cB)) + 1
        nA = list(cA)
        nB = list(cB)
        nA[a] = fresh
        nB[b] = fresh
        refine(adjA, nA, adjB, nB)
        if class_sizes(nA) != class_sizes(nB):
            continue
        m = iso_with(adjA, nA, adjB, nB)
        if m is not None:
            return m
    return None


def iso_with(adjA, cA, adjB, cB):
    n = len(adjA)
    refine(adjA, cA, adjB, cB)
    if class_sizes(cA) != class_sizes(cB):
        return None
    if len(set(cA)) == n:
        m = {}
        for v in range(n):
            m[v] = next(u for u in range(n) if cB[u] == cA[v])
        return m
    from collections import defaultdict
    clsA = defaultdict(list)
    clsB = defaultdict(list)
    for i, c in enumerate(cA):
        clsA[c].append(i)
    for i, c in enumerate(cB):
        clsB[c].append(i)
    col = min((c for c in clsA if len(clsA[c]) > 1),
              key=lambda c: len(clsA[c]))
    a = clsA[col][0]
    for b in clsB[col]:
        fresh = max(max(cA), max(cB)) + 1
        nA = list(cA)
        nB = list(cB)
        nA[a] = fresh
        nB[b] = fresh
        m = iso_with(adjA, nA, adjB, nB)
        if m is not None:
            return m
    return None


def verify_iso(adjA, adjB, m):
    if m is None:
        return False
    return all(((adjA[i] >> j) & 1) == ((adjB[m[i]] >> m[j]) & 1)
               for i in range(len(adjA)) for j in range(len(adjA)))


def main():
    pW, lW, aW = build_W()
    pQ, lQ, aQ, aD = build_Q()
    print("W deg", degrees(aW), "Q deg", degrees(aQ), "QD deg", degrees(aD))
    print("W srg", srg_check(aW), "Q srg", srg_check(aQ), "QD srg", srg_check(aD))
    print("W lines", len(lW), "Q lines", len(lQ))

    mQ = iso(aW, aQ)
    print("W iso Q:", mQ is not None, verify_iso(aW, aQ, mQ))
    mD = iso(aW, aD)
    print("W iso QD:", mD is not None, verify_iso(aW, aD, mD))

    # Also try Q iso QD (sanity)
    mQD = iso(aQ, aD)
    print("Q iso QD:", mQD is not None, verify_iso(aQ, aD, mQD))

    if mQ is not None:
        print("MODEL CHOICE: Q(4,3) itself")
    elif mD is not None:
        print("MODEL CHOICE: dual of Q(4,3)")
    else:
        print("MODEL CHOICE: neither (debug needed)")


if __name__ == "__main__":
    main()
