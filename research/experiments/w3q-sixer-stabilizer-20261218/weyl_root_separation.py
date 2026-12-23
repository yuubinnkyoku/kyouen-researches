"""Root cycle type vs reflection characteristic polynomial across Weyl groups (K3066).

In W(E6), both the reflection characteristic polynomial (K3054) and the cycle type on
the 72 roots / sixers (K3062, K3064) separate all 25 classes.  Is the root cycle type
a generally finer invariant than the reflection charpoly?  We test the classical Weyl
groups W(A4)=S5, W(A5)=S6, W(B4), W(B5), W(B6), W(D4), W(D5), W(D6):

  * enumerate the group as (signed) permutations;
  * group into conjugacy classes (union-find over conjugation by generators);
  * compute the reflection characteristic polynomial and the cycle type on the roots;
  * compare the number of distinct values, collisions, and whether one partition
    refines the other.

Writes output/weyl_root_separation.json.
"""
import itertools
import json
import math
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


# ------------------------------------------------------------------------------
# groups as signed permutations: element = (perm, signs), g(e_i) = signs[i] e_{perm[i]}
# ------------------------------------------------------------------------------
def compose(g, h, n):
    pg, sg = g
    ph, sh = h
    return (tuple(pg[ph[i]] for i in range(n)),
            tuple(sh[i] * sg[ph[i]] for i in range(n)))


def inverse(g, n):
    p, s = g
    pi = [0] * n
    si = [0] * n
    for i in range(n):
        pi[p[i]] = i
        si[p[i]] = s[i]
    return (tuple(pi), tuple(si))


def signed_perms(n, kind):
    """All elements of W(B_n) or W(D_n), as (perm, signs)."""
    out = []
    for p in itertools.permutations(range(n)):
        for s in itertools.product((1, -1), repeat=n):
            if kind == "D" and math.prod(s) != 1:
                continue
            out.append((p, tuple(s)))
    return out


def perm_group(n):
    return [((p,), tuple()) for p in itertools.permutations(range(n))]


def roots_bd(n, kind):
    which = "BD" if kind == "B" else "D"
    seen = set()
    if kind == "B":
        for i in range(n):
            for s in (1, -1):
                v = [0] * n
                v[i] = s
                seen.add(tuple(v))
    for i in range(n):
        for j in range(i + 1, n):
            for si in (1, -1):
                for sj in (1, -1):
                    v = [0] * n
                    v[i] = si
                    v[j] = sj
                    seen.add(tuple(v))
    return sorted(seen)


def canon(v):
    for x in v:
        if x != 0:
            return tuple(v) if x > 0 else tuple(-x for x in v)
    raise ValueError("zero vector")


def roots_a(n):
    """Roots +/- (e_i - e_j) of A_{n-1} = S_n, as n-tuples."""
    seen = set()
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            v = [0] * n
            v[i] = 1
            v[j] = -1
            seen.add(tuple(v))
    return sorted(seen)


def action_signed(g, roots, n):
    p, s = g
    idx = {r: i for i, r in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[canon(w)])
    return out


