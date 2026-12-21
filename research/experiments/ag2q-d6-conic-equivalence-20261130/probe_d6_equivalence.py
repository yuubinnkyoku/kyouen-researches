#!/usr/bin/env python3
# K1455 probe: D6 退化 ⟺ conic 6-subset の全称同値
# 補題N4: 4-arc を通る conic pencil の nucleus 写像は単射 (q+1 成員・q+1 相異なる nucleus)。
# 定理D6c: 6-arc S について (i) S ⊂ conic ⟺ (ii) 6 pentagon 共有点が一致 ⟺ (iii) ある2つが一致。
# 決定的 (乱数は固定シード LCG)。出力: out/probe_d6_equivalence.json
import json, sys
from itertools import combinations

# ---------- GF(2^h) ----------
CAND_POLY = {2: [0b111], 3: [0b1011, 0b1101], 4: [0b10011, 0b11001],
             5: [0b100101, 0b110101], 6: [0b1000011, 0b1101011, 0b1100111]}

def clmul_mod(a, b, poly, deg):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> deg & 1:
            a ^= poly
    return r

class GF:
    def __init__(self, h):
        self.h = h
        self.q = 1 << h
        for poly in CAND_POLY[h]:
            # find element of multiplicative order q-1 (proves irreducible)
            g = None
            for cand in range(2, self.q):
                x, n = 1, 0
                while True:
                    x = clmul_mod(x, cand, poly, h)
                    n += 1
                    if x == 1:
                        break
                if n == self.q - 1:
                    g = cand
                    break
            if g is not None:
                self.poly, self.g = poly, g
                break
        else:
            raise RuntimeError("no primitive poly")
        q = self.q
        self.exp = [1] * (2 * q)
        x = 1
        for i in range(q - 1):
            self.exp[i] = x
            x = clmul_mod(x, g, self.poly, h)
        assert x == 1
        for i in range(q - 1, 2 * q):
            self.exp[i] = self.exp[i - (q - 1)]
        self.log = [0] * q
        for i in range(q - 1):
            self.log[self.exp[i]] = i
        self.log[0] = -1
        self.one = 1

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        assert a != 0
        return self.exp[(self.q - 1) - self.log[a]]

    def div(self, a, b):
        assert b != 0
        if a == 0:
            return 0
        return self.exp[(self.log[a] - self.log[b]) % (self.q - 1)]

# ---------- projective geometry ----------
def norm_pt(p, gf):
    for c in p:
        if c != 0:
            i = gf.inv(c)
            return (gf.mul(p[0], i), gf.mul(p[1], i), gf.mul(p[2], i))
    raise ValueError("zero point")

def all_pts(gf):
    q = gf.q
    pts = [(1, y, z) for y in range(q) for z in range(q)]
    pts += [(0, 1, z) for z in range(q)]
    pts += [(0, 0, 1)]
    return pts

def cross(u, v, gf):
    m = gf.mul
    return (m(u[1], v[2]) ^ m(u[2], v[1]),
            m(u[2], v[0]) ^ m(u[0], v[2]),
            m(u[0], v[1]) ^ m(u[1], v[0]))

def dot(u, v, gf):
    m = gf.mul
    return (m(u[0], v[0]) ^ m(u[1], v[1]) ^ m(u[2], v[2])) == 0

def line_through(p, q, gf):
    return cross(p, q, gf)

def pt_linesect(l, m, gf):
    return cross(l, m, gf)

def collinear3(p, q, r, gf):
    return dot(line_through(p, q, gf), r, gf)

