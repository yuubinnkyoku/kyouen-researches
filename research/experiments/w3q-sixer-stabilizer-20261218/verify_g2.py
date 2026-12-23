"""Independent verification of the W(G2) claims in K3066.

Pure stdlib exact arithmetic.  No imports from the research repo.

Two independent constructions:
  (A) coordinate model in Q(sqrt(3))^2: the 12 G2 roots
        long : sqrt(3) * (cos 60k, sin 60k),              k=0..5   (norm^2 = 3)
        short: (cos(30+60j), sin(30+60j)),                j=0..5   (norm^2 = 1)
      W(G2) = < s_alpha, s_beta > with alpha = long root at 0 deg,
      beta = short root at 150 deg; elements are exact 2x2 matrices over Q(sqrt(3)).
      Reflection charpoly = x^2 - tr(M) x + det(M).
  (B) abstract dihedral group D12 = < r,s | r^6=s^2=1, srs=r^{-1} >
      acting combinatorially on the 12 labelled roots:
        r : long i -> i+1, short j -> j+1        (rotation by 60 deg)
        s : long i -> -i,  short j -> 5-j        (reflection in the long root at 0 deg)
      The permutation subgroup of S_12 is compared element-by-element with the
      permutation action of the coordinate model.

For both: signed root cycle type = cycle type on the 12 roots;
root-line cycle type = cycle type on the 6 antipodal pairs (no sign choice).
Conjugacy classes: union-find over conjugation by r,s; cross-checked by centralisers.
"""

import json
import os
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# arithmetic in Q(sqrt(3)): q = (a, b) means a + b*sqrt(3)
# ---------------------------------------------------------------------------
ZERO = (F(0), F(0))
ONE = (F(1), F(0))


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qscale(x, c):
    return (x[0] * c, x[1] * c)


def vadd(v, w):
    return (qadd(v[0], w[0]), qadd(v[1], w[1]))


def vdot(v, w):
    return qadd(qmul(v[0], w[0]), qmul(v[1], w[1]))


def vscale(c, v):
    return (qmul(c, v[0]), qmul(c, v[1]))


SQ3 = (F(0), F(1))


def h(fr):
    """rational as q"""
    return (F(fr), F(0))


# roots: long (norm^2=3), then short (norm^2=1)
LONG = [
    (SQ3, ZERO),
    (qscale(SQ3, F(1, 2)), h(F(3, 2))),
    (qscale(SQ3, F(-1, 2)), h(F(3, 2))),
    (qscale(SQ3, F(-1)), ZERO),
    (qscale(SQ3, F(-1, 2)), h(F(-3, 2))),
    (qscale(SQ3, F(1, 2)), h(F(-3, 2))),
]
SHORT = [
    (qscale(SQ3, F(1, 2)), h(F(1, 2))),
    (ZERO, h(F(1))),
    (qscale(SQ3, F(-1, 2)), h(F(1, 2))),
    (qscale(SQ3, F(-1, 2)), h(F(-1, 2))),
    (ZERO, h(F(-1))),
    (qscale(SQ3, F(1, 2)), h(F(-1, 2))),
]
ROOTS = LONG + SHORT
assert len(ROOTS) == 12
assert len(set(ROOTS)) == 12

rots = [vdot(r, r) for r in ROOTS]
assert [x[1] for x in rots] == [F(0)] * 12
assert [x[0] for x in rots] == [F(3)] * 6 + [F(1)] * 6

root_index = {r: i for i, r in enumerate(ROOTS)}


# ---------------------------------------------------------------------------
# matrix model over Q(sqrt(3)): row-major 2x2
# ---------------------------------------------------------------------------
def mapply(M, v):
    return (qadd(qmul(M[0][0], v[0]), qmul(M[0][1], v[1])),
            qadd(qmul(M[1][0], v[0]), qmul(M[1][1], v[1])))


def mcompose(A, B):
    return tuple(tuple(
        qadd(qmul(A[i][0], B[0][j]), qmul(A[i][1], B[1][j]))
        for j in range(2)) for i in range(2))


def mtranspose(M):
    return ((M[0][0], M[1][0]), (M[0][1], M[1][1]))