def action_perm(p, roots, n):
    idx = {r: i for i, r in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += v[i]
        out.append(idx[canon(w)])
    return out


def orb_type(act):
    n = len(act)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = act[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]


def charpoly_matrix(M):
    n = len(M)
    Mk = [row[:] for row in M]
    tr = []
    for _ in range(1, n + 1):
        tr.append(sum(Mk[i][i] for i in range(n)))
        Mk = matmul(Mk, M)
    c = [1]
    for k in range(1, n + 1):
        s = sum(c[k - i] * tr[i - 1] for i in range(1, k + 1))
        assert (-s) % k == 0
        c.append((-s) // k)
    return tuple(c)


def divide_by_x_minus_1(c):
    """Exact division of ascending/descending? c is descending, c[0]=1, by (x-1)."""
    # synthetic division for descending coefficients: quotient c[:-1] shifted
    n = len(c) - 1
    q = [c[0]]
    for i in range(1, n):
        q.append(c[i] + q[-1])
    assert c[n] + q[-1] == 0
    return tuple(q)


def charpoly_signed(g, n):
    p, s = g
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[p[i]][i] = s[i]
    return charpoly_matrix(M)


def charpoly_perm(p, n):
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[p[i]][i] = 1
    c = charpoly_matrix(M)
    return divide_by_x_minus_1(c)


def analyze_signed(n, kind):
    elems = signed_perms(n, kind)
    idx = {g: i for i, g in enumerate(elems)}
    roots = roots_bd(n, kind)
    gens = []
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append((tuple(p), tuple([1] * n)))
    if kind == "B":
        s = [1] * n
        s[n - 1] = -1
        gens.append((tuple(range(n)), tuple(s)))
    else:
        s = [1] * n
        s[n - 2] = -1
        s[n - 1] = -1
        gens.append((tuple(range(n)), tuple(s)))

    parent = list(range(len(elems)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for g in elems:
        for s in gens:
            h = compose(compose(s, g, n), inverse(s, n), n)
            union(idx[g], idx[h])
    classes = defaultdict(list)
    for i, g in enumerate(elems):
        classes[find(i)].append(g)
    reps = [v[0] for v in classes.values()]
    table = []
    for g in reps:
        table.append((charpoly_signed(g, n), orb_type(action_signed(g, roots, n)),
                      len(classes[find(idx[g])])))
    return summarize(kind + str(n), len(elems), len(roots), table)


def analyze_perm(n):
    elems = list(itertools.permutations(range(n)))
    idx = {g: i for i, g in enumerate(elems)}
    roots = roots_a(n)
    gens = []
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append(tuple(p))
    parent = list(range(len(elems)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    # compose perm: (p q)[i] = p[q[i]]
    def comp(p, q):
        return tuple(p[q[i]] for i in range(n))

    def invp(p):
        r = [0] * n
        for i, x in enumerate(p):
            r[x] = i
        return tuple(r)

    for g in elems:
        for s in gens:
            h = comp(comp(s, g), invp(s))
            union(idx[g], idx[h])
    classes = defaultdict(list)
    for i, g in enumerate(elems):
        classes[find(i)].append(g)
    table = []
    for v in classes.values():
        g = v[0]
        table.append((charpoly_perm(g, n), orb_type(action_perm(g, roots, n)), len(v)))
    return summarize("A%d" % (n - 1), len(elems), len(roots), table)


def summarize(name, order, n_roots, table):
    # table: list of (charpoly, rootct, class_size)
    cp_cnt = Counter(t[0] for t in table)
    rt_cnt = Counter(t[1] for t in table)
    # refinement:
    #  rootct refines charpoly <=> whenever rootct equal, charpoly equal
    by_rt = defaultdict(set)
    by_cp = defaultdict(set)
    for c, r, sz in table:
        by_rt[r].add(c)
        by_cp[c].add(r)
    root_refines_cp = all(len(v) == 1 for v in by_rt.values())
    cp_refines_root = all(len(v) == 1 for v in by_cp.values())
    cp_coll = sorted([[str(c)] for c, k in cp_cnt.items() if k > 1])
    # better: list collision group sizes
    cp_sizes = sorted([k for k in cp_cnt.values() if k > 1], reverse=True)
    rt_sizes = sorted([k for k in rt_cnt.values() if k > 1], reverse=True)
    return {
        "name": name,
        "order": order,
        "n_classes": len(table),
        "n_roots": n_roots,
        "class_sizes_sum": sum(t[2] for t in table),
        "n_distinct_charpoly": len(cp_cnt),
        "n_distinct_root_cycle_type": len(rt_cnt),
        "charpoly_collision_group_sizes": cp_sizes,
        "rootct_collision_group_sizes": rt_sizes,
        "n_charpoly_collision_groups": len(cp_sizes),
        "n_rootct_collision_groups": len(rt_sizes),
        "rootct_refines_charpoly": root_refines_cp,
        "charpoly_refines_rootct": cp_refines_root,
        "charpoly_collisions_split_by_rootct": not cp_refines_root,
        "rootct_collisions_split_by_charpoly": not root_refines_cp,
    }


def main():
    groups = []
    for n in (5, 6):
        groups.append(analyze_perm(n))
    for n, kind in ((4, "B"), (5, "B"), (6, "B"), (4, "D"), (5, "D"), (6, "D")):
        groups.append(analyze_signed(n, kind))

    # E6 reference from previous outputs
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    sj = json.load(open(os.path.join(OUT, "scheme_zeta_functions.json"), encoding="utf-8"))
    # charpoly distinctness from K3054: n_distinct_L = 25
    zeta = json.load(open(os.path.join(OUT, "zeta_weil_polynomials.json"), encoding="utf-8"))
    e6 = {
        "name": "E6",
        "order": 51840,
        "n_classes": 25,
        "n_roots": 72,
        "n_distinct_charpoly": zeta["n_distinct_L"],
        "n_distinct_root_cycle_type": sj["distinct_zeta_types"]["72"],
    }
    e6["both_separate"] = (e6["n_distinct_charpoly"] == 25 and e6["n_distinct_root_cycle_type"] == 25)

    by = {g["name"]: g for g in groups}
    checks = {
        "orders_and_classes": all(
            g["order"] == g["class_sizes_sum"] for g in groups),
        "B4_expected_384_20": by["B4"]["order"] == 384 and by["B4"]["n_classes"] == 20,
        "B5_expected_3840_36": by["B5"]["order"] == 3840 and by["B5"]["n_classes"] == 36,
        "D4_expected_192_13": by["D4"]["order"] == 192 and by["D4"]["n_classes"] == 13,
        "D5_expected_1920_18": by["D5"]["order"] == 1920 and by["D5"]["n_classes"] == 18,
        "root_counts": all(g["n_roots"] == r for g, r in
                           zip(groups, [20, 30, 32, 50, 72, 24, 40, 60])),
        "E6_both_separate": e6["both_separate"],
        "B6_D6_orders": by["B6"]["order"] == 46080 and by["D6"]["order"] == 23040,
    }

    out = {
        "title": "Root cycle type vs reflection characteristic polynomial across Weyl groups",
        "question": "Is the root cycle type a finer class invariant than the reflection "
                    "characteristic polynomial? E6: both separate 25 classes. Tests: "
                    "A4,A5,B4,B5,B6,D4,D5,D6.",
        "groups": groups,
        "E6_reference": e6,
        "checks": checks,
    }
    with open(os.path.join(OUT, "weyl_root_separation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("%-4s %7s %4s %4s %4s %5s %5s  root-refines cp  cp-refines root"
          % ("grp", "order", "cl", "rts", "cp", "root", "rcol"))
    for g in groups:
        print("%-4s %7d %4d %4d %4d %5d %5d  %-15s %s" % (
            g["name"], g["order"], g["n_classes"], g["n_roots"],
            g["n_distinct_charpoly"], g["n_distinct_root_cycle_type"],
            g["n_rootct_collision_groups"], g["rootct_refines_charpoly"],
            g["charpoly_refines_rootct"]))
    print("E6:", e6)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
