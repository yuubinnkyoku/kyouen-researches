#!/usr/bin/env python3
"""K8406 T-FACTOR / T-CLOSED-FORM verifier (stdlib only, deterministic, fail-closed).

Claims verified:
  T-FACTOR (universal, hand proof; machine-checked per (a,t)):
    For 1 <= t <= a-1:  NumL_a(a,t,v) = W_{a,t}(v) * Q_{a,t}(v),
    W_{a,t}(v) = prod_{m=0}^{a-1-t} (t v - m),  deg_v Q = t-1,
    Q_{a,t}(v) = (4 A_t + 2(t-1)t B_t) L_t + t(a-t-2v) C_t - 2 D_{a,t} - (t-1)t E_{a,t}
    A_t = prod_{i=max(0,4-t)}^{3}(tv-i),  B_t = prod_{i=max(0,4-t)}^{2}(tv-i),
    L_t = prod_{s=1}^{t-4}(tv+s) (empty=1),  C_t = prod_{s=1}^{t-1}(tv+s),
    D_{a,t} = prod_{s=0}^{t-1}(t(v+1)-a-s),  E_{a,t} = prod_{s=0}^{t-2}(t(v+1)-a-s).
  Corollary BOARD-ZEROS (universal): NumL_a(a,t,v) = 0 for integers 0 <= v <= floor((a-1-t)/t).
  Corollary DK-ZEROS (universal): diff(k,0,a,v) = sum_j (-1)^{k-j} C(k,j) NumL_a(a,j,v) = 0
    for 0 <= v <= floor((a-1-k)/k), k >= 1.
  Closed forms (universal polynomial identities):
    Q_{a,1} = 3(a-5);  Q_{a,2} = 12(a-5)v - 2a^2 + 10a + 4;
    Q_{a,3} = 81(a-5)v^2 - 9(2a^2-15a+25)v + 2(a^3-9a^2+29a-33).
  T2-ROOT: Q_{a,2} root v0 = (a^2-5a-2)/(6(a-5)); v0 < (a-1)/2 for a >= 6.
  T3-DISC: disc(Q_{a,3}) = -81*g(a), g(a) = 4a^4-52a^3+267a^2-674a+695 > 0 on [6,12]
    (a >= 13 by hand: 4a^3(a-13) >= 0 and 267a^2-674a+695 > 0 for all a), lead 81(a-5) > 0
    => Q_{a,3} positive definite for a >= 6.
  TT-POSITIVITY census (finite observation, NOT a theorem): NumL_a(a,t,v) > 0 for
    v > floor((a-1-t)/t) on t in [1,10], a in [6,40], v in [0,60].

All arithmetic exact (int / fractions.Fraction). Any exception => FAIL (fail-closed).
Tamper tests corrupt each gate's data and require the gate to fail.
"""
import json, sys
from fractions import Fraction
from math import comb

TAMPER = {}  # non-empty keys activate tampering inside gate helpers

# ---------- integer engine (identical to K8400 kit) ----------
def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    r = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    return r + 1 if TAMPER.get("numl") else r

def diff(k, t0_, a, v):
    r = sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v) for j in range(k + 1))
    return r + TAMPER.get("diff", 0)

def zhi_of(a_, t_):
    return (a_ - 1 - t_) // t_ + TAMPER.get("zhi", 0)

# ---------- exact univariate polynomials in v (list of Fractions, index = power) ----------
def ptrim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p if p else [Fraction(0)]

def padd(p, q):
    r = [Fraction(0)] * max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return ptrim(r)

def pmul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0: continue
        for j, d in enumerate(q): r[i + j] += c * d
    return ptrim(r)

def pscale(p, s): return ptrim([c * s for c in p])

def peval(p, x):
    r = Fraction(0)
    for c in reversed(p): r = r * x + c
    return r

def plinear(c1, c0): return ptrim([Fraction(c0), Fraction(c1)])

def _reduce(fn, xs):
    it = iter(xs); r = next(it)
    for x in it: r = fn(r, x)
    return r

