"""Rationality of W(E7), W(B7), W(D7): all rational (K3012).

Continues K3009-K3011 (rationality = gcd(d,|g|) dependence of class(g^d)).

W(E7) has order 2,903,040.  We enumerate it as a permutation group on the 126
E7 roots (E8 roots orthogonal to e7+e8), with elements stored as 126-byte
permutations and composition via bytes.translate (C speed).

  - 7 random reflections generate W(E7): BFS gives 2,903,040 elements in ~14 s.
  - conjugacy classes via union-find over conjugation by the generators:
    60 classes (W(E7) has 60 classes), exponent 30, element orders
    {1,2,3,4,5,6,7,8,9,10,12,14,15,18,30}.
  - rationality: for one representative of each of the 60 classes, for all m
    coprime to its order, a^m lies in the same class -> W(E7) is RATIONAL.
    (75 s total; memory ~1 GB.)

W(B7) (order 645120) and W(D7) (order 322560) are computed as permutations of
the 14 signed points, same methods; both rational.
W(E8) (696729600) remains out of reach of this exhaustive method.

Writes output/weyl_e7_rationality.json.
"""
import json
import os
import random
import time
from array import array
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
TAIL126 = bytes(range(126, 256))
TAIL14 = bytes(range(14, 256))


def e7_roots():
    R = set()
    for i, j in combinations(range(8), 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * 8
                v[i] = si
                v[j] = sj
                R.add(tuple(v))
                R.add(tuple(-x for x in v))
    for signs in product((1, -1), repeat=8):
        if sum(1 for s in signs if s == -1) % 2 == 0:
            v = tuple(Fr(s, 2) for s in signs)
            R.add(v)
            R.add(tuple(-x for x in v))
    r0 = (0, 0, 0, 0, 0, 0, 1, 1)  # e7 + e8

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    E7 = [r for r in R if dot(r, r0) == 0]
    return E7


def perm_order(p, n):
    vis = bytearray(n)
    o = 1
    for i in range(n):
        if not vis[i]:
            j, l = i, 0
            while not vis[j]:
                vis[j] = 1
                j = p[j]
                l += 1
            o = o * l // gcd(o, l)
    return o


def uf_rat(elems, seen, perms, tail, n_pts):
    n = len(elems)
    I = bytes(range(n_pts))

    def invperm(p):
        q = bytearray(n_pts)
        for i, x in enumerate(p):
            q[x] = i
        return bytes(q)

    ginv = [invperm(g) for g in perms]
    tabs = [g + tail for g in perms]
    parent = array('i', range(n))

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            y = parent[x]
            parent[x] = root
            x = y
        return root

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i, a in enumerate(elems):
        Ta = a + tail
        for gi, Tg in zip(ginv, tabs):
            union(i, seen[gi.translate(Ta).translate(Tg)])
    rootset = {}
    for i in range(n):
        rootset.setdefault(find(i), []).append(i)
    reps = sorted(rootset)

    def compose(p, q):
        return q.translate(p + tail)

    def perm_pow(a, m):
        res, base = I, a
        while m:
            if m & 1:
                res = compose(res, base)
            base = compose(base, base)
            m >>= 1
        return res

    bad = None
    orders = []
    for r in reps:
        a = elems[r]
        n_a = perm_order(a, n_pts)
        orders.append(n_a)
        for m in range(1, n_a + 1):
            if gcd(m, n_a) == 1:
                if find(seen[perm_pow(a, m)]) != find(r):
                    bad = {"order": n_a, "m": m}
                    break
        if bad:
            break
    return {"order": n, "n_classes": len(reps), "exponent": max(orders),
            "orders": sorted(set(orders)), "rational": bad is None,
            "counterexample": bad}


def e7():
    t0 = time.time()
    E7 = e7_roots()
    idxs = {r: i for i, r in enumerate(E7)}

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def refl_perm(r):
        rr = dot(r, r)
        out = []
        for x in E7:
            c = dot(x, r) * 2 / rr
            y = tuple(x[i] - c * r[i] for i in range(8))
            out.append(idxs[y])
        return bytes(out)

    random.seed(1)
    roots = [E7[random.randrange(126)] for _ in range(7)]
    perms = [refl_perm(r) for r in roots]
    tabs = [p + TAIL126 for p in perms]
    I = bytes(range(126))
    seen = {I: 0}
    elems = [I]
    for a in elems:
        for T in tabs:
            b = a.translate(T)
            if b not in seen:
                seen[b] = len(elems)
                elems.append(b)
    assert len(elems) == 2903040
    res = uf_rat(elems, seen, perms, TAIL126, 126)
    res["n_roots"] = 126
    res["seconds"] = round(time.time() - t0, 1)
    return res


def signed14(n, even):
    """W(B7)/W(D7) as permutations of the 2n signed points (0..n-1 plus, n..2n-1 minus)."""
    gens = []
    # adjacent swaps
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append((tuple(p), tuple([1] * n)))
    if not even:
        s = [1] * n
        s[-1] = -1
        gens.append((tuple(range(n)), tuple(s)))
    else:
        s = [1] * n
        s[-1] = s[-2] = -1
        gens.append((tuple(range(n)), tuple(s)))
        p = list(range(n))
        p[-1], p[-2] = p[-2], p[-1]
        gens.append((tuple(p), tuple([1] * n)))

    def to_perm(ps):
        p, s = ps
        img = [0] * (2 * n)
        for i in range(n):
            if s[i] == 1:
                img[i] = p[i]
                img[n + i] = n + p[i]
            else:
                img[i] = n + p[i]
                img[n + i] = p[i]
        return bytes(img)

    perms = [to_perm(g) for g in gens]
    tabs = [p + TAIL14 for p in perms]
    I = bytes(range(2 * n))
    seen = {I: 0}
    elems = [I]
    for a in elems:
        for T in tabs:
            b = a.translate(T)
            if b not in seen:
                seen[b] = len(elems)
                elems.append(b)
    res = uf_rat(elems, seen, perms, TAIL14, 2 * n)
    return res


def main():
    t0 = time.time()
    out = {}
    out["W(E7)"] = e7()
    out["W(B7)"] = signed14(7, False)
    out["W(D7)"] = signed14(7, True)
    out["W(E8)"] = {"order": 696729600, "rational": None, "computed": False}
    ch = {
        "W_E7_order_2903040": out["W(E7)"]["order"] == 2903040,
        "W_E7_60_classes": out["W(E7)"]["n_classes"] == 60,
        "W_E7_exponent_30": out["W(E7)"]["exponent"] == 30,
        "W_E7_rational": out["W(E7)"]["rational"] is True,
        "W_B7_order_645120_classes_110": out["W(B7)"]["order"] == 645120
                                        and out["W(B7)"]["n_classes"] == 110,
        "W_B7_rational": out["W(B7)"]["rational"] is True,
        "W_D7_order_322560": out["W(D7)"]["order"] == 322560,
        "W_D7_rational": out["W(D7)"]["rational"] is True,
        "all_tested_crystallographic_rational": all(
            out[k]["rational"] is True for k in ("W(E7)", "W(B7)", "W(D7)")),
    }
    out["checks"] = ch
    out["seconds_total"] = round(time.time() - t0, 1)
    with open(os.path.join(OUT, "weyl_e7_rationality.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("W(E7)", out["W(E7)"]["order"], out["W(E7)"]["n_classes"],
          out["W(E7)"]["exponent"], out["W(E7)"]["rational"])
    print("W(B7)", out["W(B7)"]["order"], out["W(B7)"]["n_classes"],
          out["W(B7)"]["rational"])
    print("W(D7)", out["W(D7)"]["order"], out["W(D7)"]["n_classes"],
          out["W(D7)"]["rational"])
    print("checks all true:", all(ch.values()))
    return out


if __name__ == "__main__":
    main()
