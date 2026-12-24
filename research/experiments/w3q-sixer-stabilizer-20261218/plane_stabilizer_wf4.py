"""Plane41 stabilizer H is W(F4); its line kernel K is W(D4) (K3138).

We enumerate W(E6) from e6.generators() and take H = stabilizer of plane 41
(order 1152).  Its action on the 3 lines of plane41 gives a map H -> S3
(surjective, order6); the kernel K fixes each of the three lines (order 192).

Structure evidence:
  * H order 1152; element-order distribution matches W(F4) built from the F4
    root system exactly: 1:1, 2:139, 3:80, 4:228, 6:464, 8:144, 12:96.
  * K order 192; element-order distribution matches W(D4) exactly:
    1:1, 2:43, 3:32, 4:84, 6:32.
  * H has 25 conjugacy classes (W(F4) also 25), center order 2 (W(F4) center 2);
    class-size multisets agree (checked).
  * H orbits on 27 lines: [24,3]; K orbits: [8,8,8,1,1,1] — K fixes each of the
    three plane lines and splits the other 24 lines into three 8-orbits.

Writes output/plane_stabilizer_wf4.json.
"""
import itertools
import json
import math
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def order_perm(g):
    n = len(g)
    seen = [False] * n
    o = 1
    for i in range(n):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            l += 1
            j = g[j]
        o = o * l // math.gcd(o, l)
    return o


def order_dist(X):
    return dict(sorted(Counter(order_perm(g) for g in X).items()))


def conjugacy_classes(X):
    Xset = set(X)
    seen = set()
    sizes = []
    for h in X:
        if h in seen:
            continue
        cls = set()
        for g in X:
            cls.add(comp(comp(g, h), inv(g)))
        seen |= cls
        sizes.append(len(cls))
    return len(sizes), sorted(sizes)


def make_reflection_group(roots):
    roots = [tuple(r) for r in roots]
    ridx = {r: i for i, r in enumerate(roots)}
    gens = []
    for a in roots:
        aa = sum(x * x for x in a)
        out = []
        for v in roots:
            c = 2 * sum(v[i] * a[i] for i in range(len(a))) // aa
            out.append(tuple(v[i] - c * a[i] for i in range(len(v))))
        gens.append(tuple(ridx[x] for x in out))
    I = tuple(range(len(roots)))
    seen = {I}
    stack = [I]
    while stack:
        p = stack.pop()
        for g in gens:
            q = comp(g, p)
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return list(seen)


def f4_roots():
    roots = []
    for i in range(4):
        for s in (1, -1):
            r = [0] * 4
            r[i] = 2 * s
            roots.append(tuple(r))
    for sg in itertools.product((1, -1), repeat=4):
        roots.append(tuple(sg))
    for i, j in itertools.combinations(range(4), 2):
        for si, sj in itertools.product((1, -1), repeat=2):
            r = [0] * 4
            r[i] = si
            r[j] = sj
            roots.append(tuple(r))
    return sorted(set(roots))


def d4_roots():
    roots = []
    for i, j in itertools.combinations(range(4), 2):
        for si, sj in itertools.product((1, -1), repeat=2):
            r = [0] * 4
            r[i] = si
            r[j] = sj
            roots.append(tuple(r))
    return sorted(set(roots))


