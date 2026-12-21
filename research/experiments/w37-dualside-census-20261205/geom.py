"""W(3,q) の点と totally isotropic 直線、および両側（点側・直線側）の m-ovoid 系。

V = F_q^4, B(x,y) = x0y1 - x1y0 + x2y3 - x3y2（交代形式）。
点 = 1 次元部分空間（交代形式なので全点が等方）。
直線 = 2 次元 totally isotropic 部分空間。
"""
import itertools


def build(q):
    pts = []
    idx = {}
    for v in itertools.product(range(q), repeat=4):
        if not any(v):
            continue
        k = next(i for i, c in enumerate(v) if c)
        inv = pow(v[k], -1, q)
        w = tuple((c * inv) % q for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    P = len(pts)

    def B(u, v):
        return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % q

    def span2(p, w):
        """<p,w> の q+1 個の 1 次元部分空間の点番号。"""
        out = set()
        wp = tuple(w)
        k = next(i for i, c in enumerate(wp) if c)
        out.add(idx[tuple((c * pow(wp[k], -1, q)) % q for c in wp)])
        for s in range(q):
            z = tuple((p[i] + s * w[i]) % q for i in range(4))
            if not any(z):
                continue
            k = next(i for i, c in enumerate(z) if c)
            out.add(idx[tuple((c * pow(z[k], -1, q)) % q for c in z)])
        return frozenset(out)

    def hyperplane_basis(v):
        """{w : B(v,w)=0} の基底（3 本）。"""
        cs = [B(v, e) for e in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]]
        piv = next(i for i, c in enumerate(cs) if c % q)
        others = [i for i in range(4) if i != piv]
        basis = []
        for i in others:
            w = [0, 0, 0, 0]
            w[i] = 1
            w[piv] = (-cs[i] * pow(cs[piv], -1, q)) % q
            basis.append(tuple(w))
        return basis

    lines = set()
    for p in pts:
        b1, b2, _b3 = hyperplane_basis(p)
        cands = [b2] + [
            tuple((b1[i] + t * b2[i]) % q for i in range(4)) for t in range(q)
        ]
        for w in cands:
            if not any(w):
                continue
            s = span2(p, w)
            # b1 + t*b2 が <p> に入る場合は 1 次元に退化するので捨てる
            if len(s) == q + 1:
                lines.add(s)
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, idx, lines


def incidence(q):
    pts, idx, lines = build(q)
    P, L = len(pts), len(lines)
    A = [[0] * P for _ in range(L)]
    for li, ln in enumerate(lines):
        for p in ln:
            A[li][p] = 1
    return pts, lines, A


def check(q):
    pts, idx, lines = build(q)
    P, L = len(pts), len(lines)
    assert P == (q + 1) * (q * q + 1), (q, P)
    assert L == (q + 1) * (q * q + 1), (q, L)
    assert all(len(ln) == q + 1 for ln in lines), "line size"
    d = [0] * P
    for ln in lines:
        for p in ln:
            d[p] += 1
    assert all(x == q + 1 for x in d), "lines per point"
    assert all(len(set(ln)) == q + 1 for ln in lines), "duplicate points in line"
    return P, L
