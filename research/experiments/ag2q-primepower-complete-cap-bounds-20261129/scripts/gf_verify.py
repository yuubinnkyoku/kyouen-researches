#!/usr/bin/env python3
"""Independent verifier for complete k-caps in AG(2,q), q = p^e (prime powers).
Second implementation, independent of the C tool (gfcap.c):
 - field arithmetic via a polynomial class over Z/p with explicit mod-reduction
   (the C tool uses precomputed MUL/ADD/SUB tables);
 - line census over all q*(q+1) affine lines: vertical x=c and slope y=mx+b;
 - cap check (no line with >=3 points), closed-form counts
   sec=C(k,2), tan=k*(q+2-k), ext=q*(q+1)-sec-tan;
 - completeness: every off-cap point lies on >=1 secant (attacked set built
   from all pair lines, endpoints excluded);
 - direction coverage: set of secant directions (slopes + vertical) == q+1.
Point index convention: i = y*q + x, x,y field elements encoded as base-p
digit strings of the poly-basis coefficients 1,t,...,t^(e-1) (same as gfcap.c).
usage: gf_verify.py p e modcoeffs k [ids_json]
  e.g. gf_verify.py 5 2 2,0,1 12 "[0,55,...]"
"""
import json, sys
from math import comb

class GF:
    def __init__(self, p, e, mod):
        self.p, self.e = p, e
        self.q = p**e
        self.mod = list(mod)
        assert len(mod) == e + 1
        assert mod[-1] == 1
    def dig(self, a):
        d = []
        for _ in range(self.e):
            d.append(a % self.p); a //= self.p
        return d
    def enc(self, d):
        r = 0
        for i in range(self.e - 1, -1, -1):
            r = r * self.p + d[i]
        return r
    def add(self, a, b):
        da, db = self.dig(a), self.dig(b)
        return self.enc([(x + y) % self.p for x, y in zip(da, db)])
    def sub(self, a, b):
        da, db = self.dig(a), self.dig(b)
        return self.enc([(x - y) % self.p for x, y in zip(da, db)])
    def mul(self, a, b):
        da, db = self.dig(a), self.dig(b)
        c = [0] * (2 * self.e)
        for i in range(self.e):
            for j in range(self.e):
                c[i + j] = (c[i + j] + da[i] * db[j]) % self.p
        for d in range(2 * self.e - 2, self.e - 1, -1):
            v = c[d]; c[d] = 0
            if v:
                for i in range(self.e):
                    c[d - self.e + i] = (c[d - self.e + i] - v * self.mod[i]) % self.p
        return self.enc(c[:self.e])
    def inv(self, a):
        assert a != 0
        for b in range(1, self.q):
            if self.mul(a, b) == 1:
                return b
        raise AssertionError("no inverse")
    def field_selftest(self):
        q = self.q
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    assert self.mul(a, self.mul(b, c)) == self.mul(self.mul(a, b), c), "assoc"
                    assert self.mul(a, self.add(b, c)) == self.add(self.mul(a, b), self.mul(a, c)), "dist"
        return True

def verify(p, e, mod, k, ids):
    F = GF(p, e, mod)
    q = F.q
    n = q * q
    assert len(ids) == k and len(set(ids)) == k, "size/distinct"
    assert all(0 <= i < n for i in ids), "id range"
    pts = [(i % q, i // q) for i in ids]  # (x, y)
    # line census
    sec = tan = ext = 0; maxcnt = 0
    for c in range(q):
        cnt = sum(1 for (x, y) in pts if x == c)
        maxcnt = max(maxcnt, cnt)
        sec += cnt == 2; tan += cnt == 1; ext += cnt == 0
    for m in range(q):
        for b in range(q):
            cnt = 0
            for (x, y) in pts:
                if F.add(F.mul(m, x), b) == y: cnt += 1
            maxcnt = max(maxcnt, cnt)
            sec += cnt == 2; tan += cnt == 1; ext += cnt == 0
    lines = q * (q + 1)
    assert maxcnt <= 2, "NOT A CAP"
    assert sec == comb(k, 2), f"sec {sec} != C(k,2)"
    assert tan == k * (q + 2 - k), f"tan {tan} != k(q+2-k)"
    assert ext == lines - sec - tan, "ext mismatch"
    # completeness
    attacked = set()
    capset = set(pts)
    for i in range(k):
        for j in range(i + 1, k):
            x1, y1 = pts[i]; x2, y2 = pts[j]
            if x1 == x2:
                for yy in range(q):
                    pp = (x1, yy)
                    if pp not in (pts[i], pts[j]): attacked.add(pp)
            else:
                m = F.mul(F.sub(y2, y1), F.inv(F.sub(x2, x1)))
                b = F.sub(y1, F.mul(m, x1))
                for xx in range(q):
                    pp = (xx, F.add(F.mul(m, xx), b))
                    if pp not in (pts[i], pts[j]): attacked.add(pp)
    allpts = {(x, y) for x in range(q) for y in range(q)}
    unatt = allpts - attacked - capset
    assert not unatt, f"NOT COMPLETE: {len(unatt)} unattacked"
    # direction coverage
    dirs = set()
    for i in range(k):
        for j in range(i + 1, k):
            x1, y1 = pts[i]; x2, y2 = pts[j]
            if x1 == x2: dirs.add('v')
            else: dirs.add(F.mul(F.sub(y2, y1), F.inv(F.sub(x2, x1))))
    return dict(p=p, e=e, q=q, k=k, sec=sec, tan=tan, ext=ext, lines=lines,
                dirs_covered=len(dirs), all_dirs=(len(dirs) == q + 1),
                cap=True, complete=True)

if __name__ == "__main__":
    p = int(sys.argv[1]); e = int(sys.argv[2])
    mod = [int(x) for x in sys.argv[3].split(',')]
    k = int(sys.argv[4])
    ids = json.loads(sys.argv[5]) if len(sys.argv) > 5 else None
    F = GF(p, e, mod)
    if ids is None:
        F.field_selftest()
        print(json.dumps({"field_selftest": True, "q": F.q}))
    else:
        print(json.dumps(verify(p, e, mod, k, ids)))
