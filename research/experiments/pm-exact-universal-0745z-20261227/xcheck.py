#!/usr/bin/env python3
# Independent Python cross-check (separate code path from the JS engine).
# Raw memoized recursion implementing the game definition directly.
# Checks (samples; the JS battery covers the complete ranges):
#   A1 row s = PM(s,.) complete for the remaining class (s even, ones=1, |X|>=3)
#      s=6..12 complete + spots s=14,16
#   A2 B-child premise: H(t; X\\{1}; s) = c_s(t) (far range samples)
#   A3 far avoidance: rho avoids forbidden value (samples, both parities)
#   A4 C-PM identity samples (both parities, exception point)
import sys

sys.setrecursionlimit(100000)

memo = {}


def norm(x):
    return tuple(sorted(x, reverse=True))


def h(r, x, z):
    if r == 0:
        return 0
    key = (r, x, z)
    if key in memo:
        return memo[key]
    opts = set()
    for t in sorted(set(x)):
        if t >= 2:
            y = list(x)
            y.remove(t)
            y.append(t - 1)
            opts.add(h(r - 1, norm(y), z))
        else:
            y = list(x)
            y.remove(1)
            opts.add(h(r - 1, norm(y), z + 1))
    if z >= 1:
        opts.add(1 ^ h(r - 1, x, z - 1))
    g = 0
    while g in opts:
        g += 1
    memo[key] = g
    return g


def q(k):
    return k if k % 2 == 1 else k - 1


def pm(s, r):
    m = q(s + 1)
    if r <= m:
        return 2 if r % 2 == 1 else 0
    return s % 2


def vtok(x, z, r):
    # K0832 single-token closed form (transcribed independently from the theorem statement)
    if z == 0:
        return min(r, x) % 2
    if z == x:
        if r % 2 == 1 and r <= 2 * x - 1:
            return 2
        if r % 2 == 0 and r <= x - 1:
            return 0
        return x % 2
    if 1 <= z <= x - 1:
        m = q(z)
        if r % 2 == 1 and r <= m:
            return 2
        if r % 2 == 0 and r <= m:
            return 0
        if r < x + z + 1 - 1:
            return (r + z) % 2
        return x % 2
    m = q(x)
    if r % 2 == 1 and r <= m:
        return 2
    if r % 2 == 0 and r <= m:
        return 0
    return x % 2


def cs(s, t):
    return vtok(s - 1, s, t)


def fams(s):
    out = []

    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2:
                out.append(tuple(sorted(cur, reverse=True)))
            return
        for t in range(min(mx, rem), 0, -1):
            cur.append(t)
            rec(rem - t, t, cur)
            cur.pop()

    rec(s, s, [])
    return out


def remove_one_1(x):
    y = list(x)
    y.remove(1)
    return norm(y)


def main():
    lines = []
    total = 0
    bad = 0

    # A1: remaining class, row s = PM complete
    pts = 0
    b = 0
    for s in range(6, 13, 2):
        for x in fams(s):
            if 1 not in x or x.count(1) != 1 or len(x) < 3:
                continue
            n = len(x)
            rmax = 2 * s + n - 2
            for r in range(0, rmax + 1):
                pts += 1
                if h(r, x, s) != pm(s, r):
                    b += 1
    for x in [(9, 3, 2), (11, 2, 1), (8, 6, 2, 1), (13, 2, 1), (7, 5, 3, 1)]:
        s = sum(x)
        n = len(x)
        rmax = 2 * s + n - 2
        for r in range(0, rmax + 1):
            pts += 1
            if h(r, x, s) != pm(s, r):
                b += 1
    lines.append(f"A1-remaining-row-s-PM pts={pts} bad={b}")
    total += pts
    bad += b

    # A2: B-child premise (far range), remaining class + samples
    pts = 0
    b = 0
    for s in range(6, 13, 2):
        for x in fams(s):
            if 1 not in x:
                continue
            n = len(x)
            rmax = 2 * s + n - 2
            y = remove_one_1(x)
            ufar = s if s % 2 == 1 else s + 1
            for u in range(ufar, rmax + 1):
                pts += 1
                if h(u - 1, y, s) != cs(s, u - 1):
                    b += 1
    lines.append(f"A2-bchild-cs-far pts={pts} bad={b}")
    total += pts
    bad += b

    # A3: far avoidance samples (both parities)
    pts = 0
    b = 0
    for s in range(5, 13):
        for x in fams(s):
            if 1 not in x:
                continue
            n = len(x)
            rmax = 2 * s + n - 2
            ufar = s if s % 2 == 1 else s + 1
            forbid = 0 if s % 2 == 1 else 1
            for u in range(ufar, rmax + 1):
                pts += 1
                if h(u, x, s - 1) == forbid:
                    b += 1
    lines.append(f"A3-rho-far-avoidance pts={pts} bad={b}")
    total += pts
    bad += b

    # A4: C-PM samples (both parities, exception point)
    pts = 0
    b = 0
    for s in range(2, 31):
        for t in range(0, 3 * s + 10):
            pts += 1
            if s % 2 == 0:
                if cs(s, t) != pm(s - 1, t):
                    b += 1
            else:
                if t == s:
                    if not (cs(s, t) == 0 and pm(s - 1, t) == 2):
                        b += 1
                elif cs(s, t) != pm(s - 1, t):
                    b += 1
    lines.append(f"A4-cpm-identity pts={pts} bad={b}")
    total += pts
    bad += b

    lines.append(f"PY-XCHECK total={total} bad={bad}")
    print("\n".join(lines))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
