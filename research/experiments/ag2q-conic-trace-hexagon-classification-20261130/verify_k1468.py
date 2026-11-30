#!/usr/bin/env python3
# K1468 verify: fully independent implementation.
#   - fields: carryless shift-XOR arithmetic, Fermat inverses, square-and-
#     multiply powers; SECOND irreducible primitive moduli found by runtime
#     search (different from the probe's first moduli).
#   - pentagon route: conic-nucleus machinery (K1454 Theorem P): fit the
#     unique conic through the 5-arc by Veronese RREF kernel, take the polar
#     kernel as the nucleus. No diagonal lines are used anywhere.
#   - determinants: elimination with bottom-up pivot search.
# Verifies the same K1468 claims on overlapping scopes.

import json
from itertools import combinations
from math import comb

# ---------------- carryless field ----------------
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
    """GF(2^h) via carryless arithmetic; exponent e reduced by x^q = x for
    point formulas is the caller's duty (pw() handles it)."""
    def __init__(self, h, mod):
        self.h = h; self.mod = mod; self.q = 1 << h
        # primitive check: x generates the multiplicative group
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

def find_modulus(h, forbidden):
    """search for a primitive irreducible modulus of degree h, != forbidden."""
    top = 1 << h
    for mod in range(top + 1, 2 * top, 2):
        if mod == forbidden:
            continue
        try:
            f = GF2(h, mod)
            # irreducibility: x^(2^h) = x mod f for all... check via powers of x
            if cl_pow(2, (1 << h), mod, h) != 2:
                continue
            # proper irreducibility: x^((2^h)-1) == 1 and no smaller 2^k-1
            ok = True
            for k in range(1, h):
                if cl_pow(2, (1 << k) - 1, mod, h) == 1:
                    ok = False; break
            if not ok:
                continue
            return f
        except (ValueError, AssertionError):
            continue
    # GF(4) has only x^2+x+1; fall back to the shared modulus (disclosed).
    return GF2(h, forbidden)

PROBE_MOD = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10001001}

# ---------------- linear algebra ----------------
def rref(F, M):
    M = [row[:] for row in M]
    rows = len(M); cols = len(M[0])
    piv = []
    r = 0
    for c in range(cols):
        pr = None
        for rr in range(r, rows):
            if M[rr][c]:
                pr = rr; break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(x, iv) for x in M[r]]
        for rr in range(rows):
            if rr != r and M[rr][c]:
                fctr = M[rr][c]
                M[rr] = [M[rr][cc] ^ F.mul(fctr, M[r][cc]) for cc in range(cols)]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M, piv

def kernel(F, M):
    Mred, piv = rref(F, M)
    cols = len(M[0])
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * cols
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = Mred[i][fc]
        basis.append(v)
    return basis

def det_bottom(F, M):
    """determinant via elimination, pivots searched from the bottom row."""
    M = [row[:] for row in M]
    n = len(M); d = 1
    for c in range(n):
        pr = None
        for r in range(n - 1, c - 1, -1):
            if M[r][c]:
                pr = r; break
        if pr is None:
            return 0
        if pr != c:
            M[c], M[pr] = M[pr], M[c]
        d = F.mul(d, M[c][c])
        iv = F.inv(M[c][c])
        for r in range(n):
            if r != c and M[r][c]:
                fctr = F.mul(M[r][c], iv)
                M[r] = [M[r][cc] ^ F.mul(fctr, M[c][cc]) for cc in range(n)]
    return d

# ---------------- projective ----------------
def norm_pt(F, p):
    for c in p:
        if c:
            iv = F.inv(c)
            return tuple(F.mul(x, iv) for x in p)
    return p

def pt_eq(F, a, b):
    # a,b normalized; projective equality via proportional coordinates
    m = [F.mul(a[i], b[(i + 1) % 3]) for i in range(3)]
    n = [F.mul(a[(i + 1) % 3], b[i]) for i in range(3)]
    return m == n

def veronese_row(F, p):
    p = norm_pt(F, p)
    x, y, z = p
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

def conic_through5(F, S):
    ker = kernel(F, [veronese_row(F, p) for p in S])
    assert len(ker) == 1, "5-subset not determining a unique conic"
    return tuple(ker[0])

