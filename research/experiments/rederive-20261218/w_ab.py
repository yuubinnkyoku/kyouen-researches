"""Independent re-derivation of CLAIM A and CLAIM B.  No repository modules are imported.

Model (as stated in the claim):  NS = Z^7, basis (l, e_1..e_6), x.x = x_0^2 - sum_{i>=1} x_i^2.

For a permutation g of the 27 lines, the linear map U with U(line_i) = line_{g(i)} is unique
whenever the 27 line classes span NS over Q.  Take any 7 line classes forming a Q-basis, put
them as the rows of B (7x7) and their images as the rows of B'.  Then B' = B U^T, hence
    U^T = B^{-1} B'   and   tr(g) := tr(U) = tr(B^{-1} B').
The trace is computed from the integer matrix D * B^{-1} B' (D = common denominator) and is
cross-checked (a) against a second, different basis, (b) against the explicit 7x7 matrix U on
all 27 lines, (c) against explicit matrix powers for the class representatives, and
(d) against the closed-form trace 5 of the 36 reflections.
"""

import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm

# ---------------------------------------------------------------- lattice  ------------
def dot(a, b):
    t = a[0] * b[0]
    for i in range(1, 7):
        t -= a[i] * b[i]
    return t


def line_classes():
    out = []
    for i in range(1, 7):                     # E_i = e_i
        v = [0] * 7
        v[i] = 1
        out.append(tuple(v))
    for i in range(1, 7):                     # L_ij = l - e_i - e_j
        for j in range(i + 1, 7):
            v = [0] * 7
            v[0] = 1
            v[i] = -1
            v[j] = -1
            out.append(tuple(v))
    for i in range(1, 7):                     # C_i = 2l - sum_{j != i} e_j
        v = [0] * 7
        v[0] = 2
        for j in range(1, 7):
            if j != i:
                v[j] = -1
        out.append(tuple(v))
    return out


LINES = line_classes()
LINE_INDEX = {v: i for i, v in enumerate(LINES)}
H = (3,) + (-1,) * 6


def meet_stats():
    n = len(LINES)
    meet = [[dot(a, b) for b in LINES] for a in LINES]
    deg = {sum(1 for j in range(n) if j != i and meet[i][j] == 1) for i in range(n)}
    lam, mu = set(), set()
    for i in range(n):
        for j in range(i + 1, n):
            common = sum(1 for k in range(n) if meet[i][k] == 1 and meet[j][k] == 1)
            (lam if meet[i][j] == 1 else mu).add(common)
    return {"n": n, "distinct_lines": len(set(LINES)),
            "diagonal": sorted({meet[i][i] for i in range(n)}),
            "off_diagonal": sorted({meet[i][j] for i in range(n) for j in range(n) if i != j}),
            "degrees": sorted(deg), "lambda": sorted(lam), "mu": sorted(mu)}


# ---------------------------------------------------------------- roots  --------------
def roots():
    """All vectors of square -2 orthogonal to h.

    Completeness of the box [-2,2]^7: write alpha = (a; b_1..b_6).  The two conditions are
    a^2 + 2 = sum b_i^2 and sum b_i = -3a.  By Cauchy-Schwarz sum b_i^2 >= (sum b_i)^2/6, so
    a^2 + 2 >= 9a^2/6 = 1.5 a^2, giving a^2 <= 4, i.e. |a| <= 2; then b_i^2 <= a^2 + 2 <= 6.
    """
    out = []
    for a in range(-2, 3):
        for rest in itertools.product(range(-2, 3), repeat=6):
            v = (a,) + rest
            if dot(v, H) != 0:
                continue
            if dot(v, v) != -2:
                continue
            out.append(v)
    return sorted(set(out))


def reflect(v, alpha):
    c = dot(v, alpha)
    return tuple(v[k] + c * alpha[k] for k in range(7))


def perm_of_map(fn):
    out = []
    for v in LINES:
        w = fn(v)
        if w not in LINE_INDEX:
            return None
        out.append(LINE_INDEX[w])
    return tuple(out)


