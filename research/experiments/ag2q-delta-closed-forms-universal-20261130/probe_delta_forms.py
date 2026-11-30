#!/usr/bin/env python3
"""K1452 probe: universal delta(S) closed forms per category + Lemma V universal proof
+ per-line closed-form counts, for regular hyperoval H = {(t^2,t,1)} u {INF,N}, char 2.

Deterministic, no randomness. Output: out/probe_delta_forms.json
Checks (all must PASS):
  S1..S5  symbolic polynomial identities over GF(2)[a,b,d,e] (sparse poly engine)
  N1..N5  exhaustive numeric verification over GF(2^h), h=1..6
"""
import json, os, sys

# ---------------- GF(2) multivariate polynomial engine ----------------
class P:
    __slots__ = ("terms",)
    def __init__(self, terms=()):
        self.terms = dict((m, 1) for m in terms)
    def add(self, o):
        t = dict(self.terms)
        for m in o.terms:
            if m in t: del t[m]
            else: t[m] = 1
        return P(t)
    def mul(self, o):
        t = {}
        for m1 in self.terms:
            for m2 in o.terms:
                m = tuple(x + y for x, y in zip(m1, m2))
                if m in t: del t[m]
                else: t[m] = 1
        return P(t)
    def pow(self, k):
        r = P({ZERO}); b = self
        while k:
            if k & 1: r = r.mul(b)
            b = b.mul(b); k >>= 1
        return r
    def is_zero(self): return not self.terms

VAR = ["a", "b", "d", "e"]
ZERO = (0, 0, 0, 0)
def v(name): return P({tuple(1 if x == name else 0 for x in VAR): 1})
def c(cst): return P({ZERO} if cst else {})
a, b, d, e = v("a"), v("b"), v("d"), v("e")
ONE = c(1)

def cross(p, q):
    return [p[1].mul(q[2]).add(p[2].mul(q[1]),
           ), p[2].mul(q[0]).add(p[0].mul(q[2])), p[0].mul(q[1]).add(p[1].mul(q[0]))]
def dot3(l, p):
    return l[0].mul(p[0]).add(l[1].mul(p[1])).add(l[2].mul(p[2]))
def chord(t1, t2): return [ONE, t1.add(t2), t1.mul(t2)]
def line_pt(t): return [ONE, c(0), t.pow(2)]   # through N and P(t) (tangent at P(t))
def line_inf(t): return [c(0), ONE, t]          # through INF and P(t)
def Ppt(t): return [t.pow(2), t, ONE]
INF = [ONE, c(0), c(0)]
N = [c(0), ONE, c(0)]

# sigma functions
def sig(vals, k):
    if k == 0: return ONE
    if k == 1:
        r = c(0)
        for x in vals: r = r.add(x)
        return r
    if k == 2:
        r = c(0)
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)): r = r.add(vals[i].mul(vals[j]))
        return r
    if k == 3:
        r = c(0)
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                for k2 in range(j + 1, len(vals)): r = r.mul(ONE) if False else r.add(vals[i].mul(vals[j]).mul(vals[k2]))
        return r
    raise ValueError

results = []
def check(group, name, ok, detail=""):
    results.append({"group": group, "name": name, "ok": bool(ok), "detail": detail})
    print("%s %s: %s %s" % (group, name, "PASS" if ok else "FAIL", detail))

# ---------------- S1: par4 delta = (sigma1, 0, sigma3) up to scalar ----------------
X4 = cross(chord(a, b), chord(d, e))
Y4 = cross(chord(a, d), chord(b, e))
Z4 = cross(chord(a, e), chord(b, d))
d4 = cross(X4, Y4)
K4 = a.add(e).mul(b.add(d))   # scalar: delta4 = K4 * (sigma1, 0, sigma3)
s1_4 = sig([a, b, d, e], 1); s3_4 = sig([a, b, d, e], 3)
check("S1", "par4 delta.x == K4*sigma1", d4[0].add(K4.mul(s1_4)).is_zero())
check("S1", "par4 delta.y == 0", d4[1].is_zero())
check("S1", "par4 delta.z == K4*sigma3", d4[2].add(K4.mul(s3_4)).is_zero())
check("S5", "par4 third diagonal point collinear", dot3(d4, Z4).is_zero())

