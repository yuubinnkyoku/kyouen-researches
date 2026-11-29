#!/usr/bin/env python3
"""Computational verification of the hyperoval-section theorem (AG(2,2^e)).

Independent implementation: PG(2,2^e) with log/exp-table GF(2^e); the same
moduli as the published K1418 verify_independent.py so the field (hence all
derived labels) agrees with published conventions. Points are (x:y:z) triples;
we use the explicit parametrization
  PG points = {(x,y,1)} u {(1,m,0)} u {(0,1,0)}      (q^2+q+1 points)
canonically scaled so the first nonzero coordinate is 1, and lines (a:b:c):
aX+bY+cZ=0, canonically scaled for set/dict keys.

Verified claim (e = 2..7, q = 2^e >= 4):
  H = {(t, t^2, 1) : t in GF(q)} u {(0,1,0), (1,0,0)}
  (the conic X^2 = YZ together with its nucleus (1:0:0)) satisfies:
  (H0) |H| = q+2; all C(q+2,2) secant lines are distinct and each meets H in
       exactly its two defining points.
       [Hence no 3 collinear: a line with 3 H-points would be the secant of
       two of them carrying a third. And every line through an H-point is a
       secant: the q+1 lines from h to the other H-points are distinct
       (by H0) and exhaust the q+1 lines through h; so H has no tangents and
       every line meets H in 0 or 2 points: H is a hyperoval.]
  (H1) external-line count = (q^2+q+1) - C(q+2,2) = q(q-1)/2  [arithmetic,
       machine-checked]; an explicit external line is L_inf = (1:1:b) with
       b = the least element of trace 1 (verified to meet H in 0 points and
       to be no secant).
  (H2) every PG point off H lies on exactly (q+2)/2 secants of H.
  (H3) with respect to L_inf, in AG = PG minus L_inf the section S = H:
       - S is a cap (from H0),
       - S is complete: every AG point off S lies on an AG secant of S
         (its (q+2)/2 >= 3 secants are all != L_inf since L_inf is external),
       - S determines all q+1 directions, exactly (q+2)/2 secants per direction.
Deterministic; no randomness.
"""
import sys

POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89}

def _clmul_mod(a, b, poly, q):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & q: a ^= poly
    return r

class GF:
    def __init__(self, e):
        self.e = e; self.q = 1 << e; self.poly = POLYS[e]
        for g in range(2, self.q):
            x = 1; logs = {}
            for i in range(self.q - 1):
                if x in logs: break
                logs[x] = i
                x = _clmul_mod(x, g, self.poly, self.q)
            if len(logs) == self.q - 1:
                self.g = g; self.log = [0]*self.q; self.exp = [0]*(2*self.q)
                for v, i in logs.items(): self.log[v] = i; self.exp[i] = v
                for i in range(self.q - 1, 2*self.q): self.exp[i] = self.exp[i-(self.q-1)]
                break
        else:
            raise RuntimeError("no generator")
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]
    def add(self, a, b): return a ^ b
    def trace(self, a):
        t = a
        for _ in range(self.e - 1):
            t = self.add(_clmul_mod(t, t, self.poly, self.q), a)
        return t

def canon_line(f, L):
    for c in L:
        if c != 0:
            return tuple(f.mul(v, f.inv(c)) for v in L)
    raise ValueError("zero line")

def canon_pt(f, p):
    for c in p:
        if c != 0:
            return tuple(f.mul(v, f.inv(c)) for v in p)
    raise ValueError("zero point")

def all_points(f):
    q = f.q
    pts = [canon_pt(f, (x, y, 1)) for x in range(q) for y in range(q)]
    pts += [canon_pt(f, (1, m, 0)) for m in range(q)]
    pts.append(canon_pt(f, (0, 1, 0)))
    assert len(set(pts)) == q*q + q + 1
    return pts

def line_through(f, p1, p2):
    x1, y1, z1 = p1; x2, y2, z2 = p2
    a = f.add(f.mul(y1, z2), f.mul(z1, y2))
    b = f.add(f.mul(z1, x2), f.mul(x1, z2))
    c = f.add(f.mul(x1, y2), f.mul(y1, x2))
    return canon_line(f, (a, b, c))

def on_line(f, pt, L):
    a, b, c = L
    x, y, z = pt
    return f.add(f.add(f.mul(a, x), f.mul(b, y)), f.mul(c, z)) == 0

