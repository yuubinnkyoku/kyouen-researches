#!/usr/bin/env python3
"""K1452 independent verifier.

Independent of probe_delta_forms.py:
 - different irreducible polynomials (h>=3) and log/exp-table arithmetic via a
   brute-force-verified primitive element (probe uses carry-less pair tables),
 - diagonal points computed by Gaussian elimination on 2x3 linear systems
   (probe uses cross products),
 - delta taken through a different pairing of diagonal points,
 - symbolic identities re-checked by exhaustive point evaluation over GF(4)^4 and
   GF(8)^3/GF(4)^3 (rigorous zero test: per-variable degree < field size).

Deterministic. Output: out/verify_delta_forms.json
"""
import json, os, sys
from itertools import combinations

IRRED2 = {1: 0b11, 2: 0b111, 3: 0b1101, 4: 0b11001, 5: 0b100101, 6: 0b1100001}

def is_irreducible_trial(poly, h):
    if poly & 1 == 0: return False
    if poly >> h != 1: return False
    top = 1 << h
    for k in range(1, h // 2 + 1):
        for d in range(1 << k, 1 << (k + 1)):
            if d & 1 == 0: continue
            # divide poly by d
            r = poly
            dbits = d.bit_length() - 1
            while r.bit_length() - 1 >= dbits and r:
                r ^= d << ((r.bit_length() - 1) - dbits)
            if r == 0: return False
    return True

class GF2h:
    """exp/log arithmetic: exp[i] = prim^i; mul via log tables."""
    def __init__(self, h):
        self.h = h; self.poly = IRRED2[h]; self.n = 1 << h
        assert is_irreducible_trial(self.poly, h)
        def clmul(x, y):
            r = 0
            while y:
                if y & 1: r ^= x
                y >>= 1; x <<= 1
                if x >> h & 1: x ^= self.poly
            return r
        self.clmul = clmul
        self.prim = None
        for g in range(1, self.n):
            x = g; cnt = 0; ok = True
            if g == 0: continue
            seen = set()
            while x != 1:
                if x in seen or x == 0: ok = False; break
                seen.add(x); x = clmul(x, g); cnt += 1
                if cnt > self.n: ok = False; break
            if ok and cnt == self.n - 2:  # full cycle: g has order n-1
                self.prim = g; break
        assert self.prim is not None
        self.exp = [0] * (self.n)
        self.log = [None] * self.n
        x = 1
        for i in range(self.n - 1):
            self.exp[i] = x; self.log[x] = i
            x = clmul(x, self.prim)
        self.exp[self.n - 1] = 1
        self.log[1] = 0
        self.log[0] = 0
        self.mul = [[0] * self.n for _ in range(self.n)]
        for i in range(self.n):
            for j in range(self.n):
                if i == 0 or j == 0: self.mul[i][j] = 0
                else: self.mul[i][j] = self.exp[(self.log[i] + self.log[j]) % (self.n - 1)]
        self.inv = [0] * self.n
        for i in range(1, self.n):
            self.inv[i] = self.exp[(self.n - 1 - self.log[i]) % (self.n - 1)]
            assert self.mul[i][self.inv[i]] == 1
    def tr(self, x):
        t = 0
        for _ in range(self.h): t ^= x; x = self.mul[x][x]
        return t

def line_through(f, p, q):
    """line (l,m,n) through points p,q via 2x2 elimination on the null space."""
    M = f.mul
    rows = [p, q]
    # find null vector of [p; q]: l*p1+m*p2+n*p3=0 and same for q
    # gaussian elimination on columns
    cols = list(range(3))
    piv = []
    r = 0
    for cidx in range(3):
        rr = None
        for i in range(r, 2):
            if rows[i][cidx]: rr = i; break
        if rr is None: continue
        rows[r], rows[rr] = rows[rr], rows[r]
        iv = f.inv[rows[r][cidx]]
        rows[r] = tuple(M[rows[r][i]][iv] for i in range(3))
        for i in range(2):
            if i != r and rows[i][cidx]:
                fac = rows[i][cidx]
                rows[i] = tuple(rows[i][k] ^ M[fac][rows[r][k]] for k in range(3))
        piv.append(cidx); r += 1
    free = [c for c in cols if c not in piv]
    assert len(piv) == 2 and len(free) == 1
    fc = free[0]
    v = [0, 0, 0]; v[fc] = 1
    for i, cidx in enumerate(piv):
        v[cidx] = rows[i][fc]
    return tuple(v)

def meet(f, l1, l2):
    """intersection point of two lines via elimination (null space of rows=l1,l2)."""
    return line_through(f, l1, l2)  # same algebra: point = null vector

def delta_direct(f, pts):
    """pts: 4 projective points (quadrangle). Diagonal points via pairings 0,1|2,3 and 0,2|1,3;
    delta = line through diagonal point pair (X, Z)."""
    L01 = line_through(f, pts[0], pts[1]); L23 = line_through(f, pts[2], pts[3])
    L02 = line_through(f, pts[0], pts[2]); L13 = line_through(f, pts[1], pts[3])
    L03 = line_through(f, pts[0], pts[3]); L12 = line_through(f, pts[1], pts[2])
    X = meet(f, L01, L23); Y = meet(f, L02, L13); Z = meet(f, L03, L12)
    dl = line_through(f, X, Z)
    # consistency: Y on delta
    M = f.mul
    dotY = M[dl[0]][Y[0]] ^ M[dl[1]][Y[1]] ^ M[dl[2]][Y[2]]
    return dl, (dotY == 0)

def chord_line(f, u, v): return line_through(f, (M2(f,u,u), u, 1), (M2(f,v,v), v, 1)) if False else None
def M2(f, x, y): return f.mul[x][y]

def cr3(f, p, q):
    M = f.mul
    return (M[p[1]][q[2]] ^ M[p[2]][q[1]],
            M[p[2]][q[0]] ^ M[p[0]][q[2]],
            M[p[0]][q[1]] ^ M[p[1]][q[0]])

def delta_cross_par4(f, a, b, d, e):
    M = f.mul
    L1 = (1, a ^ b, M[a][b]); L2 = (1, d ^ e, M[d][e])
    L3 = (1, a ^ d, M[a][d]); L4 = (1, b ^ e, M[b][e])
    X = cr3(f, L1, L2); Y = cr3(f, L3, L4)
    return cr3(f, X, Y)

def delta_cross_par3INF(f, a, b, d):
    M = f.mul
    X = cr3(f, (1, a ^ b, M[a][b]), (0, 1, d))
    Y = cr3(f, (1, a ^ d, M[a][d]), (0, 1, b))
    return cr3(f, X, Y)

def delta_cross_par3N(f, a, b, d):
    M = f.mul
    X = cr3(f, (1, a ^ b, M[a][b]), (1, 0, M[d][d]))
    Y = cr3(f, (1, a ^ d, M[a][d]), (1, 0, M[b][b]))
    return cr3(f, X, Y)

results = []
def check(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": detail})
    print("%s: %s %s" % (name, "ALL_OK" if ok else "FAIL", detail))

# ---------- V1: exhaustive identity evaluation ----------
def sigma(vals, k):
    s = 0
    if k == 1:
        for x in vals: s ^= x
        return s
    f = FLD[2]
    M = f.mul
    s = 0
    if k == 2:
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)): s ^= M[vals[i]][vals[j]]
        return s
    if k == 3:
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                for k2 in range(j + 1, len(vals)): s ^= M[vals[i]][M[vals[j]][vals[k2]]]
        return s