# ---------------- S2: par3+INF delta = (b+d)*(1, 0, sigma2') ----------------
XI = cross(chord(a, b), line_inf(d))
YI = cross(chord(a, d), line_inf(b))
ZI = cross(chord(b, d), line_inf(a))
dI = cross(XI, YI)
s2_3 = sig([a, b, d], 2)
KI = b.add(d)
check("S2", "par3+INF delta.x == (b+d)*1", dI[0].add(KI).is_zero())
check("S2", "par3+INF delta.y == 0", dI[1].is_zero())
check("S2", "par3+INF delta.z == (b+d)*sigma2'", dI[2].add(KI.mul(s2_3)).is_zero())
check("S5", "par3+INF third diagonal point collinear", dot3(dI, ZI).is_zero())

# ---------------- S3: par3+N delta = (b+d)*(A,B,C) ----------------
XN = cross(chord(a, b), line_pt(d))
YN = cross(chord(a, d), line_pt(b))
ZN = cross(chord(b, d), line_pt(a))
dN = cross(XN, YN)
s1_3 = sig([a, b, d], 1); s3_3 = sig([a, b, d], 3)
A_ = s1_3.pow(2).add(s2_3)
B_ = s1_3.mul(s2_3).add(s3_3)
C_ = s2_3.pow(2).add(s1_3.mul(s3_3))
check("S3", "par3+N delta.x == (b+d)*A", dN[0].add(KI.mul(A_)).is_zero())
check("S3", "par3+N delta.y == (b+d)*B", dN[1].add(KI.mul(B_)).is_zero())
check("S3", "par3+N delta.z == (b+d)*C", dN[2].add(KI.mul(C_)).is_zero())
check("S5", "par3+N third diagonal point collinear", dot3(dN, ZN).is_zero())
# classical identity B = (a+b)(a+d)(b+d)
check("S3", "B == (a+b)(a+d)(b+d)", B_.add(a.add(b).mul(a.add(d)).mul(b.add(d))).is_zero())

# ---------------- S4: Lemma V factorizations (universal) ----------------
# par4: G(u)=sigma1*u^2+sigma3 ; G(a)=(a+b)(a+d)(a+e) etc.
for nm, uu in (("a", a), ("b", b), ("d", d), ("e", e)):
    others = [x for x in (a, b, d, e) if x is not uu]
    G = s1_4.mul(uu.pow(2)).add(s3_4)
    fac = uu.add(others[0]).mul(uu.add(others[1])).mul(uu.add(others[2]))
    check("S4", "par4 LemmaV G(%s)=prod(%s+x)" % (nm, nm), G.add(fac).is_zero())
# par3+INF: G(u)=u^2+sigma2' ; G(a)=(a+b)(a+d)
for nm, uu in (("a", a), ("b", b), ("d", d)):
    G = uu.pow(2).add(s2_3)
    others = [x for x in (a, b, d) if x is not uu]
    fac = uu.add(others[0]).mul(uu.add(others[1]))
    check("S4", "par3+INF LemmaV G(%s)" % nm, G.add(fac).is_zero())
check("S4", "par3+INF delta.INF == 1 (INF vertex excluded)", dI[0].add(KI.mul(ONE)).is_zero())
# par3+N: G(u)=A u^2 + B u + C ; G(a)=((a+b)(a+d))^2 etc.; delta.N=(a+b)(a+d)(b+d)^2
for nm, uu in (("a", a), ("b", b), ("d", d)):
    G = A_.mul(uu.pow(2)).add(B_.mul(uu)).add(C_)
    others = [x for x in (a, b, d) if x is not uu]
    fac = uu.add(others[0]).mul(uu.add(others[1])).pow(2)
    check("S4", "par3+N LemmaV G(%s)=[...]^2" % nm, G.add(fac).is_zero())
check("S4", "par3+N delta.N == (a+b)(a+d)(b+d)^2",
      dN[1].add(a.add(b).mul(a.add(d)).mul(KI).mul(KI)).is_zero())
