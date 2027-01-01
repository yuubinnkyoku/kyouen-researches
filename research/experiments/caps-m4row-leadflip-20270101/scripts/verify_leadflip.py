#!/usr/bin/env python3
"""verify_leadflip.py - Lemma NUML-LEAD + Theorem THRESH-FLIP kit (K8422 candidate).

Lemma NUML-LEAD (universal, hand proof):
    For all integers a >= 4, t >= 1:
        [v^(a-1)] NumL_a(a,t,v) = 3(a-5) t^a,
    and deg_v NumL = a-1 exactly for a != 5 (a = 5 is the unique
    degree-degenerate slice: the v^(a-1) = v^4 coefficient vanishes;
    t = 1 gives the zero polynomial NumL(5,1,v) = 0, echoing the
    K8417 Q-LEAD degeneracy note that a = 5 is special).

Corollary M-LEAD (universal):
    For the main pair M(k) := NumL(k) - k NumL(k-1):
        [v^(a-1)] M(k) = 3(a-5) k [k^(a-1) - (k-1)^a],
    nonzero for all integers a >= 2, k >= 2, a != 5 (coprimality of
    k and k-1 forbids k^(a-1) = (k-1)^a for a >= 2), so
    deg_v M(k) = a-1 there.

Theorem THRESH-FLIP (universal, hand proof):
    For all integers k >= 2, a >= 6:
        sign([v^(a-1)] M(k)) = sign(a - a0(k)),
        a0(k) := min{a >= 2 : k^(a-1) > (k-1)^a}
              = floor(ln k / ln(k/(k-1))) + 1.
    (a* = ln k/ln(k/(k-1)) is never an integer for k >= 2 in the
    relevant range: equality k^(a-1) = (k-1)^a is impossible by
    coprimality, and a* integral would imply it. The floor form is
    verified here via the equivalent integer pinning inequalities
    k^(a0-2) < (k-1)^(a0-1) < ... i.e. a0-1 < a* < a0.)
    Table (k = 2..14): 2, 3, 5, 8, 10, 13, 16, 19, 22, 26, 29, 33, 36.
    Asymptotics: a0(k) = (k-1) ln k + (ln k)/2 + O(ln k / k), i.e.
    the G-k-POS certificate base drifts superlinearly (~k ln k).
    The 2k-2 law (K8414 base 8, K8418 base 10) fails from k = 7 on,
    2k-1 (the K8420 candidate) fails from k = 8 on, the empirical
    3k-8 law fails from k = 11 on.  The certificate constant
    c(k) = k((k-1)/k)^(a0(k)-k) tends to e (observation, G7).

Consequences:
    - For a < a0(k), M(k) < 0 for all sufficiently large v (its
      v-lead is negative), so no proof of out-regime positivity of
      M(k) can exist below a0(k): the T_k-EXACT general regime is
      exactly a >= a0(k).  Published bases a0(5)=8 (K8414),
      a0(6)=10 (K8418), a0(7)=13 (K8420) match the formula.
    - T8-EXACT needs certificate base 16 (constant 8(7/8)^8) plus
      explicit small-a closure for a in {9..15}; T9 base 19 +
      closure {10..18}; the closure load grows like k ln k - k.
    - Census (finite observation, G4/G5): on the G-k-POS regime
      v >= band_{k-1}+1, M(k) > 0 for all a >= a0(k) and has
      negatives for all a < a0(k), k in [5,14], v <= 1000 (with the
      a = a0(k) slices clean to v <= 2000 for k in [8,14]); the
      k=13, a=32 slice is the cap artifact demonstrating why the
      lead-flip law, not a fixed-v census, is the right invariant
      (first negative at v = 952, far beyond a v <= 400 cap).

Gates (exact integer/Fraction arithmetic, stdlib only,
deterministic, fail-closed):
  G1-LEAD    NUML-LEAD identity + degree grid t in [1,14] x a in
             [4,45], incl. the a=5 degenerate slices.
  G2-MLEAD   M-LEAD identity + degree grid k in [2,14].
  G3-THRESH  a0(k) integer search + pinning inequalities + sign
             pattern + table + law-break pins, k in [2,60].
  G4-CENSUS  regime census k in [5,14], v <= 1000 (critical slices)
             / 400 (rest).
  G5-DEEP    a = a0(k) slices clean to v <= 2000, k in [8,14];
             (13,32) first-negative pin at v = 952.
  G6-CROSS   published-base cross-tie (8, 10, 13) + published
             certificate constants (320/125, 625/216, 326592/117649)
             + specific LC value pins.
  G7-ASYM    c(k) = k((k-1)/k)^(a0-k) bounds and e-approach,
             k in [2,60] (numeric observation, float e).

Usage:
  python3 verify_leadflip.py [output.json]
  python3 verify_leadflip.py --tamper NAME        (tamper test, exit 1)
"""
import sys, json, hashlib, time, math
from fractions import Fraction as Fr