def numl_poly(a_, t_):
    """NumL_a(a,t,v) as exact polynomial in v (independent of the integer engine)."""
    N = plinear(t_, t_)   # t(v+1)
    tv = plinear(t_, 0)   # t v
    def pr(j_lo, j_hi, base):
        r = [Fraction(1)]
        for j in range(j_lo, j_hi): r = pmul(r, padd(base, plinear(0, -j)))
        return r
    P4 = pr(4, a_, N); P4t = pr(0, 4, tv); P3t = pr(0, 3, tv)
    P1 = pr(1, a_, N); Pa = pr(0, a_, tv); Pa1 = pr(0, a_ - 1, tv)
    t1 = pscale(pmul(P4, P4t), 4)
    t2 = pscale(pmul(P4, P3t), 2 * (t_ - 1) * t_)
    t3 = pscale(pmul(tv, P1), -2)
    t4 = pscale(P1, -(t_ - a_) * t_)
    t5 = pscale(Pa, -2)
    t6 = pscale(Pa1, -(t_ - 1) * t_)
    return ptrim(_reduce(padd, [t1, t2, t3, t4, t5, t6]))

def W_poly(a_, t_):
    r = [Fraction(1)]
    for m in range(0, a_ - t_): r = pmul(r, plinear(t_, -m))
    return r

def Q_poly(a_, t_):
    """Q_{a,t} formula as exact polynomial in v."""
    A = [Fraction(1)]
    for i in range(max(0, 4 - t_), 4): A = pmul(A, plinear(t_, -i))
    B = [Fraction(1)]
    for i in range(max(0, 4 - t_), 3): B = pmul(B, plinear(t_, -i))
    L = [Fraction(1)]
    for s in range(1, max(0, t_ - 4) + 1): L = pmul(L, plinear(t_, s))
    C = [Fraction(1)]
    for s in range(1, t_): C = pmul(C, plinear(t_, s))
    D = [Fraction(1)]
    for s in range(0, t_): D = pmul(D, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    E = [Fraction(1)]
    for s in range(0, t_ - 1): E = pmul(E, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fraction(t_ * (a_ - t_)), Fraction(-2 * t_)]))  # t(a-t-2v)
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    p = ptrim(_reduce(padd, [q1, q2, q3, q4]))
    if TAMPER.get("qform") and t_ >= 5: p = padd(p, plinear(0, 1))
    return p

def pdivmod(num, den):
    num = num[:]
    q = [Fraction(0)] * max(0, len(num) - len(den) + 1)
    dn = den[-1]
    while len(num) >= len(den) and ptrim(num) != [Fraction(0)]:
        shift = len(num) - len(den)
        c = num[-1] / dn
        q[shift] = c
        for i, dc in enumerate(den): num[shift + i] -= c * dc
        num = ptrim(num)
    return ptrim(q), ptrim(num)

def Q_eval(t_, a_, v_):
    """Q formula at exact rational (a_, v_)."""
    a_, v_ = Fraction(a_), Fraction(v_)
    tv = t_ * v_
    A = prodr(tv - i for i in range(max(0, 4 - t_), 4))
    B = prodr(tv - i for i in range(max(0, 4 - t_), 3))
    L = prodr(tv + s for s in range(1, max(0, t_ - 4) + 1))
    C = prodr(tv + s for s in range(1, t_))
    D = prodr(t_ * (v_ + 1) - a_ - s for s in range(0, t_))
    E = prodr(t_ * (v_ + 1) - a_ - s for s in range(0, t_ - 1))
    return (4 * A + 2 * (t_ - 1) * t_ * B) * L + t_ * (a_ - t_ - 2 * v_) * C - 2 * D - (t_ - 1) * t_ * E