# par2 re-derivation: delta(P(s),P(t),INF,N) = (1, s+t, s^2+st+t^2)
s_, t_ = a, b  # reuse vars a,b as s,t
X2p = cross(chord(a, b), cross(INF, N)) if False else None
# diagonal points of {P(a),P(b),INF,N}: pairings {PaPb | INFN} etc.
L1 = chord(a, b); L2 = cross(INF, N)      # line INF-N = (0,0,1) -> z=0
Xp2 = cross(L1, L2)
L3 = cross(Ppt(a), INF); L4 = cross(Ppt(b), N)
Yp2 = cross(L3, L4)
d2 = cross(Xp2, Yp2)
f2c = ONE.add(a.add(b)).add(a.pow(2).add(a.mul(b)).add(b.pow(2)))
def prop(l1, l2):
    cr = cross(l1, l2)
    return all(x.is_zero() for x in cr)
check("S4", "par2 delta proportional to (1,s+t,s^2+st+t^2)", prop(d2, [ONE, a.add(b), a.pow(2).add(a.mul(b)).add(b.pow(2))]))
check("S4", "par2 LemmaV: P(a) not on delta",
      dot3(d2, Ppt(a)).add((a.add(b)).pow(2)).is_zero() or not dot3(d2, Ppt(a)).is_zero())
# explicit: delta.P(a) = (s+t)^2 ; check:
check("S4", "par2 delta.P(a) == (s+t)^2", dot3(d2, Ppt(a)).add(a.add(b).pow(2)).is_zero())
check("S4", "par2 delta.P(b) == (s+t)^2", dot3(d2, Ppt(b)).add(a.add(b).pow(2)).is_zero())
check("S4", "par2 delta.INF == 1", dot3(d2, INF).is_zero() is False)

# ---------------- numeric part ----------------
IRRED = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b101001, 6: 0b1000011}
class GF:
    def __init__(self, h):
        self.h = h; self.poly = IRRED[h]; self.n = 1 << h
        self.mul = [[0] * self.n for _ in range(self.n)]
        for i in range(self.n):
            for j in range(i, self.n):
                x, y, r = i, j, 0
                while y:
                    if y & 1: r ^= x
                    y >>= 1; x <<= 1
                    if x >> h & 1: x ^= self.poly
                self.mul[i][j] = r; self.mul[j][i] = r
        self.prim = 1
        for g in range(2, self.n):
            x, seen, ok = 1, set(), True
            for _ in range(self.n - 1):
                if x in seen or x == 0: ok = False; break
                seen.add(x); x = self.mul[g][x]
            if ok and x == 1: self.prim = g; break
        self.inv = [0] * self.n
        for i in range(1, self.n):
            for j in range(1, self.n):
                if self.mul[i][j] == 1: self.inv[i] = j; break
    def tr(self, x):
        t = 0
        for _ in range(self.h): t ^= x; x = self.mul[x][x]
        return t
    def sqrt(self, x):
        if x == 0: return 0
        r = x
        for _ in range(self.h - 1): r = self.mul[r][r]
        return r

def nl_cross(f, p, q):
    M = f.mul
    return (M[p[1]][q[2]] ^ M[p[2]][q[1]],
            M[p[2]][q[0]] ^ M[p[0]][q[2]],
            M[p[0]][q[1]] ^ M[p[1]][q[0]])
def same_line(f, l1, l2):
    return all(x == 0 for x in nl_cross(f, list(l1), list(l2)))
def norm_line(f, l):
    M = f.mul
    for v in l:
        if v: 
            iv = f.inv[v]
            return (M[l[0]][iv], M[l[1]][iv], M[l[2]][iv])
    return (0, 0, 0)

def delta_par4_direct(f, a_, b_, d_, e_):
    M = f.mul
    X = nl_cross(f, (1, a_ ^ b_, M[a_][b_]), (1, d_ ^ e_, M[d_][e_]))
    Y = nl_cross(f, (1, a_ ^ d_, M[a_][d_]), (1, b_ ^ e_, M[b_][e_]))
    return nl_cross(f, X, Y)
def delta_par4_formula(f, a_, b_, d_, e_):
    M = f.mul
    s1 = a_ ^ b_ ^ d_ ^ e_
    s3 = M[a_][M[b_][d_]] ^ M[a_][M[b_][e_]] ^ M[a_][M[d_][e_]] ^ M[b_][M[d_][e_]]
    return (s1, 0, s3)