IDENT = ((ONE, ZERO), (ZERO, ONE))


def reflect_matrix(a):
    na = vdot(a, a)
    assert na[1] == F(0)
    c = F(2) / na[0]

    def refl(v):
        # v - (2 (v.a)/(a.a)) a
        coef = qscale(vdot(v, a), c)
        return (qsub(v[0], qmul(coef, a[0])), qsub(v[1], qmul(coef, a[1])))

    c1 = refl((ONE, ZERO))   # image of e1 = column 0
    c2 = refl((ZERO, ONE))   # image of e2 = column 1
    return ((c1[0], c2[0]), (c1[1], c2[1]))


ALPHA = LONG[0]     # long root (sqrt(3), 0)
BETA = SHORT[2]     # short root at 150 degrees
S_ALPHA = reflect_matrix(ALPHA)
S_BETA = reflect_matrix(BETA)
GENS = [S_ALPHA, S_BETA]


def closure(gens):
    seen = {IDENT}
    frontier = [IDENT]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h_ = mcompose(g, s)
                if h_ not in seen:
                    seen.add(h_)
                    nxt.append(h_)
        frontier = nxt
    return seen


G = closure(GENS)
assert len(G) == 12
elems = sorted(G, key=lambda M: tuple(str(x) for row in M for x in row))
idx = {M: i for i, M in enumerate(elems)}


def is_orth(M):
    # M^T M = I
    P = mcompose(mtranspose(M), M)
    return P == IDENT


assert all(is_orth(M) for M in G)


def root_perm(M):
    p = []
    for r in ROOTS:
        img = mapply(M, r)
        assert img in root_index, (M, r, img)
        p.append(root_index[img])
    assert len(set(p)) == 12
    return tuple(p)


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


# antipodal pairs on the 12 roots
pair_id = [-1] * 12
pairs = []
for i, r in enumerate(ROOTS):
    if pair_id[i] != -1:
        continue
    j = root_index[(qsub(ZERO, r[0]), qsub(ZERO, r[1]))]
    pid = len(pairs)
    pair_id[i] = pid
    pair_id[j] = pid
    pairs.append((i, j))
assert len(pairs) == 6 and all(x != -1 for x in pair_id)


def line_perm(rp):
    lp = [-1] * 6
    for i in range(12):
        lp[pair_id[i]] = pair_id[rp[i]]
    assert len(set(lp)) == 6
    return tuple(lp)


# charpoly of 2x2 matrices
def charpoly(M):
    tr = qadd(M[0][0], M[1][1])
    det = qsub(qmul(M[0][0], M[1][1]), qmul(M[0][1], M[1][0]))
    assert tr[1] == F(0) and det[1] == F(0)
    # high -> low: x^2 - tr x + det
    return (1, int(-tr[0]), int(det[0]))


def cp_str(cp):
    return "x^2 + (%d)x + (%d)" % (cp[1], cp[2])


def elem_order(M):
    cur = IDENT
    for k in range(1, 50):
        cur = mcompose(cur, M)
        if cur == IDENT:
            return k
    raise AssertionError("order too large")


# ---------------------------------------------------------------------------
# conjugacy classes in the coordinate model (union-find by generators)
# ---------------------------------------------------------------------------
parent = list(range(12))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra


for i, M in enumerate(elems):
    for s in GENS:
        h_ = mcompose(mcompose(s, M), s)   # s M s^{-1}, s^{-1}=s
        union(i, idx[h_])

comps = defaultdict(list)
for i in range(12):
    comps[find(i)].append(i)
classes = sorted(comps.values(), key=lambda c: (len(c), c[0]))
assert len(classes) == 6
assert sum(len(c) for c in classes) == 12

# centraliser cross-check
for comp in classes:
    M = elems[comp[0]]
    cnt = 0
    for H in elems:
        Hinv = mtranspose(H)
        if mcompose(mcompose(H, M), Hinv) == M:
            cnt += 1
    assert cnt * len(comp) == 12