def closed_eval(t_, a_, v_):
    a_, v_ = Fraction(a_), Fraction(v_)
    if t_ == 1: r = 3 * (a_ - 5)
    elif t_ == 2: r = 12 * (a_ - 5) * v_ - 2 * a_ ** 2 + 10 * a_ + 4
    elif t_ == 3:
        r = (81 * (a_ - 5) * v_ ** 2 - 9 * (2 * a_ ** 2 - 15 * a_ + 25) * v_
             + 2 * (a_ ** 3 - 9 * a_ ** 2 + 29 * a_ - 33))
    else: raise ValueError(t_)
    return r + TAMPER.get("closed", 0)

def quartic(a_):
    return (4 * a_ ** 4 - 52 * a_ ** 3 + 267 * a_ ** 2 - 674 * a_ + 695
            + TAMPER.get("quartic", 0))

GATES = {}
def gate(name):
    def deco(fn):
        GATES[name] = fn; return fn
    return deco

@gate("G1-QDIV")
def g1():
    """Per-(a,t) complete proof: exact division NumL/W has zero remainder and
    quotient identical to the Q formula. t in [1,8], a in [max(6,t+1),40]."""
    total = fails = 0
    for t in range(1, 9):
        for a_ in range(max(6, t + 1), 41):
            q, r = pdivmod(numl_poly(a_, t), W_poly(a_, t))
            if r != [Fraction(0)] or q != Q_poly(a_, t): fails += 1
            total += 1
    assert fails == 0 and total == 274, (fails, total)
    return {"total": total, "fails": fails}

@gate("G2-ENGINE")
def g2():
    """Independent integer path: engine value equals W*Q(formula) at integer points.
    t in [1,6], a in [max(6,t+1),40], v in [0,50]."""
    fails = total = 0
    for t in range(1, 7):
        for a_ in range(max(6, t + 1), 41):
            Qp = Q_poly(a_, t)
            for v_ in range(0, 51):
                Wv = prodr(t * v_ - m for m in range(0, a_ - t))
                qv = peval(Qp, Fraction(v_))
                assert qv.denominator == 1
                total += 1
                if NumL_a(a_, t, v_) != Wv * int(qv): fails += 1
    assert fails == 0 and total == 10659, (fails, total)
    return {"total": total, "fails": fails}

@gate("G3-ZEROS")
def g3():
    """BOARD-ZEROS corollary + TT-POSITIVITY census on the integer engine.
    t in [1,10], a in [max(6,t+1),40], v in [0,60]."""
    zbad = pbad = pos = 0
    for t in range(1, 11):
        for a_ in range(max(6, t + 1), 41):
            zhi = zhi_of(a_, t)
            for v_ in range(0, 61):
                d = NumL_a(a_, t, v_)
                if v_ <= zhi:
                    if d != 0: zbad += 1
                else:
                    if d <= 0: pbad += 1
                    else: pos += 1
    assert zbad == 0 and pbad == 0 and pos == 18306, (zbad, pbad, pos)
    return {"bad_zeros": zbad, "bad_nonpos": pbad, "positives": pos}

@gate("G4-T123")
def g4():
    """Universal bivariate identities Q_formula(t) == closed form (t=1,2,3).
    Differences have deg_a <= 4, deg_v <= 4; the 11x11 integer grid is a complete
    identity proof. Plus T2-ROOT: exact rational root position, a in [6,40]."""
    bad = 0
    for t in (1, 2, 3):
        for a_ in range(0, 11):
            for v_ in range(0, 11):
                if Q_eval(t, a_, v_) != closed_eval(t, a_, v_): bad += 1
    assert bad == 0, bad
    bad2 = 0
    for a_ in range(6, 41):
        v0 = Fraction(a_ * a_ - 5 * a_ - 2, 6 * (a_ - 5))
        if closed_eval(2, a_, v0) != 0: bad2 += 1
        if not (v0 < Fraction(a_ - 1, 2)): bad2 += 1
    assert bad2 == 0, bad2
    return {"identity_bad": bad, "t2root_bad": bad2}

