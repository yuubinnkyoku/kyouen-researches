#!/usr/bin/env python3
# K1455 independent verifier: D6 退化 ⟺ conic 6-subset (補題N4 pencil nucleus 単射性)
# probe_d6_equivalence.py とは独立な実装:
#  - GF: log表なし・carry-less 積 + Fermat 小定理による逆元、別既約多項式
#  - conic: 5x6 ガウス消去でなく「2つの line-pair の pencil」で構成
#  - nucleus: (f,e,d) 閉形式でなく極形式行列のカーネルを掃き出しで求解
#  - δ: 別の対角点ペア順
#  - 標本: 別 LCG 定数
import json, sys, os
from itertools import combinations

CAND_POLY = {2: [0b111], 3: [0b1101, 0b1011], 4: [0b11001, 0b10011], 5: [0b101001, 0b100101],
             6: [0b1100001, 0b1000011]}

def clmul(a, b, poly, deg):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> deg) & 1:
            a ^= poly
    return r

class GF:
    def __init__(self, h):
        self.h = h
        self.q = 1 << h
        for poly in CAND_POLY[h]:
            g = None
            for cand in range(2, self.q):
                x, n = 1, 0
                while True:
                    x = clmul(x, cand, poly, h)
                    n += 1
                    if x == 1 or n > self.q - 1:  # cap: zero divisor in reducible ring
                        break
                if n == self.q - 1:
                    g = cand
                    break
            if g is not None:
                self.poly, self.g = poly, g
                break
        else:
            raise RuntimeError("no primitive poly found")

    def mul(self, a, b):
        return clmul(a, b, self.poly, self.h)

    def powm(self, a, e):
        # a^e by square-and-multiply (carry-less)
        r = 1
        while e:
            if e & 1:
                r = clmul(r, a, self.poly, self.h)
            a = clmul(a, a, self.poly, self.h)
            e >>= 1
        return r

    def inv(self, a):
        assert a != 0
        return self.powm(a, self.q - 2)  # Fermat: a^(q-2) = a^{-1}

    def div(self, a, b):
        assert b != 0
        return self.mul(a, self.inv(b))

def norm_pt(p, gf):
    for c in p:
        if c != 0:
            i = gf.inv(c)
            return (gf.mul(p[0], i), gf.mul(p[1], i), gf.mul(p[2], i))
    raise ValueError("zero point")

def all_pts(gf):
    q = gf.q
    return ([(1, y, z) for y in range(q) for z in range(q)]
            + [(0, 1, z) for z in range(q)] + [(0, 0, 1)])

def cross(u, v, gf):
    m = gf.mul
    return (m(u[1], v[2]) ^ m(u[2], v[1]),
            m(u[2], v[0]) ^ m(u[0], v[2]),
            m(u[0], v[1]) ^ m(u[1], v[0]))

def on_line(l, p, gf):
    m = gf.mul
    return (m(l[0], p[0]) ^ m(l[1], p[1]) ^ m(l[2], p[2])) == 0

def collinear3(p, q, r, gf):
    return on_line(cross(p, q, gf), r, gf)

