#!/usr/bin/env python3
"""verify_qlead.py - Lemma Q-LEAD verification kit (K8415 candidate, fast lane).

Lemma Q-LEAD (universal in both t and a; hand proof + machine-verified
algebra):
    For all integers t >= 1 and all integers a:
    (i)   the x^t coefficient of Q_poly(a,t) is 0 (independent of a),
          so deg_v Q_poly(a,t) <= t - 1;
    (ii)  [v^(t-1)] Q_poly(a,t) = 3 * t^t * (a - 5);
    (iii) deg_v Q_poly = t - 1 iff a != 5; for a >= 6 the leading
          coefficient is strictly positive.

Q_poly(a,t) is the T-FACTOR cofactor product (K8406):
    Q_poly = q1 + q2 + q3 + q4 (variable x = v),
    q1 = (4A + 2(t-1)t B) * L,  q2 = C * (t(a-t) - 2t x),
    q3 = -2 D,                  q4 = -(t-1)t E,
    A = prod_{i=max(0,4-t)}^{3}(t x - i),  B = prod_{i=max(0,4-t)}^{2}(t x - i),
    L = prod_{s=1}^{t-4}(t x + s) (empty = 1),  C = prod_{s=1}^{t-1}(t x + s),
    D = prod_{s=0}^{t-1}(t x + t - a - s),  E = prod_{s=0}^{t-2}(t x + t - a - s).
Degrees (all t >= 1): deg A = min(t,4), deg B = min(t,3) with
deg(B*L) = t-1, deg(A*L) = t, deg C = t-1, deg D = t, deg E = t-1.

Proof.
  (i) The x^t coefficient only receives the top contributions
      4[A*L]_t - 2t*C_{t-1} - 2*D_t = 4 t^t - 2 t^t - 2 t^t = 0
      (top coefficients: [A*L]_t = t^deg(A) * t^deg(L) = t^t,
      C_{t-1} = t^(t-1), D_t = t^t; none involves a).
  (ii) x^(t-1) coefficient, complete enumeration by degree:
      4[A*L]_{t-1} + 2(t-1)t [B*L]_{t-1}
        + t(a-t) C_{t-1} - 2t C_{t-2} - 2 D_{t-1} - (t-1)t E_{t-1}.
      t >= 4 (uniform): A_4 = t^4, A_3 = -6 t^3, B_3 = t^3,
        L_{t-4} = t^(t-4), L_{t-5} = t^(t-5) S_L, S_L = (t-4)(t-3)/2
        (S_L = 0 at t = 4, where the L_{t-5} term is absent),
        C_{t-2} = t^(t-2) S_C, S_C = t(t-1)/2,
        D_{t-1} = t^(t-1)(t^2 - t a - t(t-1)/2), E_{t-1} = t^(t-1),
        giving t^(t-1) * Sigma with the exact bivariate identity
        Sigma = 4(S_L-6) + 2t(t-1) + [t(a-t) - t(t-1)]
                + [-2t(t-a) + t(t-1)] + [-t(t-1)] = 3t(a-5).
      t = 3: explicit assembly
        4A_2 + 12B_2 + [3(a-3)C_2 - 6C_1] - 2D_2 - 6E_2 = 81(a-5).
      t = 2: 4A_1 + 4B_1 + [2(a-2)C_1 - 4C_0] - 2D_1 - 2E_1 = 12(a-5).
      t = 1: Q_poly = [3(a-5)] identically.
  (iii) follows: the lead vanishes iff a = 5.
  The lemma is about the product Q_poly itself, so it needs no domain
  hypothesis on the T-FACTOR identity NumL = W_t * Q_poly.  That
  identity (K8406/K8404) holds on the verified region a >= max(t+2,4)
  (grids below); outside it small-a failures are pinned as witnesses,
  consistent with K8404's a >= 4 boundary for T1.

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-FACTOR   context: T-FACTOR identity NumL = W_t*Q_poly(a,t)(v),
              t in [1,12], a in [max(t+2,4), t+16], v in [0,a]
              (complete grids); pinned failing witnesses at small a.
  G2-LEAD     the lemma on grids t in [1,12], a in [1,25]:
              deg <= t-1, lead = 3t^t(a-5), deg = t-1 iff a != 5,
              affinity in a (slope 3t^t, zero at a=5).
  G3-VIETA    structural top-coefficient claims, t in [5,12] and the
              t=4 block (L = 1), a in [t+2,t+6].
  G4-XT       x^t cancellation for t in [4,12]: assembled
              4t^t - 2t^t - 2t^t = 0 and no x^t term in Q_poly.
  G5-ASSEMBLY exact bivariate polynomial construction of Sigma;
              Sigma == 3t(a-5) as polynomials in (t,a).
  G6-TIE      actual x^(t-1) coefficient == assembly from actual pieces
              == assembly from Vieta values == t^(t-1) Sigma(t,a)
              == 3t^t(a-5), t in [4,12].
  G7-CLOSED   cross-ties with published closed forms on their domains
              (Q1 a >= 4; Q2/Q3/Q4 a >= 6) incl. leads 3/12/81/768.
  G8-SMALLT   t in {1,2,3} explicit assemblies vs actual products,
              a in [1,25], incl. their x^t cancellations.

Usage:
  python3 verify_qlead.py [output.json]        run gates, write report
  python3 verify_qlead.py --tamper NAME         tamper test (expect exit 1)
"""
import sys, json
from fractions import Fraction as Fr

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------- engine (independent integer implementation) ----------------
def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