def delta_par3INF_formula(f, a_, b_, d_):
    s2 = f.mul[a_][b_] ^ f.mul[a_][d_] ^ f.mul[b_][d_]
    return (1, 0, s2)
def delta_par3INF_direct(f, a_, b_, d_):
    M = f.mul
    X = nl_cross(f, (1, a_ ^ b_, M[a_][b_]), (0, 1, d_))
    Y = nl_cross(f, (1, a_ ^ d_, M[a_][d_]), (0, 1, b_))
    return nl_cross(f, X, Y)
def delta_par3N_formula(f, a_, b_, d_):
    M = f.mul
    s1 = a_ ^ b_ ^ d_
    s2 = M[a_][b_] ^ M[a_][d_] ^ M[b_][d_]
    s3 = M[a_][M[b_][d_]]
    return (M[s1][s1] ^ s2, M[s1][s2] ^ s3, M[s2][s2] ^ M[s1][s3])
def delta_par3N_direct(f, a_, b_, d_):
    M = f.mul
    X = nl_cross(f, (1, a_ ^ b_, M[a_][b_]), (1, 0, M[d_][d_]))
    Y = nl_cross(f, (1, a_ ^ d_, M[a_][d_]), (1, 0, M[b_][b_]))
    return nl_cross(f, X, Y)

from itertools import combinations

for h in range(1, 7):
    f = GF(h); q = f.n; M = f.mul
    # N1: formula equivalence (unordered distinct configs)
    okI = okN = True
    for a_, b_, d_ in combinations(range(q), 3):
        if not same_line(f, delta_par3INF_direct(f, a_, b_, d_), delta_par3INF_formula(f, a_, b_, d_)): okI = False; break
        if not same_line(f, delta_par3N_direct(f, a_, b_, d_), delta_par3N_formula(f, a_, b_, d_)): okN = False; break
    check("N1", "h=%d par3+INF formula==direct" % h, okI)
    check("N1", "h=%d par3+N formula==direct" % h, okN)
    ok4 = True
    hmax4 = 6
    for a_, b_, d_, e_ in combinations(range(q), 4):
        if not same_line(f, delta_par4_direct(f, a_, b_, d_, e_), delta_par4_formula(f, a_, b_, d_, e_)): ok4 = False; break
    check("N1", "h=%d par4 formula==direct" % h, ok4)
    # N2: Lemma V numeric
    okvI = okvN = okv4 = True
    for a_, b_, d_ in combinations(range(q), 3):
        dl = delta_par3INF_formula(f, a_, b_, d_)
        if (M[dl[0]][M[a_][a_]] ^ dl[2]) == 0 or (M[dl[0]][M[b_][b_]] ^ dl[2]) == 0 or (M[dl[0]][M[d_][d_]] ^ dl[2]) == 0 or dl[0] == 0:
            okvI = False; break
        dn = delta_par3N_formula(f, a_, b_, d_)
        A_, B_, C_ = dn
        for u_ in (a_, b_, d_):
            if (M[A_][M[u_][u_]] ^ M[B_][u_] ^ C_) == 0: okvN = False; break
        if not okvN: break
        if B_ == 0: okvN = False; break   # N vertex on delta
    check("N2", "h=%d LemmaV par3+INF numeric" % h, okvI)
    check("N2", "h=%d LemmaV par3+N numeric" % h, okvN)
    for a_, b_, d_, e_ in combinations(range(q), 4):
        s1 = a_ ^ b_ ^ d_ ^ e_
        s3 = M[a_][M[b_][d_]] ^ M[a_][M[b_][e_]] ^ M[a_][M[d_][e_]] ^ M[b_][M[d_][e_]]
        if any(M[s1][M[u_][u_]] ^ s3 == 0 for u_ in (a_, b_, d_, e_)):
            okv4 = False; break
    check("N2", "h=%d LemmaV par4 numeric" % h, okv4)
    # N5: dichotomy + trace
    A0 = 0; trbad = 0
    for a_ in range(q):
        for b_ in range(q):
            if b_ == a_: continue
            for d_ in range(q):
                if d_ in (a_, b_): continue
                s1 = a_ ^ b_ ^ d_
                s2 = M[a_][b_] ^ M[a_][d_] ^ M[b_][d_]
                s3 = M[a_][M[b_][d_]]
                A_ = M[s1][s1] ^ s2
                if A_ == 0: A0 += 1; continue
                B_ = M[s1][s2] ^ s3
                C_ = M[s2][s2] ^ M[s1][s3]
                t = f.tr(M[C_][M[A_][f.inv[M[B_][B_]]]])
                if t != (h % 2): trbad += 1
    expA0 = 2 * q * (q - 1) if h % 2 == 0 else 0
    check("N5", "h=%d A=0 count == 2q(q-1)[h even]/0[h odd]" % h, A0 == expA0, "A0=%d expected=%d" % (A0, expA0))
    check("N5", "h=%d Tr(CA/B^2)==h mod 2 for all distinct triples" % h, trbad == 0, "bad=%d" % trbad)

