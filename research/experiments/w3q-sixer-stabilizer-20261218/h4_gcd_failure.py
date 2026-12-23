"""Quantitative failure of gcd-type dependence for the non-rational W(H4) (K3017).

K3009: "class(g^d) depends only on gcd(d, |g|)" <=> G rational.
For rational Weyl groups the map d -> class map is controlled by gcd(d, exp(G)):
  - W(E6) (exp 360): 24 types over d=1..360 = tau(360)  (K3003)
  - W(E7) rational (K3012).
For the non-rational W(H4) this must fail.  Here we build W(H4) again
(120 roots, 14400 elements, 34 classes; as in K3011) and compute for
d = 1..120 the "class map signature": the tuple over the 34 class
representatives of the class of g^d.

  - count distinct signatures; test whether signature(d) = signature(gcd(d,60))
    (60 = exponent / Coxeter number h of H4);
  - find explicit d, d' with the same gcd(d,60) but different signatures
    (e.g. d=1 and d=7, gcd=1);
  - record the signature-count vs tau(60)=12.

Writes output/h4_gcd_failure.json.
"""
import json
import os
from collections import deque
from fractions import Fraction as Fr
from itertools import permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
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

    def refl(r):
        def f(x):
            c = mul((Fr(2), Fr(0)), dot(x, r))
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
    roots_of_classes = sorted(set(find(i) for i in range(len(elems))))
    reps = roots_of_classes  # index in elems of a class representative

    def ppow(a, m):
        res, b = I, a
        while m:
            if m & 1:
                res = compose(res, b)
            b = compose(b, b)
            m >>= 1
        return res

    # signature(d): tuple over class reps of class(g^d)
    def signature(d):
        out = []
        for r in reps:
            out.append(find(idx[ppow(elems[r], d)]))
        return tuple(out)

    sigs = {d: signature(d) for d in range(1, 121)}
    distinct = set(sigs.values())
    # test gcd(d,60) dependence
    from math import gcd
    mism = []
    for d in range(1, 121):
        g = gcd(d, 60)
        if sigs[d] != sigs[g]:
            mism.append(d)
    # first pair with same gcd but different signature
    pairs = []
    for d in range(1, 121):
        for e in range(d + 1, 121):
            if gcd(d, 60) == gcd(e, 60) and sigs[d] != sigs[e]:
                pairs.append([d, e, gcd(d, 60)])
                break
        if pairs:
            break
    # divisors of 60
    divs = [d for d in range(1, 61) if 60 % d == 0]
    div_sigs = {d: sigs[d] for d in divs}

    checks = {
        "group_14400_elements_34_classes": len(elems) == 14400 and len(reps) == 34,
        "gcd_dependence_fails_for_H4": len(mism) > 0,
        "explicit_pair_same_gcd_different_signature": len(pairs) > 0,
        "signature_count_exceeds_tau60": len(distinct) > 12,
        "all_divisor_d_sigs": len(div_sigs) == 12,
    }
    out = {
        "group": "W(H4)",
        "n_elements": len(elems),
        "n_classes": len(reps),
        "exponent_candidate": 60,
        "d_range": [1, 120],
        "n_distinct_signatures": len(distinct),
        "tau_60": 12,
        "d_with_gcd60_dependence_failure": mism[:20],
        "n_failure_d": len(mism),
        "first_pair_same_gcd_diff_signature": pairs[0] if pairs else None,
        "signature_equal_for_all_divisors": len(div_sigs) == 12,
        "checks": checks,
    }
    with open(os.path.join(OUT, "h4_gcd_failure.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("elements", len(elems), "classes", len(reps),
          "distinct sigs (d=1..120):", len(distinct), "tau60=12")
    print("failure d (sig(d)!=sig(gcd(d,60))):", mism[:20], "count", len(mism))
    print("first pair same gcd diff sig:", pairs[0] if pairs else None)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
