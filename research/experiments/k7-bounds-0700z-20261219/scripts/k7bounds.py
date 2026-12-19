#!/usr/bin/env python3
"""k7bounds: exact certification of the 6 C7 failure-interval boundaries.

For each boundary of the 3 float failure intervals of C7 (K2658), the
crossing structure was identified by float exploration (k7bounds_explore):
just OUTSIDE the interval the W-winner is a pair (or window) candidate with
value Q(t); just INSIDE the W- and D-minima are both the horizontal pair of
the value rung r with value 2|x_r|.  The boundary is the crossing
Q(t) = 2|x_r(t)|, a polynomial equation with integer coefficients.

This script certifies, EXACTLY (Python int / Fraction):
  1. the crossing polynomial P (integer coefficients, from the model);
  2. Sturm: P has exactly ONE root in (t*-1e-5, t*+1e-5) and in
     (t*-1e-3, t*+1e-3);
  3. exact opposite signs of P at the two rational spots t* -/+ 2e-6,
     with the failure side matching the enter/exit flag;
  4. exact integer W/D at both spots (homogenized): INSIDE spot has
     W = D = 2|x_r| exactly (failure), OUTSIDE spot has gap = D - W > 0;
  5. an exact isolating interval of width 2e-12 for the boundary root
     (exact rational bisection on P);
  6. gcd of P with all elementary factors Re/Im((t+i)^n), n <= 14, and
     with (t^2+1): whether the root admits an elementary (cot) form.

NOT claimed here: the universal statement "failure set = 3 intervals +
sqrt(3)" (that needs the full candidate analysis over all t; next step).
What is certified: each of the 6 float boundaries is the unique root (in
its bracket) of the stated integer crossing polynomial, with the exact
local failure structure on both sides at exact rational spots.
"""
import json
from fractions import Fraction as Fr
from k7prelim import (PXp, PYp, MP, pev, iev, WD_int, DEG,
                      _sturm_chain, sturm_count, _cipow_poly, _tsq_pow)

def idx(r, q):
    """point index: r=0 -> q0=(0,+H0) q1=(0,-H0); r>=1 q:(+x,+H)(+x,-H)(-x,+H)(-x,-H)"""
    if r == 0:
        return q
    return 2 + 4 * (r - 1) + q

def psub(a, b):
    return [x - y for x, y in zip(a, b)] if len(a) == len(b) else None

def padd(a, b):
    return [x + y for x, y in zip(a, b)] if len(a) == len(b) else None

def trim(p):
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q

def pev_frac(p, t):
    """exact Fraction evaluation, p low-to-high, deg = len(p)-1."""
    r = Fr(0)
    for c in reversed(p):
        r = r * t + Fr(c)
    return r