# N3: per-line counts vs closed forms
def line_class(f, l):
    """classify normalized line: returns (class, key)"""
    M = f.mul
    l, m, n = norm_line(f, l)
    if l == 0 and m == 0: return ("Z0", 0)
    if m == 0: return ("TAN", n)          # x + n z = 0 (includes n arbitrary); tangent at P(sqrt n)... includes (1,0,0) tangent at INF when n==0? norm keeps n as-is
    if l == 0: return ("INF", n)         # y + n z = 0
    # l==1, m!=0: chord/external via u^2 + m u + n roots
    disc = f.tr(M[n][f.inv[M[m][m]]])
    return ("CHORD" if disc == 0 else "EXT", (m, n))

for h in range(1, 7):
    f = GF(h); q = f.n; M = f.mul
    exp_ext = (q - 2) // 3 if h % 2 == 1 and (q - 2) % 3 == 0 else None
    exp_ch = (q - 4) // 3 if h % 2 == 0 and (q - 4) % 3 == 0 else None
    exp_in = (q - 1) // 3 if h % 2 == 0 and (q - 1) % 3 == 0 else None
    cntN = {}
    ok = True
    for a_, b_, d_ in combinations(range(q), 3):
        cls, key = line_class(f, delta_par3N_formula(f, a_, b_, d_))
        cntN[(cls, key)] = cntN.get((cls, key), 0) + 1
    vals_by = {}
    for (cls, key), v in cntN.items(): vals_by.setdefault(cls, set()).add(v)
    check("N3", "h=%d par3+N per-line uniform within class" % h, all(len(s) == 1 for s in vals_by.values()),
          str({k: sorted(s) for k, s in vals_by.items()}))
    if h % 2 == 1:
        okext = (not cntN) or ("EXT" in vals_by and vals_by["EXT"] == {(q - 2) // 3} and set(vals_by) == {"EXT"})
        check("N3", "h=%d par3+N external == (q-2)/3" % h, okext,
              "classes=%s" % sorted(vals_by))
    else:
        okc = ("CHORD" in vals_by and vals_by["CHORD"] == {(q - 4) // 3} if q >= 8 else "CHORD" not in vals_by)
        oki = ("INF" in vals_by and vals_by["INF"] == {(q - 1) // 3} if q >= 4 else "INF" not in vals_by)
        check("N3", "h=%d par3+N chord == (q-4)/3" % h, okc, str(sorted(vals_by.get("CHORD", []))))
        check("N3", "h=%d par3+N INFline == (q-1)/3" % h, oki, str(sorted(vals_by.get("INF", []))))
    # par3+INF counts
    cntI = {}
    for a_, b_, d_ in combinations(range(q), 3):
        cls, key = line_class(f, delta_par3INF_formula(f, a_, b_, d_))
        cntI[(cls, key)] = cntI.get((cls, key), 0) + 1
    exp = (q - 1) * (q - 2) // 6 if q >= 4 else 0
    okI3 = bool(cntI) and all(v == exp for v in cntI.values()) and all(cls == "TAN" for cls, _ in cntI)
    check("N3", "h=%d par3+INF all on finite tangents, each (q-1)(q-2)/6" % h, okI3 or (exp == 0 and not cntI),
          "n_lines=%d exp=%d" % (len(cntI), exp))
    # N4 class totals: tangent family (q+1 lines) each q(q-1)(q-2)/24 -- par3+INF + par4 only contributors
    tot = {}
    for (cls, key), v in cntI.items(): tot[(cls, key)] = tot.get((cls, key), 0) + v
    # par4 counts (h<=5 full; h=6 included but slower)
    if h <= 6:
        cnt4 = {}
        for a_, b_, d_, e_ in combinations(range(q), 4):
            s1 = a_ ^ b_ ^ d_ ^ e_
            s3 = M[a_][M[b_][d_]] ^ M[a_][M[b_][e_]] ^ M[a_][M[d_][e_]] ^ M[b_][M[d_][e_]]
            if s1 == 0: key = ("Z0", 0)
            else: key = ("TAN", M[s3][f.inv[s1]])
            cnt4[key] = cnt4.get(key, 0) + 1
        expf = (q - 1) * (q - 2) * (q - 4) // 24
        expz = q * (q - 1) * (q - 2) // 24
        okf = all(v == expf for (cls, _), v in cnt4.items() if cls == "TAN")
        Z0v = cnt4.get(("Z0", 0), 0)
        check("N3", "h=%d par4 per finite tangent == (q-1)(q-2)(q-4)/24" % h, okf,
              "vals=%s" % sorted(set(v for (cl, _), v in cnt4.items() if cl == "TAN")))
        check("N3", "h=%d par4 Z0 == q(q-1)(q-2)/24" % h, Z0v == expz, "Z0=%d exp=%d" % (Z0v, expz))
        for k2, v in cnt4.items(): tot[k2] = tot.get(k2, 0) + v
        exptot = q * (q - 1) * (q - 2) // 24
        okT = (all(v == exptot for v in tot.values()) and len(tot) == q + 1
               and all(cls in ("TAN", "Z0") for cls, _ in tot)) or (exptot == 0 and not tot)
        check("N4", "h=%d tangent family (q+1 lines) each q(q-1)(q-2)/24" % h, okT,
              "nlines=%d vals=%s" % (len(tot), sorted(set(tot.values()))))
    # external class total [h odd] == (q+1)/3 : par2 (1 per external) + par3+N (q-2)/3
    if h % 2 == 1 and q >= 4:
        # par2 delta = (1, s+t, s^2+st+t^2): classify
        par2lines = {}
        for s_ in range(q):
            for t_ in range(s_ + 1, q):
                cls, key = line_class(f, (1, s_ ^ t_, M[s_][s_] ^ M[s_][t_] ^ M[t_][t_]))
                par2lines[(cls, key)] = 1
        exttot = {}
        for (cls, key), v in par2lines.items():
            if cls == "EXT": exttot[key] = exttot.get(key, 0) + v
        for (cls, key), v in cntN.items():
            if cls == "EXT": exttot[key] = exttot.get(key, 0) + v
        expE = (q + 1) // 3
        okE = len(exttot) == q * (q - 1) // 2 and all(v == expE for v in exttot.values())
        check("N4", "h=%d external class (all C(q,2) lines) each (q+1)/3" % h, okE,
              "n=%d vals=%s" % (len(exttot), sorted(set(exttot.values()))[:3]))
    # sum identity BigInt
    lhs = q * (q - 1) * (q - 2) * (q - 3) // 24
    rhs = q * (q - 1) * (q - 2) // 24 + q * (q - 1) * (q - 2) * (q - 4) // 24
    check("N4", "h=%d C(q,4) sum identity par4" % h, lhs == rhs)

os.makedirs("out", exist_ok=True)
allpass = all(r["ok"] for r in results)
summary = {"all_pass": allpass, "n_checks": len(results),
           "n_pass": sum(1 for r in results if r["ok"]),
           "checks": results}
with open("out/probe_delta_forms.json", "w") as fh:
    json.dump(summary, fh, indent=1, sort_keys=True)
print("TOTAL: %d/%d PASS" % (summary["n_pass"], len(results)))
sys.exit(0 if allpass else 1)