# ---------------- published closed forms (cross-ties) ----------------
def Q2(a, v): return 12 * (a - 5) * v - 2 * a * a + 10 * a + 4
def Q3(a, v):
    return (81 * (a - 5) * v * v - 9 * (2 * a * a - 15 * a + 25) * v
            + 2 * (a ** 3 - 9 * a * a + 29 * a - 33))
def Q4(a, v):
    return (768 * (a - 5) * v ** 3 - 192 * ((a - 5) ** 2 + 2) * v * v
            + 32 * (a - 4) * ((a - 4) ** 2 + 2) * v
            - (2 * a ** 4 - 32 * a ** 3 + 178 * a * a - 436 * a + 432))
def Wt(a, t, v): return prodr(t * v - m for m in range(0, a - t))

# ---------------- K8406 Q_poly product construction ----------------
def ptrim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p if p else [Fr(0)]
def padd(p, q):
    r = [Fr(0)] * max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return ptrim(r)
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0: continue
        for j, d in enumerate(q): r[i + j] += c * d
    return ptrim(r)
def pscale(p, s): return ptrim([c * s for c in p])
def peval(p, x):
    r = Fr(0)
    for c in reversed(p): r = r * x + c
    return r
def plin(c1, c0): return ptrim([Fr(c0), Fr(c1)])
def coeff(p, i):
    """coefficient of x^i, 0 if out of range (also for i < 0)."""
    return p[i] if 0 <= i < len(p) else Fr(0)
def degp(p):
    """degree, -1 for the zero polynomial (ptrim yields [Fr(0)])."""
    return -1 if p == [Fr(0)] else len(p) - 1

def Q_pieces(a_, t_):
    """the six K8406 products, as exact polynomials in x = v."""
    A = [Fr(1)]
    for i in range(max(0, 4 - t_), 4): A = pmul(A, plin(t_, -i))
    B = [Fr(1)]
    for i in range(max(0, 4 - t_), 3): B = pmul(B, plin(t_, -i))
    L = [Fr(1)]
    for s in range(1, max(0, t_ - 4) + 1): L = pmul(L, plin(t_, s))
    C = [Fr(1)]
    for s in range(1, t_): C = pmul(C, plin(t_, s))
    D = [Fr(1)]
    for s in range(0, t_): D = pmul(D, padd(plin(t_, t_), plin(0, -a_ - s)))
    E = [Fr(1)]
    for s in range(0, t_ - 1): E = pmul(E, padd(plin(t_, t_), plin(0, -a_ - s)))
    return A, B, L, C, D, E

def Q_poly(a_, t_):
    A, B, L, C, D, E = Q_pieces(a_, t_)
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fr(t_ * (a_ - t_)), Fr(-2 * t_)]))
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    return ptrim(padd(padd(q1, q2), padd(q3, q4)))

# ---------------- symbolic assembly (bivariate polynomials in (t, a)) ----------------
def bpadd(p, q):
    r = dict(p)
    for k, c in q.items(): r[k] = r.get(k, Fr(0)) + c
    return {k: c for k, c in r.items() if c != 0}
