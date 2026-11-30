#!/usr/bin/env python3
"""K1453 probe: pentagon diagonal-line concurrency at the conic nucleus (char 2).

Main implementation. Conventions follow K1452:
  P(t) = (t^2, t, 1), INF = (1,0,0)  (point of the parabola at infinity),
  N    = (0,1,0)                    (nucleus of the parabola XZ+Y^2=0),
  H = {P(t)} + {INF, N}  (regular hyperoval = conic + nucleus).

THEOREM UNDER TEST (universal, char 2, any q=2^h):
  For any 5-arc S (5 points, no 3 collinear) the five diagonal lines
  delta(S \\ p_i) of the five sub-quadrangles are concurrent, and the
  concurrence point is the nucleus of the unique conic through S.

Deterministic. Sampling uses a fixed-seed LCG.
"""
import json, sys, hashlib
from itertools import combinations

IRRED = {2: 0b111,         # x^2 + x + 1
         3: 0b1011,        # x^3 + x + 1
         4: 0b10011,       # x^4 + x + 1
         5: 0b100101,      # x^5 + x^2 + 1
         6: 0b1100001,     # x^6 + x^5 + 1
         7: 0b10001001}    # x^7 + x^3 + 1
MASK = 0

def gf_init(h):
    global MASK
    MASK = (1 << h) - 1
    return MASK

def gmul(a, b, h):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> h) & 1:
            a ^= IRRED[h]
    return r & MASK

def ginv(a, h):
    if a == 0:
        raise ValueError("inv(0)")
    r = 1
    e = (1 << h) - 2
    x = a
    while e:
        if e & 1:
            r = gmul(r, x, h)
        x = gmul(x, x, h)
        e >>= 1
    return r

def cross(A, B, h):
    (a1, a2, a3), (b1, b2, b3) = A, B
    return (gmul(a2, b3, h) ^ gmul(a3, b2, h),
            gmul(a3, b1, h) ^ gmul(a1, b3, h),
            gmul(a1, b2, h) ^ gmul(a2, b1, h))

def dot(L, P, h):
    return gmul(L[0], P[0], h) ^ gmul(L[1], P[1], h) ^ gmul(L[2], P[2], h)

def on(L, P, h):
    return dot(L, P, h) == 0

def norm(T, h):
    for i in range(3):
        if T[i] != 0:
            iv = ginv(T[i], h)
            return (gmul(T[0], iv, h), gmul(T[1], iv, h), gmul(T[2], iv, h))
    raise ValueError("zero vector")

def delta_line(Q4, h):
    """Q4: 4-arc. Returns its char-2 diagonal line (3 diagonal points collinear).
    Also returns the 3 diagonal points (must be distinct for a 4-arc)."""
    A, B, C, D = Q4
    X = cross(cross(A, B, h), cross(C, D, h), h)
    Y = cross(cross(A, C, h), cross(B, D, h), h)
    Z = cross(cross(A, D, h), cross(B, C, h), h)
    assert not (X == (0, 0, 0) or Y == (0, 0, 0) or Z == (0, 0, 0)), "degenerate diagonal point"
    assert norm(X, h) != norm(Y, h) and norm(X, h) != norm(Z, h) and norm(Y, h) != norm(Z, h), \
        "coinciding diagonal points"
    L = cross(X, Y, h)
    assert on(L, Z, h), "diagonal points not collinear"
    return norm(L, h), (X, Y, Z)

def pentagon_lines(S5, h):
    out = []
    for i in range(5):
        rest = [S5[j] for j in range(5) if j != i]
        L, _ = delta_line(rest, h)
        out.append(L)
    return out

def concurrence(S5, h):
    lines = pentagon_lines(S5, h)
    uniq = []
    for L in lines:
        if L not in uniq:
            uniq.append(L)
    if len(uniq) < 2:
        return "COINCIDENT", None, lines
    P = cross(uniq[0], uniq[1], h)
    for L in uniq[2:]:
        if not on(L, P, h):
            return "NOT_CONCURRENT", None, lines
    return "CONCURRENT", norm(P, h), lines

