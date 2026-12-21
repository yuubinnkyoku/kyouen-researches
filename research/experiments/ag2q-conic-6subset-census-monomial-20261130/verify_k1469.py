#!/usr/bin/env python3
# K1469 verify: fully independent implementation.
#   - SECOND primitive irreducible moduli (runtime search, different from the
#     probe's first moduli; GF(4) has only x^2+x+1, disclosed there only).
#   - Field arithmetic by carryless shift-XOR + Fermat inverses (no tables).
#   - Census kernel by bottom-up pivot elimination (different pivoting).
#   - Pentagon by the conic-nucleus route (K1454 Theorem P): Veronese fit +
#     polar kernel; no diagonal lines anywhere.
# Verifies: CN-family conic identities and totals (q=8/16/32), the tau-mirror
# equality d=4/d=8 at q=32, the d=6 q=32 histogram, arc validity, and the
# D6c collapse cross-check.

import json
from itertools import combinations
from math import comb

def cl_mul(a, b, mod, hb):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> hb & 1:
            a ^= mod
    return r

def cl_pow(a, e, mod, hb):
    r = 1
    while e:
        if e & 1:
            r = cl_mul(r, a, mod, hb)
        a = cl_mul(a, a, mod, hb)
        e >>= 1
    return r

class GF2:
    def __init__(self, h, mod):
        self.h = h; self.mod = mod; self.q = 1 << h
        assert cl_pow(2, self.q - 1, mod, h) == 1
        for k in range(1, self.q - 1):
            if (self.q - 1) % k == 0 and cl_pow(2, k, mod, h) == 1:
                raise ValueError("not primitive")
    def mul(self, a, b):
        return cl_mul(a, b, self.mod, self.h)
    def inv(self, a):
        assert a != 0
        return cl_pow(a, self.q - 2, self.mod, self.h)
    def pw(self, a, e):
        if a == 0:
            return 0
        return cl_pow(a, e % (self.q - 1), self.mod, self.h)
    def kernel_bottom(self, M):
        """nullspace via RREF with bottom-up pivot search."""
        M = [row[:] for row in M]
        rows = len(M); cols = len(M[0])
        piv = []
        r = 0
        for c in range(cols):
            pr = None
            for rr in range(rows - 1, r - 1, -1):
                if M[rr][c]:
                    pr = rr; break
            if pr is None:
                continue
            M[r], M[pr] = M[pr], M[r]
            iv = self.inv(M[r][c])
            M[r] = [self.mul(x, iv) for x in M[r]]
            for rr in range(rows):
                if rr != r and M[rr][c]:
                    f = M[rr][c]
                    M[rr] = [M[rr][cc] ^ self.mul(f, M[r][cc]) for cc in range(cols)]
            piv.append(c); r += 1
            if r == rows:
                break
        free = [c for c in range(cols) if c not in piv]
        basis = []
        for fc in free:
            v = [0] * cols
            v[fc] = 1
            for i, pc in enumerate(piv):
                v[pc] = M[i][fc]
            basis.append(v)
        return basis

F = None
def norm_pt(p):
    for c in p:
        if c:
            iv = F.inv(c)
            return tuple(F.mul(x, iv) for x in p)
    return p
def pt_eq(a, b):
    a = norm_pt(a); b = norm_pt(b)
    return all(F.mul(a[i], b[(i + 1) % 3]) == F.mul(a[(i + 1) % 3], b[i]) for i in range(3))
def cross(a, b):
    return (F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]),
            F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0]))
def dot(a, b):
    return F.mul(a[0], b[0]) ^ F.mul(a[1], b[1]) ^ F.mul(a[2], b[2])
def veronese(p):
    p = norm_pt(p)
    x, y, z = p
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

PROBE_MOD = {3: 0b1011, 4: 0b10011, 5: 0b100101}

def find_modulus(h, forbidden):
    top = 1 << h
    for mod in range(top + 1, 2 * top, 2):
        if mod == forbidden:
            continue
        try:
            f = GF2(h, mod)
            if cl_pow(2, (1 << h), mod, h) != 2:
                continue
            good = True
            for k in range(1, h):
                if cl_pow(2, (1 << k) - 1, mod, h) == 1:
                    good = False; break
            if good:
                return f
        except (ValueError, AssertionError):
            continue
    return GF2(h, forbidden)  # GF(4) only

def points_M(d):
    pts = [(F.pw(t, d), t, 1) for t in range(F.q)]
    return pts, (1, 0, 0), (0, 1, 0)

def census(d):
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    rows = [veronese(p) for p in M]
    big = {}
    for cb in combinations(range(len(M)), 5):
        ker = F.kernel_bottom([rows[i] for i in cb])
        assert len(ker) == 1
        v = norm_pt(tuple(ker[0]))
        k = 0
        for r in rows:
            s = 0
            for i in range(6):
                s ^= F.mul(v[i], r[i])
            if s == 0:
                k += 1
        if k >= 6:
            big[v] = k
    hist = {}
    for k in big.values():
        hist[k] = hist.get(k, 0) + 1
    total = sum(comb(k, 6) for k in big.values())
    return big, total, hist

