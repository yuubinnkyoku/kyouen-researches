"""Independent cross-check of the maximal-partial-ovoid enumeration.

Rebuilds W(3,3), then enumerates maximal cliques of the non-collinearity
graph with Bron-Kerbosch (pivot variant) -- a different traversal from the
DFS in enumerate_maximal_partial_ovoids.py -- and directly verifies every
reported maximal set.  Also runs a branch-and-bound maximum-clique search.

Does not overwrite result.json; prints a comparison and writes
verify_independent.json in this directory.
"""
import itertools
import json
import time
from collections import Counter

MOD = 3


def canon(v):
    for x in v:
        x %= MOD
        if x == 1:
            return tuple(y % MOD for y in v)
        if x == 2:
            return tuple((2 * y) % MOD for y in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((x[i] + y[i]) % MOD for i in range(4))


def vscale(c, x):
    return tuple((c * x[i]) % MOD for i in range(4))


def build_board():
    points = sorted({canon(v) for v in itertools.product(range(MOD), repeat=4)
                     if any(v)})
    assert len(points) == 40
    pidx = {p: i for i, p in enumerate(points)}
    lines = set()
    for i in range(40):
        for j in range(i + 1, 40):
            if bform(points[i], points[j]) == 0:
                span = {pidx[canon(points[i])], pidx[canon(points[j])],
                        pidx[canon(vadd(points[i], points[j]))],
                        pidx[canon(vadd(points[i], vscale(2, points[j])))]}
                assert len(span) == 4
                lines.add(frozenset(span))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 40
    for L in lines:
        Ls = sorted(L)
        for a, b in itertools.combinations(Ls, 2):
            assert bform(points[a], points[b]) == 0
    all_mask = (1 << 40) - 1
    adj = [0] * 40
    for i in range(40):
        m = 0
        for j in range(40):
            if i != j and bform(points[i], points[j]) == 0:
                m |= 1 << j
        assert m.bit_count() == 12
        adj[i] = all_mask & ~m & ~(1 << i)
        assert adj[i].bit_count() == 27

    # Cross-check collinearity against line incidence instead of the form:
    # two distinct points are collinear iff some line contains both.
    collinear_from_lines = [0] * 40
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            collinear_from_lines[a] |= 1 << b
            collinear_from_lines[b] |= 1 << a
    for i in range(40):
        assert collinear_from_lines[i].bit_count() == 12
        assert collinear_from_lines[i] == (all_mask & ~adj[i] & ~(1 << i))
    return points, lines, adj


def main():
    t0 = time.time()
    points, lines, adj = build_board()
    pidx = {p: i for i, p in enumerate(points)}
    counts = Counter()
    maximal_sets = []

    # ---- Bron-Kerbosch with pivoting, bitset version ----
    def bk(r_size, P, X, R):
        if P == 0 and X == 0:
            counts[r_size] += 1
            if len(maximal_sets) < 3000:
                maximal_sets.append(R)
            return
        # Pivot: vertex in P|X with the largest number of neighbours in P.
        u = None
        best = -1
        ux = P | X
        while ux:
            b = ux & -ux
            ux ^= b
            v = b.bit_length() - 1
            score = (P & adj[v]).bit_count()
            if score > best:
                best = score
                u = v
        branch = P & ~adj[u]
        while branch:
            b = branch & -branch
            branch ^= b
            v = b.bit_length() - 1
            bk(r_size + 1, P & adj[v], X & adj[v], R | (1 << v))
            P &= ~(1 << v)
            X |= 1 << v

    bk(0, (1 << 40) - 1, 0, 0)

    # ---- Direct verification of every maximal set found by BK ----
    verify_ok = True
    for R in maximal_sets:
        members = [i for i in range(40) if (R >> i) & 1]
        # pairwise non-collinear
        for a, b in itertools.combinations(members, 2):
            if not ((adj[a] >> b) & 1):
                verify_ok = False
        # maximal: every point outside is collinear with some member
        union = 0
        for a in members:
            union |= ((1 << 40) - 1) & ~adj[a] & ~(1 << a)  # collinear set
        outside = ((1 << 40) - 1) & ~R
        if outside & ~union:
            verify_ok = False
    assert verify_ok, "a BK maximal set failed direct verification"

    # ---- Maximum-clique branch and bound (Tomita-style, greedy colouring) ----
    def colour_sort(P):
        # Greedy colour classes; returns vertices and their colour bounds.
        order = []
        colours = []
        uncoloured = P
        colour = 0
        while uncoloured:
            colour += 1
            avail = uncoloured
            while avail:
                b = avail & -avail
                avail ^= b
                v = b.bit_length() - 1
                order.append(v)
                colours.append(colour)
                uncoloured &= ~(1 << v)
                avail &= ~adj[v]
                avail &= uncoloured
        return order, colours

    best = [0]

    def expand(R_size, P):
        order, colours = colour_sort(P)
        for idx in range(len(order) - 1, -1, -1):
            if R_size + colours[idx] < best[0]:
                return
            v = order[idx]
            bit = 1 << v
            if not (P & bit):
                continue
            if R_size + 1 > best[0]:
                best[0] = R_size + 1
            expand(R_size + 1, P & adj[v])
            P &= ~bit

    expand(0, (1 << 40) - 1)

    # ---- Structural checks on the maximal sets ----
    incidence = {4: [0] * 40, 7: [0] * 40}
    size4_sets = set()
    for R in maximal_sets:
        members = [i for i in range(40) if (R >> i) & 1]
        k = len(members)
        for a in members:
            if k in incidence:
                incidence[k][a] += 1
        if k == 4:
            size4_sets.add(frozenset(members))
    incidence_check = {}
    for k in (4, 7):
        vals = set(incidence[k])
        incidence_check[str(k)] = sorted(vals)
        assert len(vals) == 1, (k, vals)
        assert sum(incidence[k]) == k * counts[k]

    # The size-4 maximal sets should be exactly the point sets of the
    # non-isotropic 2-spaces (each such space has 4 pairwise non-collinear
    # points, and there are 130 - 40 = 90 of them).
    anisotropic_sets = set()
    for i in range(40):
        for j in range(i + 1, 40):
            if bform(points[i], points[j]) != 0:
                span = frozenset([
                    i, j,
                    pidx[canon(vadd(points[i], points[j]))],
                    pidx[canon(vadd(points[i], vscale(2, points[j])))]])
                assert len(span) == 4
                anisotropic_sets.add(span)
    assert len(anisotropic_sets) == 90
    size4_classification = (anisotropic_sets == size4_sets)

    # ---- Compare with result.json from the primary DFS ----
    with open("result.json", encoding="utf-8") as f:
        primary = json.load(f)
    primary_counts = {int(k): v for k, v in
                      primary["maximal_by_size"].items()}
    match = dict(counts) == primary_counts

    # ---- Exhaustive check of size-4 maximality over all 4-subsets ----
    size4_total = 0
    size4_maximal = 0
    for comb in itertools.combinations(range(40), 4):
        ok = True
        for a, b in itertools.combinations(comb, 2):
            if not ((adj[a] >> b) & 1):
                ok = False
                break
        if not ok:
            continue
        size4_total += 1
        union = 0
        for a in comb:
            union |= ((1 << 40) - 1) & ~adj[a] & ~(1 << a)
        if not (((1 << 40) - 1) & ~sum((1 << v) for v in comb) & ~union):
            size4_maximal += 1

    out = {
        "bk_maximal_by_size": {str(k): counts[k] for k in sorted(counts)},
        "bk_total": sum(counts.values()),
        "primary_maximal_by_size": primary["maximal_by_size"],
        "match_primary": match,
        "direct_verification_of_all_bk_sets": verify_ok,
        "point_incidence_per_size": incidence_check,
        "size4_sets_equal_anisotropic_2space_point_sets": size4_classification,
        "max_clique_branch_and_bound": best[0],
        "size4_cliques_total": size4_total,
        "size4_maximal_direct": size4_maximal,
        "elapsed_seconds": round(time.time() - t0, 3),
    }
    print(json.dumps(out, indent=2))
    with open("verify_independent.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
    assert match, "BK counts disagree with primary DFS"
    assert best[0] == primary["max_size"]
    assert size4_maximal == counts[4]


if __name__ == "__main__":
    main()