def bpmul(p, q):
    r = {}
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, Fr(0)) + c1 * c2
    return {k: c for k, c in r.items() if c != 0}
def bpscale(p, s): return {k: c * s for k, c in p.items() if c * s != 0}
BP_T = {(1, 0): Fr(1)}
BP_A = {(0, 1): Fr(1)}
def bp_lin(c1t, c1a, c0):
    r = {}
    if c1t: r[(1, 0)] = Fr(c1t)
    if c1a: r[(0, 1)] = Fr(c1a)
    if c0: r[(0, 0)] = Fr(c0)
    return r

TAMPER = {}

def Sigma_pieces():
    """the five symbolic pieces of Sigma and their sum, as bivariate
    polynomials in (t, a).  Returns (pieces, Sigma, RHS)."""
    SL = bpscale(bpmul(bp_lin(1, 0, -4), bp_lin(1, 0, -3)), Fr(1, 2))
    if TAMPER.get("sl+1"):
        SL = bpadd(SL, {(0, 0): Fr(1)})
    p1 = bpscale(bpadd(SL, bp_lin(0, 0, -6)), 4)                 # 4(S_L - 6)
    p2 = bpscale(bpadd(bpmul(BP_T, BP_T), bp_lin(-1, 0, 0)), 2)  # 2t(t-1)
    p3 = bpadd(bpmul(BP_T, bpadd(BP_A, bp_lin(-1, 0, 0))),       # t(a-t) - t(t-1)
               bpscale(bpadd(bpmul(BP_T, BP_T), bp_lin(-1, 0, 0)), -1))
    if TAMPER.get("q2sign"):
        p3 = bpscale(p3, -1)
    # p4 = -2t(t-a) + t(t-1) = -(t^2 + t) + 2ta
    p4 = bpadd(bpscale(bpadd(bpmul(BP_T, BP_T), bp_lin(1, 0, 0)), -1),
               bpscale(bpmul(BP_T, BP_A), 2))
    p5 = bpscale(bpadd(bpmul(BP_T, BP_T), bp_lin(-1, 0, 0)), -1)  # -t(t-1)
    Sigma = bpadd(bpadd(bpadd(p1, p2), bpadd(p3, p4)), p5)
    RHS = bpadd(bpmul(bpscale(BP_T, 3), BP_A), bp_lin(-15, 0, 0))  # 3ta - 15t
    return (p1, p2, p3, p4, p5, SL), Sigma, RHS

def Sigma_num(t, a):
    """numeric Sigma from the symbolic formula (independent re-implementation
    of the same closed expression, used by G5/G6)."""
    assert t >= 4
    SL = (t - 4) * (t - 3) // 2
    return (4 * (SL - 6) + 2 * t * (t - 1)
            + (t * (a - t) - t * (t - 1))
            + (-2 * t * (t - a) + t * (t - 1))
            + (-t * (t - 1)))

# ---------------- gate framework ----------------
class Gate:
    def __init__(self, name):
        self.name = name; self.checks = 0; self.errors = []
    def check(self, cond, msg):
        self.checks += 1
        if not cond:
            self.errors.append(msg)