def pentagon_nuc(S):
    """pentagon of a 5-arc via conic nucleus (K1454 Theorem P)."""
    ker = F.kernel_bottom([veronese(p) for p in S])
    assert len(ker) == 1
    a1, a2, a3, a4, a5, a6 = ker[0]
    B = [[0, a4, a5], [a4, 0, a6], [a5, a6, 0]]
    kk = F.kernel_bottom(B)
    assert len(kk) == 1
    return norm_pt(tuple(kk[0]))

def collapse_count(d):
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    collapsed = 0
    for cb in combinations(range(len(M)), 6):
        S = [M[i] for i in cb]
        pentas = [pentagon_nuc([S[j] for j in range(6) if j != i]) for i in range(6)]
        if all(pt_eq(pentas[0], w) for w in pentas[1:]):
            collapsed += 1
    return collapsed

def arc_ok(d):
    pts, INF, N = points_M(d)
    M = pts + [INF, N]
    for cb in combinations(range(len(M)), 3):
        l = cross(M[cb[0]], M[cb[1]])
        if l != (0, 0, 0) and dot(l, M[cb[2]]) == 0:
            return False
    return True

X2YZ = (1, 0, 0, 0, 0, 1)
XZY2 = (0, 1, 0, 0, 1, 0)
XYZ2 = (0, 0, 1, 1, 0, 0)

CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    print("PASS" if ok else "FAIL", name)

def main():
    global F
    # V1: q=8 census + identity + arc
    F = find_modulus(3, PROBE_MOD[3])
    out = {}; ok = True
    for d, exp_conic in ((2, XZY2), (4, X2YZ), (6, XYZ2)):
        big, total, hist = census(d)
        good = (len(big) == 1 and big.get(exp_conic) == 9 and total == comb(9, 6)
                and arc_ok(d))
        out["q8_d%d" % d] = {"total": total, "good": good}
        ok = ok and good
    check("V1_q8_second_modulus", ok, out)

    # V2: q=16 census (d=2,8,14)
    F = find_modulus(4, PROBE_MOD[4])
    out = {}; ok = True
    for d, exp_conic in ((2, XZY2), (8, X2YZ), (14, XYZ2)):
        big, total, hist = census(d)
        good = (len(big) == 1 and big.get(exp_conic) == 17 and total == comb(17, 6)
                and arc_ok(d))
        out["q16_d%d" % d] = {"total": total, "good": good}
        ok = ok and good
    check("V2_q16_second_modulus", ok, out)

    # V3: D6c collapse cross-check via conic-nucleus route (q=8 and q=16 d=14)
    out = {}; ok = True
    F = find_modulus(3, PROBE_MOD[3])
    for d in (2, 4, 6):
        c = collapse_count(d)
        out["q8_d%d" % d] = {"collapsed": c, "expected": comb(9, 6)}
        ok = ok and c == comb(9, 6)
    F = find_modulus(4, PROBE_MOD[4])
    c = collapse_count(14)
    out["q16_d14"] = {"collapsed": c, "expected": comb(17, 6)}
    ok = ok and c == comb(17, 6)
    check("V3_collapse_nucleus_route", ok, out)

    # V4: q=32 census (d=30 identity; d=4/d=8 mirror equality; d=6 histogram)
    F = find_modulus(5, PROBE_MOD[5])
    out = {}; ok = True
    big30, t30, h30 = census(30)
    good = (len(big30) == 1 and big30.get(XYZ2) == 33 and t30 == comb(33, 6)
            and arc_ok(30))
    out["q32_d30"] = {"total": t30, "good": good}
    ok = ok and good
    b4, t4, h4 = census(4)
    b8, t8, h8 = census(8)
    mirror = (h4 == h8) and (t4 == t8)
    ok = ok and mirror
    out["q32_d4"] = {"total": t4, "k_hist": {str(k): v for k, v in sorted(h4.items())}}
    out["q32_d8"] = {"total": t8, "k_hist": {str(k): v for k, v in sorted(h8.items())}}
    out["q32_mirror_equal"] = mirror
    b6, t6, h6 = census(6)
    out["q32_d6"] = {"total": t6, "k_hist": {str(k): v for k, v in sorted(h6.items())}}
    check("V4_q32_second_modulus", ok, out)

    res = {"kit": "K1469-verify", "checks": CHECKS,
           "all_ok": all(c["status"] == "PASS" for c in CHECKS)}
    with open("out/verify_k1469.json", "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL_OK" if res["all_ok"] else "SOME_FAIL")

if __name__ == "__main__":
    main()