def pgcd(a, b):
    """integer polynomial gcd (primitive, fraction-free-ish, content stripped)."""
    a, b = trim(list(a)), trim(list(b))
    while any(x != 0 for x in b):
        # polynomial division a = q*b + rem over Fractions, then scale
        fa = [Fr(x) for x in a]
        fb = [Fr(x) for x in b]
        db = len(fb) - 1
        rem = fa[:]
        while len(rem) - 1 >= db and any(x != 0 for x in rem):
            shift = len(rem) - 1 - db
            c = rem[-1] / fb[-1]
            for i in range(len(fb)):
                rem[shift + i] -= c * fb[i]
            rem = trim([Fr(x) for x in rem])
            # retrim trailing zeros
            while len(rem) > 1 and rem[-1] == 0:
                rem.pop()
        a, b = b, [int(x) if x.denominator == 1 else x for x in rem]
        if b and any(isinstance(x, Fr) for x in b):
            # scale to integers
            from math import lcm
            den = 1
            for x in b:
                if isinstance(x, Fr):
                    den = lcm(den, x.denominator)
            b = [int(x * den) for x in b]
    g = trim(list(a))
    # strip content
    c = 0
    for x in g:
        from math import gcd
        c = gcd(c, abs(x))
    if c > 1:
        g = [x // c for x in g]
    return g

def elementary_factors(k=7):
    """Re/Im((t+i)^n) for n = 1..2k, as integer polys low-to-high, plus t^2+1."""
    out = {}
    for n in range(1, 2 * k + 1):
        p = _cipow_poly(n)  # (re, im) coeff lists? check convention
        re, im = p
        out["Re%d" % n] = trim(list(re))
        out["Im%d" % n] = trim(list(im))
    out["T2P1"] = [1, 0, 1]
    return out

def pdiv(a, b):
    """exact polynomial division over Fractions: (quotient, remainder)."""
    fa = [Fr(x) for x in trim(list(a))]
    fb = [Fr(x) for x in trim(list(b))]
    db = len(fb) - 1
    q = [Fr(0)] * max(0, len(fa) - db)
    rem = fa[:]
    while len(rem) - 1 >= db and any(x != 0 for x in rem):
        shift = len(rem) - 1 - db
        c = rem[-1] / fb[-1]
        q[shift] = c
        for i in range(len(fb)):
            rem[shift + i] -= c * fb[i]
        while len(rem) > 1 and rem[-1] == 0:
            rem.pop()
    return q, rem

def pgcd_selftest():
    """validate pgcd/pdiv on known k-agnostic identities."""
    ok = []
    # Im((t+i)^10) = 2 Re5 Im5 -> gcd(Im10, Re5) = Re5 (deg 5)
    efs = elementary_factors(7)
    g = pgcd(efs["Im10"], efs["Re5"])
    ok.append(("gcd(Im10,Re5)=Re5", trim(g) == trim(efs["Re5"])))
    # Re4 = (t^2+2t-1)(t^2-2t-1)
    q, r = pdiv(efs["Re4"], [ -1, 2, 1 ])  # t^2+2t-1
    ok.append(("Re4/(t^2+2t-1) exact", not any(x != 0 for x in r)))
    # x2 + x7 = 2*Im9*Re5 (model identity)
    from k7prelim import MP as _MP
    lhs = padd(_MP["x2"], _MP["x7"])
    i9 = efs["Im9"]; re5 = efs["Re5"]
    rhs = [2 * a * b for a, b in zip(i9, re5)] if len(i9) == len(re5) else None
    if rhs is None:
        # pad and multiply properly
        prod = [0] * (len(i9) + len(re5) - 1)
        for i, a in enumerate(i9):
            for j, b in enumerate(re5):
                prod[i + j] += a * b
        rhs = [2 * c for c in prod]
    ok.append(("x2+x7 = +-2 Im9 Re5", trim(lhs) == trim(rhs) or trim(lhs) == trim([-c for c in rhs])))
    return ok

def main():
    K = 7
    d = json.load(open("kit/outputs/k7map.json"))
    # boundary spec: (t*, enter?, W-out pair (r,q)x2 or window, value rung, kind)
    specs = [
        dict(tag="B1-enter", t=1.285447943206577, enter=True,
             pair=(idx(2, 0), idx(7, 2)), window=None, vr=5),
        dict(tag="B2-exit", t=1.318922190478607, enter=False,
             pair=None, window=(idx(7, 0), idx(1, 1)), vr=7),
        dict(tag="B3-enter", t=2.170120560877418, enter=True,
             pair=(idx(5, 2), idx(4, 2)), window=None, vr=4),
        dict(tag="B4-exit", t=2.200321031328987, enter=False,
             pair=(idx(6, 2), idx(7, 2)), window=None, vr=7),
        dict(tag="B5-enter", t=3.971526549746357, enter=True,
             pair=(idx(4, 0), idx(7, 2)), window=None, vr=7),
        dict(tag="B6-exit", t=4.161670571138002, enter=False,
             pair=(idx(1, 0), idx(7, 0)), window=None, vr=6),
    ]
    # map boundaries from the map file (authoritative float values)
    trans = d["transitions"]
    assert len(trans) == 6
    for sp, tr in zip(specs, trans):
        assert abs(sp["t"] - tr["boundary"]) < 1e-9, (sp["tag"], sp["t"], tr["boundary"])
        assert sp["enter"] == tr["enter"]

    xr_poly = {r: MP["x%d" % r] for r in range(K + 1)}
    print("selftest:", pgcd_selftest())
    results = []
    for sp in specs:
        t = sp["t"]; vr = sp["vr"]
        # Q poly: the outside W-winner candidate value
        if sp["pair"] is not None:
            a, b = sp["pair"]
            Q = psub(PXp[b], PXp[a])
            kind = "pair-xspan %d|%d" % (a, b)
        else:
            a, b = sp["window"]
            Q = psub(PYp[a], PYp[b])
            kind = "window-yspan %d|%d" % (a, b)
        # value poly: 2*x_vr (horizontal pair span); choose sign so P(t*) ~ 0
        V = [2 * c for c in xr_poly[vr]]
        cand = {}
        for s in (+1, -1):
            P = psub(Q, [s * c for c in V])
            cand[s] = pev(P, t)
        s = min(cand, key=lambda k: abs(cand[k]))
        P = psub(Q, [s * c for c in V])
        rec = dict(tag=sp["tag"], enter=sp["enter"], t_star=t, kind=kind,
                   value_rung=vr, sign=s, P_deg=len(trim(P)) - 1,
                   float_P_at_tstar=cand[s], float_P_other=cand[-s])
        # exact Sturm
        lo5 = Fr(round(t * 10 ** 5) - 1, 10 ** 5)
        hi5 = Fr(round(t * 10 ** 5) + 1, 10 ** 5)
        lo3 = Fr(round(t * 10 ** 3) - 1, 10 ** 3)
        hi3 = Fr(round(t * 10 ** 3) + 1, 10 ** 3)
        c5 = sturm_count(P, lo5, hi5)
        c3 = sturm_count(P, lo3, hi3)
        rec["sturm_roots_pm1e-5"] = c5
        rec["sturm_roots_pm1e-3"] = c3
        # exact signs at spots t* -/+ 2e-6; enter: inside is t > t*
        A = round(t * 10 ** 6)
        if sp["enter"]:
            tin = Fr(A + 2, 10 ** 6)
            tout = Fr(A - 2, 10 ** 6)
        else:
            tin = Fr(A - 2, 10 ** 6)
            tout = Fr(A + 2, 10 ** 6)
        Pin = pev_frac(P, tin)
        Pout = pev_frac(P, tout)
        rec["P_inside_spot"] = str(Pin)
        rec["P_outside_spot"] = str(Pout)
        rec["signs_opposite"] = (Pin > 0) != (Pout > 0)
        # exact integer W/D at both spots
        Win, Din, _, _ = WD_int(tin.numerator, tin.denominator)
        Wout, Dout, _, _ = WD_int(tout.numerator, tout.denominator)
        xvr_in = iev(xr_poly[vr], tin.numerator, tin.denominator, DEG)
        gap_in = Din - Win
        gap_out = Dout - Wout
        rec["inside"] = dict(t=str(tin), W=Win, D=Din, gap=gap_in,
                             two_abs_x_vr=2 * abs(xvr_in),
                             failure=(Win == Din),
                             value_match=(Win == 2 * abs(xvr_in)))
        rec["outside"] = dict(t=str(tout), W=Wout, D=Dout, gap=gap_out,
                              gap_positive=(gap_out > 0))
        # exact isolating interval (width 2e-12)
        lo = Fr(A - 2, 10 ** 6)
        hi = Fr(A + 2, 10 ** 6)
        plo = pev_frac(P, lo)
        # ensure bracket
        assert (plo > 0) != (pev_frac(P, hi) > 0), sp["tag"]
        target = Fr(1, 10 ** 12)
        while hi - lo > target:
            mid = (lo + hi) / 2
            if (pev_frac(P, mid) > 0) == (plo > 0):
                lo = mid
            else:
                hi = mid
        rec["isolating_interval"] = [str(lo), str(hi)]
        # elementary gcd identification + mixed cofactor extraction
        efs = elementary_factors(K)
        hits = []
        C = trim(list(P))
        for nm, ef in efs.items():
            ef_t = trim(list(ef))
            if len(ef_t) <= 1:
                continue
            while True:
                g = pgcd(C, ef_t)
                if len(trim(g)) <= 1:
                    break
                q, r = pdiv(C, g)
                assert not any(x != 0 for x in r), (sp["tag"], nm)
                hits.append((nm, len(trim(g)) - 1))
                C = trim([Fr(x) for x in q])
                # also divide out the full ef if g == ef (up to constant)
                g2 = pgcd(C, ef_t)
                if len(trim(g2)) <= 1:
                    break
                q2, r2 = pdiv(C, g2)
                assert not any(x != 0 for x in r2)
                hits.append((nm + "(x2)", len(trim(g2)) - 1))
                C = trim([Fr(x) for x in q2])
        # normalize C to integer primitive
        if C and any(isinstance(x, Fr) for x in C):
            from math import lcm
            den = 1
            for x in C:
                if isinstance(x, Fr):
                    den = lcm(den, x.denominator)
            C = [int(x * den) for x in C]
        cc = 0
        from math import gcd as _g
        for x in C:
            cc = _g(cc, abs(int(x)))
        if cc > 1:
            C = [int(x) // cc for x in C]
        cC5 = sturm_count(C, lo5, hi5)
        rec["elementary_gcd"] = hits
        rec["cofactor_deg"] = len(trim(C)) - 1
        rec["cofactor_sturm_pm1e-5"] = cC5
        rec["cofactor_coeffs"] = trim([int(x) for x in C])
        results.append(rec)
        print(rec["tag"], "sturm5=%d sturm3=%d opp=%s fail_in=%s val=%s gap_out>0=%s" % (
            c5, c3, rec["signs_opposite"], rec["inside"]["failure"],
            rec["inside"]["value_match"], rec["outside"]["gap_positive"]))
        print("   gcd=%s cofactor_deg=%d cof_sturm=%d" % (hits, rec["cofactor_deg"], rec["cofactor_sturm_pm1e-5"]))
    json.dump(results, open("outputs/k7bounds.json", "w"), indent=1)
    print("wrote outputs/k7bounds.json")

if __name__ == "__main__":
    main()
