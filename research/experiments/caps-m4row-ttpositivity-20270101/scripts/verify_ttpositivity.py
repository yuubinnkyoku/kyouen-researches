#!/usr/bin/env python3
"""K8407 TT-POSITIVITY-T18 verifier (stdlib only, deterministic, fail-closed).

Theorem TT-POSITIVITY-T18 (universal; hand structure from K8406 T-FACTOR +
machine-complete certificates):
  For all t in [1,8], a >= max(6, t+1), and integers v >= floor((a-1-t)/t)+1:
      NumL_a(a,t,v) > 0.
  Combined with K8406 BOARD-ZEROS this is the COMPLETE sign determination of
  NumL_a(a,t,v) on integer v >= 0 for all t in [1,8]:
      NumL_a(a,t,v) = 0  iff  0 <= v <= floor((a-1-t)/t),  else > 0.

Method (hand + machine):
  (H1) T-FACTOR (K8406): NumL = W*Q, W = prod_{m=0}^{a-1-t}(tv-m), deg_v Q = t-1.
  (H2) Threshold substitution: for s := tv-(a-t) >= 0 (equivalent to
       v >= floor((a-1-t)/t)+1), W > 0 (each factor tv-m >= 1), and
       P_t(a,s) := t^{t-1} * Q_{a,t}((a-t+s)/t) is a polynomial in s of degree
       t-1 whose coefficients c_{t,i}(a) are polynomials in a of degree <= t
       (pinned below). NumL > 0 iff P_t(a,s) > 0.
  (M1) G1-SUBST: the pinned coefficient polynomials are verified against the
       Q formula as bivariate identities (complete: grid sizes exceed the
       pinned degrees deg_a <= t, deg_s <= t-1).
  (M2) G2-CERTS: for every (t,i), a Taylor certificate at an integer base
       b in [6,14] is found: c_{t,i}(b+x) has all coefficients >= 0 and
       positive constant term => c_{t,i}(a) > 0 for all a >= b. Hence
       P_t(a,s) > 0 for all s >= 0, a >= A_t := max_i b_{t,i}.
  (M3) G3-EXCEPT: the only (a,t) with max(6,t+1) <= a < A_t is (t+1, t),
       t in [5,8]. For each, P_t(t+1, s) has a Taylor certificate at
       s_min = t-1 (the smallest admissible s), closing the exception.
  (M4) G4-ENGINE / G5-WPOS: independent integer-engine census of the full
       sign determination and of W > 0 beyond the threshold.

All arithmetic exact (int / fractions.Fraction). Any exception => FAIL.
"""
import json, sys
from fractions import Fraction
from math import comb

TAMPER = {}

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

def zhi_of(a_, t_):
    return (a_ - 1 - t_) // t_ + TAMPER.get("zhi", 0)

# ---------- exact univariate polynomials (list of coefficients, index = power) ----------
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

# Q_{a,t} formula as exact polynomial in v (K8406 T-FACTOR)
def Q_poly(a_, t_):
    A = [Fraction(1)]
    for i in range(max(0, 4 - t_), 4): A = pmul(A, plinear(t_, -i))
    B = [Fraction(1)]
    for i in range(max(0, 4 - t_), 3): B = pmul(B, plinear(t_, -i))
    L = [Fraction(1)]
    for s_ in range(1, max(0, t_ - 4) + 1): L = pmul(L, plinear(t_, s_))
    C = [Fraction(1)]
    for s_ in range(1, t_): C = pmul(C, plinear(t_, s_))
    D = [Fraction(1)]
    for s_ in range(0, t_): D = pmul(D, padd(plinear(t_, t_), plinear(0, -a_ - s_)))
    E = [Fraction(1)]
    for s_ in range(0, t_ - 1): E = pmul(E, padd(plinear(t_, t_), plinear(0, -a_ - s_)))
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fraction(t_ * (a_ - t_)), Fraction(-2 * t_)]))
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    p = ptrim(_reduce(padd, [q1, q2, q3, q4]))
    if TAMPER.get("qform") and t_ >= 5: p = padd(p, plinear(0, 1))
    return p

