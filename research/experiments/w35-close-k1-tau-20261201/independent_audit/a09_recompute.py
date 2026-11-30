"""Independent recomputations for the five-item audit.

1. Doily GQ(2,2) built from K6 edges / perfect matchings: incidence rank and
   full CIS enumeration (t = 0..3).
2. W(3,5) built from F_5^4 and the alternating form: 156 points / 156 lines,
   exact rational rank of the incidence matrix (expect 91), 2-ovoid
   certificate re-verified, plane moments, and t3 over ALL PG(3,5) lines.
3. t3 closed form vs the moment definition for (q,m) = (5,2) and (7,3);
   integrality of the closed form for q = 3..60 and all m.
4. K1476 census / polynomials / 36-vs-35 classes / 8192 ratio / 21 days.

Read-only; prints results only.
"""
import itertools
import json
import os
from fractions import Fraction
from functools import lru_cache

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
RESULTS = {}


def rec(key, value):
    RESULTS[key] = value
    print(f"{key}: {value}")


# ---------------------------------------------------------------- doily
def doily():
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]

    def matchings(vertices):
        if not vertices:
            yield []
            return
        a = vertices[0]
        for k in range(1, len(vertices)):
            b = vertices[k]
            rest = vertices[1:k] + vertices[k + 1:]
            for m in matchings(rest):
                yield [(a, b)] + m

    lines = []
    for m in matchings(list(range(6))):
        lines.append([edges.index(e) for e in m])
    assert len(lines) == 15 and all(len(L) == 3 for L in lines)
    A = [[1 if p in L else 0 for p in range(15)] for L in lines]

    # exact rank over Q
    def rank_q(M):
        M = [[Fraction(x) for x in row] for row in M]
        r = 0
        rows, cols = len(M), len(M[0])
        for c in range(cols):
            piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            pv = M[r][c]
            M[r] = [x / pv for x in M[r]]
            for i in range(rows):
                if i != r and M[i][c] != 0:
                    f = M[i][c]
                    M[i] = [a - f * b for a, b in zip(M[i], M[r])]
            r += 1
        return r

    rank = rank_q(A)
    # GQ axioms
    pair_on = [0] * (15 * 15)
    for p in range(15):
        for q in range(p + 1, 15):
            pair_on[p * 15 + q] = sum(1 for L in lines if p in L and q in L)
    max_pair_on = max(pair_on)
    n_collinear_pairs = sum(1 for x in pair_on if x == 1)
    counts = {}
    for t in range(0, 4):
        n = 0
        for mask in range(1 << 15):
            if all(sum((mask >> p) & 1 for p in L) == t for L in lines):
                n += 1
        counts[t] = n
    rec("doily.rank_A", rank)
    rec("doily.corank", 15 - rank)
    rec("doily.max_pair_on_lines", max_pair_on)
    rec("doily.n_collinear_pairs", n_collinear_pairs)
    rec("doily.cis_counts", counts)
    rec("doily.cis", [t for t in sorted(counts) if counts[t] > 0])


# ---------------------------------------------------------------- W(3,q)
class GF:
    def __init__(self, p):
        self.p = p

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))

    def scal(self, s, a):
        return tuple((s * x) % self.p for x in a)

    def mul(self, s, a):
        return self.scal(s, a)

    def B(self, a, b):
        return (a[0] * b[1] - a[1] * b[0] + a[2] * b[3] - a[3] * b[2]) % self.p

    def canon(self, v):
        v = tuple(x % self.p for x in v)
        if all(x == 0 for x in v):
            return None
        for x in v:
            if x != 0:
                inv = pow(x, -1, self.p)
                return tuple((y * inv) % self.p for y in v)