FLD = {}
for hh in (2, 3, 4, 5, 6):
    FLD[hh] = GF2h(hh)

f4 = FLD[2]  # GF(4)
q4 = 4
M = f4.mul
bad = 0; checked = 0
for a in range(q4):
    for b in range(q4):
        for d in range(q4):
            for e in range(q4):
                dl = delta_cross_par4(f4, a, b, d, e)
                s1 = a ^ b ^ d ^ e
                s3 = M[a][M[b][d]] ^ M[a][M[b][e]] ^ M[a][M[d][e]] ^ M[b][M[d][e]]
                # closed-form proportionality: cross(dl, (s1,0,s3)) == 0
                l1, l2 = dl, (s1, 0, s3)
                crossv = (M[l1[1]][l2[2]] ^ M[l1[2]][l2[1]],
                          M[l1[2]][l2[0]] ^ M[l1[0]][l2[2]],
                          M[l1[0]][l2[1]] ^ M[l1[1]][l2[0]])
                if any(crossv): bad += 1
                # Lemma V zero-locus (distinct configs only; degenerate delta may vanish):
                if len(set((a, b, d, e))) == 4:
                    for u in (a, b, d, e):
                        dotU = M[dl[0]][M[u][u]] ^ M[dl[1]][u] ^ dl[2]
                        pr = 1
                        for x in (a, b, d, e):
                            if x != u: pr = M[pr][u ^ x]
                        if (dotU == 0) != (pr == 0): bad += 1
                checked += 1
check("V1a par4 GF(4)^4 full-space closed-form identity + LemmaV zero-locus (distinct)", bad == 0,
      "checked=%d bad=%d" % (checked, bad))

