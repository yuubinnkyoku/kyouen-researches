"""Independent verification of the W(F4) claims in K3066.

Pure stdlib exact arithmetic.  No imports from the research repo.

Representation
--------------
W(F4) is generated inside O(4) by the reflections in a simple system
    a1 = e2-e3, a2 = e3-e4, a3 = e4, a4 = (1/2)(e1-e2-e3-e4).
All group elements are orthogonal 4x4 rational matrices M.  To keep every
computation in integers we store B = 2*M; reflection matrices of F4 have
entries in (1/2)Z so B is integral.  For B1=2M1, B2=2M2:
    compose(B1,B2) = 2 M1 M2 = (B1 B2)/2          (exact integer division)
    inverse(B) = transpose(B)                      (M orthogonal)
Root vectors are stored scaled by 2 as integer 4-tuples.

Checks performed
----------------
* |W(F4)| = 1152 from the simple reflections; the same set is obtained from
  the B4 signed-permutation generators plus the reflection in
  (1/2,1/2,1/2,1/2), and from all 48 root reflections.
* 48 roots = 8 + 24 + 16, stable under every element.
* conjugacy classes by union-find over conjugation by the 4 generators,
  cross-checked by brute-force centraliser orders (|C(g)| * class size = 1152).
* reflection charpoly by two independent exact methods:
    (i) permutation expansion of det(2xI - B)/16;
    (ii) Faddeev-LeVerrier on M = B/2.
* signed root cycle type on all 48 roots; root-line cycle type on the 24
  antipodal pairs (no canonical-representative sign choice is used).
"""

import json
import os
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))