def nucleus_of(F, coeffs):
    a1, a2, a3, a4, a5, a6 = coeffs
    B = [[0, a4, a5], [a4, 0, a6], [a5, a6, 0]]
    ker = kernel(F, B)
    assert len(ker) == 1, "polar kernel not 1-dim"
    return norm_pt(F, tuple(ker[0]))

def pentagon_nuc(F, S):
    """pentagon point of a 5-arc via the conic nucleus (K1454 Theorem P)."""
    co = conic_through5(F, S)
    return nucleus_of(F, co)

def conic_eval(F, coeffs, p):
    a1, a2, a3, a4, a5, a6 = coeffs
    x, y, z = norm_pt(F, p)
    return (F.mul(a1, F.mul(x, x)) ^ F.mul(a2, F.mul(y, y)) ^ F.mul(a3, F.mul(z, z))
            ^ F.mul(a4, F.mul(x, y)) ^ F.mul(a5, F.mul(x, z)) ^ F.mul(a6, F.mul(y, z)))

def points_M(F, d):
    pts = [(F.pw(t, d), t, 1) for t in range(F.q)]
    return pts, (1, 0, 0), (0, 1, 0)

# ---------------- checks ----------------
CHECKS = []
def check(name, ok, details):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", **details})
    print("PASS" if ok else "FAIL", name)

def analyze(F, d, nuc_pt, combos, M):
    collapsed = 0; with_nuc = 0; bad = 0
    for cb in combos:
        S = [M[i] for i in cb]
        S = [norm_pt(F, p) for p in S]
        # hexagon must be a 6-arc (hyperoval subset): no 3 collinear
        pentas = [pentagon_nuc(F, [S[j] for j in range(6) if j != i]) for i in range(6)]
        all_nuc = all(pt_eq(F, w, nuc_pt) for w in pentas)
        has_nuc_hex = any(pt_eq(F, p, nuc_pt) for p in S)
        if has_nuc_hex:
            with_nuc += 1
            cnt = sum(1 for w in pentas if pt_eq(F, w, nuc_pt))
            others = [w for w in pentas if not pt_eq(F, w, nuc_pt)]
            dis = all(not pt_eq(F, others[i], others[j]) for i in range(5) for j in range(i + 1, 5))
            d6 = det_bottom(F, [veronese_row(F, w) for w in pentas])
            d6h = det_bottom(F, [veronese_row(F, p) for p in S])
            if not (cnt == 1 and dis and d6 and d6h and not all_nuc):
                bad += 1
        else:
            if all_nuc:
                collapsed += 1
            else:
                bad += 1
            if det_bottom(F, [veronese_row(F, w) for w in pentas]) != 0:
                bad += 1
    return {"collapsed": collapsed, "with_nuc": with_nuc, "bad": bad}