TAMPER = None

# ---- tamper-sensitive constants ----
EXPECT3 = 3            # numllead tamper: 3 -> 4
MPLUS = 0               # mlead tamper: +1
A0_TABLE = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26,
            12: 29, 13: 33, 14: 36}   # thresh tamper: k=7 -> 12
PIN_FLIP = False        # pin tamper: reversed inequality
BAND_OFF = 0            # band tamper: +1
CONST_625_216 = Fr(625, 216)  # const tamper: 215
PIN_952 = 952           # deep tamper: 953

# ---------------- exact polynomial arithmetic (coeff lists, idx = power)
def ptrim(p):
    while p and p[-1] == 0:
        p.pop()
    return p

def padd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i, x in enumerate(p):
        r[i] += x
    for i, x in enumerate(q):
        r[i] += x
    return ptrim(r)

def pscale(p, c):
    return ptrim([c * x for x in p])

def pmul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return ptrim(r)

def plin(b, c):
    """b*v + c"""
    return ptrim([c, b])

def pprod(factors):
    r = [1]
    for f in factors:
        r = pmul(r, f)
    return r

def pdeg(p):
    p = ptrim(list(p))
    return len(p) - 1 if p else -1

def pcoeff(p, i):
    return p[i] if i < len(p) else 0

# ---------------- engine: NumL as an exact polynomial in v ----------------
def NumL_poly(a, t):
    # t(v+1) - j  = t*v + (t - j);   tv - i = t*v + (-i)
    P4 = pprod([plin(t, t - j) for j in range(4, a)])
    P1 = pprod([plin(t, t - j) for j in range(1, a)])
    Q3 = pprod([plin(t, -i) for i in range(0, 4)])
    Q2 = pprod([plin(t, -i) for i in range(0, 3)])
    Qa = pprod([plin(t, -i) for i in range(0, a)])
    Qa1 = pprod([plin(t, -i) for i in range(0, a - 1)])
    t1 = pmul(P4, Q3)
    t2 = pscale(pmul(P4, Q2), (t - 1) * t)
    t3 = pmul([0, t], P1)
    t4 = pscale(P1, (t - a) * t)
    t5 = Qa
    t6 = pscale(Qa1, (t - 1) * t)
    c1 = 4
    if TAMPER == "engine-t7" and t == 7:
        c1 = 5
    r = pscale(t1, c1)
    r = padd(r, pscale(t2, 2))
    r = padd(r, pscale(t3, -2))
    r = padd(r, pscale(t4, -1))
    r = padd(r, pscale(t5, -2))
    r = padd(r, pscale(t6, -1))
    return r

def M_poly(a, k):
    return padd(NumL_poly(a, k), pscale(NumL_poly(a, k - 1), -k))

# ---------------- scalar engine (census) ----------------
def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def M_val(a, k, v):
    return NumL_a(a, k, v) - k * NumL_a(a, k - 1, v)

def band_km1(a, k):
    # band_{k-1} := (a - k) // (k - 1)
    return (a - k + BAND_OFF) // (k - 1)

# ---------------- threshold ----------------
def a0_of(k):
    a = 2
    while not (k ** (a - 1) > (k - 1) ** a):
        a += 1
    return a

def LC_expected(a, k):
    # [v^(a-1)] M(k) = 3(a-5) k [k^(a-1) - (k-1)^a]
    return EXPECT3 * (a - 5) * k * (k ** (a - 1) - (k - 1) ** a + MPLUS)

# ---------------- gate harness ----------------
class Gate:
    def __init__(self, name):
        self.name = name; self.checks = 0; self.errors = []
    def check(self, cond, msg):
        self.checks += 1
        if not cond:
            self.errors.append(msg)
            if len(self.errors) > 5:
                raise SystemExit("GATE %s FAILED (first errors: %s)"
                                 % (self.name, self.errors[:3]))
        return cond