all_rp = [root_perm(M) for M in elems]
all_lp = [line_perm(rp) for rp in all_rp]
all_sg = [cycle_type(rp) for rp in all_rp]
all_ln = [cycle_type(lp) for lp in all_lp]
all_cp = [charpoly(M) for M in elems]
for comp in classes:
    # cycle types and charpoly are class functions; the raw root permutation is not
    for nm, arr in (("sg", all_sg), ("ln", all_ln), ("cp", all_cp)):
        if len({arr[i] for i in comp}) != 1:
            print("NONCONSTANT", nm, comp, [arr[i] for i in comp])
            raise AssertionError((nm, comp))


def word_label(comp):
    """Describe each element as r^k or r^k s using the permutation action."""
    # r: long i->i+1, short j->j+1 ; s: long i->-i, short j->5-j
    def rp(k, eps):
        # returns permutation tuple
        p = [0] * 12
        for i in range(12):
            base = i
            if eps:
                if base < 6:
                    base = (-base) % 6
                else:
                    base = 6 + ((5 - (base - 6)) % 6)
            if base < 6:
                p[i] = (base + k) % 6
            else:
                p[i] = 6 + ((base - 6 + k) % 6)
        return tuple(p)

    rlab = []
    for k in range(6):
        for eps in (0, 1):
            rlab.append((k, eps, rp(k, eps)))
    labels = []
    for i in comp:
        for k, eps, p in rlab:
            if p == all_rp[i]:
                labels.append("r^%d%s" % (k, " s" if eps else ""))
                break
        else:
            raise AssertionError("no dihedral label")
    return labels


class_rows = []
for cid, comp in enumerate(classes):
    i = comp[0]
    class_rows.append({
        "class_id": cid,
        "class_size": len(comp),
        "element_order": elem_order(elems[i]),
        "elements": word_label(comp),
        "charpoly_high_to_low": list(all_cp[i]),
        "charpoly": cp_str(all_cp[i]),
        "signed_root_cycle_type": list(all_sg[i]),
        "signed_root_cycle_type_str": ctype_str(all_sg[i]),
        "line_root_cycle_type": list(all_ln[i]),
        "line_root_cycle_type_str": ctype_str(all_ln[i]),
    })

# ---------------------------------------------------------------------------
# (B) abstract dihedral permutation model, independent of Q(sqrt(3))
# ---------------------------------------------------------------------------
def perm_r(k):
    p = [0] * 12
    for i in range(12):
        if i < 6:
            p[i] = (i + k) % 6
        else:
            p[i] = 6 + ((i - 6 + k) % 6)
    return tuple(p)


def perm_s():
    p = [0] * 12
    for i in range(12):
        if i < 6:
            p[i] = (-i) % 6
        else:
            p[i] = 6 + ((5 - (i - 6)) % 6)
    return tuple(p)


R1 = perm_r(1)
S1 = perm_s()


def pcomp(a, b):
    return tuple(a[b[i]] for i in range(12))


def pclosure(gens):
    e = tuple(range(12))
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h_ = pcomp(g, s)
                if h_ not in seen:
                    seen.add(h_)
                    nxt.append(h_)
        frontier = nxt
    return seen


P = pclosure([R1, S1])
assert len(P) == 12


def pairs_from_perm(p):
    # long pairs {i,i+3}; short pairs {6+j, 6+j+3}
    plist = [(0, 3), (1, 4), (2, 5), (6, 9), (7, 10), (8, 11)]
    seen = set()
    cyc = []
    for a, b in plist:
        if a in seen:
            continue
        # find image pair by applying p repeatedly to a
        x = a
        ln = 0
        while x not in seen:
            seen.add(x)
            x = p[x]
            ln += 1
        cyc.append(ln)
    cyc.sort(reverse=True)
    return tuple(cyc)


abstract_sgi = Counter()
abstract_cp = Counter()
abstract_rp = {}
for p in P:
    abstract_sgi[cycle_type(p)] += 1
    abstract_rp[p] = cycle_type((p[0], p[3], p[1], p[4], p[2], p[5],
                                 p[6], p[9], p[7], p[10], p[8], p[11]))

# identity/line consistency between the two models: compare the full subgroup of S12
coord_perm_set = {r for r in all_rp}
assert coord_perm_set == P, "coordinate and abstract permutation models differ"

