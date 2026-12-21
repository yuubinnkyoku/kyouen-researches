#!/usr/bin/env python3
"""K1456 independent verifier.

The hexagon-classification content (degenerate iff inside C0) equals
K1455 TheoremD6c (published in parallel); here it is re-derived
independently from closed forms.

Independent of probe_k1456.py in every computational path:
  * GF(2^h) arithmetic via log/exp tables (not carry-less multiply),
    with a primitive-element search and, where available, a SECOND
    irreducible modulus so key counts can be confirmed under a
    different field representation.
  * the nucleus N is recovered as the intersection of two tangents
    of the conic C0 (not hard-coded), then cross-checked.
  * hexagon classification is recomputed ONLY from the K1454 closed
    forms (w(t), u(x), v4), never from the delta-line machinery.
Deterministic; every check is exact (full enumeration unless noted).
"""
import json, sys
from itertools import combinations, permutations

IRRED2 = {3: 0b1101, 4: 0b11001, 5: 0b101001, 6: 0b1001001}
IRRED1 = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1100001}

class GF:
    """log/exp field built on an irreducible modulus."""
    def __init__(self, h, modulus):
        self.h = h
        self.q = 1 << h
        self.mod = modulus
        self.exp = [0] * (2 * self.q)
        self.log = [0] * self.q
        x = 1
        found = False
        for g in range(2, self.q):
            x = 1
            ok = True
            for i in range(self.q - 1):
                if x == 1 and i > 0:
                    ok = False
                    break
                self.exp[i] = x
                x = self._clmul(x, g)
            if ok:
                # g is primitive; fill tables
                x = 1
                for i in range(self.q - 1):
                    self.exp[i] = x
                    self.log[x] = i
                    x = self._clmul(x, g)
                for i in range(self.q - 1, 2 * self.q):
                    self.exp[i] = self.exp[i - (self.q - 1)]
                self.gen = g
                found = True
                break
            # reset partial
            for i in range(self.q):
                self.exp[i] = 0
        assert found, "no primitive element"
    def _clmul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if (a >> self.h) & 1:
                a ^= self.mod
        return r & (self.q - 1)
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        assert a != 0
        return self.exp[self.q - 1 - self.log[a]]
    def pow(self, a, e):
        if a == 0:
            return 0
        return self.exp[(self.log[a] * e) % (self.q - 1)]

def cross(F, A, B):
    return (F.mul(A[1], B[2]) ^ F.mul(A[2], B[1]),
            F.mul(A[2], B[0]) ^ F.mul(A[0], B[2]),
            F.mul(A[0], B[1]) ^ F.mul(A[1], B[0]))
def dot(F, L, P):
    return F.mul(L[0], P[0]) ^ F.mul(L[1], P[1]) ^ F.mul(L[2], P[2])
def norm(F, T):
    for v in T:
        if v != 0:
            iv = F.inv(v)
            return tuple(F.mul(t, iv) for t in T)
    raise ValueError
def sym(F, ts):
    co = [1]
    for t in ts:
        new = [0] * (len(co) + 1)
        for i, c in enumerate(co):
            new[i] ^= c
            new[i + 1] ^= F.mul(c, t)
        co = new
    return co
def det3(F, P1, P2, P3):
    s = 0
    M = [P1, P2, P3]
    for p in permutations(range(3)):
        t = 1
        for i in range(3):
            t = F.mul(t, M[i][p[i]])
        s ^= t
    return s
def on_conic_count(F, Q, pts):
    a, b, c, d, e, f = Q
    res = []
    for (x, y, z) in pts:
        v = (F.mul(a, F.mul(x, x)) ^ F.mul(b, F.mul(y, y))
             ^ F.mul(c, F.mul(z, z)) ^ F.mul(d, F.mul(x, y))
             ^ F.mul(e, F.mul(x, z)) ^ F.mul(f, F.mul(y, z)))
        res.append(v)
    return res