def do_V1():
    ok = True
    det = {}
    for h in (3, 4, 5):
        F = find_modulus(h, PROBE_MOD[h])
        q = F.q
        CX = (1, 0, 0, 0, 0, 1)   # X^2+YZ
        CX2 = (0, 1, 0, 0, 1, 0)  # XZ+Y^2
        bad = 0
        pts, INF, N = points_M(F, q // 2)
        for t in range(q):
            if conic_eval(F, CX, pts[t]): bad += 1
        if conic_eval(F, CX, N): bad += 1
        if not conic_eval(F, CX, INF): bad += 1
        if not pt_eq(F, nucleus_of(F, CX), INF): bad += 1
        pts2, _, _ = points_M(F, 2)
        for t in range(q):
            if conic_eval(F, CX2, pts2[t]): bad += 1
        if conic_eval(F, CX2, INF): bad += 1
        if not conic_eval(F, CX2, N): bad += 1
        if not pt_eq(F, nucleus_of(F, CX2), N): bad += 1
        # BS kernels over the second modulus
        for d in valid_ds(h):
            rows = [veronese_row(F, p) for p in [x for x in points_M(F, d)[0]]]
            kN = kernel(F, rows + [[0, 1, 0, 0, 0, 0]])
            kI = kernel(F, rows + [[1, 0, 0, 0, 0, 0]])
            kA = kernel(F, rows + [[0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]])
            expN = 1 if d == q // 2 else 0
            expI = 1 if d == 2 else 0
            good = len(kN) == expN and len(kI) == expI and len(kA) == 0
            if len(kN) == 1 and d == q // 2:
                good = good and norm_pt(F, tuple(kN[0])) == (1, 0, 0, 0, 0, 1)
            if len(kI) == 1 and d == 2:
                good = good and norm_pt(F, tuple(kI[0])) == (0, 1, 0, 0, 1, 0)
            det["q%d_d%d" % (q, d)] = good
            ok = ok and good
        det["q%d_conic" % q] = bad
        ok = ok and bad == 0
    check("V1_second_moduli_conics_BS", ok, det)

def valid_ds(h):
    from math import gcd
    return [1 << i for i in range(1, h) if gcd(i, h) == 1]

def do_V2():
    ok = True
    det = {}
    for h, d in ((2, 2), (3, 4), (3, 2), (4, 8), (4, 2)):
        F = find_modulus(h, PROBE_MOD[h]) if h >= 3 else find_modulus(2, PROBE_MOD[2])
        q = F.q
        pts, INF, N = points_M(F, d)
        M = pts + [INF, N]
        nuc = INF if d == q // 2 else N
        combos = list(combinations(range(len(M)), 6))
        st = analyze(F, d, nuc, combos, M)
        exp = comb(q + 1, 6)
        good = st["bad"] == 0 and st["collapsed"] == exp
        ok = ok and good
        det["q%d_d%d" % (q, d)] = {"hexagons": len(combos), "collapsed": st["collapsed"],
                                   "expected": exp, "with_nuc": st["with_nuc"], "bad": st["bad"]}
    check("V2_exhaustive", ok, det)

def do_V3():
    # section 5-subsets collapse at the nucleus (conic-nucleus route)
    ok = True
    det = {}
    for h, d in ((3, 4), (3, 2), (4, 8), (4, 2)):
        F = find_modulus(h, PROBE_MOD[h])
        q = F.q
        pts, INF, N = points_M(F, d)
        if d == q // 2:
            section = pts + [N]; nuc = INF
        else:
            section = pts + [INF]; nuc = N
        bad = 0; cnt = 0
        for cb in combinations(range(len(section)), 5):
            S5 = [norm_pt(F, section[i]) for i in cb]
            if not pt_eq(F, pentagon_nuc(F, S5), nuc):
                bad += 1
            cnt += 1
        ok = ok and bad == 0
        det["q%d_d%d" % (q, d)] = {"subsets": cnt, "bad": bad}
    check("V3_section_collapse", ok, det)

def do_V4():
    # samples at q=32 over the second modulus, stratified by nucleus membership
    ok = True
    det = {}
    for d in (16, 2):
        F = find_modulus(5, PROBE_MOD[5])
        q = F.q
        pts, INF, N = points_M(F, d)
        M = pts + [INF, N]
        nuc = INF if d == q // 2 else N
        nidx = next(i for i, p in enumerate(M) if pt_eq(F, p, nuc))
        s = 0x243F6A8885A308D3
        combos = []
        for i in range(600):
            s = (s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            r = (s >> 33) % 2
            if r == 0:
                pool = [j for j in range(len(M)) if j != nidx]
            else:
                pool = [j for j in range(len(M)) if j != nidx]
            k = 6 if r == 0 else 5
            sel = []
            while len(sel) < k:
                s = (s * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
                j = pool[(s >> 33) % len(pool)]
                if j not in sel:
                    sel.append(j)
            if r == 1:
                sel.append(nidx)
            combos.append(tuple(sel))
        st = analyze(F, d, nuc, combos, M)
        good = st["bad"] == 0
        ok = ok and good
        det["q32_d%d" % d] = {"samples": len(combos), "collapsed": st["collapsed"],
                              "with_nuc": st["with_nuc"], "bad": st["bad"]}
    check("V4_q32_samples", ok, det)

def main():
    do_V1()
    do_V2()
    do_V3()
    do_V4()
    res = {"kit": "K1468-verify", "checks": CHECKS,
           "all_ok": all(c["status"] == "PASS" for c in CHECKS)}
    with open("out/verify_k1468.json", "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL_OK" if res["all_ok"] else "SOME_FAIL")

if __name__ == "__main__":
    main()