def is_karc(S, h):
    n = len(S)
    for i in range(n):
        for j in range(i + 1, n):
            L = cross(S[i], S[j], h)
            for m in range(n):
                if m != i and m != j and on(L, S[m], h):
                    return False
    return True

def conic_through(S5, h):
    """Solve for Q = aX^2+bY^2+cZ^2+dXY+eXZ+fYZ vanishing on the 5 points.
    Returns coefficient 6-tuple, or None if the solution space is not exactly
    1-dimensional (should not happen for a 5-arc)."""
    rows = []
    for (x, y, z) in S5:
        rows.append([gmul(x, x, h), gmul(y, y, h), gmul(z, z, h),
                     gmul(x, y, h), gmul(x, z, h), gmul(y, z, h)])
    m, n = 5, 6
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(n):
        pr = None
        for rr in range(r, m):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = ginv(M[r][c], h)
        M[r] = [gmul(v, iv, h) for v in M[r]]
        for rr in range(m):
            if rr != r and M[rr][c] != 0:
                fac = M[rr][c]
                M[rr] = [M[rr][k] ^ gmul(fac, M[r][k], h) for k in range(n)]
        piv.append(c)
        r += 1
        if r == m:
            break
    if len(piv) != 5:
        return None
    free = [c for c in range(n) if c not in piv]
    sol = [0] * n
    sol[free[0]] = 1
    for i, c in enumerate(piv):
        sol[c] = M[i][free[0]]
    return tuple(sol)

def conic_eval(Q, P, h):
    a, b, c, d, e, f = Q
    x, y, z = P
    return (gmul(a, gmul(x, x, h), h) ^ gmul(b, gmul(y, y, h), h)
            ^ gmul(c, gmul(z, z, h), h) ^ gmul(d, gmul(x, y, h), h)
            ^ gmul(e, gmul(x, z, h), h) ^ gmul(f, gmul(y, z, h), h))

def nucleus(Q, h):
    """Nucleus = radical of the polar form.
    B(v,w) = d(vx wy + vy wx) + e(vx wz + vz wx) + f(vy wz + vz wy).
    Radical = kernel of rows [[0,d,e],[d,0,f],[e,f,0]].
    For a nondegenerate conic (B-rank 2) this is 1-dimensional."""
    a, b, c, d, e, f = Q
    rows = [[0, d, e], [d, 0, f], [e, f, 0]]
    for i in range(3):
        for j in range(i + 1, 3):
            K = cross(rows[i], rows[j], h)
            if K != (0, 0, 0):
                for rr in rows:
                    if dot(rr, K, h) != 0:
                        return None
                return norm(K, h)
    return None

def sym_coeffs(ts, h):
    """coefficients of prod (x + t_i): [1, s1, s2, ..., sk]"""
    coeffs = [1]
    for t in ts:
        new = [0] * (len(coeffs) + 1)
        for i, cc in enumerate(coeffs):
            new[i] ^= cc
            new[i + 1] ^= gmul(cc, t, h)
        coeffs = new
    return coeffs

def hyperoval(q, h):
    P = lambda t: (gmul(t, t, h), t, 1)
    return [P(t) for t in range(q)] + [(1, 0, 0), (0, 1, 0)], P

class LCG:
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFF
    def next(self):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s
    def randrange(self, n):
        return self.next() % n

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