def points_on_line(f, L):
    a, b, c = L; q = f.q
    out = set()
    if c != 0:
        ci = f.inv(c)
        for x in range(q):
            for y in range(q):
                z = f.mul(ci, f.add(f.mul(a, x), f.mul(b, y)))
                if x or y or z:
                    out.add(canon_pt(f, (x, y, z)))
    elif b != 0:
        bi = f.inv(b)
        for x in range(q):
            y = f.mul(bi, f.mul(a, x))
            for z in range(q):
                if x or y or z:
                    out.add(canon_pt(f, (x, y, z)))
    else:
        for y in range(q):
            for z in range(q):
                if y or z:
                    out.add(canon_pt(f, (0, y, z)))
    res = sorted(out)
    assert len(res) == q + 1, ("line size", L, len(res))
    return res

def check(e):
    f = GF(e); q = f.q
    pts = all_points(f)
    # hyperoval H
    H = [canon_pt(f, (t, f.mul(t, t), 1)) for t in range(q)]
    H.append(canon_pt(f, (0, 1, 0))); H.append(canon_pt(f, (1, 0, 0)))
    assert len(set(H)) == q + 2, "hyperoval size"
    Hset = set(H)
    # secants
    n = len(H)
    lineset = {}
    for i in range(n):
        for j in range(i+1, n):
            L = line_through(f, H[i], H[j])
            lineset[L] = lineset.get(L, 0) + 1
    if len(lineset) != (q+2)*(q+1)//2:
        print("FAIL H0: distinct secants %d != %d" % (len(lineset), (q+2)*(q+1)//2)); return False
    for L in lineset:
        cnt = sum(1 for h in H if on_line(f, h, L))
        if cnt != 2:
            print("FAIL H0: secant %s meets H in %d" % (L, cnt)); return False
    # external line count arithmetic (no tangents: every line through an
    # H-point is one of the q+1 distinct secants from it)
    ext_count = q*q + q + 1 - len(lineset)
    if ext_count != q*(q-1)//2:
        print("FAIL H1: external count %d != %d" % (ext_count, q*(q-1)//2)); return False
    # explicit external line: L_inf = (1:1:b), b = least element with trace 1
    b = next(bb for bb in range(1, q) if f.trace(bb) == 1)
    Linf_raw = (1, 1, b)
    Linf = canon_line(f, Linf_raw)
    if sum(1 for h in H if on_line(f, h, Linf)) != 0:
        print("FAIL H1: candidate L_inf meets H"); return False
    if Linf in lineset:
        print("FAIL H1: L_inf is a secant"); return False
    # point-secant counts (H2)
    point_sec = {p: 0 for p in pts}
    for L in lineset:
        for p in points_on_line(f, L):
            point_sec[p] += 1
    exp_s = (q + 2) // 2
    for p in pts:
        if p in Hset: continue
        if point_sec[p] != exp_s:
            print("FAIL H2: point %s has %d secants != %d" % (p, point_sec[p], exp_s)); return False
    # H3: directions w.r.t. Linf
    dirsec = {}
    for L in lineset:
        a1, b1, c1 = L; a2, b2, c2 = Linf
        px = f.add(f.mul(b1, c2), f.mul(c1, b2))
        py = f.add(f.mul(c1, a2), f.mul(a1, c2))
        pz = f.add(f.mul(a1, b2), f.mul(b1, a2))
        if px == 0 and py == 0 and pz == 0:
            print("FAIL H3: secant equals L_inf"); return False
        d = canon_pt(f, (px, py, pz))
        dirsec[d] = dirsec.get(d, 0) + 1
    if len(dirsec) != q + 1:
        print("FAIL H3: directions %d != %d" % (len(dirsec), q+1)); return False
    if any(v != exp_s for v in dirsec.values()):
        print("FAIL H3: per-direction secant count != %d" % exp_s); return False
    # completeness in AG = PG minus Linf
    for p in pts:
        if p in Hset or on_line(f, p, Linf): continue
        if point_sec[p] < 1:
            print("FAIL completeness at", p); return False
    print("q=%d OK: |H|=%d secants=%d ext_lines=%d (arithmetic) L_inf=%s b=%d | S=H: cap+complete D=%d secants/dir=%d point_secants=%d"
          % (q, q+2, len(lineset), ext_count, Linf, b, q+1, exp_s, exp_s))
    return True

def main():
    ok = True
    for e in range(2, 8):
        ok = check(e) and ok
    print("ALL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