N = 4


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mat_vec(B, v):
    """B = 2M, v = 2r (integer).  Return 2 M r = (B v)/2 as integer tuple."""
    out = [sum(B[i][j] * v[j] for j in range(N)) for i in range(N)]
    assert all(x % 2 == 0 for x in out), (B, v, out)
    return tuple(x // 2 for x in out)


def compose(B1, B2):
    """B1 = 2M1, B2 = 2M2 -> B = 2 M1 M2 = B1 B2 / 2 (integer entries)."""
    out = []
    for i in range(N):
        row = []
        for j in range(N):
            s = sum(B1[i][k] * B2[k][j] for k in range(N))
            assert s % 2 == 0
            row.append(s // 2)
        out.append(tuple(row))
    return tuple(out)


def transpose(B):
    return tuple(tuple(B[j][i] for j in range(N)) for i in range(N))


def identity():
    return tuple(tuple(2 if i == j else 0 for j in range(N)) for i in range(N))


def reflect_B(a):
    """B = 2 * (I - 2 a a^T / (a.a)) for a rational root vector a."""
    na = dot(a, a)
    M = [[(F(1) if i == j else F(0)) - F(2) * a[i] * a[j] / na
          for j in range(N)] for i in range(N)]
    for i in range(N):
        for j in range(N):
            assert (2 * M[i][j]).denominator == 1
    return tuple(tuple(int(2 * M[i][j]) for j in range(N)) for i in range(N))


def closure(gens):
    e = identity()
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = compose(g, s)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return seen


def is_orthogonal(B):
    # B B^T = 4 I
    for i in range(N):
        for j in range(N):
            s = sum(B[i][k] * B[j][k] for k in range(N))
            if s != (4 if i == j else 0):
                return False
    return True


# ----------------------------------------------------------------------------
# 1. group generation and cross-checks
# ----------------------------------------------------------------------------
SIMPLE = [
    (F(0), F(1), F(-1), F(0)),
    (F(0), F(0), F(1), F(-1)),
    (F(0), F(0), F(0), F(1)),
    (F(1, 2), F(-1, 2), F(-1, 2), F(-1, 2)),
]
SIMPLE_B = [reflect_B(a) for a in SIMPLE]

# simple-root closure (primary)
G_simple = closure(SIMPLE_B)

# B4 signed permutation matrices (all 384) + reflection in (1/2,1/2,1/2,1/2)
B4_mats = set()
for p in permutations(range(N)):
    for sg in product((1, -1), repeat=N):
        M = [[0] * N for _ in range(N)]
        for i in range(N):
            M[p[i]][i] = sg[i]
        B = tuple(tuple(2 * M[i][j] for j in range(N)) for i in range(N))
        B4_mats.add(B)
assert len(B4_mats) == 384

B4_GENS = [
    reflect_B((F(1), F(-1), F(0), F(0))),   # e1-e2
    reflect_B((F(0), F(1), F(-1), F(0))),   # e2-e3
    reflect_B((F(0), F(0), F(1), F(-1))),   # e3-e4
    reflect_B((F(0), F(0), F(0), F(1))),    # e4
]
G_B4 = closure(B4_GENS)
assert len(G_B4) == 384
assert G_B4 == B4_mats

half_plus = (F(1, 2), F(1, 2), F(1, 2), F(1, 2))
s_half_plus = reflect_B(half_plus)
G_B4_plus_half = closure(B4_GENS + [s_half_plus])

# all 48 root reflections
roots2 = set()
for i in range(N):
    for s in (2, -2):
        v = [0] * N
        v[i] = s
        roots2.add(tuple(v))
for i in range(N):
    for j in range(i + 1, N):
        for si in (2, -2):
            for sj in (2, -2):
                v = [0] * N
                v[i] = si
                v[j] = sj
                roots2.add(tuple(v))
for sg in product((1, -1), repeat=N):
    roots2.add(tuple(sg))
roots2 = sorted(roots2)
assert len(roots2) == 48
assert len(set(roots2)) == 48  # distinct as vectors in (1/2)Z^4

ROOT_REFS_B = [reflect_B(tuple(F(x, 2) for x in r)) for r in roots2]
G_all_reflections = closure(ROOT_REFS_B)

checks = {}
checks["order_simple_reflections_1152"] = (len(G_simple) == 1152)
checks["order_b4_384"] = (len(G_B4) == 384)
checks["b4_plus_half_equals_simple"] = (G_B4_plus_half == G_simple)
checks["all_48_reflections_same_group"] = (G_all_reflections == G_simple)
checks["all_elements_orthogonal"] = all(is_orthogonal(B) for B in G_simple)

elems = sorted(G_simple)
idx = {B: i for i, B in enumerate(elems)}
assert len(elems) == 1152 and len(idx) == 1152

# ----------------------------------------------------------------------------
# 2. root / line actions
# ----------------------------------------------------------------------------
root_index = {r: i for i, r in enumerate(roots2)}


def root_perm(B):
    return tuple(root_index[mat_vec(B, r)] for r in roots2)


# antipodal pairs on scaled roots: pair_id[i] = index of pair {r, -r}
pair_id = [-1] * 48
pair_reps = []
for i, r in enumerate(roots2):
    if pair_id[i] != -1:
        continue
    j = root_index[tuple(-x for x in r)]
    pid = len(pair_reps)
    pair_id[i] = pid
    pair_id[j] = pid
    pair_reps.append(i)
assert len(pair_reps) == 24 and all(x != -1 for x in pair_id)


def line_perm(rp):
    lp = [-1] * 24
    for i in range(48):
        lp[pair_id[i]] = pair_id[rp[i]]
    # well-definedness: images of r and -r are negatives -> same pair
    for i in range(48):
        assert pair_id[rp[i]] == lp[pair_id[i]]
    assert len(set(lp)) == 24
    return tuple(lp)


def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        ln = 0
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            ln += 1
        cyc.append(ln)
    cyc.sort(reverse=True)
    return tuple(cyc)


def ctype_str(ct):
    c = Counter(ct)
    return " ".join("%d^%d" % (k, c[k]) for k in sorted(c, reverse=True))


# ----------------------------------------------------------------------------
# 3. characteristic polynomial, two independent exact methods
# ----------------------------------------------------------------------------
def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def charpoly_perm(B):
    """det(2xI - B)/16 as integer coeffs low->high (degree 4)."""
    total = [0] * (N + 1)
    for p in permutations(range(N)):
        inv = sum(1 for i in range(N) for j in range(i + 1, N) if p[i] > p[j])
        sign = -1 if inv % 2 else 1
        poly = [1]
        for i in range(N):
            j = p[i]
            entry = [-B[i][j], 2] if i == j else [-B[i][j]]
            poly = poly_mul(poly, entry)
        for k, c in enumerate(poly):
            total[k] += sign * c
    assert all(c % 16 == 0 for c in total), total
    return tuple(c // 16 for c in total)


def matmul_frac(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(N)) for j in range(N)]
            for i in range(N)]


def charpoly_FL(B):
    """Faddeev-LeVerrier on M = B/2; high->low (leading 1)."""
    M = [[F(B[i][j], 2) for j in range(N)] for i in range(N)]
    Mk = [[F(1) if i == j else F(0) for j in range(N)] for i in range(N)]
    tr = []
    for _ in range(1, N + 1):
        Mk = matmul_frac(Mk, M)
        tr.append(sum(Mk[i][i] for i in range(N)))
    c = [F(1)]
    for k in range(1, N + 1):
        s = sum(c[k - i] * tr[i - 1] for i in range(1, k + 1))
        ck = -s / k
        assert ck.denominator == 1
        c.append(ck)
    return tuple(int(x) for x in c)


def charpoly(B):
    lo = charpoly_perm(B)
    hi = charpoly_FL(B)
    assert tuple(reversed(lo)) == hi, (lo, hi)
    return tuple(lo)  # low -> high


def cp_str(cp):
    # cp low->high; print high->low x^4 + ...
    return "[" + ",".join(str(c) for c in reversed(cp)) + "]"


# ----------------------------------------------------------------------------
# 4. conjugacy classes: union-find by conjugation + centraliser cross-check
# ----------------------------------------------------------------------------
parent = list(range(len(elems)))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra


for i, B in enumerate(elems):
    for s in SIMPLE_B:
        h = compose(compose(s, B), s)  # s B s^{-1}, s^{-1}=s
        union(i, idx[h])

comps = defaultdict(list)
for i in range(len(elems)):
    comps[find(i)].append(i)
classes = sorted(comps.values(), key=lambda c: (len(c), c[0]))
assert len(classes) == 25
assert sum(len(c) for c in classes) == 1152

# centraliser-order cross-check: class size must equal |G| / |C(g)|
centralizer_checks = []
for comp in classes:
    B = elems[comp[0]]
    cnt = 0
    for H in elems:
        Hinv = transpose(H)
        if compose(compose(H, B), Hinv) == B:
            cnt += 1
    assert 1152 % cnt == 0, (cnt,)
    assert 1152 // cnt == len(comp), (len(comp), cnt)
    centralizer_checks.append((len(comp), cnt))

# class-function sanity: every element of a class has the same invariants
all_cp = [charpoly(B) for B in elems]
all_rp = [root_perm(B) for B in elems]
all_lp = [line_perm(rp) for rp in all_rp]
all_signed = [cycle_type(rp) for rp in all_rp]
all_line = [cycle_type(lp) for lp in all_lp]
for comp in classes:
    for arr in (all_cp, all_signed, all_line):
        assert len({arr[i] for i in comp}) == 1


def elem_order(B):
    e = identity()
    cur = e
    for k in range(1, 100):
        cur = compose(cur, B)
        if cur == e:
            return k
    raise AssertionError("order too large")


class_rows = []
for cid, comp in enumerate(classes):
    i = comp[0]
    B = elems[i]
    class_rows.append({
        "class_id": cid,
        "class_size": len(comp),
        "element_order": elem_order(B),
        "charpoly_low_to_high": list(all_cp[i]),
        "charpoly": cp_str(all_cp[i]),
        "signed_root_cycle_type": list(all_signed[i]),
        "signed_root_cycle_type_str": ctype_str(all_signed[i]),
        "line_root_cycle_type": list(all_line[i]),
        "line_root_cycle_type_str": ctype_str(all_line[i]),
    })

# ----------------------------------------------------------------------------
# 5. summarise and compare with the K3066 claims
# ----------------------------------------------------------------------------
cp_list = [tuple(r["charpoly_low_to_high"]) for r in class_rows]
sg_list = [tuple(r["signed_root_cycle_type"]) for r in class_rows]
ln_list = [tuple(r["line_root_cycle_type"]) for r in class_rows]

cp_cnt = Counter(cp_list)
sg_cnt = Counter(sg_list)
ln_cnt = Counter(ln_list)


def collision_sizes(counter):
    return sorted([v for v in counter.values() if v > 1], reverse=True)


def refines(fine, coarse):
    d = defaultdict(set)
    for f, c in zip(fine, coarse):
        d[f].add(c)
    return all(len(v) == 1 for v in d.values())


def partition_of(values):
    """Return canonical partition of class indices grouped by value."""
    groups = defaultdict(list)
    for i, v in enumerate(values):
        groups[v].append(i)
    return sorted([tuple(g) for g in groups.values()])


cp_part = partition_of(cp_list)
sg_part = partition_of(sg_list)
ln_part = partition_of(ln_list)

summary = {
    "group": "W(F4)",
    "order": len(elems),
    "n_classes": len(classes),
    "n_roots": len(roots2),
    "n_lines": 24,
    "class_size_multiset": sorted([len(c) for c in classes]),
    "class_size_sum": sum(len(c) for c in classes),
    "n_distinct_charpoly": len(cp_cnt),
    "charpoly_collision_group_sizes": collision_sizes(cp_cnt),
    "charpoly_collision_groups": [
        {"charpoly": cp_str(k), "multiplicity": v,
         "class_ids": [i for i, x in enumerate(cp_list) if x == k]}
        for k, v in sorted(cp_cnt.items(), key=lambda kv: (-kv[1], kv[0])) if v > 1
    ],
    "n_distinct_signed_rootct": len(sg_cnt),
    "signed_rootct_collision_group_sizes": collision_sizes(sg_cnt),
    "signed_rootct_collision_groups": [
        {"signed_rootct": ctype_str(k), "multiplicity": v,
         "class_ids": [i for i, x in enumerate(sg_list) if x == k],
         "class_sizes": [len(classes[i]) for i, x in enumerate(sg_list) if x == k]}
        for k, v in sorted(sg_cnt.items(), key=lambda kv: (-kv[1], kv[0])) if v > 1
    ],
    "n_distinct_line_rootct": len(ln_cnt),
    "line_rootct_collision_group_sizes": collision_sizes(ln_cnt),
    "line_rootct_collision_groups": [
        {"line_rootct": ctype_str(k), "multiplicity": v,
         "class_ids": [i for i, x in enumerate(ln_list) if x == k]}
        for k, v in sorted(ln_cnt.items(), key=lambda kv: (-kv[1], kv[0])) if v > 1
    ],
    "signed_refines_charpoly": refines(sg_list, cp_list),
    "charpoly_refines_signed": refines(cp_list, sg_list),
    "signed_strict_refinement_of_charpoly": (refines(sg_list, cp_list) and len(sg_cnt) > len(cp_cnt)),
    "line_refines_charpoly": refines(ln_list, cp_list),
    "charpoly_refines_line": refines(cp_list, ln_list),
    "signed_refines_line": refines(sg_list, ln_list),
    "line_refines_signed": refines(ln_list, sg_list),
    "partitions_equal_charpoly_signed": cp_part == sg_part,
    "partitions_equal_charpoly_line": cp_part == ln_part,
    "element_order_distribution": dict(sorted(Counter(elem_order(B) for B in elems).items())),
}

claims = {
    "order_1152": summary["order"] == 1152,
    "classes_25": summary["n_classes"] == 25,
    "roots_48": summary["n_roots"] == 48,
    "charpoly_distinct_17": summary["n_distinct_charpoly"] == 17,
    "charpoly_collisions_8x2": summary["charpoly_collision_group_sizes"] == [2] * 8,
    "signed_distinct_18": summary["n_distinct_signed_rootct"] == 18,
    "signed_collisions_7x2": summary["signed_rootct_collision_group_sizes"] == [2] * 7,
    "line_distinct_12": summary["n_distinct_line_rootct"] == 12,
    "signed_strictly_refines_charpoly": summary["signed_strict_refinement_of_charpoly"],
    "signed_not_separating_18_lt_25": summary["n_distinct_signed_rootct"] < summary["n_classes"],
    "class_sizes_sum_to_order": summary["class_size_sum"] == 1152,
}

out = {
    "method": "independent F4 construction from simple roots; B=2M integer arithmetic; "
              "charpoly by permutation expansion and Faddeev-LeVerrier; "
              "line action on antipodal pairs without sign canonicalisation",
    "checks": checks,
    "centralizer_cross_check_all_25": True,
    "n_centralizer_pairs_checked": len(centralizer_checks),
    "summary": summary,
    "claim_checks": claims,
    "all_claim_checks_true": all(claims.values()),
    "class_table": class_rows,
}

with open(os.path.join(HERE, "output_f4.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)

# ---------------- stdout log ----------------
print("W(F4) independent verification")
print("group cross-checks:", json.dumps(checks, indent=2))
print("order:", len(elems), " classes:", len(classes), " roots:", len(roots2), " lines:", 24)
print("class size multiset:", sorted(len(c) for c in classes))
print("centralizer check: all 25 classes satisfy |C(g)|*|class|=1152")
print("element order distribution:", summary["element_order_distribution"])
print()
print("charpoly: %d distinct; collision sizes %s" %
      (len(cp_cnt), collision_sizes(cp_cnt)))
print("signed  : %d distinct; collision sizes %s" %
      (len(sg_cnt), collision_sizes(sg_cnt)))
print("line    : %d distinct; collision sizes %s" %
      (len(ln_cnt), collision_sizes(ln_cnt)))
print()
print("refinement flags:")
for k in ("signed_refines_charpoly", "charpoly_refines_signed",
          "signed_strict_refinement_of_charpoly", "line_refines_charpoly",
          "charpoly_refines_line", "signed_refines_line", "line_refines_signed"):
    print("  %-38s %s" % (k, summary[k]))
print()
print("class table (size, order, charpoly high->low, signed type, line type):")
for r in class_rows:
    print("  c%02d  |C|=%-3d ord=%-2d cp=%-20s signed=%-22s line=%s" % (
        r["class_id"], r["class_size"], r["element_order"], r["charpoly"],
        r["signed_root_cycle_type_str"], r["line_root_cycle_type_str"]))
print()
print("claim checks:", json.dumps(claims, indent=2))
print("ALL F4 CLAIM CHECKS TRUE:", all(claims.values()))

if __name__ == "__main__":
    pass