# ---------------------------------------------------------------- permutation group -----
def compose(p, q):
    """(p o q)[i] = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    out = [0] * len(p)
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def closure(gens):
    n = len(gens[0])
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = tuple(g[x[i]] for i in range(n))
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return seen


def generators_and_group(target=51840):
    rs = roots()
    rset = set(rs)
    simples = []
    for i in range(1, 6):
        v = [0] * 7
        v[i] = 1
        v[i + 1] = -1
        assert tuple(v) in rset, "e_i - e_{i+1} missing from the root set"
        simples.append(tuple(v))
    extras = [a for a in rs if a[0] == 1] + [a for a in rs if a[0] == 2]
    chosen = list(simples)
    gens = [perm_of_map(lambda v, al=a: reflect(v, al)) for a in chosen]
    k = 0
    while True:
        group = closure([g for g in gens if g is not None])
        if len(group) == target or k >= len(extras):
            break
        chosen.append(extras[k])
        gens.append(perm_of_map(lambda v, al=extras[k]: reflect(v, al)))
        k += 1
    return chosen, gens, group


# ---------------------------------------------------------------- exact linear algebra --
def inverse_matrix(A):
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] +
         [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            raise ValueError("singular matrix")
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(2 * n)]
    return [row[n:] for row in M]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def rank_rows(rows):
    if not rows:
        return 0
    m = [list(map(Fraction, r)) for r in rows]
    ncol = len(m[0])
    rank = 0
    for c in range(ncol):
        piv = next((r for r in range(rank, len(m)) if m[r][c] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        pv = m[rank][c]
        m[rank] = [x / pv for x in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][c] != 0:
                f = m[r][c]
                m[r] = [m[r][k] - f * m[rank][k] for k in range(ncol)]
        rank += 1
    return rank


def choose_basis():
    basis = []
    for idx in range(27):
        if rank_rows([LINES[i] for i in basis] + [LINES[idx]]) > len(basis):
            basis.append(idx)
        if len(basis) == 7:
            break
    return basis


class TraceOracle(object):
    """tr of the unique linear map U with U(line_i) = line_{perm(i)}."""

    def __init__(self, basis):
        self.basis = basis
        B = [[Fraction(LINES[i][k]) for k in range(7)] for i in basis]
        Binv = inverse_matrix(B)
        # tr(B^{-1} B') = sum_j sum_i Binv[i][j] * line_{perm(basis[j])}[i]
        w = [[sum(Binv[i][j] * LINES[ln][i] for i in range(7)) for ln in range(27)]
             for j in range(7)]
        den = 1
        for row in w:
            for x in row:
                den = lcm(den, x.denominator)
        self.den = den
        self.W = [[int(x * den) for x in row] for row in w]

    def trace(self, perm):
        num = sum(self.W[j][perm[self.basis[j]]] for j in range(7))
        if num % self.den != 0:
            raise ValueError("non-integral trace")
        return num // self.den


def U_transpose(perm, basis):
    B = [[Fraction(LINES[i][k]) for k in range(7)] for i in basis]
    Bp = [[Fraction(LINES[perm[i]][k]) for k in range(7)] for i in basis]
    return matmul(inverse_matrix(B), Bp)


# ---------------------------------------------------------------- group data ------------
def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    parts = []
    for i in range(n):
        if seen[i]:
            continue
        j, ln = i, 0
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            ln += 1
        parts.append(ln)
    return tuple(sorted(parts, reverse=True))


def order_of(perm):
    o = 1
    for p in cycle_type(perm):
        o = o * p // gcd(o, p)
    return o


def conjugate_classes(group, gens):
    parent = {g: g for g in group}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    ginv = [(g, inverse(g)) for g in gens]
    for g in group:
        for s, sinv in ginv:
            # s g s^{-1}
            c = tuple(s[g[sinv[i]]] for i in range(27))
            union(g, c)
    buckets = defaultdict(list)
    for g in group:
        buckets[find(g)].append(g)
    return list(buckets.values())


def main():
    out = {}
    out["meet_graph"] = meet_stats()
    rs = roots()
    out["roots"] = len(rs)

    # every root gives a reflection that permutes the 27 lines and the 72 roots
    rset = set(rs)
    bad = [a for a in rs if perm_of_map(lambda v, al=a: reflect(v, al)) is None]
    out["reflections_not_permuting_lines"] = len(bad)
    out["reflections_not_preserving_roots"] = sum(
        1 for a in rs if any(reflect(r, a) not in rset for r in rs))

    basis = choose_basis()
    out["basis_lines"] = basis
    out["basis_rank"] = rank_rows([LINES[i] for i in basis])
    oracle = TraceOracle(basis)
    # second, deliberately different basis (greedy from the other end) for an independent
    # trace value
    scrambled = []
    order_try = list(range(26, -1, -1))
    for idx in order_try:
        if rank_rows([LINES[i] for i in scrambled] + [LINES[idx]]) > len(scrambled):
            scrambled.append(idx)
        if len(scrambled) == 7:
            break
    oracle2 = TraceOracle(scrambled)
    out["alt_basis_lines"] = scrambled

    chosen_roots, gens, group = generators_and_group()
    out["generators"] = [list(a) for a in chosen_roots]
    out["group_order"] = len(group)
    glist = sorted(group)

    # ---- trace cross-checks ----
    # (a) two bases agree; (d) the 36 reflections have trace 5
    mism = 0
    for g in glist:
        if oracle.trace(g) != oracle2.trace(g):
            mism += 1
    out["two_basis_trace_mismatches"] = mism
    refl_perms = {perm_of_map(lambda v, al=a: reflect(v, al)) for a in rs}
    out["distinct_reflections"] = len(refl_perms)
    out["reflection_traces"] = sorted({oracle.trace(p) for p in refl_perms})

    # (b) the explicit matrix U maps every line correctly, for a sample of elements
    sample = glist[::max(1, len(glist) // 60)]
    badU = 0
    for g in sample:
        M = U_transpose(g, basis)
        for ln in range(27):
            for k in range(7):
                if sum(Fraction(LINES[ln][i]) * M[i][k] for i in range(7)) != LINES[g[ln]][k]:
                    badU += 1
    out["U_matrix_line_check_failures"] = badU
    out["U_matrix_sample_size"] = len(sample)

    # ---- conjugacy classes ----
    classes = conjugate_classes(group, gens)
    rows = []
    for members in classes:
        rep = members[0]
        ps = []
        cur = rep
        for _ in range(4):
            ps.append(oracle.trace(cur))
            cur = compose(rep, cur)
        rows.append({"order": order_of(rep),
                     "cycle_type": list(cycle_type(rep)),
                     "trace": ps[0],
                     "power_sums": ps,
                     "size": len(members),
                     "rep": list(rep)})
    rows.sort(key=lambda r: (r["order"], r["trace"], -r["size"], r["cycle_type"]))

    # (c) explicit matrix powers for each class representative
    power_mismatch = []
    for r in rows:
        perm = tuple(r["rep"])
        M = U_transpose(perm, basis)
        U = [[M[j][i] for j in range(7)] for i in range(7)]       # U = (U^T)^T
        A = [row[:] for row in U]
        for k in range(1, 5):
            tr_mat = sum(A[i][i] for i in range(7))
            if tr_mat != r["power_sums"][k - 1]:
                power_mismatch.append([r["order"], k, str(tr_mat), r["power_sums"][k - 1]])
            A = matmul(A, U)
    out["matrix_power_mismatches"] = power_mismatch

    out["class_count"] = len(rows)
    out["class_size_sum"] = sum(r["size"] for r in rows)
    out["classes"] = rows

    # ---- CLAIM A: trace multiset over all 51840 elements ----
    hist = Counter(oracle.trace(g) for g in glist)
    out["trace_histogram"] = {str(k): hist[k] for k in sorted(hist)}
    out["trace_histogram_total"] = sum(hist.values())
    out["trace_values"] = sorted(hist)
    out["has_trace_6"] = 6 in hist

    # ---- CLAIM B: distinct prefixes of (t_1, ..., t_k) ----
    prefixes = {}
    for k in range(1, 8):
        prefixes[str(k)] = len({tuple(r["power_sums"][:k]) for r in rows})
    out["distinct_prefixes"] = prefixes
    # collisions at k = 3
    coll = {}
    for r in rows:
        coll.setdefault(tuple(r["power_sums"][:3]), []).append(r)
    out["k3_collisions"] = [
        {"prefix": list(key),
         "classes": [{"order": c["order"], "cycle_type": c["cycle_type"],
                      "trace": c["trace"], "power_sums": c["power_sums"],
                      "size": c["size"]} for c in grp]}
        for key, grp in sorted(coll.items()) if len(grp) > 1]
    # collisions at k = 2 (for completeness)
    coll2 = {}
    for r in rows:
        coll2.setdefault(tuple(r["power_sums"][:2]), []).append(r)
    out["k2_collision_groups"] = sum(1 for v in coll2.values() if len(v) > 1)
    out["k2_collisions"] = [
        {"prefix": list(key),
         "classes": [{"order": c["order"], "cycle_type": c["cycle_type"],
                      "power_sums": c["power_sums"]} for c in grp]}
        for key, grp in sorted(coll2.items()) if len(grp) > 1]

    # claim A reference multiset
    claimed = {-2: 80, -1: 3465, 0: 11664, 1: 20820, 2: 13104, 3: 2430, 4: 240, 5: 36, 7: 1}
    out["claimA_match"] = all(hist.get(k, 0) == v for k, v in claimed.items()) and \
        set(hist) == set(claimed)
    out["claimB_prefix_match"] = (prefixes["1"] == 9 and prefixes["2"] == 19 and
                                 prefixes["3"] == 24 and prefixes["4"] == 25)
    return out


if __name__ == "__main__":
    data = main()
    print("meet graph:", data["meet_graph"])
    print("roots:", data["roots"], "reflections not permuting lines:",
          data["reflections_not_permuting_lines"], "not preserving roots:",
          data["reflections_not_preserving_roots"])
    print("basis:", data["basis_lines"], "rank", data["basis_rank"],
          "| alt basis:", data["alt_basis_lines"])
    print("group order:", data["group_order"])
    print("trace cross-checks: two-basis mismatches", data["two_basis_trace_mismatches"],
          "| U-matrix failures", data["U_matrix_line_check_failures"],
          "| matrix-power mismatches", data["matrix_power_mismatches"])
    print("distinct reflections:", data["distinct_reflections"],
          "traces", data["reflection_traces"])
    print()
    print("%-5s %-3s %-22s %5s  %s" % ("order", "t1", "cycle type (27 lines)",
                                       "size", "power sums t1..t4"))
    for r in data["classes"]:
        print("%-5d %-3d %-22s %5d  %s" % (
            r["order"], r["trace"],
            str(tuple(r["cycle_type"])), r["size"], r["power_sums"]))
    print()
    print("classes:", data["class_count"], "size sum:", data["class_size_sum"])
    print("trace histogram:", data["trace_histogram"])
    print("total elements:", data["trace_histogram_total"], "values:", data["trace_values"],
          "6 present:", data["has_trace_6"])
    print("CLAIM A multiset match:", data["claimA_match"])
    print()
    print("distinct prefixes:", data["distinct_prefixes"])
    print("CLAIM B prefix match:", data["claimB_prefix_match"])
    print("k=3 collisions:", json.dumps(data["k3_collisions"], indent=1))
    print("k=2 collision groups:", data["k2_collision_groups"])
    print("k=2 collisions:", json.dumps(data["k2_collisions"], indent=1))
    with open("out_ab.json", "w") as fh:
        json.dump(data, fh, indent=1, default=str)