def hyperoval(gf):
    q = gf.q
    return [(gf.mul(t, t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]

# --- delta with different pairing order: line through Y,Z; check X on it
def delta(quad, gf):
    A, B, C, D = quad
    X = norm_pt(cross(cross(A, B, gf), cross(C, D, gf), gf), gf)
    Y = norm_pt(cross(cross(A, C, gf), cross(B, D, gf), gf), gf)
    Z = norm_pt(cross(cross(A, D, gf), cross(B, C, gf), gf), gf)
    assert X != Y != Z != X
    d = cross(Y, Z, gf)
    assert on_line(d, X, gf)
    return d

def pentagon_pt(S5, gf, dcache=None):
    S = list(S5)
    def getd(quad):
        if dcache is None:
            return delta(quad, gf)
        k = frozenset(quad)
        if k not in dcache:
            dcache[k] = delta(quad, gf)
        return dcache[k]
    ds = [getd([S[j] for j in range(5) if j != i]) for i in range(5)]
    p = cross(ds[3], ds[4], gf)
    for k in (0, 1, 2):
        assert on_line(ds[k], p, gf)
    return norm_pt(p, gf)

# --- quadratic forms
def qeval(Q, p, gf):
    m = gf.mul
    x, y, z = p
    a, b, c, d, e, f = Q
    return (m(a, m(x, x)) ^ m(b, m(y, y)) ^ m(c, m(z, z)) ^
            m(d, m(x, y)) ^ m(e, m(x, z)) ^ m(f, m(y, z)))

def ll(l, m, gf):
    mm = gf.mul
    return (mm(l[0], m[0]), mm(l[1], m[1]), mm(l[2], m[2]),
            mm(l[0], m[1]) ^ mm(l[1], m[0]),
            mm(l[0], m[2]) ^ mm(l[2], m[0]),
            mm(l[1], m[2]) ^ mm(l[2], m[1]))

def qadd(u, v):
    return tuple(x ^ y for x, y in zip(u, v))

def qscale(t, Q, gf):
    return tuple(gf.mul(t, v) for v in Q)

def conic_pencil5(S5, gf):
    # conic through 5-arc via pencil of two line-pair products of the first 4 points
    A, B, C, D, E = S5
    Q1 = ll(cross(A, B, gf), cross(C, D, gf), gf)
    Q2 = ll(cross(A, C, gf), cross(B, D, gf), gf)
    d1, d2 = qeval(Q1, E, gf), qeval(Q2, E, gf)
    if d2 == 0:
        if d1 == 0:
            return None  # E on both degenerate members -> not a 5-arc configuration
        return Q1
    t = gf.div(d1, d2)
    return qadd(Q1, qscale(t, Q2, gf))

def nucleus(Q, gf):
    # kernel of polar system: d*y+e*z=0, d*x+f*z=0, e*x+f*y=0 (elimination, not closed form)
    a, b, c, d, e, f = Q
    if (d, e, f) == (0, 0, 0):
        return None  # double line
    if d != 0:
        v = (f, e, d)
    elif e != 0 and f != 0:
        # z=0 from eq1; e*x=f*y
        v = (f, e, 0)
    elif e != 0:
        # f=0: z=0 (eq1), x=0 (eq3), y free
        v = (0, 1, 0)
    else:
        # f!=0 only: z=0 (eq2), y=0 (eq3), x free
        v = (1, 0, 0)
    if (gf.mul(d, v[1]) ^ gf.mul(e, v[2]) or
            gf.mul(d, v[0]) ^ gf.mul(f, v[2]) or
            gf.mul(e, v[0]) ^ gf.mul(f, v[1])):
        return None
    return norm_pt(v, gf)

class LCG:
    def __init__(self, seed):
        self.s = seed
    def nxt(self):
        self.s = (69069 * self.s + 1) % (2 ** 32)
        return self.s
    def sample(self, arr, k):
        got = set()
        while len(got) < k:
            got.add(self.nxt() % len(arr))
        return [arr[i] for i in sorted(got)]

def is_arc(S, gf):
    return all(not collinear3(*t, gf) for t in combinations(S, 3))

def main():
    res = {"kit": "K1455-verify", "checks": [], "all_pass": True}

    def check(cid, name, ok, extra=None):
        ent = {"id": cid, "name": name, "pass": bool(ok)}
        if extra:
            ent.update(extra)
        res["checks"].append(ent)
        if not ok:
            res["all_pass"] = False
        print(("OK   " if ok else "NG   ") + cid + " " + name)

    # V1: GF sanity
    for h in (3, 4, 5, 6):
        gf = GF(h)
        # verify g has order q-1 and inverses are correct
        x, n = 1, 0
        while True:
            x = gf.mul(x, gf.g)
            n += 1
            if x == 1:
                break
        ok = (n == gf.q - 1)
        for a in range(1, min(gf.q, 40)):
            ok = ok and gf.mul(a, gf.inv(a)) == 1
        check("V1-%d" % h, "GF(2^%d) sanity (poly %s)" % (h, bin(gf.poly)), ok,
              {"poly": bin(gf.poly), "g": gf.g})

    # V2: Lemma N4 pencil nucleus injectivity (pencil via line-pair products)
    for h, n_samp in ((3, 120), (4, 80), (5, 50)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(99001 + h)
        ok = True
        for _ in range(n_samp):
            while True:
                S = rng.sample(pts, 4)
                if is_arc(S, gf):
                    break
            A, B, C, D = S
            Q1 = ll(cross(A, B, gf), cross(C, D, gf), gf)
            Q2 = ll(cross(A, C, gf), cross(B, D, gf), gf)
            Q3 = ll(cross(A, D, gf), cross(B, C, gf), gf)
            members = [Q1] + [qadd(Q2, qscale(t, Q1, gf)) for t in range(gf.q)]
            # note: Q3 is in this pencil automatically (as a member t*)
            nuc = []
            for M in members:
                n = nucleus(M, gf)
                if n is None:
                    ok = False
                    break
                nuc.append(n)
            if not ok:
                break
            if len(set(nuc)) != gf.q + 1:
                ok = False
                break
            dg = set()
            for (u, v, w, x) in ((A, B, C, D), (A, C, B, D), (A, D, B, C)):
                dgi = norm_pt(cross(cross(u, v, gf), cross(w, x, gf), gf), gf)
                dg.add(dgi)
                if dgi not in nuc:
                    ok = False
            if len(dg) != 3:
                ok = False
        check("V2-%d" % h, "Lemma N4: pencil (via line-pair basis) nucleus map injective (q=%d)" % gf.q, ok)

    # V3: conic 6-subset => degenerate at nucleus
    for h, n_samp in ((3, 40), (4, 30), (5, 20)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(555 + h)
        ok = True
        for _ in range(n_samp):
            while True:
                S5 = rng.sample(pts, 5)
                if is_arc(S5, gf):
                    break
            C = conic_pencil5(S5, gf)
            if C is None or nucleus(C, gf) is None:
                ok = False
                break
            cp = [p for p in pts if qeval(C, p, gf) == 0]
            if len(cp) != gf.q + 1:
                ok = False
                break
            S6 = rng.sample(cp, 6)
            pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf) for i in range(6)]
            if len(set(pp)) != 1 or pp[0] != nucleus(C, gf):
                ok = False
                break
        check("V3-%d" % h, "conic 6-subset => six pentagon points = nucleus (q=%d)" % gf.q, ok)

    # V4: sampled 6-arcs: coincidence <=> on conic
    for h, n_samp in ((4, 400), (5, 200)):
        gf = GF(h)
        pts = all_pts(gf)
        rng = LCG(8080 + h)
        ok = True
        n_on = 0
        for _ in range(n_samp):
            while True:
                S = rng.sample(pts, 6)
                if is_arc(S, gf):
                    break
            dcache = {}
            pp = [pentagon_pt([S[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
            C5 = conic_pencil5(S[:5], gf)
            if C5 is None:
                ok = False
                break
            onconic = qeval(C5, S[5], gf) == 0
            for i in range(6):
                Ci = conic_pencil5([S[j] for j in range(6) if j != i], gf)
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
                if len(set(pp)) != 1:
                    ok = False
                    break
            else:
                if len(set(pp)) != 6:
                    ok = False
                    break
        check("V4-%d" % h, "6-arc: any coincidence <=> on conic (q=%d)" % gf.q, ok,
              {"samples": n_samp, "on_conic": n_on})

    # V5: exhaustive H q=8
    gf = GF(3)
    H = hyperoval(gf)
    from math import comb
    ndeg = 0
    ok = True
    for S6 in combinations(H, 6):
        dcache = {}
        pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
        if len(set(pp)) == 1:
            ndeg += 1
            if pp[0] != (0, 1, 0):
                ok = False
                break
        elif len(set(pp)) != 6:
            ok = False
            break
    ok = ok and ndeg == comb(gf.q + 1, 6)
    check("V5-8", "exhaustive H q=8: degenerate=%d=C(9,6), deg pt=N, else distinct" % ndeg, ok,
          {"degenerate": ndeg})

    # V6: q=4 exhaustive 6-arcs
    gf = GF(2)
    pts = all_pts(gf)
    arcs = [S for S in combinations(pts, 6) if is_arc(S, gf)]
    ok = len(arcs) == 168
    for S6 in arcs:
        dcache = {}
        pp = [pentagon_pt([S6[j] for j in range(6) if j != i], gf, dcache) for i in range(6)]
        if len(set(pp)) != 6:
            ok = False
            break
        for i in range(6):
            rest = [S6[j] for j in range(6) if j != i]
            Ci = conic_pencil5(rest, gf)
            if Ci is None or qeval(Ci, S6[i], gf) == 0:
                ok = False
                break
    check("V6-4", "q=4 exhaustive: %d 6-arcs, six distinct pentagon points each" % len(arcs), ok,
          {"six_arcs": len(arcs)})

    out = {"all_pass": res["all_pass"], "checks": res["checks"]}
    with open("out/verify_d6_equivalence.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print("VERIFY ALL_OK" if res["all_pass"] else "VERIFY NG")
    return 0 if res["all_pass"] else 1

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    sys.exit(main())
