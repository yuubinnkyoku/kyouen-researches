"""Adversarial check: brute-force homology of small complexes of finite abelian
groups by enumerating elements (no Smith normal form at all), compared with
diamond.exact_homology.

A complex of *finite* abelian groups is given by orders[k] (all > 0) and the
matrices d_k (dense ints).  We enumerate the actual group elements, compute
kernels and images as plain sets of tuples, and identify the quotient group by
counting its p^k-torsion subgroups.  Completely independent of integral.py.
"""

import itertools
import random

import diamond as D


def Zpow(orders):
    """All elements of prod Z/orders[i] as tuples."""
    return list(itertools.product(*[range(a) for a in orders]))


def apply_matrix(mat, vec, orders_in):
    """mat (rows x cols) acting on vec reduced mod orders_in; returns tuple."""
    out = []
    for row in mat:
        s = sum(c * v for c, v in zip(row, vec))
        out.append(s)
    return out


def normalise(mat, orders_in):
    """Reduce a (rows x cols) matrix mod orders_in (columns) -> integer matrix."""
    rows = len(mat)
    cols = len(orders_in)
    return [[mat[i][j] for j in range(cols)] for i in range(rows)]


def is_homomorphism(mat, orders_out, orders_in):
    """d(a_j e_j) must be 0 in the target group for every torsion generator."""
    for j, a in enumerate(orders_in):
        col = [mat[i][j] * a for i in range(len(orders_out))]
        for i, o in enumerate(orders_out):
            if col[i] % o:
                return False
    return True


def dmap(mat, orders_out, orders_in, vec):
    img = apply_matrix(mat, vec, orders_in)
    return tuple(img[i] % orders_out[i] for i in range(len(orders_out)))


def homology_brute(orders, mats):
    """orders[k] finite; mats[k] is d_k : C_k -> C_{k-1} (rows = len(orders[k-1])).

    Returns {k: (type-list, order)} found purely by enumeration.
    """
    top = len(orders) - 1
    groups = [Zpow(o) for o in orders]
    zero = [tuple(0 for _ in o) for o in orders]
    ker = [None] * len(orders)
    zer = [tuple(0 for _ in o) for o in orders]
    im = [{zer[k]} for k in range(len(orders))]
    for k in range(top + 1):
        if k == 0:
            ker[0] = set(groups[0])
            continue
        mat = mats[k]
        assert is_homomorphism(mat, orders[k - 1], orders[k]), ("not a hom", k)
        ker[k] = set()
        for v in groups[k]:
            if dmap(mat, orders[k - 1], orders[k], v) == zero[k - 1]:
                ker[k].add(v)
        imset = set()
        for w in groups[k]:
            imset.add(dmap(mat, orders[k - 1], orders[k], w))
        im[k - 1] = imset
    out = {}
    for k in range(top + 1):
        kerg = ker[k]
        img = im[k]
        assert img <= kerg, ("d^2 != 0", k)
        # cosets of img inside kerg
        reps = []
        seen = set()
        for v in sorted(kerg):
            if v in seen:
                continue
            reps.append(v)
            for w in img:
                seen.add(tuple((v[i] + w[i]) % orders[k][i] for i in range(len(v))))
        assert set(seen) == kerg
        type_ = type_of_coset_group(reps, img, orders[k])
        out[k] = (type_, len(reps))
    return out


def add(v, w, orders):
    return tuple((a + b) % o for a, b, o in zip(v, w, orders))


def smul(n, v, orders):
    return tuple((n * a) % o for a, o in zip(v, orders))