abstract_line_types = Counter()
for p in P:
    # induce on the partition into the six antipodal pairs
    pair_of = {}
    for pid, (a, b) in enumerate([(0, 3), (1, 4), (2, 5), (6, 9), (7, 10), (8, 11)]):
        pair_of[a] = pid
        pair_of[b] = pid
    lp = [None] * 6
    for i in range(12):
        lp[pair_of[i]] = pair_of[p[i]]
    assert len(set(lp)) == 6
    abstract_line_types[cycle_type(lp)] += 1

# element-wise: abstract permutation -> same invariants as coordinate element
coord_by_perm = {all_rp[i]: i for i in range(12)}
for p in P:
    i = coord_by_perm[p]
    assert cycle_type(p) == all_sg[i]
    lp = None
    pair_of = {}
    for pid, (a, b) in enumerate([(0, 3), (1, 4), (2, 5), (6, 9), (7, 10), (8, 11)]):
        pair_of[a] = pid
        pair_of[b] = pid
    lp = [None] * 6
    for j in range(12):
        lp[pair_of[j]] = pair_of[p[j]]
    assert cycle_type(tuple(lp)) == all_ln[i]

# ---------------------------------------------------------------------------
# summary / claim checks
# ---------------------------------------------------------------------------
# class-level invariants (one entry per conjugacy class; collision counts are
# counts of CLASSES, not of elements, matching the K3066 convention)
cp_list = [all_cp[c[0]] for c in classes]
sg_list = [all_sg[c[0]] for c in classes]
ln_list = [all_ln[c[0]] for c in classes]
cp_cnt = Counter(cp_list)
sg_cnt = Counter(sg_list)
ln_cnt = Counter(ln_list)
ln_elem_cnt = Counter(all_ln)


def collision_sizes(counter):
    return sorted([v for v in counter.values() if v > 1], reverse=True)


def refines(fine, coarse):
    d = defaultdict(set)
    for f, c in zip(fine, coarse):
        d[f].add(c)
    return all(len(v) == 1 for v in d.values())


# kernel of the line action and the image size
kernel_indices = [i for i in range(12) if all_lp[i] == tuple(range(6))]
minus_I = ((h(F(-1)), ZERO), (ZERO, h(F(-1))))
assert minus_I in G
kernel_set = {elems[i] for i in kernel_indices}
assert kernel_set == {IDENT, minus_I}
line_image_size = len({all_lp[i] for i in range(12)})
assert line_image_size == 6

summary = {
    "group": "W(G2) = D12",
    "order": len(G),
    "n_classes": len(classes),
    "n_roots": 12,
    "long_roots": 6,
    "short_roots": 6,
    "n_lines": 6,
    "class_size_multiset": sorted([len(c) for c in classes]),
    "class_size_sum": sum(len(c) for c in classes),
    "n_distinct_charpoly": len(cp_cnt),
    "charpoly_collision_group_sizes": collision_sizes(cp_cnt),
    "charpoly_collision_groups": [
        {"charpoly": cp_str(k), "multiplicity": v,
         "class_ids": [i for i, x in enumerate(cp_list) if x == k],
         "class_sizes": [len(classes[i]) for i, x in enumerate(cp_list) if x == k]}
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
         "class_ids": [i for i, x in enumerate(ln_list) if x == k],
         "class_sizes": [len(classes[i]) for i, x in enumerate(ln_list) if x == k]}
        for k, v in sorted(ln_cnt.items(), key=lambda kv: (-kv[1], kv[0])) if v > 1
    ],
    "line_rootct_type_counts_per_class": {ctype_str(k): v for k, v in sorted(ln_cnt.items(), key=lambda kv: (-kv[1], kv[0]))},
    "line_rootct_type_counts_per_element": {ctype_str(k): v for k, v in sorted(ln_elem_cnt.items(), key=lambda kv: (-kv[1], kv[0]))},
    "signed_refines_charpoly": refines(sg_list, cp_list),
    "charpoly_refines_signed": refines(cp_list, sg_list),
    "signed_strict_refinement_of_charpoly": refines(sg_list, cp_list) and len(sg_cnt) > len(cp_cnt),
    "line_refines_charpoly": refines(ln_list, cp_list),
    "charpoly_refines_line": refines(cp_list, ln_list),
    "signed_refines_line": refines(sg_list, ln_list),
    "line_refines_signed": refines(ln_list, sg_list),
    "element_order_distribution": dict(sorted(Counter(elem_order(M) for M in elems).items())),
    "kernel_of_line_action_is_center": True,
    "line_action_kernel_size": len(kernel_set),
    "line_action_image_size": line_image_size,
    "line_action_image_is_S3": line_image_size == 6,
    "abstract_model_same_permutation_group": (coord_perm_set == P),
    "abstract_model_signed_type_counts": {ctype_str(k): v for k, v in sorted(abstract_sgi.items(), key=lambda kv: (-kv[1], kv[0]))},
    "abstract_model_line_type_counts": {ctype_str(k): v for k, v in sorted(abstract_line_types.items(), key=lambda kv: (-kv[1], kv[0]))},
}