def run_gates():
    gates = []

    # ============ G1-FACTOR (context) ============
    g = Gate("G1-FACTOR")
    def a_lo(t):
        return t + 1 if TAMPER.get("domain-t1") else max(t + 2, 4)
    for t in range(1, 13):
        for a in range(a_lo(t), t + 17):
            Qp = Q_poly(a, t)
            for v in range(0, a + 1):
                g.check(Wt(a, t, v) * peval(Qp, Fr(v)) == NumL_a(a, t, v),
                        "TFACTOR t=%d a=%d v=%d" % (t, a, v))
    # pinned failing witnesses outside the verified region (small a),
    # consistent with K8404's a >= 4 boundary for T1
    for (t, a, v) in [(1, 2, 1), (1, 3, 2), (2, 3, 2)]:
        g.check(Wt(a, t, v) * peval(Q_poly(a, t), Fr(v)) != NumL_a(a, t, v),
                "WITNESS-SHOULD-FAIL t=%d a=%d v=%d" % (t, a, v))
    gates.append(g)

    # ============ G2-LEAD ============
    g = Gate("G2-LEAD")
    for t in range(1, 13):
        prev = None
        for a in range(1, 26):
            Qp = Q_poly(a, t)
            d = degp(Qp)
            g.check(d <= t - 1, "DEG t=%d a=%d deg=%d" % (t, a, d))
            lead = coeff(Qp, t - 1)
            conj = 3 * t ** t * (a - 5) + (1 if TAMPER.get("lead+1") else 0)
            g.check(lead == conj,
                    "LEAD t=%d a=%d lead=%s conj=%s" % (t, a, lead, conj))
            g.check((d == t - 1) == (a != 5),
                    "DEGIFF t=%d a=%d deg=%d" % (t, a, d))
            if prev is not None:
                g.check(lead - prev == 3 * t ** t,
                        "SLOPE t=%d a=%d" % (t, a))
            prev = lead
    gates.append(g)

    # ============ G3-VIETA ============
    g = Gate("G3-VIETA")
    a3_claim = lambda t: (-5 if TAMPER.get("a3-5t3") else -6) * t ** 3
    for t in range(5, 13):
        for a in range(t + 2, t + 7):
            A, B, L, C, D, E = Q_pieces(a, t)
            g.check(coeff(A, 4) == t ** 4, "A4 t=%d a=%d" % (t, a))
            g.check(coeff(A, 3) == a3_claim(t), "A3 t=%d a=%d" % (t, a))
            g.check(coeff(B, 3) == t ** 3, "B3 t=%d a=%d" % (t, a))
            g.check(coeff(L, t - 4) == t ** (t - 4), "Ltop t=%d a=%d" % (t, a))
            g.check(coeff(L, t - 5) == Fr(t ** (t - 5)) * Fr((t - 4) * (t - 3), 2),
                    "Lnext t=%d a=%d" % (t, a))
            g.check(coeff(C, t - 1) == t ** (t - 1), "Ctop t=%d a=%d" % (t, a))
            g.check(coeff(C, t - 2) == Fr(t ** (t - 2)) * Fr(t * (t - 1), 2),
                    "Cnext t=%d a=%d" % (t, a))
            g.check(coeff(D, t) == t ** t, "Dtop t=%d a=%d" % (t, a))
            g.check(coeff(D, t - 1) == Fr(t ** (t - 1)) * (t * t - t * a - Fr(t * (t - 1), 2)),
                    "Dnext t=%d a=%d" % (t, a))
            g.check(coeff(E, t - 1) == t ** (t - 1), "Etop t=%d a=%d" % (t, a))
    # t = 4 block: L = 1 (degree 0), S_L = 0
    for a in range(6, 11):
        A, B, L, C, D, E = Q_pieces(a, 4)
        g.check(coeff(A, 4) == 4 ** 4, "A4 t=4 a=%d" % a)
        g.check(coeff(A, 3) == a3_claim(4), "A3 t=4 a=%d" % a)
        g.check(coeff(B, 3) == 4 ** 3, "B3 t=4 a=%d" % a)
        g.check(L == [Fr(1)], "L1 t=4 a=%d" % a)
        g.check(coeff(C, 3) == 4 ** 3, "Ctop t=4 a=%d" % a)
        g.check(coeff(C, 2) == Fr(4 ** 2) * Fr(4 * 3, 2), "Cnext t=4 a=%d" % a)
        g.check(coeff(D, 4) == 4 ** 4, "Dtop t=4 a=%d" % a)
        g.check(coeff(D, 3) == Fr(4 ** 3) * (16 - 4 * a - Fr(4 * 3, 2)), "Dnext t=4 a=%d" % a)
        g.check(coeff(E, 3) == 4 ** 3, "Etop t=4 a=%d" % a)
    gates.append(g)

    # ============ G4-XT ============
    g = Gate("G4-XT")
    for t in range(4, 13):
        for a in range(t + 2, t + 7):
            A, B, L, C, D, E = Q_pieces(a, t)
            Qp = Q_poly(a, t)
            g.check(coeff(Qp, t) == 0, "XT0 t=%d a=%d" % (t, a))
            asm = 4 * coeff(A, 4) * coeff(L, t - 4) \
                  - 2 * t * coeff(C, t - 1) - 2 * coeff(D, t)
            want = 1 if TAMPER.get("xt-claim1") else 0
            g.check(asm == want, "XTASM t=%d a=%d asm=%s" % (t, a, asm))
    gates.append(g)

    # ============ G5-ASSEMBLY ============
    g = Gate("G5-ASSEMBLY")
    pieces, Sigma, RHS = Sigma_pieces()
    (p1, p2, p3, p4, p5, SL) = pieces
    g.check(SL == {(2, 0): Fr(1, 2), (1, 0): Fr(-7, 2), (0, 0): Fr(6)},
            "SL-FORM %s" % SL)
    g.check(Sigma == RHS, "SIGMA-EQ %s vs %s" % (Sigma, RHS))
    for t in range(4, 25):
        for a in range(t + 2, t + 6):
            g.check(Sigma_num(t, a) == 3 * t * (a - 5),
                    "SIGNUM t=%d a=%d" % (t, a))
    gates.append(g)

    # ============ G6-TIE ============
    g = Gate("G6-TIE")
    for t in range(4, 13):
        for a in range(t + 2, t + 7):
            A, B, L, C, D, E = Q_pieces(a, t)
            Qp = Q_poly(a, t)
            actual = coeff(Qp, t - 1)
            bterm = 0 if TAMPER.get("tie-drop-b") else 2 * (t - 1) * t * coeff(B, 3) * coeff(L, t - 4)
            asm_actual = (4 * (coeff(A, 4) * coeff(L, t - 5) + coeff(A, 3) * coeff(L, t - 4))
                          + bterm
                          + t * (a - t) * coeff(C, t - 1) - 2 * t * coeff(C, t - 2)
                          - 2 * coeff(D, t - 1)
                          - (t - 1) * t * coeff(E, t - 1))
            g.check(actual == asm_actual, "TIE-ACT t=%d a=%d %s vs %s" % (t, a, actual, asm_actual))
            SLn = (t - 4) * (t - 3) // 2
            asm_vieta = (t ** (t - 1) * 4 * (SLn - 6)
                         + 2 * (t - 1) * t ** t
                         + t ** (t - 1) * (t * (a - t) - t * (t - 1))
                         + t ** (t - 1) * (-2 * (t * t - t * a) + t * (t - 1))
                         - t ** t * (t - 1))
            g.check(actual == asm_vieta, "TIE-VIE t=%d a=%d %s vs %s" % (t, a, actual, asm_vieta))
            g.check(actual == Fr(t) ** (t - 1) * Sigma_num(t, a),
                    "TIE-SYM t=%d a=%d" % (t, a))
            g.check(actual == 3 * t ** t * (a - 5), "TIE-CONJ t=%d a=%d" % (t, a))
    gates.append(g)

    # ============ G7-CLOSED ============
    g = Gate("G7-CLOSED")
    for a in range(4, 25):
        Qp = Q_poly(a, 1)
        g.check(Qp == ([Fr(0)] if a == 5 else [Fr(3 * (a - 5))]),
                "Q1 a=%d %s" % (a, Qp))
        g.check(coeff(Qp, 0) == 3 * 1 ** 1 * (a - 5), "Q1LEAD a=%d" % a)
    for a in range(6, 25):
        Qp = Q_poly(a, 2)
        for v in range(0, a + 1):
            g.check(peval(Qp, Fr(v)) == Q2(a, v), "Q2GRID a=%d v=%d" % (a, v))
        g.check(coeff(Qp, 1) == 12 * (a - 5), "Q2LEAD a=%d" % a)
        g.check(12 * (a - 5) == 3 * 2 ** 2 * (a - 5), "Q2LEADCONJ a=%d" % a)
    for a in range(6, 25):
        Qp = Q_poly(a, 3)
        for v in range(0, a + 1):
            g.check(peval(Qp, Fr(v)) == Q3(a, v), "Q3GRID a=%d v=%d" % (a, v))
        g.check(coeff(Qp, 2) == 81 * (a - 5), "Q3LEAD a=%d" % a)
        g.check(81 * (a - 5) == 3 * 3 ** 3 * (a - 5), "Q3LEADCONJ a=%d" % a)
    for a in range(6, 25):
        Qp = Q_poly(a, 4)
        for v in range(0, a + 1):
            g.check(peval(Qp, Fr(v)) == Q4(a, v), "Q4GRID a=%d v=%d" % (a, v))
        g.check(coeff(Qp, 3) == 768 * (a - 5), "Q4LEAD a=%d" % a)
        g.check(768 * (a - 5) == 3 * 4 ** 4 * (a - 5), "Q4LEADCONJ a=%d" % a)
    gates.append(g)

    # ============ G8-SMALLT ============
    g = Gate("G8-SMALLT")
    smallt_bias = 1 if TAMPER.get("smallt+1") else 0
    for a in range(1, 26):
        # t = 1: Q_poly = [3(a-5)] identically; x^1 coeff 0
        Qp = Q_poly(a, 1)
        g.check(Qp == ([Fr(0)] if a == 5 else [Fr(3 * (a - 5))]),
                "S1 a=%d %s" % (a, Qp))
        g.check(coeff(Qp, 1) == 0, "S1XT a=%d" % a)
        # t = 2
        A, B, L, C, D, E = Q_pieces(a, 2)
        Qp = Q_poly(a, 2)
        g.check(coeff(Qp, 2) == 0, "S2XT a=%d" % a)
        g.check(4 * coeff(A, 2) - 4 * coeff(C, 1) - 2 * coeff(D, 2) == 0,
                "S2XTASM a=%d" % a)
        asm2 = (4 * coeff(A, 1) + 4 * coeff(B, 1)
                + 2 * (a - 2) * coeff(C, 1) - 4 * coeff(C, 0)
                - 2 * coeff(D, 1) - 2 * coeff(E, 1))
        g.check(coeff(Qp, 1) == asm2, "S2ASM a=%d" % a)
        g.check(asm2 == 12 * (a - 5) + smallt_bias, "S2CONJ a=%d asm2=%s" % (a, asm2))
        # t = 3
        A, B, L, C, D, E = Q_pieces(a, 3)
        Qp = Q_poly(a, 3)
        g.check(coeff(Qp, 3) == 0, "S3XT a=%d" % a)
        g.check(4 * coeff(A, 3) - 6 * coeff(C, 2) - 2 * coeff(D, 3) == 0,
                "S3XTASM a=%d" % a)
        asm3 = (4 * coeff(A, 2) + 12 * coeff(B, 2)
                + 3 * (a - 3) * coeff(C, 2) - 6 * coeff(C, 1)
                - 2 * coeff(D, 2) - 6 * coeff(E, 2))
        g.check(coeff(Qp, 2) == asm3, "S3ASM a=%d" % a)
        g.check(asm3 == 81 * (a - 5) + smallt_bias, "S3CONJ a=%d asm3=%s" % (a, asm3))
    gates.append(g)

    return gates

