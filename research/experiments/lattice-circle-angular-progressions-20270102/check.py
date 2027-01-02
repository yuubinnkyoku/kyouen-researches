"""Pure geometry: direct integer-coordinate tests, independent of Gaussian factorization."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt


def shells(limit):
    out = {n: [] for n in range(1, limit + 1)}
    m = isqrt(limit)
    for x in range(-m, m + 1):
        for y in range(-m, m + 1):
            if 0 < x*x+y*y <= limit:
                out[x*x+y*y].append((x, y))
    return out


def factor(n):
    p = 2
    out = {}
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def step(x, y, a, b, d):
    xx, yy = a*x-b*y, b*x+a*y
    if xx % d or yy % d:
        return None
    return xx//d, yy//d


def fixed_radius(limit=400, max_l=6):
    sets = shells(limit)
    checked_pairs = 0
    checks = 0
    for n, points in sets.items():
        if not points:
            continue
        actual = Counter()
        for x, y in points:
            for xx, yy in points:
                a, b = x*xx+y*yy, x*yy-y*xx
                if a == 0 or b == 0:  # exclude the four Gaussian units
                    continue
                checked_pairs += 1
                actual[2] += 1
                p = (xx, yy)
                for L in range(3, max_l+1):
                    p = step(*p, a, b, n)
                    if p is None:
                        break
                    assert p in points
                    actual[L] += 1
        for L in range(2, max_l+1):
            predicted = 0
            for B in range(2, n+1):
                if B**(L-1) > n:
                    break
                if n % (B**(L-1)):
                    continue
                f = factor(B)
                if any(p % 4 != 1 for p in f):
                    continue
                predicted += 4 * 2**len(f) * len(sets[n//B**(L-1)])
            assert actual[L] == predicted, (n, L, actual[L], predicted)
            checks += 1
        pmax = max((exp for p, exp in factor(n).items() if p%4 == 1), default=0)
        assert max(actual, default=1) == 1+pmax, (n, actual, pmax)
    print(f"integer-center shells={sum(bool(v) for v in sets.values())}, ordered nonunit starting pairs={checked_pairs}, length-count checks={checks}")


def rational_rotations(max_b):
    for d in range(2, max_b+1):
        for a in range(-d+1, d):
            y = d*d-a*a
            b = isqrt(y)
            if a and b and b*b == y and gcd(gcd(abs(a), b), d) == 1:
                yield a, b, d
                yield a, -b, d


def arbitrary_center():
    cases = tested = 0
    for a,b,B in rational_rotations(29):
        for L in range(2,5):
            # No Gaussian gcd or factorization: inspect every integer first chord
            # of length <= the theoretical minimum, then iterate rational rotation.
            bound = B**(L-2)
            good = []
            m = isqrt(bound)
            for x in range(-m,m+1):
                for y in range(-m,m+1):
                    q = x*x+y*y
                    if q == 0 or q > bound:
                        continue
                    tested += 1
                    p = x,y
                    for _ in range(L-2):
                        p = step(*p,a,b,B)
                        if p is None:
                            break
                    if p is not None:
                        good.append(q)
            assert good == [bound]*4, (a,b,B,L,good)
            cases += 1
    print(f"arbitrary-center direct first-chord cases={cases}, integer first chords tested={tested}")
    rotations = list(rational_rotations(200))
    for L in range(3,8):
        result = min(Fraction(B**(L-1),2*(B-a)) for a,b,B in rotations)
        assert result == Fraction(5**(L-1),18)
    print(f"global rational-radius minima squared L=3..7, primitive rational rotations={len(rotations)}: 25/18,125/18,625/18,3125/18,15625/18")


if __name__ == "__main__":
    fixed_radius()
    arbitrary_center()
