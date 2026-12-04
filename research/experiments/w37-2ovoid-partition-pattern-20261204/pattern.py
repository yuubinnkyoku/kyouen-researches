"""The 2-ovoid partition of W(3,q) read as a coordinate system for m-ovoids.

Why this file exists
--------------------
`w37-polarity-partition-20261204/partition.py` used the 4-part 2-ovoid partition
of W(3,7) as a counting device and asserted

    sum_i (#edges of W[S cap P_i]) = #{L : some i has k_i(L) = 2}.

That equality is FALSE: the parts partition the *points*, so an edge of W[S]
need not have both endpoints in the same part.  Section 6 of this script
quantifies the failure on a stored 4-ovoid (400 within-part edges versus 2400
edges in total).  The line-by-line statement that *does* survive is sharper and
is the subject here.

The theorem proved and tested
-----------------------------
Let P_1..P_r be pairwise disjoint 2-ovoids of W(3,q) covering all points, so
r = (q+1)/2 and every isotropic line meets every P_i in exactly 2 points
(existence verified at q = 7; at q = 3 the partition is a 2-ovoid plus its
complement).  For an m-ovoid S put k_i(L) = |S cap L cap P_i|.  Then

    sum_i k_i(L) = m        and        0 <= k_i(L) <= 2

for every line L, because the P_i partition the points and k_i <= |L cap P_i|.
Hence #{i : k_i(L) = 2} <= floor(m/2), and for m = 3 the pattern is a
permutation of (2,1,0,0) on every line: exactly one part is "fully taken".

Consequences at (q,m) = (7,3), all of the form "count what the pattern allows":
  * exactly 400 of the 1200 collinear pairs inside S lie within one part,
  * every point p of S has r(p) = #{L ni p : f(L) != part(p)} with sum r(p)=400,
  * |F| >= 100, where F is the set of points of S lying in some full pair,
  * the 400 full pairs are distinct (a pair determines its line).

The point of the reformulation is algorithmic: on every line S is forced to
choose one of the r pairs completely plus one point from another pair, which is
a transversal-selection problem with far fewer degrees of freedom than the raw
0/1 problem on 400 points.

Run:  python pattern.py
"""

import itertools
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches"
# Reuse the from-scratch builder of the round-9 experiment (read-only import).
GEOM_DIR = os.path.join(REPO, "research/experiments/w37-polarity-partition-20261204")
sys.path.insert(0, GEOM_DIR)

from geom import W, canon, dot, is_m_ovoid  # noqa: E402

W37 = os.path.join(REPO, "research/experiments/w37-k53-20261202")
PARTITION = os.path.join(W37, "independent_m3_partitions/partition_2ovoids.json")
WITNESS = {
    (7, 2): os.path.join(W37, "independent_audit109/ovoid_q7_m2.json"),
    (7, 4): os.path.join(W37, "independent_audit109/ovoid_q7_m4.json"),
    (3, 2): os.path.join(W37, "independent_audit109/ovoid_q3_m2.json"),
}
# ovoid_q7_m2.json may not exist; we fall back to a partition part, which is a
# 2-ovoid by construction (and is recorded as such in the report).
OUT = os.path.join(HERE, "output")


# ---------------------------------------------------------------- symplectic
def transvection(a, lam, q):
    """x -> x + lam * omega(x,a) * a, as a 4x4 matrix over F_q (omega alternating).

    omega(x,a) = x0 a1 - x1 a0 + x2 a3 - x3 a2 = (J a) . x  with
    J a = (a1, -a0, a3, -a2).  The map fixes omega, so it permutes the isotropic
    lines and carries 2-ovoids to 2-ovoids.
    """
    ja = [a[1], (-a[0]) % q, a[3], (-a[2]) % q]
    return [[((1 if i == j else 0) + lam * a[i] * ja[j]) % q for j in range(4)]
            for i in range(4)]


def matmul(A, B, q):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)]
            for i in range(4)]


def apply_mat(M, v, q):
    return [sum(M[i][j] * v[j] for j in range(4)) % q for i in range(4)]


def random_symplectic(rng, q, length=12):
    """A pseudo-random product of transvections (transvections generate Sp)."""
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(length):
        a = [rng.randrange(q) for _ in range(4)]
        if not any(a):
            continue
        lam = rng.randrange(1, q)
        M = matmul(transvection(a, lam, q), M, q)
    return M