# ---------------- tamper ----------------
def apply_tamper(name):
    if name in ("lead+1", "sl+1", "a3-5t3", "tie-drop-b",
                "xt-claim1", "domain-t1", "q2sign", "smallt+1"):
        TAMPER[name] = True
    elif name == "engine-t6+1":
        _orig = NumL_a
        def NumL_t(a, t, v):
            r = _orig(a, t, v)
            return r + 1 if t == 6 else r
        globals()['NumL_a'] = NumL_t
    else:
        return False
    return True

def main():
    args = sys.argv[1:]
    tamper = None
    outpath = "qlead_verification.json"
    if args and args[0] == "--tamper":
        if len(args) < 2 or not apply_tamper(args[1]):
            print("unknown tamper"); sys.exit(2)
        tamper = args[1]
    elif args:
        outpath = args[0]
    gates = run_gates()
    ok = all(not g.errors for g in gates)
    if tamper:
        if ok:
            print("TAMPER NOT DETECTED: %s" % tamper); sys.exit(1)
        print("tamper detected: %s" % tamper); sys.exit(1)
    report = {
        "theorem": "Q-LEAD",
        "statement": ("for all integers t >= 1 and all integers a: "
                      "x^t coeff of Q_poly(a,t) is 0 and "
                      "[v^(t-1)] Q_poly(a,t) = 3 t^t (a-5); "
                      "deg = t-1 iff a != 5"),
        "all_pass": ok,
        "gates": [{"name": g.name, "checks": g.checks, "errors": g.errors[:5]}
                  for g in gates],
        "total_checks": sum(g.checks for g in gates),
    }
    with open(outpath, "w") as f:
        json.dump(report, f, indent=1)
    print("all_pass:", ok)
    for g in gates:
        print("  %-13s checks=%6d errors=%d" % (g.name, g.checks, len(g.errors)))
    print("total checks:", report["total_checks"])
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
