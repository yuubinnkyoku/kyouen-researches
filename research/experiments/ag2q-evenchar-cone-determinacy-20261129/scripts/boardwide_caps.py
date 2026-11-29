#!/usr/bin/env python3
"""boardwide_caps.py — complete census of ALL caps (no-3-collinear sets) of
AG(2,q) for q in {4,8} (even characteristic), by exhaustive memo DFS from the
empty set over the full board (not the cone). Reports the number of caps and
the size census of maximal caps (cand==0 termination), plus the all-even check.

This is a from-scratch independent board construction (GF(2^m) via
x^2+x+1 resp. x^3+x+1); the AG(2,8) cap total is an anchor against the
published K1300 census (9,136,801 safe positions).

Usage: boardwide_caps.py <q> <out.json>
"""
import collections
import json
import sys


def main():
    q = int(sys.argv[1])
    assert q in (4, 8)
    poly = 0x7 if q == 4 else 0xB
    deg = 2 if q == 4 else 3

    def gmul(a, b):
        r, aa = 0, a
        while b:
            if b & 1:
                r ^= aa
            b >>= 1
            aa <<= 1
        i = 2 * deg - 1
        while i >= deg:
            if (r >> i) & 1:
                r ^= poly << (i - deg)
            i -= 1
        return r

    gadd = lambda a, b: a ^ b
    gsub = lambda a, b: a ^ b
    N = q * q
    pair = {}

    def getpl(i, j):
        k = (i, j) if i < j else (j, i)
        v = pair.get(k)
        if v is None:
            x1, y1 = divmod(i, q)
            x2, y2 = divmod(j, q)
            dx, dy = gsub(x2, x1), gsub(y2, y1)
            m = 0
            for t in range(q):
                m |= 1 << (gadd(gmul(t, dx), x1) * q + gadd(gmul(t, dy), y1))
            v = m & ~((1 << i) | (1 << j))
            pair[k] = v
        return v

    def bits(m):
        r = []
        i = 0
        while m:
            if m & 1:
                r.append(i)
            m >>= 1
            i += 1
        return r

    FULL = (1 << N) - 1
    seen = set()
    maxcnt = collections.Counter()
    ncap = 0

    def dfs(m):
        nonlocal ncap
        if m in seen:
            return
        seen.add(m)
        ncap += 1
        pts = bits(m)
        cand = FULL & ~m
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                cand &= ~getpl(pts[a], pts[b])
        if cand == 0:
            maxcnt[len(pts)] += 1
            return
        cm = cand
        while cm:
            p = (cm & -cm).bit_length() - 1
            cm &= cm - 1
            dfs(m | (1 << p))

    dfs(0)
    out = {
        "impl": "py-boardwide-caps",
        "q": q,
        "caps_total": ncap,
        "maximal_cap_size_census": {str(k): v for k, v in sorted(maxcnt.items())},
        "all_maximal_caps_even": all(s % 2 == 0 for s in maxcnt),
    }
    with open(sys.argv[2], "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"q={q} caps={ncap} maximal={dict(sorted(maxcnt.items()))} "
          f"all_even={out['all_maximal_caps_even']}")


if __name__ == "__main__":
    main()