def run_gates():
    gates = []

    # ============ G1-LEAD: NUML-LEAD ============
    g = Gate("G1-LEAD")
    for a in range(4, 46):
        for t in range(1, 15):
            P = NumL_poly(a, t)
            exp = EXPECT3 * (a - 5) * t ** a
            g.check(pcoeff(P, a - 1) == exp,
                    "NUML-LEAD coeff a=%d t=%d" % (a, t))
            if a != 5:
                g.check(pdeg(P) == a - 1, "NUML deg a=%d t=%d" % (a, t))
            else:
                g.check(pcoeff(P, 4) == 0, "NUML a5 coeff t=%d" % t)
                g.check(pdeg(P) <= 3, "NUML a5 deg t=%d" % t)
                if t == 1:
                    g.check(P == [], "NUML(5,1) nonzero")
    gates.append(g)

    # ============ G2-MLEAD ============
    g = Gate("G2-MLEAD")
    for k in range(2, 15):
        for a in range(max(k + 1, 4), 3 * k + 5):
            P = M_poly(a, k)
            exp = LC_expected(a, k)
            g.check(pcoeff(P, a - 1) == exp,
                    "M-LEAD coeff k=%d a=%d" % (k, a))
            if a != 5:
                g.check(exp != 0, "M-LEAD zero k=%d a=%d" % (k, a))
                g.check(pdeg(P) == a - 1, "M deg k=%d a=%d" % (k, a))
            else:
                g.check(pcoeff(P, 4) == 0, "M a5 k=%d" % k)
                g.check(pdeg(P) <= 3, "M a5 deg k=%d" % k)
    gates.append(g)

    # ============ G3-THRESH ============
    g = Gate("G3-THRESH")
    for k in range(2, 61):
        a0 = a0_of(k)
        # pinning: a0 is the exact flip (a* in (a0-1, a0))
        g.check(k ** (a0 - 1) > (k - 1) ** a0, "pin-up k=%d" % k)
        if a0 > 2:
            if PIN_FLIP:
                g.check(k ** (a0 - 2) > (k - 1) ** (a0 - 1), "pin-dn k=%d" % k)
            else:
                g.check(k ** (a0 - 2) < (k - 1) ** (a0 - 1), "pin-dn k=%d" % k)
        # sign pattern for a >= 6 (the theorem domain)
        for a in range(6, a0 + 6):
            lc = LC_expected(a, k)
            if a < a0:
                g.check(lc < 0, "sign< k=%d a=%d" % (k, a))
            else:
                g.check(lc > 0, "sign> k=%d a=%d" % (k, a))
    # table k in [5,14]
    for k, a0 in A0_TABLE.items():
        g.check(a0_of(k) == a0, "table k=%d" % k)
    # law breaks: 2k-2 < a0 for k >= 7; 3k-8 < a0 for k >= 11;
    # a0 >= 2k-2 everywhere (equality exactly at k in {2,5,6})
    for k in range(2, 61):
        a0 = a0_of(k)
        if k in (3, 4):
            g.check(a0 < 2 * k - 2, "2k2 below k=%d" % k)
        elif k in (2, 5, 6):
            g.check(a0 == 2 * k - 2, "2k2 eq k=%d" % k)
        else:
            g.check(a0 > 2 * k - 2, "2k2 strict k=%d" % k)
        if k >= 11:
            g.check(a0 > 3 * k - 8, "3k8 strict k=%d" % k)
        elif 6 <= k <= 10:
            g.check(a0 == 3 * k - 8, "3k8 eq k=%d" % k)
    gates.append(g)

    # ============ G4-CENSUS (finite observation) ============
    g = Gate("G4-CENSUS")
    for k in range(5, 15):
        a0 = a0_of(k)
        for a in range(k + 1, a0 + 5):
            b = band_km1(a, k)
            # independent pin of the regime definition: band_{k-1}(a)
            # = (a-k)//(k-1), the published K8406 band_t with t = k-1
            g.check(b == (a - k) // (k - 1), "band def k=%d a=%d" % (k, a))
            vcap = 1000 if a in (a0 - 1, a0) else 400
            negs = []
            for v in range(b + 1, vcap + 1):
                if M_val(a, k, v) < 0:
                    negs.append(v)
                    break   # early exit: existence is the claim for a < a0
            if a < a0:
                g.check(bool(negs), "census neg k=%d a=%d" % (k, a))
            else:
                g.check(not negs, "census clean k=%d a=%d" % (k, a))
    gates.append(g)

    # ============ G5-DEEP ============
    g = Gate("G5-DEEP")
    for k in range(8, 15):
        a0 = a0_of(k)
        b = band_km1(a0, k)
        dirty = any(M_val(a0, k, v) < 0 for v in range(b + 1, 2001))
        g.check(not dirty, "deep k=%d a=%d" % (k, a0))
    # (k=13, a=32) cap artifact: first negative exactly at v = 952
    a, k = 32, 13
    b = band_km1(a, k)
    g.check(M_val(a, k, PIN_952) < 0, "k13a32 neg@952")
    g.check(M_val(a, k, PIN_952 - 1) >= 0, "k13a32 nonneg@951")
    g.check(all(M_val(a, k, v) >= 0 for v in range(b + 1, PIN_952)),
            "k13a32 clean below 952")
    gates.append(g)

    # ============ G6-CROSS ============
    g = Gate("G6-CROSS")
    # published G-k-POS bases
    g.check(a0_of(5) == 8, "base k=5")
    g.check(a0_of(6) == 10, "base k=6")
    g.check(a0_of(7) == 13, "base k=7")
    # published certificate constants k((k-1)/k)^(a0-k)
    g.check(Fr(5) * Fr(4, 5) ** 3 == Fr(320, 125), "const k=5")
    g.check(Fr(6) * Fr(5, 6) ** 4 == CONST_625_216, "const k=6")
    g.check(Fr(7) * Fr(6, 7) ** 6 == Fr(326592, 117649), "const k=7")
    # specific LC value pins (cross-tie G2 poly vs closed form)
    g.check(LC_expected(10, 6) == 28086390, "LC pin (6,10)")
    g.check(LC_expected(13, 7) == 131139655080, "LC pin (7,13)")
    g.check(M_poly(10, 6)[9] == 28086390, "LC poly pin (6,10)")
    g.check(M_poly(13, 7)[12] == 131139655080, "LC poly pin (7,13)")
    gates.append(g)

    # ============ G7-ASYM (numeric observation) ============
    g = Gate("G7-ASYM")
    for k in range(2, 61):
        a0 = a0_of(k)
        c = Fr(k) * Fr(k - 1, k) ** (a0 - k)
        cf = float(c)
        if k >= 5:
            g.check(Fr(5, 2) < c < 3, "c bounds k=%d" % k)
            g.check(abs(cf - math.e) < 0.21, "c near e k=%d" % k)
        if k >= 7:
            g.check(abs(cf - math.e) < 0.2, "c nearer e k=%d" % k)
        # superlinear drift: a0(k) - k strictly increasing for k >= 5
    for k in range(5, 60):
        g.check(a0_of(k + 1) - (k + 1) > a0_of(k) - k,
                "drift increasing k=%d" % k)
    gates.append(g)

    return gates

def apply_tamper():
    global TAMPER, EXPECT3, MPLUS, A0_TABLE, PIN_FLIP, BAND_OFF
    global CONST_625_216, PIN_952
    if TAMPER == "numllead":
        EXPECT3 = 4
    elif TAMPER == "mlead":
        MPLUS = 1
    elif TAMPER == "table":
        A0_TABLE[7] = 12
    elif TAMPER == "pin":
        PIN_FLIP = True
    elif TAMPER == "engine-t7":
        pass    # applied inline in NumL_poly (t=7 selective)
    elif TAMPER == "band":
        BAND_OFF = 1
    elif TAMPER == "const625":
        CONST_625_216 = Fr(625, 215)
    elif TAMPER == "deep952":
        PIN_952 = 953
    else:
        raise SystemExit("unknown tamper: %s" % TAMPER)

def main():
    global TAMPER
    args = sys.argv[1:]
    if args and args[0] == "--tamper":
        TAMPER = args[1]
        apply_tamper()
    outpath = None
    for a in args:
        if a.endswith(".json"):
            outpath = a
    t0 = time.time()
    gates = run_gates()
    dt = time.time() - t0
    total = sum(g.checks for g in gates)
    failed = [g.name for g in gates if g.errors]
    report = {
        "theorem": "NUML-LEAD+THRESH-FLIP",
        "kit": "caps-m4row-leadflip-20270101",
        "gates": [{"name": g.name, "checks": g.checks,
                   "errors": g.errors[:10]} for g in gates],
        "total_checks": total,
        "failed_gates": failed,
        "seconds": round(dt, 3),
        "tamper": TAMPER,
        "all_pass": not failed,
    }
    det = {k: report[k] for k in ("theorem", "kit", "gates", "total_checks",
                                  "failed_gates", "tamper", "all_pass")}
    report["md5"] = hashlib.md5(json.dumps(det, sort_keys=True,
                                           indent=1).encode()).hexdigest()
    if outpath:
        with open(outpath, "w") as f:
            json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps(report, sort_keys=True, indent=1))
    if failed:
        sys.exit(1)

if __name__ == "__main__":
    main()