@gate("G5-T3DISC")
def g5():
    """disc(Q_{a,3}) = -81*g(a) identity (deg 4 in a, complete via 6 points);
    g > 0 on [6,12] with pinned values; lead coeff 81(a-5) > 0 for a >= 6."""
    bad = 0
    for a_ in range(0, 6):
        c2 = 81 * (a_ - 5)
        c1 = -9 * (2 * a_ ** 2 - 15 * a_ + 25)
        c0 = 2 * (a_ ** 3 - 9 * a_ ** 2 + 29 * a_ - 33)
        if c1 * c1 - 4 * c0 * c2 != -81 * quartic(a_): bad += 1
    assert bad == 0, bad
    vals = [quartic(a_) for a_ in range(6, 13)]
    assert vals == [215, 828, 2151, 4592, 8655, 14940, 24143], vals
    return {"quartic_vals_6_12": vals, "identity_bad": bad}

@gate("G6-DKZ")
def g6():
    """DK-ZEROS: diff(k,0,a,v) = 0 for 0 <= v <= floor((a-1-k)/k), k in [1,6],
    a in [max(6,k+1),30], integer engine path."""
    bad = total = 0
    for k in range(1, 7):
        for a_ in range(max(6, k + 1), 31):
            for v_ in range(0, zhi_of(a_, k) + 1):
                total += 1
                if diff(k, 0, a_, v_) != 0: bad += 1
    assert bad == 0 and total > 0, (bad, total)
    return {"total": total, "bad": bad}

TAMPERS = {
    "T1-QFORM":  {"qform": True},
    "T2-ENGINE": {"numl": True},
    "T3-ZEROS":  {"zhi": 1},
    "T4-CLOSED": {"closed": 1},
    "T5-DISC":   {"quartic": 1},
    "T6-DKZ":    {"diff": 1},
}
GATE_OF_TAMPER = {
    "T1-QFORM": g1, "T2-ENGINE": g2, "T3-ZEROS": g3,
    "T4-CLOSED": g4, "T5-DISC": g5, "T6-DKZ": g6,
}

def main():
    out = {"gates": {}, "tamper": {}, "ok": True}
    for name in ["G1-QDIV", "G2-ENGINE", "G3-ZEROS", "G4-T123", "G5-T3DISC", "G6-DKZ"]:
        try:
            res = GATES[name]()
            res["status"] = "PASS"
            out["gates"][name] = res
        except Exception as e:
            out["gates"][name] = {"status": "FAIL", "error": repr(e)}
            out["ok"] = False
    for tname, mods in TAMPERS.items():
        TAMPER.clear(); TAMPER.update(mods)
        try:
            GATE_OF_TAMPER[tname]()
            out["tamper"][tname] = "NOT-DETECTED"  # gate passed despite tamper
            out["ok"] = False
        except Exception:
            out["tamper"][tname] = "detected"
        finally:
            TAMPER.clear()
    out["claims"] = {
        "T-FACTOR": "universal hand proof; per-(a,t) machine proof t in [1,8] x a in [6,40] (G1)",
        "BOARD-ZEROS": "universal (hand, from T-FACTOR); machine-checked t in [1,10] x a in [6,40] (G3)",
        "DK-ZEROS": "universal (hand); machine-checked k in [1,6] x a in [6,30] (G6)",
        "T1/T2/T3-CLOSED": "universal polynomial identities, machine-complete 11x11 grid (G4)",
        "T2-THRESHOLD": "universal a>=6: zeros iff v<=floor((a-3)/2), positive beyond (hand + G4 root)",
        "T3-THRESHOLD": "universal a>=6: zeros iff v<=floor((a-4)/3), positive beyond (hand + G5 disc; a>=13 hand argument in K item)",
        "TT-POSITIVITY": "CONJECTURE (general t): census t in [1,10] x a in [6,40] x v in [0,60], 18306 positives, 0 violations (G3)",
    }
    print(json.dumps(out, indent=1, default=str))
    with open(__file__.replace("scripts/verify_tfactor.py", "output/tfactor_verification.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(0 if out["ok"] else 1)

if __name__ == "__main__":
    main()
