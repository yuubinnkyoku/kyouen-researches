#!/usr/bin/env python3
"""K1453 independent verifier: pentagon diagonal concurrency == conic nucleus.

Independent of probe_pentagon.py:
  - GF(2^h) via log/antilog tables w.r.t. a primitive element
  - different irreducible polynomials (asserted irreducible by brute force)
  - conic through 5 points built as a pencil of two degenerate line-pair
    conics (classical construction), NOT by direct 5x6 Gaussian elimination
  - nucleus as kernel of the alternating polar matrix, computed by row-cross
    with full kernel verification
  - concurrence checked with a different diagonal-point pairing order
"""
import json, sys, hashlib
from itertools import combinations

def poly_irreducible(coeffs_lsb):
    d = len(coeffs_lsb) - 1
    if coeffs_lsb[0] == 0:
        return False
    if sum(coeffs_lsb) % 2 == 0:
        return False  # root at 1
    def polymod(a, b):
        a = a[:]
        db = len(b) - 1
        while True:
            da = -1
            for i in range(len(a) - 1, -1, -1):
                if a[i]:
                    da = i
                    break
            if da < db or da < 0:
                break
            sh = da - db
            for i, x in enumerate(b):
                a[sh + i] ^= x
        return a
    for dd in range(1, d // 2 + 1):
        for v in range((1 << dd) | 1, 1 << (dd + 1), 2):
            b = [(v >> i) & 1 for i in range(dd + 1)]
            if not any(polymod(coeffs_lsb[:], b)):
                return False
    return True

# different polynomials from the probe
POLY = {2: [1, 1, 1],              # x^2+x+1
        3: [1, 0, 1, 1],           # x^3+x^2+1
        4: [1, 1, 1, 1, 1],        # x^4+x^3+x^2+x+1
        5: [1, 1, 0, 1, 1, 1],     # x^5+x^4+x^2+x+1
        6: [1, 0, 0, 1, 0, 0, 1]}  # x^6+x^3+1

LOG = {}
ANT = {}

def gf_init(h):
    poly = POLY[h]
    assert poly_irreducible(poly[:]), f"poly for h={h} not irreducible"
    q = 1 << h
    qm = q - 1
    red = 0
    for i2, c in enumerate(poly):
        if i2 < h and c:
            red ^= 1 << i2
    def mulraw(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> h & 1:
                a = (a ^ (1 << h)) ^ red
        return r
    # find a primitive element (alpha=2 need not be primitive, e.g. h=4 poly)
    facs = set()
    mm = qm
    d = 2
    while d * d <= mm:
        while mm % d == 0:
            facs.add(d)
            mm //= d
        d += 1
    if mm > 1:
        facs.add(mm)
    prim = None
    for cand in range(2, q):
        ok = True
        for p in facs:
            e = qm // p
            y = 1
            x2 = cand
            while e:
                if e & 1:
                    y = mulraw(y, x2)
                x2 = mulraw(x2, x2)
                e >>= 1
            if y == 1:
                ok = False
                break
        if ok:
            prim = cand
            break
    assert prim is not None, "no primitive element found"
    log = [0] * q
    ant = [0] * q
    x = 1
    for i in range(qm):
        ant[i] = x
        log[x] = i
        x = mulraw(x, prim)
    assert x == 1, "cycle error"
    LOG[h] = log
    ANT[h] = ant
    return q

def gmul(a, b, h):
    if a == 0 or b == 0:
        return 0
    qm = (1 << h) - 1
    e = LOG[h][a] + LOG[h][b]
    if e >= qm:
        e -= qm
    return ANT[h][e]

def ginv(a, h):
    assert a != 0
    qm = (1 << h) - 1
    return ANT[h][(qm - LOG[h][a]) % qm]

def cross(A, B, h):
    (a1, a2, a3), (b1, b2, b3) = A, B
    return (gmul(a2, b3, h) ^ gmul(a3, b2, h),
            gmul(a3, b1, h) ^ gmul(a1, b3, h),
            gmul(a1, b2, h) ^ gmul(a2, b1, h))

def dot(L, P, h):
    return gmul(L[0], P[0], h) ^ gmul(L[1], P[1], h) ^ gmul(L[2], P[2], h)

def norm(T, h):
    for i in range(3):
        if T[i] != 0:
            iv = ginv(T[i], h)
            return (gmul(T[0], iv, h), gmul(T[1], iv, h), gmul(T[2], iv, h))
    raise ValueError

def line(P, Q, h):
    return cross(P, Q, h)

def line_eval(L, P, h):
    return dot(L, P, h)

def delta_line_alt(Q4, h):
    """4-arc -> diagonal line, computed with a DIFFERENT pairing order:
    diagonal points (AD)(BC), (AB)(CD), (AC)(BD); line through pts 1,2 then check 3."""
    A, B, C, D = Q4
    X = cross(cross(A, D, h), cross(B, C, h), h)
    Y = cross(cross(A, B, h), cross(C, D, h), h)
    Z = cross(cross(A, C, h), cross(B, D, h), h)
    L = cross(X, Y, h)
    assert line_eval(L, Z, h) == 0
    return norm(L, h)

def conic_pencil(S5, h):
    """Conic through 5 points via the pencil of degenerate conics
    (L12 * L34) + t * (L13 * L24) through the first 4 points.
    Returns the coefficient 6-tuple of the quadratic form."""
    P1, P2, P3, P4, P5 = S5
    L12, L34 = line(P1, P2, h), line(P3, P4, h)
    L13, L24 = line(P1, P3, h), line(P2, P4, h)
    def q1(P):
        return gmul(line_eval(L12, P, h), line_eval(L34, P, h), h)
    def q2(P):
        return gmul(line_eval(L13, P, h), line_eval(L24, P, h), h)
    den = q2(P5)
    assert den != 0, "p5 on L13 or L24 (not a 5-arc?)"
    t = gmul(q1(P5), ginv(den, h), h)
    pts6 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    rows = []
    for (x, y, z) in pts6:
        v = q1((x, y, z)) ^ gmul(t, q2((x, y, z)), h)
        rows.append([gmul(x, x, h), gmul(y, y, h), gmul(z, z, h),
                    gmul(x, y, h), gmul(x, z, h), gmul(y, z, h), v])
    piv = []
    r = 0
    for c in range(6):
        pr = None
        for rr in range(r, 6):
            if rows[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            return None
        rows[r], rows[pr] = rows[pr], rows[r]
        iv = ginv(rows[r][c], h)
        rows[r] = [gmul(v, iv, h) for v in rows[r]]
        for rr in range(6):
            if rr != r and rows[rr][c] != 0:
                fac = rows[rr][c]
                rows[rr] = [rows[rr][k] ^ gmul(fac, rows[r][k], h) for k in range(7)]
        piv.append(c)
        r += 1
    if r < 6:
        return None
    return tuple(rows[i][6] for i in range(6))

def conic_eval(Q, P, h):
    a, b, c, d, e, f = Q
    x, y, z = P
    return (gmul(a, gmul(x, x, h), h) ^ gmul(b, gmul(y, y, h), h)
            ^ gmul(c, gmul(z, z, h), h) ^ gmul(d, gmul(x, y, h), h)
            ^ gmul(e, gmul(x, z, h), h) ^ gmul(f, gmul(y, z, h), h))

def nucleus_rows(Q, h):
    """nucleus = kernel of the alternating matrix rows [[0,d,e],[d,0,f],[e,f,0]],
    computed by row-cross and verified to annihilate all rows."""
    a, b, c, d, e, f = Q
    rows = [[0, d, e], [d, 0, f], [e, f, 0]]
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            K = cross(rows[i], rows[j], h)
            if K != (0, 0, 0):
                if all(dot(rr, K, h) == 0 for rr in rows):
                    return norm(K, h)
                return None
    return None

def pentagon_concurrence(S5, h):
    lines = []
    for i in range(5):
        rest = [S5[j] for j in range(5) if j != i]
        lines.append(delta_line_alt(rest, h))
    uniq = []
    for L in lines:
        if L not in uniq:
            uniq.append(L)
    if len(uniq) < 2:
        return "COINCIDENT", None
    Pt = cross(uniq[0], uniq[-1], h)  # different pair than the probe
    for L in uniq[1:-1]:
        if line_eval(L, Pt, h) != 0:
            return "NOT_CONCURRENT", None
    return "CONCURRENT", norm(Pt, h)

def is_karc(S, h):
    n = len(S)
    for i in range(n):
        for j in range(i + 1, n):
            L = cross(S[i], S[j], h)
            for m in range(n):
                if m != i and m != j and line_eval(L, S[m], h) == 0:
                    return False
    return True

def hyperoval(q, h):
    P = lambda t: (gmul(t, t, h), t, 1)
    return [P(t) for t in range(q)] + [(1, 0, 0), (0, 1, 0)], P

def all_points(q, h):
    pts, seen = [], set()
    for x in range(q):
        for y in range(q):
            for z in range(q):
                p = (x, y, z)
                if p == (0, 0, 0):
                    continue
                np_ = norm(p, h)
                if np_ not in seen:
                    seen.add(np_)
                    pts.append(np_)
    return pts

def symc(ts, h):
    co = [1]
    for t in ts:
        new = [0] * (len(co) + 1)
        for i, cc in enumerate(co):
            new[i] ^= cc
            new[i + 1] ^= gmul(cc, t, h)
        co = new
    return co

def main():
    results = []
    INF, N = (1, 0, 0), (0, 1, 0)

    def rec(name, ok, detail=""):
        results.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        print(("OK   " if ok else "BAD  ") + name + ((" | " + str(detail)) if detail else ""))

    # V0: polynomials irreducible + primitive element found (asserted in gf_init)
    for h in (2, 3, 4, 5, 6):
        gf_init(h)
    rec("V0 gf tables (log/antilog, alt polys, primitive elem)", True)

    # V1: hyperoval pentagons q=8,16 full: concurrent == nucleus
    for h in (3, 4):
        q = 1 << h
        H, P = hyperoval(q, h)
        n = 0; okc = 0
        for S in combinations(H, 5):
            st, w = pentagon_concurrence(S, h)
            Q = conic_pencil(S, h)
            assert Q is not None
            assert all(conic_eval(Q, p, h) == 0 for p in S)  # pencil conic through all 5
            nuc = nucleus_rows(Q, h)
            n += 1
            if st == "CONCURRENT" and w == nuc:
                okc += 1
        rec(f"V1.h{h} hyperoval pentagons concurrent==nucleus (pencil conic)",
            okc == n, f"{okc}/{n}")

    # V2: q=4 complete sweep
    h = 2
    q = 4
    gf_init(h)
    pts = all_points(q, h)
    n = 0; okc = 0
    for S in combinations(pts, 5):
        if not is_karc(S, h):
            continue
        st, w = pentagon_concurrence(S, h)
        Q = conic_pencil(S, h)
        nuc = nucleus_rows(Q, h)
        n += 1
        if st == "CONCURRENT" and w == nuc:
            okc += 1
    rec("V2.q4 complete sweep all 5-arcs concurrent==nucleus",
        okc == n == 1008, f"{okc}/{n}")

    # V3: generic 5-arcs q=32 (sampled, LCG)
    h = 5
    q = 1 << h
    gf_init(h)
    pts = all_points(q, h)
    s = 0x1234
    def rnd(nv):
        nonlocal s
        s = (1103515245 * s + 12345) & 0x7FFFFFFF
        return s % nv
    n = 0; okc = 0
    while n < 800:
        S = [pts[rnd(len(pts))] for _ in range(5)]
        if len(set(S)) < 5:
            continue
        if not is_karc(S, h):
            continue
        st, w = pentagon_concurrence(S, h)
        Q = conic_pencil(S, h)
        nuc = nucleus_rows(Q, h)
        n += 1
        if st == "CONCURRENT" and w == nuc:
            okc += 1
    rec("V3.q32 generic 5-arcs concurrent==nucleus", okc == n, f"{okc}/{n}")

    # V4: closed-form full checks (repo conventions)
    for h in (3, 4, 5, 6):
        q = 1 << h
        gf_init(h)
        H, P = hyperoval(q, h)
        ok1 = 0; n1 = 0
        for ts in combinations(range(q), 4):
            co = symc(ts, h)
            s1, s2, s3, s4 = co[1], co[2], co[3], co[4]
            if (s1, s2, s3) == (0, 0, 0):
                continue
            S = [P(t) for t in ts] + [N]
            Q = conic_pencil(S, h)
            nuc = nucleus_rows(Q, h)
            n1 += 1
            if nuc == norm((s3, s2, s1), h):
                ok1 += 1
        ok2 = 0; n2 = 0
        for ts in combinations(range(q), 3):
            co = symc(ts, h)
            S = [P(t) for t in ts] + [INF, N]
            Q = conic_pencil(S, h)
            nuc = nucleus_rows(Q, h)
            n2 += 1
            if nuc == norm((co[2], co[1], 1), h):
                ok2 += 1
        rec(f"V4.h{h} closed forms (par4+N)==(s3,s2,s1), (par3+INF+N)==(s2',s1',1)",
            ok1 == n1 and ok2 == n2, f"{ok1}/{n1}, {ok2}/{n2}")

    # V5: D6 degenerate count at q=8
    h = 3
    q = 1 << h
    gf_init(h)
    H, P = hyperoval(q, h)
    degen = 0
    for S in combinations(H, 6):
        ws = []
        for i in range(6):
            rest = [S[j] for j in range(6) if j != i]
            st, w = pentagon_concurrence(rest, h)
            ws.append(w)
        if all(w == ws[0] for w in ws):
            degen += 1
    from math import comb
    rec("V5.q8 D6 all-equal count == C(9,6)=84", degen == comb(9, 6), f"{degen}")

    allok = all(r["ok"] for r in results)
    print("VERIFY " + ("ALL_OK" if allok else "HAS_FAILURES"))
    out = json.dumps({"results": results, "all_ok": allok}, indent=1, sort_keys=True,
                     ensure_ascii=False)
    sha = hashlib.sha256(out.encode()).hexdigest()
    print("VERIFY_SHA256 " + sha)
    with open("out/verify_pentagon.json", "w") as f:
        f.write(out)
    with open("out/verify_pentagon.sha", "w") as f:
        f.write(sha + "\n")

if __name__ == "__main__":
    main()