# ---------- pinned s-coefficients c_{t,i}(a) (low->high powers of a) ----------
# Generated from the T-FACTOR Q formula by the threshold substitution
# v = (a-t+s)/t; deg_s = t-1, deg_a = t for every t in [1,8].
PINS = {1: {"s_coeffs": {"0": [-15, 3]}, "deg_a": 1, "deg_s": 0},
 2: {"s_coeffs": {"1": [-60, 12], "0": [128, -64, 8]}, "deg_a": 2, "deg_s": 1},
 3: {"s_coeffs": {"2": [-405, 81], "1": [1755, -891, 108], "0": [-2214, 1791, -486, 45]}, "deg_a": 3, "deg_s": 2},
 4: {"s_coeffs": {"3": [-3840, 768], "2": [25344, -13056, 1536], "1": [-55296, 51712, -14592, 1280], "0": [33792, -56064, 27264, -5376, 384]}, "deg_a": 4, "deg_s": 3},
 5: {"s_coeffs": {"4": [-46875, 9375], "3": [418750, -218750, 25000], "2": [-1040625, 1271875, -375000, 31250], "1": [-606250, -2087500, 1381250, -281250, 18750], "0": [3975000, -576250, -1121875, 496875, -78125, 4375]}, "deg_a": 5, "deg_s": 4},
 6: {"s_coeffs": {"5": [-699840, 139968], "4": [7931520, -4199040, 466560], "3": [-15163200, 31648320, -9797760, 777600], "2": [-156297600, -41990400, 53421120, -11197440, 699840], "1": [847272960, -314616960, -52488000, 39579840, -6298560, 326592], "0": [-1231718400, 845406720, -150916608, -20995200, 10886400, -1399680, 62208]}, "deg_a": 6, "deg_s": 5},
 7: {"s_coeffs": {"6": [-12353145, 2470629], "5": [170473401, -91413273, 9882516], "4": [-37059435, 831778430, -271769190, 20588575], "3": [-12316085565, 234709755, 1951796910, -420006930, 24706290], "2": [91660335900, -37799800157, -555891525, 2240036960, -358241205, 17294403], "1": [-275732078916, 183745619988, -36462366325, -975898455, 1264138505, -160590885, 6588344], "0": [310113352080, -275562664356, 91146445068, -11708310831, -395300640, 281651706, -29647548, 1058841]}, "deg_a": 7, "deg_s": 6},
 8: {"s_coeffs": {"7": [-251658240, 50331648], "6": [4110417920, -2231369728, 234881024], "5": [11626610688, 23370661888, -8103395328, 587202560], "4": [-767473745920, 86905978880, 71932313600, -15854469120, 880803840], "3": [7684132700160, -3188040138752, 108045271040, 113917296640, -18203279360, 822083584], "2": [-36653183795200, 23239011074048, -4611712745472, 42278584320, 98943631360, -12331253760, 469762048], "1": [88065485832192, -73391830728704, 23018692673536, -2960910188544, -11744051200, 44979716096, -4580179968, 150994944], "0": [-85740969000960, 88044346540032, -36586293035008, 7599458091008, -711836303360, -8925478912, 8396996608, -721420288, 20971520]}, "deg_a": 8, "deg_s": 7}}

def cpins(t, i):
    key = str(i)
    assert key in PINS[t]["s_coeffs"], (t, i)
    return [Fraction(c) for c in PINS[t]["s_coeffs"][key]]

def cpins_tampered(t, i):
    p = cpins(t, i)
    if TAMPER.get("pin") and t == 8 and i == 0:
        p = [c + 1 for c in p]
    if TAMPER.get("pin_neg") and t == 8 and i == 0:
        p = [-c for c in p]
    return p

def ceval(coeffs, a_):
    return peval(coeffs, Fraction(a_))

def taylor_coeffs(coeffs, base):
    """Coefficients (low->high) of c(base+x) as a polynomial in x."""
    n = len(coeffs)
    out = [Fraction(0)] * n
    for i, c in enumerate(coeffs):
        for k in range(i + 1):
            out[k] += c * comb(i, k) * Fraction(base) ** (i - k)
    return out

def has_cert(coeffs, base):
    tc = taylor_coeffs(coeffs, base)
    return tc[0] > 0 and all(x >= 0 for x in tc)

GATES = {}
def gate(name):
    def deco(fn):
        GATES[name] = fn; return fn
    return deco

@gate("G1-SUBST")
def g1():
    """Bivariate identity: t^{t-1} Q_{a,t}((a-t+s)/t) == sum_i c_{t,i}(a) s^i.
    Complete: difference has pinned degrees deg_a <= t, deg_s <= t-1;
    grid uses (t+2) a-values and (t+1) s-values."""
    total = bad = 0
    for t in range(1, 9):
        a0 = max(6, t + 1)
        assert PINS[t]["deg_a"] <= t and PINS[t]["deg_s"] == t - 1, (t, PINS[t])
        for a_ in range(a0, a0 + t + 2):
            Qp = Q_poly(a_, t)
            for s_ in range(0, t + 1):
                lhs = Fraction(t ** (t - 1)) * peval(Qp, Fraction(a_ - t + s_, t))
                rhs = sum((ceval(cpins_tampered(t, i), a_)) * s_ ** i
                          for i in range(0, t))
                total += 1
                if lhs != rhs: bad += 1
    assert bad == 0 and total == sum((max(6, t + 1) is not None) and (t + 2) * (t + 1) for t in range(1, 9)), (bad, total)
    return {"total": total, "bad": bad}

@gate("G2-CERTS")
def g2():
    """Taylor certificates: for each (t,i) find base b in [6,14] with
    c_{t,i}(b+x) all-nonnegative and positive constant. Valid for ALL a >= b."""
    certs = {}
    for t in range(1, 9):
        certs[t] = {}
        for i in range(0, t):
            found = None
            for b in range(6, 15):
                if has_cert(cpins_tampered(t, i), b): found = b; break
            assert found is not None, (t, i)
            certs[t][i] = found
        if t <= 4:
            assert all(v == 6 for v in certs[t].values()), certs[t]
    return {"cert_bases": {str(t): certs[t] for t in certs}}