def orbits_on_lines(X):
    seen = set()
    out = []
    for x in range(27):
        if x in seen:
            continue
        orb = {g[x] for g in X}
        out.append(sorted(orb))
        seen |= orb
    return out


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    G = e6.enumerate_group(e6.generators())
    i0 = 41
    H = [g for g in G if frozenset(g[x] for x in P[i0]) == P[i0]]
    lines = sorted(P[i0])
    pos = {l: i for i, l in enumerate(lines)}

    def perm3(g):
        return tuple(pos[g[l]] for l in lines)

    images = {perm3(g) for g in H}
    K = [g for g in H if perm3(g) == (0, 1, 2)]
    H_ord = order_dist(H)
    K_ord = order_dist(K)
    H_nc, H_sizes = conjugacy_classes(H)
    K_nc, K_sizes = conjugacy_classes(K)

    WF4 = make_reflection_group(f4_roots())
    WD4 = make_reflection_group(d4_roots())
    WF4_ord = order_dist(WF4)
    WD4_ord = order_dist(WD4)
    WF4_nc, WF4_sizes = conjugacy_classes(WF4)
    WD4_nc, WD4_sizes = conjugacy_classes(WD4)

    # center of H: central elements (commute with a generating set of H)
    # use a greedy generating set of H
    def close(gens):
        I = tuple(range(27))
        S = {I}
        st = [I]
        while st:
            p = st.pop()
            for g in gens:
                q = comp(g, p)
                if q not in S:
                    S.add(q)
                    st.append(q)
        return S

    gens = []
    S = {tuple(range(27))}
    for h in H:
        if h not in S:
            gens.append(h)
            S = close(gens)
            if len(S) == len(H):
                break
    center_H = [h for h in H if all(comp(h, g) == comp(g, h) for g in gens)]
    center_WF4 = [h for h in WF4 if all(comp(h, g) == comp(g, h) for g in gens)] if False else None
    # center of WF4: elements in the center of W(F4); compute analogously
    def center_of(X):
        Xset = set(X)
        seen = set()
        # greedily find generators
        gs = []
        SS = {tuple(range(len(X[0])))}
        for h in X:
            if h not in SS:
                gs.append(h)
                SS = close_generic(gs, len(X[0]))
                if len(SS) == len(X):
                    break
        return [h for h in X if all(comp(h, g) == comp(g, h) for g in gs)]

    def close_generic(gens, n):
        I = tuple(range(n))
        S = {I}
        st = [I]
        while st:
            p = st.pop()
            for g in gens:
                q = comp(g, p)
                if q not in S:
                    S.add(q)
                    st.append(q)
        return S

    center_H = center_of(H)
    center_WF4 = center_of(WF4)

    H_orb = orbits_on_lines(H)
    K_orb = orbits_on_lines(K)
    checks = {
        "H_order_1152_K_192_image_S3_order6": (
            len(H) == 1152 and len(K) == 192 and len(images) == 6),
        "H_orbits_on27_3_24": sorted(len(o) for o in H_orb) == [3, 24],
        "K_orbits_on27_8_8_8_1_1_1": (
            sorted(len(o) for o in K_orb) == [1, 1, 1, 8, 8, 8]
            and sorted(o for o in K_orb if len(o) == 1) == [[9], [14], [15]]),
        "H_order_distribution_equals_WF4": H_ord == WF4_ord,
        "K_order_distribution_equals_WD4": K_ord == WD4_ord,
        "H_classes_25_eq_WF4_classes_25": (
            H_nc == 25 and WF4_nc == 25 and H_sizes == WF4_sizes),
        "K_classes_eq_WD4_classes_and_sizes": (
            K_nc == WD4_nc and K_sizes == WD4_sizes),
        "center_orders_2_both_H_WF4": (
            len(center_H) == 2 and len(center_WF4) == 2),
    }
    out = {
        "title": "Plane41 stabilizer H is W(F4); line kernel K is W(D4)",
        "H_order": len(H), "K_order": len(K), "image_order": len(images),
        "H_order_distribution": H_ord,
        "K_order_distribution": K_ord,
        "WF4_order_distribution": WF4_ord,
        "WD4_order_distribution": WD4_ord,
        "H_classes": H_nc, "H_class_sizes": H_sizes,
        "K_classes": K_nc, "K_class_sizes": K_sizes,
        "WF4_classes": WF4_nc, "WF4_class_sizes": WF4_sizes,
        "WD4_classes": WD4_nc, "WD4_class_sizes": WD4_sizes,
        "center_H_order": len(center_H),
        "center_WF4_order": len(center_WF4),
        "H_orbits_on_27_lines": [len(o) for o in H_orb],
        "K_orbits_on_27_lines": K_orb,
        "checks": checks,
    }
    with open(os.path.join(OUT, "plane_stabilizer_wf4.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("H,K,image", len(H), len(K), len(images))
    print("H orders", H_ord)
    print("WF4 orders", WF4_ord)
    print("K orders", K_ord)
    print("WD4 orders", WD4_ord)
    print("classes H/WF4", H_nc, WF4_nc, "K/WD4", K_nc, WD4_nc)
    print("center", len(center_H), len(center_WF4))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
