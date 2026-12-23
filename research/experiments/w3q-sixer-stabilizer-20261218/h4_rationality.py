"""Rationality of W(H4): non-rational (K3011).

Continues K3009/K3010 (rationality = gcd(d,|g|) dependence of class(g^d)).

W(H4) has order 14400 and 120 roots in R^4 (600-cell vertices).  Construction
used here (exact arithmetic in Q(phi), phi = (1+sqrt5)/2, encoded as pairs
(a,b) = a + b*phi):

  candidate roots: (+-1,0,0,0), (+-1/2)^4, and all coordinate permutations of
  (0, +-1/2, +-phi/2, +-1/(2*phi))  -> 216 candidates (superset of H4 roots);

  a simple system with Dynkin diagram 5-3-3-3 was found in the candidate pool
  by inner-product search:  2<alpha1,alpha2> = -phi,  2<alpha2,alpha3> = -1,
  2<alpha3,alpha4> = -1, all other 2<alpha_i,alpha_j> = 0.
  Reflections in the 4 simple roots generate a root system of 120 roots and a
  group of order 14400 = |W(H4)|; conjugacy classes are computed by union-find
  over conjugation by the generators (34 classes; exponent 30; orders
  {1,2,3,4,5,6,10,12,15,20,30}).
  Rationality check: exists g of order 10 and m=3 (gcd(3,10)=1) with
  g^3 not conjugate to g  =>  W(H4) is NOT rational.

Writes output/h4_rationality.json.
"""
import json
import os
from collections import deque
from fractions import Fraction as Fr
from itertools import permutations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

Z = (Fr(0), Fr(0))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def neg(x):
    return (-x[0], -x[1])


def dot(x, y):
    acc = Z
    for a, b in zip(x, y):
        acc = add(acc, mul(a, b))
    return acc


def main():
    pool = set()
    for i in range(4):
        for s in (1, -1):
            v = [Z] * 4
            v[i] = (Fr(s), Fr(0))
            pool.add(tuple(v))
    for signs in product((1, -1), repeat=4):
        pool.add(tuple((Fr(s, 2), Fr(0)) for s in signs))
    base = [Z, (Fr(1, 2), Fr(0)), (Fr(0), Fr(1, 2)), (Fr(-1, 2), Fr(1, 2))]
    for p in permutations(range(4)):
        for signs in product((1, -1), repeat=4):
            v = [neg(base[i]) if signs[i] == -1 else base[i] for i in p]
            pool.add(tuple(v))
    pool = list(pool)

    def ip2(r, s):
        return mul((Fr(2), Fr(0)), dot(r, s))

    negphi = (Fr(0), Fr(-1))
    mhalf = (Fr(-1), Fr(0))
    zero = (Fr(0), Fr(0))
    S = None
    for i in range(len(pool)):
        if S:
            break
        for j in range(len(pool)):
            if ip2(pool[i], pool[j]) != negphi:
                continue
            if S:
                break
            for k in range(len(pool)):
                if (k in (i, j) or ip2(pool[j], pool[k]) != mhalf
                        or ip2(pool[i], pool[k]) != zero):
                    continue
                for l in range(len(pool)):
                    if (l in (i, j, k) or ip2(pool[k], pool[l]) != mhalf
                            or ip2(pool[i], pool[l]) != zero
                            or ip2(pool[j], pool[l]) != zero):
                        continue
                    S = [pool[i], pool[j], pool[k], pool[l]]
                    break
                if S:
                    break
            if S:
                break
            if S:
                break
    assert S is not None

    def refl(r):
        def f(x):
            c = mul((Fr(2), Fr(0)), dot(x, r))  # all roots have norm 1
            return tuple(add(x[i], neg(mul(c, r[i]))) for i in range(4))
        return f

    rf = [refl(r) for r in S]
    roots = set(S)
    changed = True
    while changed:
        changed = False
        for r in list(roots):
            for f in rf:
                y = f(r)
                if y not in roots:
                    roots.add(y)
                    changed = True
    roots = list(roots)
    ridx = {r: i for i, r in enumerate(roots)}
    perms = [tuple(ridx[refl(r)(x)] for x in roots) for r in S]

    def compose(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def invperm(p):
        q = [0] * len(p)
        for i, x in enumerate(p):
            q[x] = i
        return tuple(q)

    I = tuple(range(len(roots)))
    seen = {I}
    dq = deque([I])
    while dq:
        a = dq.popleft()
        for g in perms:
            b = compose(g, a)
            if b not in seen:
                seen.add(b)
                dq.append(b)
    elems = list(seen)
    idx = {e: i for i, e in enumerate(elems)}
    ginv = [invperm(g) for g in perms]
    parent = list(range(len(elems)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i, a in enumerate(elems):
        for g, gi in zip(perms, ginv):
            union(i, idx[compose(g, compose(a, gi))])
    classes = {}
    for i in range(len(elems)):
        classes.setdefault(find(i), []).append(i)

    def perm_order(p):
        seen2 = [False] * len(p)
        o = 1
        for i in range(len(p)):
            if not seen2[i]:
                j, l = i, 0
                while not seen2[j]:
                    seen2[j] = True
                    j = p[j]
                    l += 1
                o = o * l // gcd(o, l)
        return o

    orders = [perm_order(a) for a in elems]

    def perm_pow(a, m):
        res, base_p = I, a
        while m:
            if m & 1:
                res = compose(res, base_p)
            base_p = compose(base_p, base_p)
            m >>= 1
        return res

    counter = None
    for i, a in enumerate(elems):
        n = orders[i]
        root = find(i)
        for m in range(1, n + 1):
            if gcd(m, n) == 1 and find(idx[perm_pow(a, m)]) != root:
                counter = {"order": n, "m": m}
                break
        if counter:
            break

    out = {
        "group": "W(H4)",
        "order": len(elems),
        "n_roots": len(roots),
        "n_classes": len(classes),
        "exponent": max(orders),
        "orders": sorted(set(orders)),
        "simple_root_ip2_matrix": [[str(ip2(S[a], S[b])) for b in range(4)]
                                   for a in range(4)],
        "simple_roots": [[str(x) for x in r] for r in S],
        "rational": counter is None,
        "counterexample": counter,
        "checks": {
            "order_14400": len(elems) == 14400,
            "roots_120": len(roots) == 120,
            "classes_34": len(classes) == 34,
            "exponent_30": max(orders) == 30,
            "non_rational_with_counterexample": counter is not None
                                                and gcd(counter["m"], counter["order"]) == 1,
        },
    }
    with open(os.path.join(OUT, "h4_rationality.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("order", out["order"], "roots", out["n_roots"], "classes", out["n_classes"],
          "exp", out["exponent"], "rational", out["rational"], "ce", counter)
    print("checks all true:", all(out["checks"].values()))
    return out


if __name__ == "__main__":
    main()