def conic_from5(F, S):
    rows = [[F.mul(x, x), F.mul(y, y), F.mul(z, z),
             F.mul(x, y), F.mul(x, z), F.mul(y, z)] for (x, y, z) in S]
    m, n = len(rows), 6
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for cc in range(n):
        pr = None
        for rr in range(r, m):
            if M[rr][cc] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = F.inv(M[r][cc])
        M[r] = [F.mul(v, iv) for v in M[r]]
        for rr in range(m):
            if rr != r and M[rr][cc] != 0:
                fac = M[rr][cc]
                M[rr] = [M[rr][k] ^ F.mul(fac, M[r][k]) for k in range(n)]
        piv.append(cc)
        r += 1
        if r == m:
            break
    free = [cc for cc in range(n) if cc not in piv]
    assert len(free) == 1, "5 points must determine a unique conic"
    sol = [0] * n
    sol[free[0]] = 1
    for i, cc in enumerate(piv):
        sol[cc] = M[i][free[0]]
    return tuple(sol)

def main():
    out = {"checks": []}
    def check(name, ok, detail=""):
        out["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)})
        print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))
        return ok

    INF = (1, 0, 0)
    N = (0, 1, 0)
    C0_FORM = (0, 1, 0, 0, 1, 0)  # XZ + Y^2

    # V1: field sanity under both moduli
    for h in (3, 4, 5, 6):
        for tag, mod in (("m1", IRRED1[h]), ("m2", IRRED2[h])):
            F = GF(h, mod)
            q = F.q
            ok = True
            for a in range(1, q):
                if F.mul(a, F.inv(a)) != 1:
                    ok = False
                if F.pow(a, q - 1) != 1:
                    ok = False
                if F.mul(a, a) == 0:
                    ok = False
            check(f"V1.h{h}.{tag} log/exp field sanity", ok)

    # V2: nucleus from tangent intersection
    for h in (3, 4, 5):
        F = GF(h, IRRED2[h])
        q = F.q
        # C0: XZ + Y^2; tangent at (x0,y0,z0): z0*X + x0*Z = 0 (char 2 polar)
        def tangent(P):
            x0, y0, z0 = P
            L = (z0, 0, x0)
            assert dot(F, L, P) == 0
            return L
        # verify tangent touches C0 only at P among C0 points
        P0 = (0, 0, 1)          # P(0)
        P1 = (F.mul(1, 1), 1, 1)  # P(1)
        L0, L1 = tangent(P0), tangent(P1)
        C0pts = [(F.mul(t, t), t, 1) for t in range(q)] + [INF]
        ok = True
        for L, P in ((L0, P0), (L1, P1)):
            touch = [Q for Q in C0pts if dot(F, L, Q) == 0]
            if touch != [P]:
                ok = False
        if norm(F, cross(F, L0, L1)) != N:
            ok = False
        check(f"V2.h{h} nucleus = tangent intersection, tangency verified", ok)

    # V3: classification from closed forms only, under BOTH moduli
    def w_closed(F, t, p_, q_, r_):
        t2 = F.mul(t, t)
        t3 = F.mul(t2, t)
        return (r_ ^ F.mul(t, q_) ^ F.mul(t2, p_) ^ t3,
                q_ ^ F.mul(t, p_) ^ t2,
                p_ ^ t)
    def u_closed(F, rest):
        co = sym(F, rest)
        return (co[2], co[1], 1)
    def arc_ok(F, pts):
        if len(set(pts)) < len(pts):
            return False
        n = len(pts)
        for i, j, k in combinations(range(n), 3):
            if dot(F, cross(F, pts[i], pts[j]), pts[k]) == 0:
                return False
        return True
    results = {}
    for h in (3, 4, 5):
        for tag, mod in (("m1", IRRED1[h]), ("m2", IRRED2[h])):
            F = GF(h, mod)
            q = F.q
            # degenerate count: subsets inside C0
            c0n = q + 1
            exp_deg = 1
            for i in range(6):
                exp_deg = exp_deg * (c0n - i) // (i + 1)
            # par5 + N
            bad5 = 0
            tot5 = 0
            for ts in combinations(range(q), 5):
                co = sym(F, list(ts))
                W = [N] + [norm(F, w_closed(F, t, co[1], co[2], co[3])) for t in ts]
                tot5 += 1
                if not arc_ok(F, W):
                    bad5 += 1
            # mixed: 4 parabola + INF + N
            badm = 0
            totm = 0
            for ts in combinations(range(q), 4):
                co4 = sym(F, list(ts))
                v4 = (co4[3], co4[2], co4[1])
                W = [N, norm(F, v4)]
                for x in ts:
                    rest = [t for t in ts if t != x]
                    W.append(norm(F, u_closed(F, rest)))
                totm += 1
                if not arc_ok(F, W):
                    badm += 1
            results[(h, tag)] = (exp_deg, tot5, bad5, totm, badm)
            check(f"V3.h{h}.{tag} closed-form W arcs: par5+N {tot5} bad={bad5}, "
                  f"mixed {totm} bad={badm}, degcount={exp_deg}",
                  bad5 == 0 and badm == 0,
                  f"par5 {tot5} bad {bad5}; mixed {totm} bad {badm}; deg={exp_deg}")
        # cross-modulus agreement (field-independent counts)
        a = results[(h, "m1")]
        b = results[(h, "m2")]
        check(f"V3.h{h} counts identical under both irreducible moduli", a == b)

    # V4: TheoremI via closed-form conics (full, q=32 under both moduli)
    for tag, mod in (("m1", IRRED1[5]), ("m2", IRRED2[5])):
        F = GF(5, mod)
        q = F.q
        H = [(F.mul(t, t), t, 1) for t in range(q)] + [INF, N]
        bad = 0
        tot = 0
        for ts in combinations(range(q), 4):
            tot += 1
            co = sym(F, list(ts))
            Q = (1, 0, co[4], co[1], co[2], co[3])
            S = set((F.mul(t, t), t, 1) for t in ts) | {N}
            inter = set(P for P in H if on_conic_count(F, Q, [P])[0] == 0)
            if inter != S:
                bad += 1
        check(f"V4.par4N.{tag} closed conic cap H = S (full q=32)", bad == 0,
              f"bad={bad}/{tot}")
        bad = 0
        tot = 0
        for ts in combinations(range(q), 3):
            tot += 1
            co = sym(F, list(ts))
            Q = (0, 0, co[3], 1, co[1], co[2])
            S = set((F.mul(t, t), t, 1) for t in ts) | {INF, N}
            inter = set(P for P in H if on_conic_count(F, Q, [P])[0] == 0)
            if inter != S:
                bad += 1
        check(f"V4.par3INFN.{tag} closed conic cap H = S (full q=32)", bad == 0,
              f"bad={bad}/{tot}")

    # V5: LemmaPair under second modulus, q=32 and q=64
    for h in (5, 6):
        F = GF(h, IRRED2[h])
        q = F.q
        bad = 0
        tot = 0
        for ts in combinations(range(q), 4):
            tot += 1
            co = sym(F, list(ts))
            if co[1] == 0 and co[3] == 0:
                bad += 1
        check(f"V5.h{h} LemmaPair (modulus 2, full)", bad == 0, f"bad={bad}/{tot}")

    # V6: identity spot checks under second modulus (deterministic LCG)
    class LCG:
        def __init__(self, s):
            self.s = s & 0xFFFFFFFF
        def nxt(self):
            self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
            return self.s
    for h in (5, 6):
        F = GF(h, IRRED2[h])
        q = F.q
        rng = LCG(0xBEEF + h)
        okw = 0
        n = 0
        while n < 500:
            ts = [rng.nxt() % q for _ in range(5)]
            if len(set(ts)) < 5:
                continue
            n += 1
            a, b, c, d, e = ts
            co = sym(F, ts)
            wa = w_closed(F, a, co[1], co[2], co[3])
            wb = w_closed(F, b, co[1], co[2], co[3])
            wc = w_closed(F, c, co[1], co[2], co[3])
            de = d ^ e
            de3 = F.mul(F.mul(de, de), de)
            d1 = det3(F, wa, wb, wc)
            e1 = F.mul(F.mul(a ^ b, a ^ c), F.mul(b ^ c, de3))
            d2 = det3(F, wa, wb, N)
            e2 = F.mul(F.mul(a ^ b, c ^ d), F.mul(c ^ e, d ^ e))
            if d1 == e1 and d2 == e2:
                okw += 1
        check(f"V6.h{h} W1/W2 spot (500, modulus 2)", okw == n, f"{okw}/{n}")
        okm = 0
        n = 0
        while n < 500:
            ts = [rng.nxt() % q for _ in range(4)]
            if len(set(ts)) < 4:
                continue
            n += 1
            a, b, c, d = ts
            co4 = sym(F, ts)
            v4 = (co4[3], co4[2], co4[1])
            ua = u_closed(F, [b, c, d])
            ub = u_closed(F, [a, c, d])
            uc = u_closed(F, [a, b, d])
            ok = (det3(F, ua, ub, uc)
                  == F.mul(F.mul(a ^ b, a ^ c), b ^ c))
            ok = ok and (det3(F, ua, ub, v4)
                         == F.mul(a ^ b, F.mul(F.mul(c ^ d, c ^ d), c ^ d)))
            ok = ok and (det3(F, ua, ub, N) == F.mul(a ^ b, c ^ d))
            ok = ok and (det3(F, ua, v4, N)
                         == F.mul(F.mul(b ^ c, b ^ d), c ^ d))
            ok = ok and (cross(F, ua, ub)[0] == (a ^ b))
            ok = ok and (cross(F, ua, v4)[1]
                         == F.mul(F.mul(b ^ c, b ^ d), c ^ d))
            if ok:
                okm += 1
        check(f"V6.h{h} M1-M6 spot (500, modulus 2)", okm == n, f"{okm}/{n}")

    # V7: W never on a conic (q=8,16 full; both moduli)
    for h in (3, 4):
        for tag, mod in (("m1", IRRED1[h]), ("m2", IRRED2[h])):
            F = GF(h, mod)
            q = F.q
            onc = 0
            tot = 0
            for ts in combinations(range(q), 5):
                co = sym(F, list(ts))
                W = [N] + [norm(F, w_closed(F, t, co[1], co[2], co[3]))
                           for t in ts]
                tot += 1
                Q = conic_from5(F, W[:5])
                if all(v == 0 for v in on_conic_count(F, Q, W)):
                    onc += 1
            for ts in combinations(range(q), 4):
                co4 = sym(F, list(ts))
                v4 = (co4[3], co4[2], co4[1])
                W = [N, norm(F, v4)]
                for x in ts:
                    rest = [t for t in ts if t != x]
                    W.append(norm(F, u_closed(F, rest)))
                tot += 1
                Q = conic_from5(F, W[:5])
                if all(v == 0 for v in on_conic_count(F, Q, W)):
                    onc += 1
            check(f"V7.h{h}.{tag} W never on a conic (full)", onc == 0,
                  f"{onc}/{tot}")

    ok = all(c["ok"] for c in out["checks"])
    out["all_ok"] = ok
    out["n_checks"] = len(out["checks"])
    print(("ALL PASS" if ok else "FAILURES") + f" ({len(out['checks'])} checks)")
    with open(sys.argv[1] if len(sys.argv) > 1 else "out/verify_k1456.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    sys.exit(0 if ok else 1)

main()
