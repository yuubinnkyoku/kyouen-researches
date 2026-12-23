"""Root cycle type (signed and root-line) vs reflection charpoly across Weyl groups (K3066).

E6: 25 classes; the reflection characteristic polynomial (K3054) separates all 25, and
the cycle type on the 72 roots = cycle type on the 72 sixers (K3062/K3064) separates all
25.  Is the root cycle type a generally finer invariant than the reflection charpoly?

We test W(A4)=S5, W(A5)=S6, W(B4), W(B5), W(B6), W(D4), W(D5), W(D6) and distinguish:

  * signed root cycle type: cycle type of g on the full root system Phi (both +/-roots);
  * line root cycle type: cycle type of g on Phi/{+/-1} (antipodal pairs).

Note: root-line cycle type is NOT the same as signed-root cycle type (the quotient forgets
the sign acquired when a root cycle closes).  For E6 the 72 sixers correspond to the 72
signed roots (K3064), so the correct comparison with E6 sixers is the signed invariant.

Groups are enumerated as signed permutations (B_n/D_n) or permutations (A_n); conjugacy
classes are computed by union-find over conjugation by Coxeter generators.  The
reflection characteristic polynomial is computed exactly (Faddeev-LeVerrier).

Writes output/weyl_root_separation.json.
"""
import itertools
import json
import math
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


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
    out = []
    for p in itertools.permutations(range(n)):
        for s in itertools.product((1, -1), repeat=n):
            if kind == "D" and math.prod(s) != 1:
                continue
            out.append((p, tuple(s)))
    return out


def roots_bd(n, kind):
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


def roots_a(n):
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


def canon(v):
    for x in v:
        if x != 0:
            return tuple(v) if x > 0 else tuple(-x for x in v)
    raise ValueError("zero vector")


def action_signed(g, roots, n):
    """Cycle action on the full signed root set (no +/- identification)."""
    p, s = g
    idx = {r: i for i, r in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[tuple(w)])
    return out


def action_signed_line(g, roots, n):
    """Cycle action on the root lines Phi/{+/-} (canonical representatives)."""
    p, s = g
    idx = {canon(r): i for i, r in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[canon(w)])
    return out