def w3q(p):
    F = GF(p)
    pts = sorted({F.canon(v) for v in itertools.product(range(p), repeat=4) if any(v)})
    pid = {v: i for i, v in enumerate(pts)}
    assert len(pts) == (p ** 4 - 1) // (p - 1)

    # all 2-dim subspaces (PG lines), canonical key = frozenset of points
    spaces = {}
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            span = set()
            for s in range(p):
                for t in range(p):
                    if s == 0 and t == 0:
                        continue
                    span.add(pid[F.canon(F.add(F.scal(s, a), F.scal(t, b)))])
            spaces[frozenset(span)] = span
    lines2 = sorted((sorted(s) for s in spaces.values()), key=lambda L: L[0])
    iso = [L for L in lines2 if all(F.B(pts[L[i]], pts[L[j]]) == 0
                                   for i in range(len(L)) for j in range(i + 1, len(L)))]
    rec(f"W(3,{p}).n_points", len(pts))
    rec(f"W(3,{p}).n_PG_lines_2spaces", len(lines2))
    rec(f"W(3,{p}).n_isotropic_lines", len(iso))
    rec(f"W(3,{p}).line_sizes_isotropic", sorted({len(L) for L in iso}))
    rec(f"W(3,{p}).point_degrees_isotropic",
        sorted({sum(1 for L in iso if x in L) for x in range(len(pts))}))

    # hyperplanes = p^perp
    perp = {}
    for pi in range(len(pts)):
        perp[pi] = [x for x in range(len(pts)) if F.B(pts[pi], pts[x]) == 0]
    rec(f"W(3,{p}).n_hyperplanes", len({frozenset(v) for v in perp.values()}))

    A = [[1 if q in L else 0 for q in range(len(pts))] for L in iso]

    def rank_q(M):
        M = [[Fraction(x) for x in row] for row in M]
        r = 0
        rows, cols = len(M), len(M[0])
        for c in range(cols):
            piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            pv = M[r][c]
            M[r] = [x / pv for x in M[r]]
            for i in range(rows):
                if i != r and M[i][c] != 0:
                    f = M[i][c]
                    M[i] = [a - f * b for a, b in zip(M[i], M[r])]
            r += 1
        return r

    rank = rank_q(A)
    rec(f"W(3,{p}).rank_incidence_Q", rank)
    rec(f"W(3,{p}).corank", len(pts) - rank)
    return F, pts, pid, iso, perp, lines2


