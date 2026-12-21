#!/usr/bin/env python3
"""Independent verifier for the direction-coverage study (AG(2,2^e)).
Deliberately independent implementation: log/exp-table GF(2^e) with a found
generator, set-based line construction, brute-force q=4 census over all
subsets. Verifies every witness emitted by dircover (C implementation)."""
import json, sys, itertools

POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89}  # same moduli as dircover (required: same point labeling)

def _clmul_mod(a, b, poly, q):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & q: a ^= poly
    return r

def _polydeg(a): return a.bit_length() - 1

def _polymod(a, m):
    dm = _polydeg(m)
    while _polydeg(a) >= dm and a:
        a ^= m << (_polydeg(a) - dm)
    return a

def _polygcd(a, b):
    while b:
        a, b = b, _polymod(a, b)
    return a

def _xpow2d_mod(d, poly, q):
    # x^(2^d) mod poly over GF(2)
    r = 2  # x
    for _ in range(d):
        r = _clmul_mod(r, r, poly, q)
    return r

def _irreducible(poly, e, q):
    if _polydeg(poly) != e or not (poly >> e & 1) or (poly & 1) == 0: return False
    for d in range(1, e // 2 + 1):
        g = _polygcd(poly, _xpow2d_mod(d, poly, q) ^ 2)
        if _polydeg(g) > 0: return False
    return True

class GF:
    """Independent arithmetic: same modulus (same point labels) but log/exp implementation."""
    def __init__(self, e):
        self.e = e; self.q = 1 << e
        self.poly = POLYS[e]
        assert _irreducible(self.poly, e, self.q), "modulus not irreducible"
        # find generator, build log/exp
        for g in range(2, self.q):
            x = 1; logs = {}
            for i in range(self.q - 1):
                if x in logs: break
                logs[x] = i
                x = _clmul_mod(x, g, self.poly, self.q)
            if len(logs) == self.q - 1:
                self.g = g; self.log = [0] * self.q; self.exp = [0] * (2 * self.q)
                for v, i in logs.items(): self.log[v] = i
                for v, i in logs.items(): self.exp[i] = v
                for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
                break
        else:
            raise RuntimeError("no generator")
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]

def collinear(f, p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    dx1, dy1 = x1 ^ x2, y1 ^ y2
    dx2, dy2 = x1 ^ x3, y1 ^ y3
    return f.mul(dy1, dx2) == f.mul(dy2, dx1)

def is_arc(f, pts):
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(j + 1, n):
                if collinear(f, pts[i], pts[j], pts[l]):
                    return False
    return True

def complete_dirs(f, pts):
    """returns (complete:bool, D:int, dirset:set) — assumes arc"""
    q = f.q; N = q * q
    covered = set()
    dset = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            dx, dy = x1 ^ x2, y1 ^ y2
            d = 0 if dx == 0 else 1 + f.mul(dy, f.inv(dx))
            dset.add(d)
            # line points: p + t*(s-p)
            for t in range(q):
                lx = x1 ^ (f.mul(t, dx)); ly = y1 ^ (f.mul(t, dy))
                covered.add(ly * q + lx)
    S = set(p[1] * q + p[0] for p in pts)
    comp = all(c in covered for c in range(N) if c not in S)
    return comp, len(dset), dset

def census_q4():
    e = 2; f = GF(e); q = f.q; N = q * q
    pts = [(x, y) for y in range(q) for x in range(q)]
    tot = {k: 0 for k in range(N + 1)}
    comp = {k: 0 for k in range(N + 1)}
    alld = {k: 0 for k in range(N + 1)}
    dmin = {}; dmax = {}
    for mask in range(1 << N):
        sel = [pts[i] for i in range(N) if mask >> i & 1]
        k = len(sel)
        tot[k] += 1
        if not is_arc(f, sel): continue
        c, D, _ = complete_dirs(f, sel)
        if c:
            comp[k] += 1
            dmin[k] = min(dmin.get(k, 99), D); dmax[k] = max(dmax.get(k, -1), D)
            if D == q + 1: alld[k] += 1
    kall = min((k for k in alld if alld[k] > 0), default=-1)
    return dict(total=tot, complete=comp, all_dirs=alld, dmin=dmin, dmax=dmax,
                kall=kall, total_sum=sum(tot.values()), complete_sum=sum(comp.values()))

def main():
    ok = True
    # ---- q=4 census vs C enum ----
    c4 = json.load(open("out/out_enum_q4.json"))
    cen = census_q4()
    print("PY q4 census: total=%d complete=%d kall=%d" % (cen["total_sum"], cen["complete_sum"], cen["kall"]))
    print("C  q4 enum  : total=%d complete=%d kall=%d" % (c4["total_caps"], c4["complete_caps"], c4["min_k_all_dirs"]))
    if cen["complete_sum"] != c4["complete_caps"] or cen["kall"] != c4["min_k_all_dirs"]:
        ok = False; print("MISMATCH q4 aggregate")
    # NOTE: python totals count ALL subsets (collinear included); C totals count caps (arcs) only.
    # The independent cross-check therefore compares only complete-cap quantities.
    for r in c4["per_k"]:
        k = r["k"]
        if cen["complete"][k] != r["complete"] or cen["all_dirs"][k] != r["all_dirs"]:
            ok = False; print("MISMATCH q4 k=%d" % k)
        if r["complete"] > 0 and (cen["dmin"][k] != r["D_min"] or cen["dmax"][k] != r["D_max"]):
            ok = False; print("MISMATCH q4 D-range k=%d" % k)
    print("q4 census match: %s" % ("PASS" if ok else "FAIL"))
    # ---- verify witnesses from greedy outputs ----
    for fname, e in [("out/out_greedy_q16.json", 4), ("out/out_greedy_q32.json", 5),
                     ("out/out_greedy_q64.json", 6), ("out/out_greedy_q128.json", 7),
                     ("out/out_greedy2_q64.json", 6), ("out/out_greedy2_q128.json", 7)]:
        d = json.load(open(fname))
        f = GF(e); q = f.q
        if d.get("witness"):
            w = d["witness"]
            pts = [tuple(p) for p in w["points_xy"]]
            arc = is_arc(f, pts)
            comp, D, dset = complete_dirs(f, pts)
            alld = (D == q + 1)
            good = arc and comp and alld and len(pts) == w["k"]
            print("%s witness q=%d k=%d: arc=%s complete=%s D=%d all_dirs=%s -> %s" %
                  (fname, q, w["k"], arc, comp, D, alld, "PASS" if good else "FAIL"))
            ok = ok and good
        else:
            print("%s: no witness (expected for greedy2 q128 kmax=37)" % fname)
    # ---- parabola theorem computational check e=2..7 ----
    for e in range(2, 8):
        f = GF(e); q = f.q
        pts = [(t, f.mul(t, t)) for t in range(q)]
        arc = is_arc(f, pts)
        comp, D, dset = complete_dirs(f, pts)
        missing = sorted(set(range(q + 1)) - dset)
        good = arc and comp and D == q - 1 and missing == [0, 1]
        print("parabola q=%d: arc=%s complete=%s D=%d missing=%s -> %s" %
              (q, arc, comp, D, missing, "PASS" if good else "FAIL"))
        ok = ok and good
    print("ALL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