def hyperoval(gf):
    q = gf.q
    return [(gf.mul(t, t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]

# ---------- diagonal line & pentagon ----------
def delta(quad, gf):
    # quad: 4-arc (A,B,C,D). char 2: 3 diagonal points are distinct collinear (Lemma D')
    A, B, C, D = quad
    X = norm_pt(pt_linesect(line_through(A, B, gf), line_through(C, D, gf), gf), gf)
    Y = norm_pt(pt_linesect(line_through(A, C, gf), line_through(B, D, gf), gf), gf)
    Z = norm_pt(pt_linesect(line_through(A, D, gf), line_through(B, C, gf), gf), gf)
    assert X != Y and Y != Z and X != Z, "diagonal points coincide"
    d = line_through(X, Y, gf)
    assert dot(d, Z, gf), "diagonal points not collinear"
    return d

def pentagon_pt(S5, gf, dcache=None):
    # concurrency point of the 5 diagonal lines of the 5 sub-quadrangles (Theorem P)
    def getd(quad):
        if dcache is not None:
            k = frozenset(quad)
            if k in dcache:
                return dcache[k]
            v = delta(quad, gf)
            dcache[k] = v
            return v
        return delta(quad, gf)
    S = list(S5)
    ds = []
    for i in range(5):
        rest = [S[j] for j in range(5) if j != i]
        ds.append(getd(rest))
    p = pt_linesect(ds[0], ds[1], gf)
    for k in (2, 3, 4):
        assert dot(ds[k], p, gf), "pentagon lines not concurrent"
    return norm_pt(p, gf)

# ---------- conics ----------
# quadratic form (a,b,c,d,e,f) ~ aX^2+bY^2+cZ^2+dXY+eXZ+fYZ
def qform_eval(Q, p, gf):
    m = gf.mul
    x, y, z = p
    a, b, c, d, e, f = Q
    return (m(a, m(x, x)) ^ m(b, m(y, y)) ^ m(c, m(z, z)) ^
            m(d, m(x, y)) ^ m(e, m(x, z)) ^ m(f, m(y, z)))

def qform_row(p, gf):
    m = gf.mul
    x, y, z = p
    return [m(x, x), m(y, y), m(z, z), m(x, y), m(x, z), m(y, z)]

def nullspace(rows, gf, ncols=6):
    # Gaussian elimination over GF(2^h); returns basis of nullspace
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pivrow = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pivrow = rr
                break
        if pivrow is None:
            continue
        M[r], M[pivrow] = M[pivrow], M[r]
        iv = gf.inv(M[r][c])
        M[r] = [gf.mul(v, iv) for v in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                fac = M[rr][c]
                M[rr] = [M[rr][j] ^ gf.mul(fac, M[r][j]) for j in range(ncols)]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncols
        v[fc] = 1
        for rr, pc in enumerate(piv):
            v[pc] = M[rr][fc]
        basis.append(v)
    return basis

def conic_through5(S5, gf):
    # unique conic (up to scalar) through a 5-arc; None if degenerate space
    ns = nullspace([qform_row(p, gf) for p in S5], gf)
    if len(ns) != 1:
        return None
    return tuple(ns[0])

def nucleus(Q, gf):
    # kernel of alternating polar matrix [[0,d,e],[d,0,f],[e,f,0]] = (f,e,d)
    a, b, c, d, e, f = Q
    if (d, e, f) == (0, 0, 0):
        return None  # double line
    return norm_pt((f, e, d), gf)

def lin_lin(l, m, gf):
    # quadratic form of product of two linear forms
    return (gf.mul(l[0], m[0]), gf.mul(l[1], m[1]), gf.mul(l[2], m[2]),
            gf.mul(l[0], m[1]) ^ gf.mul(l[1], m[0]),
            gf.mul(l[0], m[2]) ^ gf.mul(l[2], m[0]),
            gf.mul(l[1], m[2]) ^ gf.mul(l[2], m[1]))

def prop(a, b, gf):
    # are (projective) vectors a,b proportional?
    for i in range(3):
        if a[i] != 0 and b[i] != 0:
            r = gf.div(a[i], b[i])
            return all(gf.mul(b[j], r) == a[j] for j in range(3))
        if (a[i] == 0) != (b[i] == 0):
            return False
    return False

# ---------- deterministic sampling ----------
class LCG:
    def __init__(self, seed):
        self.s = seed
    def next(self):
        self.s = (1103515245 * self.s + 12345) % (2 ** 31)
        return self.s
    def below(self, n):
        return self.next() % n
    def sample(self, arr, k):
        # sorted distinct k-subset (deterministic)
        # draw until k distinct (deterministic given seed)
        got = set()
        while len(got) < k:
            got.add(self.below(len(arr)))
        return [arr[i] for i in sorted(got)]

def is_arc(S, gf):
    for t in combinations(S, 3):
        if collinear3(*t, gf):
            return False
    return True

# ---------- main ----------
def main():
    res = {"kit": "K1455", "checks": [], "all_pass": True}

    def check(cid, name, ok, extra=None):
        ent = {"id": cid, "name": name, "pass": bool(ok)}
        if extra:
            ent.update(extra)
        res["checks"].append(ent)
        if not ok:
            res["all_pass"] = False
        print(("PASS " if ok else "FAIL ") + cid + " " + name)

    # P0: GF sanity
    for h in (3, 4, 5, 6):
        gf = GF(h)
        ok = gf.exp[0] == 1 and gf.mul(gf.g, gf.exp[gf.q - 2]) == 1
        # associativity/commutativity spot checks
        ok = ok and gf.mul(3, 5) == gf.mul(5, 3)
        ok = ok and all(gf.mul(0, x) == 0 for x in (1, 3, gf.q - 1))
        check("P0-%d" % h, "GF(2^%d) sanity (poly %s, primitive g=%d)" % (h, bin(gf.poly), gf.g), ok,
              {"poly": bin(gf.poly), "g": gf.g})

    # P1: hyperoval has no 3 collinear
    for h in (3, 4, 5):
        gf = GF(h)
        H = hyperoval(gf)
        ok = all(not collinear3(*t, gf) for t in combinations(H, 3))
        check("P1-%d" % h, "hyperoval q=%d no-3-collinear" % gf.q, ok, {"n": len(H)})

    # P2: Lemma N4 - pencil nucleus map injective
    for h, n_samp in ((3, 200), (4, 150), (5, 100), (6, 60)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(20261130 + h)
        ok = True
        for _ in range(n_samp):
            while True:
                S = rng.sample(pts, 4)
                if is_arc(S, gf):
                    break
            A, B, C, D = S
            ns = nullspace([qform_row(p, gf) for p in S], gf)
            if len(ns) != 2:
                ok = False
                break
            Q0, Q1 = tuple(ns[0]), tuple(ns[1])
            members = [tuple((Q0[j] ^ gf.mul(t, Q1[j])) for j in range(6)) for t in range(gf.q)]
            members.append(Q1)
            nuc = []
            for M in members:
                if all(v == 0 for v in M):
                    ok = False
                    break
                n = nucleus(M, gf)
                if n is None:
                    ok = False
                    break
                nuc.append(n)
            if not ok:
                break
            # pairwise distinct nuclei (q+1 of them)
            if len(set(nuc)) != gf.q + 1:
                ok = False
                break
            # the three line-pair members have nuclei = diagonal points
            dg = []
            for (u, v, w, x) in ((A, B, C, D), (A, C, B, D), (A, D, B, C)):
                lp = lin_lin(cross(u, v, gf), cross(w, x, gf), gf)
                dg.append(norm_pt(pt_linesect(cross(u, v, gf), cross(w, x, gf), gf), gf))
                nl = nucleus(lp, gf)
                if nl != dg[-1] or nl not in nuc:
                    ok = False
                    break
            if not ok:
                break
            if len(set(dg)) != 3:
                ok = False  # Lemma D'
        check("P2-%d" % h, "Lemma N4: pencil nucleus map injective on 4-arc (q=%d, %d samples)" % (gf.q, n_samp), ok)

    # P3: conic 6-subset => D6 degenerate, concurrency = nucleus
    for h, n_samp in ((3, 60), (4, 50), (5, 40), (6, 30)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(777000 + h)
        ok = True
        npos = 0
        for _ in range(n_samp):
            while True:
                S5 = rng.sample(pts, 5)
                if is_arc(S5, gf):
                    break
            C = conic_through5(S5, gf)
            if C is None or nucleus(C, gf) is None:
                ok = False
                break
            cp = [p for p in pts if qform_eval(C, p, gf) == 0]
            if len(cp) != gf.q + 1:
                ok = False
                break
            if len(cp) >= 6:
                S6 = rng.sample(cp, 6)
                npos += 1
                pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf) for i in range(6)]
                if len(set(pp)) != 1 or pp[0] != nucleus(C, gf):
                    ok = False
                    break
        check("P3-%d" % h, "conic 6-subset => all six pentagon points = nucleus (q=%d, %d cases)" % (gf.q, npos), ok,
              {"positive_cases": npos})

    # P4: sampled general 6-arcs: any-coincidence <=> on conic; pairwise distinct otherwise
    for h, n_samp in ((4, 800), (5, 400), (6, 250)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(31415 + h)
        ok = True
        n_on = 0
        n_off = 0
        for _ in range(n_samp):
            while True:
                S = rng.sample(pts, 6)
                if is_arc(S, gf):
                    break
            dcache = {}
            pp = [pentagon_pt([S[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
            C5 = conic_through5(S[:5], gf)
            if C5 is None:
                ok = False
                break
            onconic = qform_eval(C5, S[5], gf) == 0
            # cross-check: every 5-subset conic nucleus == geometric pentagon point (Theorem P)
            for i in range(6):
                Ci = conic_through5([S[j] for j in range(6) if j != i], gf)
                if Ci is None or nucleus(Ci, gf) != pp[i]:
                    ok = False
                    break
            if not ok:
                break
            coinc = len(set(pp)) < 6
            if coinc != onconic:
                ok = False
                break
            if onconic:
                n_on += 1
                if len(set(pp)) != 1 or pp[0] != nucleus(C5, gf):
                    ok = False
                    break
            else:
                n_off += 1
                if len(set(pp)) != 6:
                    ok = False
                    break
        check("P4-%d" % h, "6-arc: any pentagon-point coincidence <=> on conic; else 6 distinct (q=%d)" % gf.q, ok,
              {"samples": n_samp, "on_conic": n_on, "off_conic": n_off})

    # P5/P6: exhaustive over regular hyperoval H
    for h, expect_deg in ((3, 84), (4, 12376)):
        gf = GF(h)
        H = hyperoval(gf)
        ndeg = 0
        ok = True
        n_nondeg_distinct = 0
        n_allcollinear = 0
        for S6 in combinations(H, 6):
            dcache = {}
            pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
            if len(set(pp)) == 1:
                ndeg += 1
                if pp[0] != (0, 1, 0):
                    ok = False
                    break
            else:
                if len(set(pp)) != 6:
                    ok = False
                    break
                n_nondeg_distinct += 1
                # observation: the six points are never all collinear
                l01 = line_through(pp[0], pp[1], gf)
                if all(dot(l01, p, gf) for p in pp):
                    n_allcollinear += 1
        expected = None
        from math import comb
        expected = comb(gf.q + 1, 6)
        ok = ok and ndeg == expected
        check("P5-%d" % h, "exhaustive H q=%d: degenerate count = C(q+1,6), degenerate pt=N, else 6 distinct" % gf.q, ok,
              {"subsets": comb(len(H), 6), "degenerate": ndeg, "expected": expected,
               "nondeg_distinct": n_nondeg_distinct, "nondeg_allcollinear": n_allcollinear})

    # P7: q=4 exhaustive general 6-arcs of PG(2,4)
    gf = GF(2)
    pts = all_pts(gf)
    arcs = []
    for S6 in combinations(pts, 6):
        if is_arc(S6, gf):
            arcs.append(S6)
    ok = True
    for S6 in arcs:
        dcache = {}
        pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
        if len(set(pp)) != 6:
            ok = False
            break
        # no conic contains 6 points in PG(2,4) (conic has 5); each 5-subset conic misses the 6th
        for i in range(6):
            rest = [S6[j] for j in range(6) if j != i]
            Ci = conic_through5(rest, gf)
            if Ci is None or qform_eval(Ci, S6[i], gf) == 0:
                ok = False
                break
    check("P7-4", "q=4 exhaustive: all %d 6-arcs (hyperovals) have 6 distinct pentagon points, no 6-subset on a conic" % len(arcs),
          ok and len(arcs) == 168, {"six_arcs": len(arcs)})

    out = {"all_pass": res["all_pass"], "checks": res["checks"]}
    with open("out/probe_d6_equivalence.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print("PROBE ALL_PASS" if res["all_pass"] else "PROBE FAIL")
    return 0 if res["all_pass"] else 1

if __name__ == "__main__":
    import os
    os.makedirs("out", exist_ok=True)
    sys.exit(main())