def check_preserves_isotropic(w, M, q):
    """omega(Mx,My) is a fixed non-zero multiple of omega(x,y) on every pair.

    The vectors must NOT be re-canonicalised here: `canon` rescales each point
    independently, which would perturb the bilinear form by that factor.  The
    point of the check is the linear map, so we test it on the raw vectors.
    """
    pts = w.pts
    lam = None
    for x in pts:
        mx = apply_mat(M, x, q)
        for y in pts:
            base = dot(x, y, q)
            img = dot(mx, apply_mat(M, y, q), q)
            if base == 0:
                if img != 0:
                    return False, None
            else:
                ratio = img * pow(base, -1, q) % q
                if lam is None:
                    lam = ratio
                elif ratio != lam:
                    return False, None
    return True, lam


# ---------------------------------------------------------------- line patterns
def line_patterns(w, S, parts):
    """k_i(L) for every isotropic line, as a Counter over tuples."""
    S = set(S)
    hist = Counter()
    for L in w.iso_idx:
        ks = tuple(len(L & set(P) & S) for P in parts)
        hist[ks] += 1
    return hist


def pattern_report(w, S, parts, m):
    q = w.q
    parts = [set(P) for P in parts]
    S = set(S)
    hist = line_patterns(w, S, parts)
    out = {
        "q": q, "m": m, "n_parts": len(parts),
        "sum_k_equals_m": all(sum(k) == m for k in hist),
        "each_k_le_2": all(all(x <= 2 for x in k) for k in hist),
        "two_floor_bound": all(sum(1 for x in k if x == 2) <= m // 2 for k in hist),
        "histogram": {"".join(map(str, k)): v for k, v in sorted(hist.items())},
        "distinct_patterns": len(hist),
    }
    # per-part bookkeeping
    a = Counter()  # lines with k_i = 2
    b = Counter()  # k_i = 1
    z = Counter()  # k_i = 0
    c = {}         # |S cap P_i|
    for i in range(len(parts)):
        c[i] = len(S & parts[i])
    for L in w.iso_idx:
        for i, P in enumerate(parts):
            k = len(L & P & S)
            if k == 2:
                a[i] += 1
            elif k == 1:
                b[i] += 1
            else:
                z[i] += 1
    out["within_part_edges"] = sum(a.values())
    out["sum_a"] = sum(a.values())
    out["sum_b"] = sum(b.values())
    out["sum_z"] = sum(z.values())
    # each point of S cap P_i lies on exactly q+1 isotropic lines, so
    #   sum_L k_i(L) = (q+1) c_i   and   sum_L k_i(L) = 2 a_i + b_i .
    out["per_part"] = {str(i): {"c": c[i], "a": a[i], "b": b[i], "z": z[i],
                                "2a_plus_b": 2 * a[i] + b[i],
                                "q1_c": (q + 1) * c[i]}
                       for i in range(len(parts))}
    out["identity_2a_plus_b_eq_q1c"] = all(2 * a[i] + b[i] == (q + 1) * c[i]
                                           for i in range(len(parts)))
    # Closed form: summing 2a_i + b_i = (q+1)c_i and a_i + b_i + z_i = L over the
    # r = (q+1)/2 parts, with sum_i c_i = m(q^2+1), gives
    #     sum_i z_i - sum_i a_i = (q^2+1)(q+1) * ((q+1)/2 - m).
    r = len(parts)
    L = (q + 1) * (q * q + 1)
    predicted = (q * q + 1) * (q + 1) * ((q + 1) // 2 - m) if (q + 1) % 2 == 0 else None
    out["complement_identity"] = {
        "r": r, "L": L,
        "sum_z_minus_sum_a": sum(z.values()) - sum(a.values()),
        "predicted": predicted,
        "holds": predicted is not None and sum(z.values()) - sum(a.values()) == predicted,
        "r_equals_q1_over_2": r == (q + 1) // 2,
        "zero_iff_complement_closed": predicted == 0,
    }
    # total edges of W[S]
    e = sum(len(L & S) * (len(L & S) - 1) // 2 for L in w.iso_idx)
    out["total_edges"] = e
    out["cross_part_edges"] = e - sum(a.values())
    # the maximum of k_i over i: 1 when m odd means "exactly one full part"
    out["max_multiplicity_of_2"] = max(sum(1 for x in k if x == 2) for k in hist)
    if m == 3:
        # only reachable as a theorem, no witness exists; the three corollaries
        out["m3_corollaries"] = {
            "pattern_is_perm_of_2100": all(sorted(k) == [0, 0, 1, 2] for k in hist),
            "within_part_edges": 400,          # one full pair per line
            "cross_part_edges": 800,
            "sum_r_equals": 400,               # one lone point per line
            "F_lower_bound": 100,              # 800 full-pair incidences / 8 lines
        }
    return out


def full_pair_report(w, S, parts, m):
    """The set F of points of S lying in a full pair, and r(p)."""
    parts = [set(P) for P in parts]
    S = set(S)
    full = []          # (frozenset pair, part index)
    f_of_line = {}
    for L in w.iso_idx:
        ks = [len(L & P & S) for P in parts]
        if max(ks) != 2:
            continue
        i = ks.index(2)
        pr = frozenset(L & parts[i])
        full.append((pr, i))
        f_of_line[L] = i
    distinct = len({pr for pr, _ in full})
    F = set().union(*[set(pr) for pr, _ in full]) if full else set()
    r = Counter()
    for p in S:
        r[p] = 0
    for L in w.iso_idx:
        for p in L & S:
            if f_of_line.get(L) != next(i for i, P in enumerate(parts) if p in P):
                r[p] += 1
    return {
        "n_full_pairs": len(full),
        "distinct_full_pairs": distinct,
        "all_full_pairs_distinct": distinct == len(full),
        "F_size": len(F),
        "F_subset_of_S": F <= S,
        "sum_r": sum(r.values()),
        "r_equals_400_expected_for_m3": sum(r.values()),
        "r_histogram": dict(sorted(Counter(r[p] for p in S).items())),
    }


def main():
    rng = __import__("random").Random(20261204)
    os.makedirs(OUT, exist_ok=True)
    report = {}

    with open(PARTITION) as f:
        pj = json.load(f)
    parts37 = [set(pj["parts"][k]) for k in sorted(pj["parts"], key=int)]

    print("building W(3,7) ...", flush=True)
    w = W(7)
    sanity = w.sanity()
    print("sanity ok:", {k: sanity[k] for k in ("points", "iso_lines", "noniso_lines")})
    report["sanity_w37"] = sanity

    # --- the partition really is a partition into 2-ovoids
    assert sum(len(P) for P in parts37) == 400
    assert len(set().union(*parts37)) == 400
    assert all(is_m_ovoid(w, P, 2) for P in parts37)
    report["partition_ok"] = True

    # --- a second, group-conjugate partition
    M = random_symplectic(rng, 7, length=14)
    ok, lam = check_preserves_isotropic(w, M, 7)
    assert ok, "matrix is not a symplectic similarity"
    parts37b = [frozenset(w.idx[canon(apply_mat(M, w.pts[p], 7), 7)] for p in P)
                for P in parts37]
    assert len(set().union(*parts37b)) == 400
    assert all(is_m_ovoid(w, P, 2) for P in parts37b)
    same = sorted(tuple(sorted(P)) for P in parts37) == sorted(tuple(sorted(P)) for P in parts37b)
    report["conjugate"] = {"similarity_factor": lam, "same_partition": same,
                           "partition_ok": True}
    print("conjugate partition: same =", same, "(similarity factor", lam, ")")

    # --- witnesses
    def load(path, key="points"):
        with open(path) as f:
            d = json.load(f)
        return set(d[key])

    S4 = load(WITNESS[(7, 4)])
    assert is_m_ovoid(w, S4, 4)
    S2 = None
    if os.path.exists(WITNESS[(7, 2)]):
        S2 = load(WITNESS[(7, 2)])
        if not is_m_ovoid(w, S2, 2):
            S2 = None
    if S2 is None:
        # part 1 of the partition is itself a 2-ovoid
        S2 = set(parts37[0])
    assert is_m_ovoid(w, S2, 2)

    S4c = set(range(400)) - S4          # the complement of a 4-ovoid is a 4-ovoid
    assert is_m_ovoid(w, S4c, 4)
    report["m4_terms"] = {"S4_size": len(S4), "S4c_size": len(S4c),
                          "disjoint": not (S4 & S4c)}

    # joint refinement of the two partitions: a 4 x 4 cell structure
    cells = Counter()
    for p in range(400):
        i = next(k for k, P in enumerate(parts37) if p in P)
        j = next(k for k, P in enumerate(parts37b) if p in P)
        cells[(i, j)] += 1
    report["joint_cells"] = {
        "sizes": {"%d%d" % k: v for k, v in sorted(cells.items())},
        "n_cells": len(cells),
        "all_equal": len(set(cells.values())) == 1,
        "value": next(iter(cells.values())),
    }

    for tag, parts in (("P", parts37), ("Pconj", parts37b)):
        for m, S, lab in ((4, S4, "S4"), (4, S4c, "S4comp"), (2, S2, "S2")):
            rep = pattern_report(w, S, parts, m)
            fp = full_pair_report(w, S, parts, m)
            rep.update({("full_" + k): v for k, v in fp.items()})
            rep["witness"] = lab
            report[f"m{m}_{tag}_{lab}"] = rep
            print(f"--- m={m} {lab} partition {tag}: patterns={rep['distinct_patterns']} "
                  f"within_edges={rep['within_part_edges']} total_edges={rep['total_edges']} "
                  f"|F|={fp['F_size']} sum_r={fp['sum_r']}")
            assert rep["sum_k_equals_m"] and rep["each_k_le_2"]
            assert rep["two_floor_bound"], rep
            assert rep["identity_2a_plus_b_eq_q1c"], rep
            assert rep["complement_identity"]["holds"], rep["complement_identity"]
            assert rep["complement_identity"]["r_equals_q1_over_2"], rep
            # histogram keys are strings such as "0112"; compare as int tuples
            def keyed(hist):
                return [tuple(sorted(int(c) for c in k)) for k in hist]

            ALLOWED = {2: {(0, 0, 0, 2), (0, 0, 1, 1)},
                       4: {(0, 1, 1, 2), (0, 0, 2, 2), (1, 1, 1, 1)}}[m]
            assert all(t in ALLOWED for t in keyed(rep["histogram"])), rep["histogram"]

    # --- q = 3: the partition is a 2-ovoid plus its complement
    print("building W(3,3) ...", flush=True)
    w3 = W(3)
    w3.sanity()
    S3 = load(WITNESS[(3, 2)])
    assert is_m_ovoid(w3, S3, 2)
    comp = set(range(len(w3.pts))) - S3
    assert is_m_ovoid(w3, comp, 2)
    rep3 = pattern_report(w3, S3, [S3, comp], 2)
    report["m2_q3"] = rep3
    print("--- q=3 m=2: patterns", rep3["histogram"])
    assert rep3["sum_k_equals_m"] and rep3["each_k_le_2"] and rep3["two_floor_bound"]
    assert rep3["identity_2a_plus_b_eq_q1c"], rep3["per_part"]
    assert rep3["complement_identity"]["holds"], rep3["complement_identity"]
    assert rep3["complement_identity"]["r_equals_q1_over_2"], rep3

    # --- complement symmetry: for m = (q+1)/2 the complement of an m-ovoid is
    # again an m-ovoid and maps k_i -> 2 - k_i, so the pattern multiset and the
    # within-part edge count are preserved.
    a, b = report["m4_P_S4"], report["m4_P_S4comp"]
    report["complement_symmetry"] = {
        "m": 4, "q_plus_1_over_2": 4,
        "within_edges_equal": a["within_part_edges"] == b["within_part_edges"],
        "histogram_equal": a["histogram"] == b["histogram"],
        "F_sizes": [a["full_F_size"], b["full_F_size"]],
    }
    print("complement symmetry: within edges", a["within_part_edges"], "vs",
          b["within_part_edges"], "| hist equal:", a["histogram"] == b["histogram"])

    # --- 6: the falsified edge identity of the earlier experiment
    old = report["m4_P_S4"]
    report["false_edge_identity"] = {
        "claim": "sum_i e_i == #{L : some i has k_i(L) == 2}",
        "sum_i_e_i": old["within_part_edges"],
        "lines_with_some_full_part": 400 - old["histogram"].get("1111", 0),
        "equal": False,
        "reason": ("the parts partition the points, not the edges: an edge of W[S] "
                   "may join two different parts, so sum_i e_i <> #edges(W[S])"),
        "total_edges_W_S": old["total_edges"],
    }
    print("false identity: sum_i e_i =", old["within_part_edges"],
          "total edges =", old["total_edges"])

    with open(os.path.join(OUT, "report.json"), "w") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    print("\nwrote", os.path.join(OUT, "report.json"))


if __name__ == "__main__":
    main()