claims = {
    "order_12": summary["order"] == 12,
    "classes_6": summary["n_classes"] == 6,
    "roots_12": summary["n_roots"] == 12,
    "charpoly_distinct_5": summary["n_distinct_charpoly"] == 5,
    "signed_rootct_distinct_5": summary["n_distinct_signed_rootct"] == 5,
    "line_rootct_distinct_5_CLAIMED": summary["n_distinct_line_rootct"] == 5,
    "two_reflections_collide_in_charpoly": summary["charpoly_collision_group_sizes"] == [2],
    "two_reflections_collide_in_signed": summary["signed_rootct_collision_group_sizes"] == [2],
    "two_reflections_collide_in_line": summary["line_rootct_collision_group_sizes"][-1] == 2 and
                                        len(summary["line_rootct_collision_group_sizes"]) == 3,
    "reflection_charpoly_x2_minus_1": "x^2 + (0)x + (-1)" in {cp_str(x) for x in cp_list},
    "reflection_signed_type_2^5_1^2": "2^5 1^2" in {ctype_str(x) for x in sg_list},
}

out = {
    "method": "two independent W(G2)=D12 models: exact Q(sqrt(3)) 2x2 reflection "
              "matrices on the 12 G2 roots, and the abstract dihedral permutation "
              "action on the same 12 labelled roots; line action on the 6 antipodal "
              "pairs without sign canonicalisation",
    "summary": summary,
    "claim_checks_against_K3066_bullet": claims,
    "all_claims_holding": all(v for k, v in claims.items() if not k.endswith("_CLAIMED")),
    "class_table": class_rows,
}

with open(os.path.join(HERE, "output_g2.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)

print("W(G2) independent verification (two models agree)")
print("order:", len(G), " classes:", len(classes), " roots: 12 (6 long + 6 short)  lines: 6")
print("class sizes:", summary["class_size_multiset"])
print("element order distribution:", summary["element_order_distribution"])
print("line-action kernel size:", len(kernel_set), " image size:", line_image_size)
print()
print("distinct charpoly:", len(cp_cnt), " collision sizes:", collision_sizes(cp_cnt))
print("distinct signed  :", len(sg_cnt), " collision sizes:", collision_sizes(sg_cnt))
print("distinct line    :", len(ln_cnt), " collision sizes:", collision_sizes(ln_cnt))
print("line type counts per element:", summary["line_rootct_type_counts_per_element"])
print()
print("class table:")
for r in class_rows:
    print("  c%d |C|=%-2d ord=%-2d elements=%-16s cp=%-26s signed=%-10s line=%s" % (
        r["class_id"], r["class_size"], r["element_order"], ",".join(r["elements"]),
        r["charpoly"], r["signed_root_cycle_type_str"], r["line_root_cycle_type_str"]))
print()
print("claim checks:", json.dumps(claims, indent=2))
print()
print("KEY DISCREPANCY: K3066 claims G2 line rootct = 5; computed = %d." % len(ln_cnt))
print("  line types: %s" % summary["line_rootct_type_counts_per_element"])
print("  line collision groups: %s" % json.dumps(summary["line_rootct_collision_groups"]))
print("  reason: line action has kernel Z(W(G2))={1,-I} (order 2), image S3;")
print("          S3 has cycle types 1^6, 1^2 2^2, 3^2 on the two 3-element sets of lines.")