def main():
    results = {"checks": []}
    def check(name, ok, detail=""):
        results["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)})
        print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))
        return ok

    INF = (1, 0, 0)
    N = (0, 1, 0)

    # ---------- C1/C2: hyperoval sanity + pentagon full enumeration ----------
    for h in (3, 4, 5):
        gf_init(h)
        q = 1 << h
        H, P = hyperoval(q, h)
        bad3 = 0
        for a, b, c in combinations(H, 3):
            if on(cross(a, b, h), c, h):
                bad3 += 1
        check(f"C1.h{h} hyperoval no-3-collinear", bad3 == 0, f"bad={bad3}")

        cats = {}
        for S in combinations(H, 5):
            st, w, lines = concurrence(S, h)
            nINF = 1 if INF in S else 0
            nN = 1 if N in S else 0
            naff = 5 - nINF - nN
            cat = f"par{naff}" + ("+INF" * nINF) + ("+N" * nN)
            Q = conic_through(S, h)
            nuc = nucleus(Q, h)
            entry = cats.setdefault(cat, {"n": 0, "conc": 0, "at_nucleus": 0,
                                          "closed_form_ok": 0, "cf_checked": 0})
            entry["n"] += 1
            if st == "CONCURRENT":
                entry["conc"] += 1
                if w == nuc:
                    entry["at_nucleus"] += 1
            ts = sorted(t for t in range(q) if P(t) in S)
            if cat == "par5" or cat == "par4+INF":
                entry["cf_checked"] += 1
                if st == "CONCURRENT" and w == N:
                    entry["closed_form_ok"] += 1
            elif cat == "par4+N":
                co = sym_coeffs(ts, h)
                s1, s2, s3 = co[1], co[2], co[3]
                assert (s1, s2, s3) != (0, 0, 0)
                entry["cf_checked"] += 1
                if st == "CONCURRENT" and w == norm((s3, s2, s1), h):
                    entry["closed_form_ok"] += 1
                s4 = co[4]
                Qcf = (1, 0, s4, s1, s2, s3)
                if all(conic_eval(Qcf, p, h) == 0 for p in S):
                    entry.setdefault("conic_cf_ok", 0)
                    entry["conic_cf_ok"] += 1
            elif cat == "par3+INF+N":
                co = sym_coeffs(ts, h)
                s1p, s2p = co[1], co[2]
                entry["cf_checked"] += 1
                if st == "CONCURRENT" and w == norm((s2p, s1p, 1), h):
                    entry["closed_form_ok"] += 1
                Qcf = (0, 0, co[3], 1, co[1], co[2])
                if all(conic_eval(Qcf, p, h) == 0 for p in S):
                    entry.setdefault("conic_cf_ok", 0)
                    entry["conic_cf_ok"] += 1
        results[f"C2.h{h}"] = cats
        allok = True
        for cat, e in cats.items():
            allok &= (e["conc"] == e["n"] == e["at_nucleus"])
            allok &= (e["cf_checked"] == e["closed_form_ok"])
        check(f"C2.h{h} hyperoval pentagons: concurrent==nucleus==closed-form",
              allok, json.dumps(cats, sort_keys=True))

    # ---------- C3: conic closed forms, full sweep at q=32 ----------
    h = 5
    gf_init(h)
    q = 1 << h
    H, P = hyperoval(q, h)
    okN = 0; nN2 = 0
    for ts in combinations(range(q), 4):
        co = sym_coeffs(list(ts), h)
        s1, s2, s3, s4 = co[1], co[2], co[3], co[4]
        if (s1, s2, s3) == (0, 0, 0):
            continue  # 4 collinear parabola points: not a 5-arc with N
        S = [P(t) for t in ts] + [N]
        Q = conic_through(S, h)
        nuc = nucleus(Q, h)
        nN2 += 1
        if nuc == norm((s3, s2, s1), h):
            okN += 1
    check("C3.q32 par4+N nucleus==(s3,s2,s1) full sweep", okN == nN2, f"{okN}/{nN2}")
    okI = 0; nI = 0
    for ts in combinations(range(q), 3):
        co = sym_coeffs(list(ts), h)
        S = [P(t) for t in ts] + [INF, N]
        Q = conic_through(S, h)
        nuc = nucleus(Q, h)
        nI += 1
        if nuc == norm((co[2], co[1], 1), h):
            okI += 1
    check("C3.q32 par3+INF+N nucleus==(s2',s1',1) full sweep", okI == nI, f"{okI}/{nI}")

    # ---------- C4: generic 5-arcs (sampled) ----------
    for h in (4, 5, 6):
        gf_init(h)
        q = 1 << h
        pts = all_points(q, h)
        rng = LCG(0xBEEF + h)
        n = 0; conc = 0; at_nuc = 0
        while n < 3000:
            S = [pts[rng.randrange(len(pts))] for _ in range(5)]
            if len(set(S)) < 5:
                continue
            if not is_karc(S, h):
                continue
            n += 1
            st, w, lines = concurrence(S, h)
            Q = conic_through(S, h)
            nuc = nucleus(Q, h)
            if st == "CONCURRENT":
                conc += 1
                if w == nuc:
                    at_nuc += 1
        check(f"C4.h{h} generic 5-arcs concurrent==nucleus",
              conc == at_nuc == n, f"{at_nuc}/{conc}/{n}")

    # ---------- C5: q=4 complete sweep of ALL 5-arcs in PG(2,4) ----------
    h = 2
    gf_init(h)
    q = 4
    pts = all_points(q, h)
    narcs = 0; conc = 0; at_nuc = 0
    for S in combinations(pts, 5):
        if not is_karc(S, h):
            continue
        narcs += 1
        st, w, lines = concurrence(S, h)
        Q = conic_through(S, h)
        nuc = nucleus(Q, h)
        if st == "CONCURRENT":
            conc += 1
            if w == nuc:
                at_nuc += 1
    # expected count: #conics = |PGL(3,4)|/|PGL(2,4)| = 60480/60 = 1008
    # (each conic in PG(2,4) has exactly 5 points -> one 5-arc per conic)
    check("C5.q4 complete sweep: 5-arc count == 1008", narcs == 1008, f"narcs={narcs}")
    check("C5.q4 complete sweep: concurrent==nucleus", conc == at_nuc == narcs,
          f"{at_nuc}/{conc}/{narcs}")

    # ---------- C6: D6 (6-subsets): conic case degenerate, count identity ----------
    for h in (3, 4):
        gf_init(h)
        q = 1 << h
        H, P = hyperoval(q, h)
        degen = 0; degen_at_N = 0; nondegen = 0; nondegen_collinear = 0
        for S in combinations(H, 6):
            wpts = []
            for i in range(6):
                rest = [S[j] for j in range(6) if j != i]
                st, w, lines = concurrence(rest, h)
                wpts.append((st, w))
            uniq = []
            for st, w in wpts:
                if st == "CONCURRENT" and w not in uniq:
                    uniq.append(w)
            if len(uniq) == 1:
                degen += 1
                if uniq[0] == N:
                    degen_at_N += 1
            else:
                nondegen += 1
                if len(uniq) >= 3:
                    L = cross(uniq[0], uniq[1], h)
                    if all(on(L, p, h) for p in uniq[2:]):
                        nondegen_collinear += 1
        from math import comb
        expect = comb(q + 1, 6)
        check(f"C6.h{h} D6 degenerate count == C(q+1,6)", degen == expect,
              f"degen={degen} expect={expect} atN={degen_at_N} "
              f"nondegen={nondegen} nondegen_collinear={nondegen_collinear}")
        check(f"C6.h{h} D6 degenerate common point == N", degen == degen_at_N)

    # ---------- C7: 4-arc sanity (distinct collinear diagonal points) ----------
    h = 4
    gf_init(h)
    q = 1 << h
    pts = all_points(q, h)
    rng = LCG(77)
    n = 0
    while n < 2000:
        Q4 = [pts[rng.randrange(len(pts))] for _ in range(4)]
        if len(set(Q4)) < 4:
            continue
        if not is_karc(Q4, h):
            continue
        n += 1
        L, (X, Y, Z) = delta_line(Q4, h)  # asserts distinctness + collinearity
    check("C7.q16 4-arcs: 3 distinct collinear diagonal points (2000 samples)", n == 2000)

    out = json.dumps(results, indent=1, sort_keys=True, ensure_ascii=False)
    sha = hashlib.sha256(out.encode()).hexdigest()
    print("PROBE_SHA256 " + sha)
    with open("out/probe_pentagon.json", "w") as f:
        f.write(out)
    with open("out/probe_pentagon.sha", "w") as f:
        f.write(sha + "\n")

if __name__ == "__main__":
    main()