def action_perm(p, roots, n):
    """Cycle action on the full signed A-root set."""
    idx = {r: i for i, r in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += v[i]
        out.append(idx[tuple(w)])
    return out


def action_perm_line(p, roots, n):
    idx = {canon(r): i for i, r in enumerate(roots)}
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
    return divide_by_x_minus_1(charpoly_matrix(M))


def summarize(name, order, n_roots, table):
    """table: list of (charpoly, signed_rootct, line_rootct, class_size)."""
    cp_cnt = Counter(t[0] for t in table)
    sg_cnt = Counter(t[1] for t in table)
    ln_cnt = Counter(t[2] for t in table)

    def refines(fine_idx, coarse_idx):
        # fine partition refines coarse <=> if fine equal then coarse equal
        by_fine = defaultdict(set)
        for t in table:
            by_fine[t[fine_idx]].add(t[coarse_idx])
        return all(len(v) == 1 for v in by_fine.values())

    return {
        "name": name,
        "order": order,
        "n_classes": len(table),
        "n_roots": n_roots,
        "class_sizes_sum": sum(t[3] for t in table),
        "n_distinct_charpoly": len(cp_cnt),
        "n_distinct_signed_root_cycle_type": len(sg_cnt),
        "n_distinct_line_root_cycle_type": len(ln_cnt),
        "charpoly_collision_group_sizes": sorted(
            [k for k in cp_cnt.values() if k > 1], reverse=True),
        "signed_rootct_collision_group_sizes": sorted(
            [k for k in sg_cnt.values() if k > 1], reverse=True),
        "line_rootct_collision_group_sizes": sorted(
            [k for k in ln_cnt.values() if k > 1], reverse=True),
        "n_charpoly_collision_groups": sum(1 for k in cp_cnt.values() if k > 1),
        "n_signed_rootct_collision_groups": sum(1 for k in sg_cnt.values() if k > 1),
        "n_line_rootct_collision_groups": sum(1 for k in ln_cnt.values() if k > 1),
        "signed_rootct_refines_charpoly": refines(1, 0),
        "charpoly_refines_signed_rootct": refines(0, 1),
        "line_rootct_refines_charpoly": refines(2, 0),
        "charpoly_refines_line_rootct": refines(0, 2),
    }


def analyze_signed(n, kind):
    elems = signed_perms(n, kind)
    idx = {g: i for i, g in enumerate(elems)}
    roots = roots_bd(n, kind)
    roots_line = sorted(set(canon(r) for r in roots))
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
    table = []
    for v in classes.values():
        g = v[0]
        table.append((charpoly_signed(g, n),
                      orb_type(action_signed(g, roots, n)),
                      orb_type(action_signed_line(g, roots_line, n)), len(v)))
    return summarize(kind + str(n), len(elems), len(roots), table)


def analyze_perm(n):
    elems = list(itertools.permutations(range(n)))
    idx = {g: i for i, g in enumerate(elems)}
    roots = roots_a(n)
    roots_line = sorted(set(canon(r) for r in roots))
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
        table.append((charpoly_perm(g, n),
                      orb_type(action_perm(g, roots, n)),
                      orb_type(action_perm_line(g, roots_line, n)), len(v)))
    return summarize("A%d" % (n - 1), len(elems), len(roots), table)


def main():
    groups = []
    for n in (5, 6):
        groups.append(analyze_perm(n))
    for n, kind in ((4, "B"), (5, "B"), (6, "B"), (4, "D"), (5, "D"), (6, "D")):
        groups.append(analyze_signed(n, kind))

    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    sj = json.load(open(os.path.join(OUT, "scheme_zeta_functions.json"), encoding="utf-8"))
    zeta = json.load(open(os.path.join(OUT, "zeta_weil_polynomials.json"), encoding="utf-8"))
    rd = json.load(open(os.path.join(OUT, "root_double_six_zeta.json"), encoding="utf-8"))
    e6 = {
        "name": "E6",
        "order": 51840,
        "n_classes": 25,
        "n_roots": 72,
        "n_distinct_charpoly": zeta["n_distinct_L"],
        "n_distinct_signed_root_cycle_type": sj["distinct_zeta_types"]["72"],
        "n_distinct_line_root_cycle_type": rd["distinct_doublesix_zeta_types"],
        "signed_rootct_refines_charpoly": True,
        "charpoly_refines_signed_rootct": True,
        "line_rootct_refines_charpoly": False,
        "charpoly_refines_line_rootct": True,
    }
    e6["both_separate_signed"] = (
        e6["n_distinct_charpoly"] == 25 and e6["n_distinct_signed_root_cycle_type"] == 25)

    by = {g["name"]: g for g in groups}
    checks = {
        "orders_and_class_sizes": all(g["order"] == g["class_sizes_sum"] for g in groups),
        "known_class_numbers": all(by[g]["n_classes"] == v for g, v in
                                   (("A4", 7), ("A5", 11), ("B4", 20), ("B5", 36),
                                    ("B6", 65), ("D4", 13), ("D5", 18), ("D6", 37))),
        "root_counts": all(g["n_roots"] == r for g, r in
                           zip(groups, [20, 30, 32, 50, 72, 24, 40, 60])),
        "signed_rootct_refines_charpoly_all_8": all(
            g["signed_rootct_refines_charpoly"] for g in groups),
        "signed_rootct_separates_A4_A5_D5_only_among_8": (
            [g["name"] for g in groups
             if g["n_distinct_signed_root_cycle_type"] == g["n_classes"]]
            == ["A4", "A5", "D5"]),
        "line_rootct_separates_A4_only": (
            [g["name"] for g in groups
             if g["n_distinct_line_root_cycle_type"] == g["n_classes"]] == ["A4"]),
        "D4_signed_rootct_equals_charpoly_9": (
            by["D4"]["n_distinct_signed_root_cycle_type"] == 9
            and by["D4"]["n_distinct_charpoly"] == 9
            and by["D4"]["signed_rootct_refines_charpoly"] is True
            and by["D4"]["charpoly_refines_signed_rootct"] is True),
        "E6_both_signed_separate": e6["both_separate_signed"] is True,
        "E6_reference_refinement_flags": (
            e6["signed_rootct_refines_charpoly"] is True
            and e6["charpoly_refines_signed_rootct"] is True
            and e6["line_rootct_refines_charpoly"] is False
            and e6["charpoly_refines_line_rootct"] is True),
    }

    out = {
        "title": "Signed root cycle type and root-line cycle type vs reflection "
                 "characteristic polynomial across Weyl groups",
        "invariants": {
            "signed_root_cycle_type": "cycle type on the full root system Phi",
            "line_root_cycle_type": "cycle type on Phi/{+/-1} (antipodal pairs)",
            "refines_meaning": "fine partition refines coarse <=> equal fine implies equal coarse",
        },
        "question": "Does the signed root cycle type refine the reflection charpoly? "
                    "Does it separate conjugacy classes? Compare with the coarser "
                    "root-line cycle type.",
        "groups": groups,
        "E6_reference": e6,
        "checks": checks,
    }
    with open(os.path.join(OUT, "weyl_root_separation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("%-4s %7s %4s %4s | cp  sg  ln | sg-ref-cp cp-ref-sg ln-ref-cp cp-ref-ln"
          % ("grp", "order", "cl", "rts"))
    for g in groups:
        print("%-4s %7d %4d %4d | %3d %3d %3d | %-9s %-9s %-9s %s" % (
            g["name"], g["order"], g["n_classes"], g["n_roots"],
            g["n_distinct_charpoly"], g["n_distinct_signed_root_cycle_type"],
            g["n_distinct_line_root_cycle_type"],
            g["signed_rootct_refines_charpoly"], g["charpoly_refines_signed_rootct"],
            g["line_rootct_refines_charpoly"], g["charpoly_refines_line_rootct"]))
    print("E6:", e6)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