# par3 identities over GF(8)^3 and GF(4)^3
for hh in (3, 2):
    f = FLD[hh]; q = f.n; M = f.mul
    INF = (1, 0, 0); N = (0, 1, 0)
    badI = badN = bad0 = 0; checked = 0
    for a in range(q):
        for b in range(q):
            for d in range(q):
                s1 = a ^ b ^ d
                s2 = M[a][b] ^ M[a][d] ^ M[b][d]
                s3 = M[a][M[b][d]]
                A = M[s1][s1] ^ s2; B = M[s1][s2] ^ s3; C = M[s2][s2] ^ M[s1][s3]
                # par3+INF direct
                dlI = delta_cross_par3INF(f, a, b, d)
                cr = (M[dlI[1]][s2] ^ M[dlI[2]][0], M[dlI[2]][1] ^ M[dlI[0]][s2], M[dlI[0]][0] ^ M[dlI[1]][1])
                # proportional to (1,0,s2):
                l1, l2 = dlI, (1, 0, s2)
                cross = (M[l1[1]][l2[2]] ^ M[l1[2]][l2[1]], M[l1[2]][l2[0]] ^ M[l1[0]][l2[2]], M[l1[0]][l2[1]] ^ M[l1[1]][l2[0]])
                if any(cross): badI += 1
                if len(set((a, b, d))) == 3:
                    # Lemma V zero-locus: delta.P(u)==0 iff prod(u^x)==0; INF never on delta
                    for u in (a, b, d):
                        dotU = M[dlI[0]][M[u][u]] ^ M[dlI[1]][u] ^ dlI[2]
                        pr = 1
                        for x in (a, b, d):
                            if x != u: pr = M[pr][u ^ x]
                        if (dotU == 0) != (pr == 0): badI += 1
                    if dlI[0] == 0: badI += 1
                # par3+N direct
                dlN = delta_cross_par3N(f, a, b, d)
                l1, l2 = dlN, (A, B, C)
                cross = (M[l1[1]][l2[2]] ^ M[l1[2]][l2[1]], M[l1[2]][l2[0]] ^ M[l1[0]][l2[2]], M[l1[0]][l2[1]] ^ M[l1[1]][l2[0]])
                if any(cross): badN += 1
                if len(set((a, b, d))) == 3:
                    # Lemma V: delta.P(u)==0 iff prod(u^x)==0 ; delta.N==0 iff prod(pairwise)==0
                    for u in (a, b, d):
                        dotU = M[dlN[0]][M[u][u]] ^ M[dlN[1]][u] ^ dlN[2]
                        pr = 1
                        for x in (a, b, d):
                            if x != u: pr = M[pr][u ^ x]
                        if (dotU == 0) != (pr == 0): badN += 1
                    dotN = dlN[1]
                    prn = 1
                    for x, y in ((a, b), (a, d), (b, d)): prn = M[prn][x ^ y]
                    if (dotN == 0) != (prn == 0): badN += 1
                checked += 1
    check("V1b par3 GF(2^%d)^3: collinearity+closed forms+LemmaV zero-locus" % hh,
          badI == 0 and badN == 0, "checked=%d badI=%d badN=%d" % (checked, badI, badN))

# ---------- V2/V3: distinct-config equivalence + Lemma V, h=2..5 ----------
for hh in (2, 3, 4, 5):
    f = FLD[hh]; q = f.n; M = f.mul
    INF = (1, 0, 0); N = (0, 1, 0)
    okI = okN = ok4 = True
    for a, b, d in combinations(range(q), 3):
        dlI, collI = delta_direct(f, [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), INF])
        dlN, collN = delta_direct(f, [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), N])
        if not (collI and collN): okI = False; break
        # Lemma V: no vertex on delta
        for pt in [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), INF]:
            if M[dlI[0]][pt[0]] ^ M[dlI[1]][pt[1]] ^ M[dlI[2]][pt[2]] == 0: okI = False
        for pt in [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), N]:
            if M[dlN[0]][pt[0]] ^ M[dlN[1]][pt[1]] ^ M[dlN[2]][pt[2]] == 0: okN = False
    for a, b, d, e in combinations(range(q), 4):
        dl4, coll4 = delta_direct(f, [(M[t][t], t, 1) for t in (a, b, d, e)])
        if not coll4: ok4 = False; break
        for pt in [(M[t][t], t, 1) for t in (a, b, d, e)]:
            if M[dl4[0]][pt[0]] ^ M[dl4[1]][pt[1]] ^ M[dl4[2]][pt[2]] == 0: ok4 = False
    check("V2 h=%d direct-delta LemmaV (all categories, distinct configs)" % hh,
          okI and okN and ok4)

# ---------- V4: per-line counts vs closed forms, h=2..5 ----------
def norm_line(f, l):
    for v in l:
        if v:
            iv = f.inv[v]
            return (f.mul[l[0]][iv], f.mul[l[1]][iv], f.mul[l[2]][iv])
    return (0, 0, 0)