def type_of_coset_group(reps, sub, orders):
    """Isomorphism type of the group of cosets reps + sub, by counting p^i-torsion."""
    n = len(reps)
    primes = {}
    for p in factor(n):
        profile = []
        i = 1
        while True:
            pk = p ** i
            cnt = 0
            for r in reps:
                if smul(pk, r, orders) in sub:
                    cnt += 1
            profile.append(cnt)
            if cnt == n or i > 30:
                break
            i += 1
        # k_i = #{j : e_j >= i} = log_p(|A[p^i]| / |A[p^{i-1}]|)
        counts = []
        prev = 1
        for c in profile:
            val = c // prev
            e = 0
            while val % p == 0:
                val //= p
                e += 1
            counts.append(e)
            prev = c
        exps = []
        for idx, k in enumerate(counts):
            nxt = counts[idx + 1] if idx + 1 < len(counts) else 0
            exps.extend([idx + 1] * (k - nxt))
        primes[p] = sorted(exps, reverse=True)
    out = []
    for p, exps in primes.items():
        for e in exps:
            out.append(p ** e)
    return sorted(out)


def factor(n):
    out = {}
    m = n
    p = 2
    while p * p <= m:
        while m % p == 0:
            out[p] = out.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def dense(mat, rows, cols):
    """diamond's columns-style (list of {row: value}) -> dense matrix."""
    out = [[0] * cols for _ in range(rows)]
    for j, col in enumerate(mat):
        for i, v in col.items():
            out[i][j] = v
    return out


def columns_style(mat):
    """dense matrix -> diamond's column dicts."""
    cols = []
    for j in range(len(mat[0]) if mat else 0):
        col = {}
        for i in range(len(mat)):
            if mat[i][j]:
                col[i] = mat[i][j]
        cols.append(col)
    return cols


def elementary(factors):
    """invariant factors -> sorted list of prime powers."""
    out = []
    for a in factors:
        assert a > 0
        for p, e in factor(a).items():
            out.append(p ** e)
    return sorted(out)


def compare(orders, mats, verbose=False):
    """orders[k] all > 0. mats[k] dense d_k. Returns list of mismatches."""
    got = D.exact_homology(orders, {k: columns_style(m) for k, m in mats.items() if k})
    want = homology_brute(orders, mats)
    bad = []
    for k in range(len(orders)):
        g = elementary(got[k])
        w = sorted(want[k][0])
        if g != w:
            bad.append((k, g, w, got, want))
    if verbose:
        return got, want, bad
    return bad


def random_finite_case(rng, maxdeg=3, maxgen=3, maxord=6, modulus_choices=(1, 2, 3, 4, 6)):
    top = rng.randint(0, maxdeg)
    orders = [[rng.choice(modulus_choices) for _ in range(rng.randint(0, maxgen))]
              for _ in range(top + 1)]
    mats = {}
    for k in range(1, top + 1):
        rows, cols = len(orders[k - 1]), len(orders[k])
        mat = [[rng.randint(-3, 3) for _ in range(cols)] for _ in range(rows)]
        mats[k] = mat
    return orders, mats


def main():
    rng = random.Random(20261216)
    checked = 0
    failed = []
    for trial in range(4000):
        orders, mats = random_finite_case(rng)
        if any(len(o) == 0 for o in orders):
            continue
        # validity: every d_k a homomorphism and d^2 = 0
        ok = True
        for k in range(1, len(orders)):
            if not is_homomorphism(mats[k], orders[k - 1], orders[k]):
                ok = False
                break
            if k >= 2:
                prod = [[sum(mats[k - 1][i][t] * mats[k][t][j]
                             for t in range(len(orders[k - 1])))
                         for j in range(len(orders[k]))]
                        for i in range(len(orders[k - 2]))]
                if any(v for row in prod for v in row):
                    ok = False
                    break
        if not ok:
            continue
        # keep sizes tiny so enumeration is fast
        big = False
        for o in orders:
            size = 1
            for a in o:
                size *= a
            if size > 400:
                big = True
        if big:
            continue
        checked += 1
        bad = compare(orders, mats)
        if bad:
            failed.append((orders, mats, bad))
            if len(failed) > 6:
                break
    print("valid finite cases checked:", checked)
    print("mismatches:", len(failed))
    for orders, mats, bad in failed[:6]:
        print("orders", orders, "mats", mats)
        for k, g, w, got, want in bad:
            print("  degree", k, "diamond", g, "brute", w)
    return failed


if __name__ == "__main__":
    main()