@gate("G3-EXCEPT")
def g3():
    """Exceptions (a,t) with max(6,t+1) <= a < A_t must close via a Taylor
    certificate of P_t(a, s) at s_min = t-1 (smallest admissible s)."""
    closed = {}
    for t in range(1, 9):
        a0 = max(6, t + 1)
        A_t = max(g2_bases[t].values())
        for a_ in range(a0, A_t):
            # admissible s values: s = t*v-(a-t) for v >= zhi+1; smallest at v = zhi+1
            vmin = zhi_of(a_, t) + 1
            smin = t * vmin - (a_ - t) + TAMPER.get("smin", 0)
            assert smin >= 0, (a_, t, smin)
            P = [ceval(cpins_tampered(t, i), a_) for i in range(0, t)]  # low->high in s
            assert has_cert(P, smin), (a_, t, smin)
            closed[f"({a_},{t})"] = smin
    assert closed == {"(6,5)": 4, "(7,6)": 5, "(8,7)": 6, "(9,8)": 7}, closed
    return {"closed_exceptions": closed}

@gate("G4-ENGINE")
def g4():
    """Full sign determination on the integer engine:
    t in [1,8], a in [max(6,t+1),45], v in [0,70]:
    NumL == 0 iff v <= floor((a-1-t)/t), else NumL > 0."""
    zbad = pbad = pos = 0
    for t in range(1, 9):
        for a_ in range(max(6, t + 1), 46):
            zhi = zhi_of(a_, t)
            for v_ in range(0, 71):
                d = NumL_a(a_, t, v_)
                if v_ <= zhi:
                    if d != 0: zbad += 1
                else:
                    if d <= 0: pbad += 1
                    else: pos += 1
    assert zbad == 0 and pbad == 0 and pos > 0, (zbad, pbad, pos)
    return {"bad_zeros": zbad, "bad_nonpos": pbad, "positives": pos}

@gate("G5-WPOS")
def g5():
    """W > 0 beyond the threshold (hand step H2, engine-level support):
    for v >= zhi+1 every factor tv-m (m <= a-1-t) is >= 1."""
    bad = total = 0
    for t in range(1, 9):
        for a_ in range(max(6, t + 1), 46):
            vmin = zhi_of(a_, t) + 1
            for v_ in range(vmin, vmin + 31):
                W = 1
                for m in range(0, a_ - t + TAMPER.get("wextra", 0)):
                    W *= (t * v_ - m)
                total += 1
                if W <= 0: bad += 1
    assert bad == 0 and total > 0, (bad, total)
    return {"total": total, "bad": bad}

TAMPERS = {
    "T1-PIN":    {"pin": True},      # corrupt a pinned coefficient -> G1 (and G2/G3) must fail
    "T2-ENGINE": {"numl": True},     # corrupt engine -> G4 must fail
    "T3-ZHI":    {"zhi": 1},         # shift threshold -> G4 must fail
    "T4-PINNEG": {"pin_neg": True},  # negate a pin -> no certificate -> G2 must fail
    "T5-SMIN":   {"smin": -4},      # wrong exception point -> G3 must fail
    "T6-WEXTRA": {"wextra": 1},      # extra factor in W -> G5 must fail
}
GATE_OF_TAMPER = {
    "T1-PIN": g1, "T2-ENGINE": g4, "T3-ZHI": g4,
    "T4-PINNEG": g2, "T5-SMIN": g3, "T6-WEXTRA": g5,
}

def main():
    global g2_bases
    out = {"gates": {}, "tamper": {}, "ok": True}
    # G3 needs the certificate bases from G2; compute them first (shared, untampered)
    g2_bases = {}
    for t in range(1, 9):
        g2_bases[t] = {}
        for i in range(0, t):
            found = None
            for b in range(6, 15):
                if has_cert(cpins_tampered(t, i), b): found = b; break
            g2_bases[t][i] = found
    for name in ["G1-SUBST", "G2-CERTS", "G3-EXCEPT", "G4-ENGINE", "G5-WPOS"]:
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
            out["tamper"][tname] = "NOT-DETECTED"
            out["ok"] = False
        except Exception:
            out["tamper"][tname] = "detected"
        finally:
            TAMPER.clear()
    out["claims"] = {
        "TT-POSITIVITY-T18": "universal: t in [1,8], a >= max(6,t+1), v >= floor((a-1-t)/t)+1 => NumL_a(a,t,v) > 0 (T-FACTOR + threshold substitution + Taylor certificates; complete sign determination with BOARD-ZEROS)",
        "certificates": "per-(t,i) Taylor certificates valid for ALL a >= base; exceptions (t+1,t), t in [5,8], closed at s_min = t-1",
        "census": "G4 engine census t in [1,8] x a in [6,45] x v in [0,70] (finite support, not part of the proof)",
    }
    print(json.dumps(out, indent=1, default=str))
    with open(__file__.replace("scripts/verify_ttpositivity.py", "output/ttpositivity_verification.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(0 if out["ok"] else 1)

if __name__ == "__main__":
    main()