def w35_checks():
    F, pts, pid, iso, perp, lines2 = w3q(5)
    # explicit 2-ovoid certificate
    cert = json.load(open(os.path.join(
        ROOT, "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"),
        encoding="utf-8"))
    S = cert["points"]
    rec("w35.cert.size", len(S))
    hist = {}
    for L in iso:
        c = sum(1 for q in L if q in S)
        hist[c] = hist.get(c, 0) + 1
    rec("w35.cert.line_histogram", hist)
    # plane intersections (p^perp)
    ph = {}
    for p in range(156):
        c = sum(1 for q in perp[p] if q in S)
        ph[c] = ph.get(c, 0) + 1
    rec("w35.cert.plane_histogram", ph)
    rec("w35.cert.sum_C_plane_3",
        sum(v * (c * (c - 1) * (c - 2) // 6) for c, v in ph.items()))
    # t3 over ALL PG(3,5) lines (2-spaces), including non-isotropic
    t3 = 0
    ih = {}
    for L in lines2:
        c = sum(1 for q in L if q in S)
        ih[c] = ih.get(c, 0) + 1
        t3 += c * (c - 1) * (c - 2) // 6
    rec("w35.cert.intersections_all_2spaces", ih)
    rec("w35.cert.t3_all_PG_lines", t3)
    # non-isotropic 2-spaces and the published intersection histogram
    iso_keys = {frozenset(L) for L in iso}
    noniso = [L for L in lines2 if frozenset(L) not in iso_keys]
    nh = {}
    for L in noniso:
        c = sum(1 for q in L if q in S)
        nh[c] = nh.get(c, 0) + 1
    rec("w35.n_nonisotropic_2spaces", len(noniso))
    rec("w35.cert.nonisotropic_intersection_histogram", nh)


# ---------------------------------------------------------------- t3
def k1k2(q, m):
    return 1 + (q + 1) * (m - 1), m * (q + 1)


def t3_definition(q, m):
    if m == 0:
        return Fraction(0)
    n = m * (q * q + 1)
    k1, k2 = k1k2(q, m)
    planes = q ** 3 + q ** 2 + q + 1
    if not (0 <= k1 <= q * q + q + 1 and 0 <= k2 <= q * q + q + 1):
        return None
    if n > planes:
        return None
    total = n * (k1 * (k1 - 1) * (k1 - 2) // 6) + \
        (planes - n) * (k2 * (k2 - 1) * (k2 - 2) // 6)
    num = total - n * (n - 1) * (n - 2) // 6
    return Fraction(num, q)


def t3_closed(q, m):
    return Fraction(m * (m - 1) * (q - 1) * (q * q + 1) *
                    (m * q - m + q + 2), 6)


# ---------------------------------------------------------------- main
doily()

print()
print("== W(3,5)")
w35_checks()

print()
print("== t3 closed form vs definition")
for q, m in ((5, 2), (7, 3)):
    d = t3_definition(q, m)
    c = t3_closed(q, m)
    rec(f"t3({q},{m}).definition", d)
    rec(f"t3({q},{m}).closed_form", c)
    rec(f"t3({q},{m}).equal", d == c)
    rec(f"t3({q},{m}).k1_k2", k1k2(q, m))

bad = []
for q in range(3, 61):
    for m in range(0, q + 2):
        c = t3_closed(q, m)
        if c.denominator != 1:
            bad.append((q, m, str(c)))
rec("t3.integrality_q3_to_60_all_m.failures", bad)
rec("t3.integrality_q3_to_60_all_m.count_pairs", sum(q + 2 for q in range(3, 61)))

# closed form vs definition where the 2-valued model applies (m <= q)
mism = []
for q in range(3, 31):
    for m in range(0, q + 1):
        d = t3_definition(q, m)
        c = t3_closed(q, m)
        if d is None or d != c:
            mism.append((q, m, str(d), str(c)))
rec("t3.definition_vs_closed_form_q3_to_30_m0_to_q.mismatches", mism[:10])
rec("t3.definition_vs_closed_form_q3_to_30_m0_to_q.count", len(mism))

print()
print("== K1476 arithmetic")
N3 = 605800000
N2 = 4950000
rec("census.sum", 1 + 0 + N2 + N3 + N2 + 0 + 1)
rec("census.P5_1", 1 + N2 + N3 + N2 + 1)
rec("census.P2_1", 1 + 6 + 6 + 1)
rec("census.P3_1", 1 + 432 + 1)
rec("census.P4_1", 1 + 120 + 28800 + 28800 + 120 + 1)
rec("census.N3_over_2", Fraction(N3, 2))
rec("census.N3_equals_2_times_through_p", N3 == 2 * 302900000)
rec("census.N2_equals_3_times_through_p", N2 == 3 * 1650000)
rec("ratio.N3_over_8192", float(Fraction(N3, 8192)))
rec("ratio.N3_over_8192_exact", str(Fraction(N3, 8192)))
rec("ratio.8192_over_N3_percent", float(Fraction(8192, N3) * 100))
rec("ratio.N3_over_8192_rounded", round(N3 / 8192))
rec("days.3ms_census", N3 * 0.003 / 86400)
rec("days.3ms_through_p", 302900000 * 0.003 / 86400)
rec("days.3ms_census_exact_s", N3 * 0.003)
rec("types.36_incl_zero", None)
pairs = list(range(3, 6))
rec("poly.q2", [1, 6, 6, 1])
rec("poly.q3", [1, 0, 432, 0, 1])
rec("poly.q4", [1, 120, 28800, 28800, 120, 1])
rec("poly.q5", [1, 0, N2, N3, N2, 0, 1])
rec("poly.q4_sum", sum([1, 120, 28800, 28800, 120, 1]))

# K1476 36-types claim from the artifact
d = json.load(open(os.path.join(
    ROOT, "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json"),
    encoding="utf-8"))
dist = {int(k): v for k, v in d["per_config_count_distribution"].items()}
rec("types.distinct_incl_zero", len(dist))
rec("types.nonzero", len([k for k in dist if k != 0]))
rec("types.min_nonzero", min(k for k in dist if k != 0))
rec("types.max_nonzero", max(k for k in dist if k != 0))
rec("types.mean", sum(k * v for k, v in dist.items()) / sum(dist.values()))
rec("types.zero_count", dist.get(0))
rec("types.total_weight", sum(dist.values()))

# moment_sieve rows: flags, t3 vs closed form
ms = json.load(open(os.path.join(
    ROOT, "research/experiments/m-ovoid-moment-sieve-20261201/output/moment_sieve.json"),
    encoding="utf-8"))
rows = ms["rows"]
rec("moment_sieve.n_rows", len(rows))
rec("moment_sieve.flagged", ms["flagged"])
row_mism = []
for r in rows:
    q, m = r["q"], r["m"]
    if Fraction(r["t3"]) != t3_closed(q, m):
        row_mism.append((q, m, r["t3"], str(t3_closed(q, m))))
rec("moment_sieve.t3_vs_closed_form.mismatches", row_mism)
rec("moment_sieve.t3_integral_all", all(r["t3_integral"] for r in rows))
rec("moment_sieve.flags_all_empty", all(r["flags"] == [] for r in rows))
for q, m in ((7, 3), (9, 3), (11, 3), (3, 3), (5, 2)):
    r = next(r for r in rows if r["q"] == q and r["m"] == m)
    rec(f"moment_sieve.row({q},{m})",
        {"t3": r["t3"], "k1": r["k1"], "k2": r["k2"], "M4": r["M4"],
         "flags": r["flags"], "t3_lower_bound": r["t3_lower_bound"]})

with open(os.path.join(os.path.dirname(__file__), "recompute.json"), "w",
          encoding="utf-8") as f:
    json.dump(RESULTS, f, ensure_ascii=False, indent=1, default=str)
print()
print("wrote recompute.json")
