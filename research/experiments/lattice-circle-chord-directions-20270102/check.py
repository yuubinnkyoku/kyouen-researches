"""Pure integer audit of chord slopes of complete integer-centred circles."""
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt, prod


def points(n):
    out = set()
    for x in range(-isqrt(n), isqrt(n) + 1):
        y = isqrt(n - x*x)
        if x*x + y*y == n:
            out.update(((x,y),(x,-y)))
    return sorted(out)


def factors(n):
    d = 2
    a = []
    while d*d <= n:
        e = 0
        while n % d == 0:
            e += 1
            n //= d
        if e:
            a.append((d,e))
        d += 1
    if n > 1:
        a.append((n,1))
    return a


def slope(p,q):
    x, y = q[0]-p[0], q[1]-p[1]
    d = gcd(x,y)
    x,y = x//d,y//d
    return (-x,-y) if (x < 0 or (x == 0 and y < 0)) else (x,y)


def mul(p,q):
    a,b = p
    c,d = q
    return (a*c-b*d,a*d+b*c)


def predicted_hist(e):
    hist = Counter()
    for s in product(*(range(2*k+1) for k in e)):
        t = prod(1+min(x,2*k-x) for x,k in zip(s,e))
        if all(x%2 == 0 for x in s):
            hist[2*t-1] += 2
            hist[2*t] += 2
        else:
            hist[2*t] += 4
    return hist


def main():
    tested = nonempty = pair_total = direct_products = 0
    max_dirs = (0,0,0)
    examples = {}
    numbers = list(range(1,5001)) + [5**2*13**2*17,5*13*17*29,5**3*13**2,2**6*3**4*5**2*13]
    for n in numbers:
        tested += 1
        f = factors(n)
        possible = all(e%2 == 0 for p,e in f if p%4 == 3)
        e = [e for p,e in f if p%4 == 1]
        pts = points(n)
        assert bool(pts) == possible, n
        if not pts:
            continue
        nonempty += 1
        cnt = Counter()
        slope_prod = {}
        prod_slope = {}
        for p,q in combinations(pts,2):
            d = slope(p,q)
            z = mul(p,q)
            cnt[d] += 1
            assert slope_prod.setdefault(d,z) == z, (n,d,z)
            assert prod_slope.setdefault(z,d) == d, (n,d,z)
            pair_total += 1
        hist = Counter(cnt.values())
        m = prod(k+1 for k in e)
        a = prod((k+1)*(2*k*k+4*k+3)//3 for k in e)
        b = prod((k//2+1)**2+((k+1)//2)**2 for k in e)
        assert len(pts) == 4*m, n
        assert len(cnt) == 4*prod(2*k+1 for k in e), n
        assert hist == predicted_hist(e), (n,hist,predicted_hist(e))
        assert sum(x*x for x in cnt.values()) == 16*a-8*b+2*m, n
        assert min(cnt.values()) == 1 and max(cnt.values()) == 2*m, n
        assert hist[1] == 2**(len(e)+1), n
        assert sum(k for v,k in hist.items() if v%2) == 2*m, n
        assert hist[2*m] == (2 if all(k%2 == 0 for k in e) else 4), n
        if n <= 120:
            assert set(prod_slope) == set(points(n*n)), n
            direct_products += 1
        max_dirs=max(max_dirs,(len(cnt),n,len(pts)))
        if n in (1,2,5,25,65,1105,5**2*13**2*17,5*13*17*29):
            examples[n]=(len(pts),len(cnt),sum(x*x for x in cnt.values()),dict(sorted(hist.items())))
    print("integer-radius-squared circles tested:",tested)
    print("nonempty circles:",nonempty)
    print("unordered chord pairs:",pair_total)
    print("direct norm-N^2 product set checks (N<=120):",direct_products)
    print("max (directions,N,lattice points):",max_dirs)
    for n,example in examples.items():
        print(n, "points, directions, sum(m^2), histogram:",example)
    print("PASS: Gaussian product bijection, multiplicity histogram, second moment, extrema")


if __name__ == '__main__':
    main()