def line_class(f, l):
    l, m, n = norm_line(f, l)
    if l == 0 and m == 0: return ("Z0", 0)
    if m == 0: return ("TAN", n)
    if l == 0: return ("INF", n)
    disc = f.tr(f.mul[n][f.inv[f.mul[m][m]]])
    return ("CHORD" if disc == 0 else "EXT", (m, n))

for hh in (2, 3, 4, 5):
    f = FLD[hh]; q = f.n; M = f.mul
    INF = (1, 0, 0); N = (0, 1, 0)
    cntN = {}; cntI = {}; cnt4 = {}
    for a, b, d in combinations(range(q), 3):
        dlN, _ = delta_direct(f, [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), N])
        k = line_class(f, dlN); cntN[k] = cntN.get(k, 0) + 1
        dlI, _ = delta_direct(f, [(M[a][a], a, 1), (M[b][b], b, 1), (M[d][d], d, 1), INF])
        k = line_class(f, dlI); cntI[k] = cntI.get(k, 0) + 1
    for a, b, d, e in combinations(range(q), 4):
        dl4, _ = delta_direct(f, [(M[t][t], t, 1) for t in (a, b, d, e)])
        k = line_class(f, dl4); cnt4[k] = cnt4.get(k, 0) + 1
    h = hh
    ok = True; det = []
    if h % 2 == 1:
        ok &= set(k[0] for k in cntN) <= {"EXT"} and all(v == (q - 2) // 3 for v in cntN.values())
        det.append("par3N->EXT %s" % sorted(set(cntN.values())))
    else:
        ok &= set(k[0] for k in cntN) <= {"CHORD", "INF"}
        if q >= 8: ok &= all(v == (q - 4) // 3 for k, v in cntN.items() if k[0] == "CHORD")
        if q >= 4: ok &= all(v == (q - 1) // 3 for k, v in cntN.items() if k[0] == "INF")
        det.append("par3N %s" % sorted(set(cntN.values())))
    ex = (q - 1) * (q - 2) // 6
    ok &= all(k[0] == "TAN" and v == ex for k, v in cntI.items())
    det.append("par3INF %s" % sorted(set(cntI.values())))
    ok &= all(k[0] == "TAN" and v == (q - 1) * (q - 2) * (q - 4) // 24 for k, v in cnt4.items() if k[0] == "TAN")
    z0 = sum(v for k, v in cnt4.items() if k[0] == "Z0")
    ok &= z0 == q * (q - 1) * (q - 2) // 24
    det.append("par4 %s Z0=%d" % (sorted(set(v for k, v in cnt4.items() if k[0] == "TAN")), z0))
    # tangent family total
    tot = {}
    for k, v in cntI.items(): tot[k] = tot.get(k, 0) + v
    for k, v in cnt4.items(): tot[k] = tot.get(k, 0) + v
    ok &= len(tot) == q + 1 and all(v == q * (q - 1) * (q - 2) // 24 for v in tot.values())
    check("V4 h=%d per-line counts (independent direct-delta path)" % h, ok, "; ".join(det))

# ---------- V5: dichotomy ----------
for hh in (2, 3, 4, 5):
    f = FLD[hh]; q = f.n; M = f.mul
    A0 = 0; trbad = 0
    for a in range(q):
        for b in range(q):
            if b == a: continue
            for d in range(q):
                if d in (a, b): continue
                s1 = a ^ b ^ d
                s2 = M[a][b] ^ M[a][d] ^ M[b][d]
                s3 = M[a][M[b][d]]
                A = M[s1][s1] ^ s2
                if A == 0: A0 += 1; continue
                B = M[s1][s2] ^ s3
                C = M[s2][s2] ^ M[s1][s3]
                t = f.tr(M[C][M[A][f.inv[M[B][B]]]])
                if t != (hh % 2): trbad += 1
    expA0 = 2 * q * (q - 1) if hh % 2 == 0 else 0
    check("V5 h=%d A=0==2q(q-1)[h even]/0[h odd]; Tr==h mod 2" % hh, A0 == expA0 and trbad == 0,
          "A0=%d exp=%d trbad=%d" % (A0, expA0, trbad))

os.makedirs("out", exist_ok=True)
allok = all(r["ok"] for r in results)
summary = {"all_ok": allok, "n_checks": len(results),
           "n_ok": sum(1 for r in results if r["ok"]), "checks": results}
with open("out/verify_delta_forms.json", "w") as fh:
    json.dump(summary, fh, indent=1, sort_keys=True)
print("TOTAL: %d/%d ALL_OK" % (summary["n_ok"], len(results)))
sys.exit(0 if allok else 1)
