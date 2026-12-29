import itertools, json, sys, os
from math import gcd, comb
def build(N):
    pts = [(x, y) for y in range(N) for x in range(N)]
    PIDX = {p: i for i, p in enumerate(pts)}
    def circle_key(a, b, c):
        (x1, y1), (x2, y2), (x3, y3) = a, b, c
        d1, e1, r1 = x1-x2, y1-y2, -(x1*x1-x2*x2 + y1*y1-y2*y2)
        d2, e2, r2 = x1-x3, y1-y3, -(x1*x1-x3*x3 + y1*y1-y3*y3)
        det = d1*e2 - d2*e1
        if det == 0: return None
        Dn, Dd = r1*e2 - r2*e1, det
        En, Ed = d1*r2 - d2*r1, det
        g = gcd(gcd(abs(Dn), abs(En)), abs(Dd)) or 1
        Dn //= g; En //= g; Dd //= g
        if Dd < 0: Dn, En, Dd = -Dn, -En, -Dd
        Fn = -((x1*x1 + y1*y1)*Dd + Dn*x1 + En*y1); Fd = Dd
        gg = gcd(abs(Fn), abs(Fd));
        if gg: Fn //= gg; Fd //= gg
        if Fd < 0: Fn, Fd = -Fn, -Fd
        L = Dd * Fd // gcd(Dd, Fd)
        Dn2 = Dn * (L // Dd); En2 = En * (L // Dd); Fn2 = Fn * (L // Fd)
        g = gcd(gcd(abs(Dn2), abs(En2)), gcd(abs(Fn2), L)) or 1
        Dn2 //= g; En2 //= g; Fn2 //= g; L //= g
        if L < 0: Dn2, En2, Fn2, L = -Dn2, -En2, -Fn2, -L
        return (Dn2, En2, Fn2, L)
    def line_key(a, b):
        (x1, y1), (x2, y2) = a, b
        dx, dy = x2-x1, y2-y1
        g = gcd(abs(dx), abs(dy)) or 1
        A, B = dy//g, -(dx//g)
        C = -(A*x1 + B*y1)
        if A < 0 or (A == 0 and B < 0): A, B, C = -A, -B, -C
        return ('L', A, B, C)
    curves = {}
    for a, b, c in itertools.combinations(pts, 3):
        ck = circle_key(a, b, c)
        key = ck if ck is not None else line_key(a, b)
        curves.setdefault(key, set()).update([PIDX[a], PIDX[b], PIDX[c]])
    sizes = {}
    for k_, v in curves.items(): sizes[len(v)] = sizes.get(len(v), 0) + 1
    fq = sum(comb(sz, 4) * cnt for sz, cnt in sizes.items() if sz >= 4)
    data = {"points": pts, "curves": [{"key": list(k), "pts": sorted(v)} for k, v in curves.items()],
            "forbidden_quads": fq, "size_dist": {str(a): b for a, b in sorted(sizes.items())}}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f"curves_{N}.json")
    with open(out, "w") as f: json.dump(data, f)
    print(N, "curves", len(curves), "fq", fq, file=sys.stderr)
for N in [5, 6, 7, 8, 9, 10, 11]: build(N)
