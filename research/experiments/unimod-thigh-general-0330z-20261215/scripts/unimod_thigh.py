#!/usr/bin/env python3
"""K2370 kit: UNIMOD-THIGH -- lattice-wide band upper edge for oriented-basis pairs.

Theorem (hand proof; every identity and finite instance here is machine-checked):

  For any pair {q1, q2} in Z^2 with d := q2 - q1 and det(q1, d) = -1
  (equivalently det(q1, q2) = -1: an oriented lattice basis), use the
  (q1, d) basis: every lattice point is p = a*q1 + b*d uniquely, and

      B_p = a - 1 =: x,      A(x, b) = x^2*T2 + x*(2b-1)*tau + b*(b-1)*d2,

  with T2 = |q1|^2, tau = q1.d, d2 = |d|^2 and T2*d2 - tau^2 = 1.
  Let  c := floor(tau/d2),  rho := tau/d2 - c  in [0,1),
       w := q1 - c*d,  S := |w|^2,  P := w.d = rho*d2.  Then

    * the LATTICE-WIDE minimum of f_p = A_p/(2B_p) over B_p > 0 is

        T_plus_lat = (S - P)/2,

      attained at p* = q1 + w = 2*q1 - c*d (unique if rho > 0;
      the two-way tie {p*, p*+d} if rho = 0);
    * hence for EVERY domain D (any subset of Z^2):

        T_plus(D) = (S - P)/2  iff  the binder lies in D,
        T_plus(D) > (S - P)/2  otherwise,

      a domain-independent O(1) certificate (no feasibility, no H);
    * by the m-reflection p -> q1 + q2 - p (A fixed, B negated),
      T_minus_lat = (P - S)/2 at the reflected binder.

Proof skeleton (each fact machine-checked below):

  (P1) basis identities: coords, B_p = a-1, the A-form, the decomposition
       A(x,b) = x^2/d2 - d2/4 + d2*(x*tau/d2 + b - 1/2)^2,
       Lagrange S*d2 - P^2 = 1, A* := S - P = 1/d2 - d2*rho*(1-rho),
       binder identities (p* = 2*q1 - c*d, p*-q1 = w, p*-q2 = w - d,
       A_{p*} = S - P, B_{p*} = 1), reflection identity.
  (P2) row x = 1: the b-differences 2*tau + 2*b*d2 have signs
       (>= 0 at b = -c, < 0 at b = -c-1, > 0 at b = -c+1), so the
       integer argmin is uniquely b = -c (rho > 0) or the tie
       {-c, -c+1} (rho = 0); A(1, -c) = S - P.
  (P3) rows x >= 2, ALL rho in [0,1) (no case split, no rho <= 1/2
       restriction -- this strictly generalises K2369's L4):
       with u = x*rho = m + f (m = floor(u) in [0, x-1], f = frac(u)),

         rowmin(x) - x*A* = x*(x-1)/d2 + d2*Diff/x   (EXACT),

         Diff = x*(x*rho*(1-rho) - f*(1-f))
              = (x-1)*(f - m/(x-1))^2 + m*x*(x-1-m)/(x-1)  >= 0,

       with Diff = 0 iff rho = 0.  Hence rowmin(x) > x*A* strictly
       for every x >= 2 and every rho in [0,1): the binder row wins.

Subsumption (all recomputed through the general theorem, part D):
  * metallic fwd pairs  (K2366 BAND-FWD, even n): c = 0, w = q1,
    T_plus = (T2 - tau)/2, binder (2, 0);
  * metallic mirror pairs (K2369 MIR-THIGH, odd n): c = C-1,
    w = conv_{n-2}, T_plus = (S-P)/2, binder (2, -(C+1)) in mirror
    coords; C = 1 golden now DIRECT (K2369 needed the relabel);
  * unit basis pairs (K2368 UNIT-BAND, det = -1 subclass):
    T_plus = 1/2, binders the two vertical unit neighbours.

No floats anywhere: Fraction arithmetic only.  Deterministic: seeded LCG.
"""

import json
import math
import os
import sys
from fractions import Fraction as F

CHECKS = 0
FAILS = 0
FAIL_MSGS = []


def chk(cond, msg=""):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if len(FAIL_MSGS) < 40:
            FAIL_MSGS.append(msg)


# ---------- vector helpers ----------

def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def vdot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def vsmul(k, a):
    return (k * a[0], k * a[1])


def vdet(a, b):
    return a[0] * b[1] - a[1] * b[0]


def gcd2(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def floorF(x):
    return math.floor(x)  # exact on Fraction


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next(self):
        self.s = (self.s * 1103515245 + 12345) % (2 ** 31)
        return self.s

    def rand(self, lo, hi):
        return lo + self.next() % (hi - lo + 1)


# ---------- instance ----------

class Inst:
    def __init__(self, q1, q2, tag):
        self.tag = tag
        self.q1, self.q2 = q1, q2
        self.d = vsub(q2, q1)
        assert vdet(q1, self.d) == -1, tag
        self.T2 = vdot(q1, q1)
        self.tau = vdot(q1, self.d)
        self.d2 = vdot(self.d, self.d)
        self.c = floorF(F(self.tau, self.d2))
        self.rho = F(self.tau, self.d2) - self.c
        self.w = vsub(q1, vsmul(self.c, self.d))
        self.S = vdot(self.w, self.w)
        self.P = vdot(self.w, self.d)
        self.Astar = self.S - self.P
        self.Tplus = F(self.Astar, 2)
        self.pstar = vadd(q1, self.w)  # = 2*q1 - c*d

    def A_of(self, x, b):
        return x * x * self.T2 + x * (2 * b - 1) * self.tau + b * (b - 1) * self.d2

    def A_direct(self, p):
        return vdot(vsub(p, self.q1), vsub(p, self.q2))

    def B_direct(self, p):
        d = self.d
        v = (-d[1], d[0])
        return vdot(v, vsub(p, self.q1))

    def coords(self, p):
        dd = vdet(self.q1, self.d)  # == -1
        a = vdet(p, self.d) // dd
        b = vdet(self.q1, p) // dd
        return (a, b)

    def f_of(self, p):
        return F(self.A_direct(p), 2 * self.B_direct(p))

    def binders(self):
        bs = [self.pstar]
        if self.rho == 0:
            bs.append(vadd(self.pstar, self.d))
        return bs

    def exact_rowmin(self, x):
        bstar = F(1, 2) - F(x * self.tau, self.d2)
        lo = floorF(bstar) - 2
        hi = floorF(bstar) + 3
        return min(self.A_of(x, b) for b in range(lo, hi + 1))


# ---------- metallic convergents ----------

def convs(C, upto):
    cs = {-1: (0, 1), 0: (1, 0)}
    for n in range(1, upto + 1):
        cs[n] = vadd(vsmul(C, cs[n - 1]), cs[n - 2])
    return cs


# ---------- part A: core identities ----------

def part_a(instances):
    for inst in instances:
        q1, q2, d = inst.q1, inst.q2, inst.d
        t = inst.tag
        chk(vdet(q1, d) == -1, f"{t}: det")
        chk(vdet(q1, q2) == -1, f"{t}: det(q1,q2)")
        chk(inst.T2 * inst.d2 - inst.tau ** 2 == 1, f"{t}: lagrange-q1")
        chk(inst.S * inst.d2 - inst.P ** 2 == 1, f"{t}: lagrange-w")
        chk(0 <= inst.rho < 1, f"{t}: rho-range")
        chk(inst.P == inst.rho * inst.d2, f"{t}: P=rho*d2")
        chk(inst.Astar == F(1, inst.d2) - inst.d2 * inst.rho * (1 - inst.rho),
            f"{t}: Astar-form")
        for a in range(-3, 6):
            for b in range(-3, 6):
                p = vadd(vsmul(a, q1), vsmul(b, d))
                chk(inst.coords(p) == (a, b), f"{t}: coords")
                chk(inst.B_direct(p) == a - 1, f"{t}: B=a-1")
                chk(inst.A_direct(p) == inst.A_of(a - 1, b), f"{t}: A-form")
                x = a - 1
                if x != 0:
                    lhs = inst.A_of(x, b)
                    rhs = F(x * x, inst.d2) - F(inst.d2, 4) + \
                        inst.d2 * (F(x * inst.tau, inst.d2) + b - F(1, 2)) ** 2
                    chk(lhs == rhs, f"{t}: decomposition")
        ps = inst.pstar
        chk(ps == vsub(vsmul(2, q1), vsmul(inst.c, d)), f"{t}: pstar-form")
        chk(vsub(ps, q1) == inst.w, f"{t}: pstar-q1")
        chk(vsub(ps, q2) == vsub(inst.w, d), f"{t}: pstar-q2")
        chk(inst.A_direct(ps) == inst.Astar, f"{t}: A-pstar")
        chk(inst.B_direct(ps) == 1, f"{t}: B-pstar")
        chk(inst.coords(ps) == (2, -inst.c), f"{t}: pstar-coords")
        chk(inst.A_of(1, -inst.c) == inst.Astar, f"{t}: A(1,-c)")
        pr = vsub(vadd(q1, q2), ps)
        chk(inst.A_direct(pr) == inst.A_direct(ps), f"{t}: refl-A")
        chk(inst.B_direct(pr) == -1, f"{t}: refl-B")
        chk(inst.f_of(pr) == -inst.Tplus, f"{t}: refl-f")
        for b in range(inst.c - 3, inst.c + 4):
            diff = inst.A_of(1, b + 1) - inst.A_of(1, b)
            chk(diff == 2 * inst.tau + 2 * b * inst.d2, f"{t}: row1-diff")


# ---------- part B: the Diff lemma, exact rowmin identity ----------

def part_b(instances, xmax=64):
    for inst in instances:
        t, rho = inst.tag, inst.rho
        for x in range(2, xmax + 1):
            u = x * rho
            m = floorF(u)
            f = u - m
            chk(0 <= m <= x - 1, f"{t}: m-range x={x}")
            chk(0 <= f < 1, f"{t}: f-range x={x}")
            Diff = u * (x - u) - x * f * (1 - f)
            rhs = (x - 1) * (f - F(m, x - 1)) ** 2 + \
                F(m * x * (x - 1 - m), x - 1)
            chk(Diff == rhs, f"{t}: Diff-identity x={x}")
            chk(Diff >= 0, f"{t}: Diff-nonneg x={x}")
            chk((Diff == 0) == (rho == 0), f"{t}: Diff-zero x={x}")
            rowmin = inst.exact_rowmin(x)
            eps2 = (f - F(1, 2)) ** 2
            chk(rowmin == F(x * x, inst.d2) - F(inst.d2, 4) + inst.d2 * eps2,
                f"{t}: rowmin-closed x={x}")
            gap = rowmin - x * inst.Astar
            chk(gap == F(x * (x - 1), inst.d2) + inst.d2 * Diff / x,
                f"{t}: gap-identity x={x}")
            chk(gap > 0, f"{t}: gap-positive x={x}")
            chk(gap >= F(x * (x - 1), inst.d2), f"{t}: gap-universal x={x}")


# ---------- part C: row-1 argmin and binder set ----------

def part_c(instances):
    for inst in instances:
        t = inst.tag
        bstar = F(1, 2) - F(inst.tau, inst.d2)
        lo = floorF(bstar) - 6
        hi = floorF(bstar) + 7
        vals = [(inst.A_of(1, b), b) for b in range(lo, hi + 1)]
        mn = min(v for v, _ in vals)
        arg = sorted(b for v, b in vals if v == mn)
        if inst.rho > 0:
            chk(arg == [-inst.c], f"{t}: row1-argmin {arg}")
        else:
            chk(arg == [-inst.c, -inst.c + 1], f"{t}: row1-argmin-tie {arg}")
        chk(mn == inst.Astar, f"{t}: row1-min=Astar")
        for p in inst.binders():
            chk(inst.A_direct(p) == inst.Astar, f"{t}: binder-A")
            chk(inst.B_direct(p) == 1, f"{t}: binder-B")


# ---------- part D: subsumption + published cross-walks ----------

def part_d(data_dir):
    # D1: metallic mirror instances (K2369) through the general theorem
    for C in range(1, 13):
        cs = convs(C, 11)
        for n in range(1, 12, 2):
            q1 = vsub(cs[n], cs[n - 1])
            q2 = cs[n]
            inst = Inst(q1, q2, f"mir-C{C}-n{n}")
            chk(inst.w == cs[n - 2], f"mir-C{C}-n{n}: w=conv(n-2)")
            chk(inst.c == C - 1, f"mir-C{C}-n{n}: c=C-1")
            # binder in mirror coords (q2, d) = (conv_n, conv_{n-1}):
            # p* = 2*q2 - (c+2)*d
            chk(inst.pstar == vsub(vsmul(2, q2), vsmul(inst.c + 2, inst.d)),
                f"mir-C{C}-n{n}: mirror-coords")
    # D2: metallic fwd instances (K2366) through the general theorem
    for C in range(1, 13):
        cs = convs(C, 10)
        for n in range(2, 11, 2):
            q1 = cs[n - 1]
            q2 = vadd(cs[n - 1], cs[n])
            inst = Inst(q1, q2, f"fwd-C{C}-n{n}")
            chk(inst.c == 0, f"fwd-C{C}-n{n}: c=0")
            chk(inst.w == q1, f"fwd-C{C}-n{n}: w=q1")
            chk(inst.S == inst.T2 and inst.P == inst.tau,
                f"fwd-C{C}-n{n}: S,P")
            chk(inst.Tplus == F(inst.T2 - inst.tau, 2),
                f"fwd-C{C}-n{n}: Tplus=(T2-tau)/2")
            chk(inst.coords(inst.pstar) == (2, 0), f"fwd-C{C}-n{n}: (2,0)")
    # D3: metallic bwd instances are basis pairs too (generic check)
    for C in range(1, 9):
        cs = convs(C, 6)
        for n in range(2, 7, 2):
            q1 = vsub(cs[n - 1], cs[n])
            q2 = cs[n - 1]
            inst = Inst(q1, q2, f"bwd-C{C}-n{n}")
            chk(inst.Tplus == F(inst.S - inst.P, 2), f"bwd-C{C}-n{n}: Tplus")
    # D4: unit basis pairs (K2368 overlap: det = -1 subclass)
    for tt in range(-5, 6):
        q1 = (tt, 1)
        q2 = (tt + 1, 1)
        inst = Inst(q1, q2, f"unit-t{tt}")
        chk(inst.rho == 0, f"unit-t{tt}: rho=0")
        chk(inst.Tplus == F(1, 2), f"unit-t{tt}: Tplus=1/2")
        chk(sorted(inst.binders()) == sorted([(tt, 2), (tt + 1, 2)]),
            f"unit-t{tt}: vertical binders")
    # D5: cross-walk the 44 published mirror rows (K2369 data, verbatim)
    with open(os.path.join(data_dir, "expected-mir-44.json")) as fh:
        mir44 = json.load(fh)
    for row in mir44["rows"]:
        C, n = row["c"], row["n"]
        cs = convs(C, 11)
        q1 = vsub(cs[n], cs[n - 1])
        q2 = cs[n]
        inst = Inst(q1, q2, f"mir44-C{C}-n{n}")
        chk(inst.Tplus == F(row["t_high"][0], row["t_high"][1]),
            f"mir44-C{C}-n{n}: t_high")
        chk(F(-vdot(q1, q2), 2) == F(row["t_low"][0], row["t_low"][1]),
            f"mir44-C{C}-n{n}: t_low (K2366 origin edge)")
        pred = [[2, -(inst.c + 2)]]
        if inst.rho == 0:
            pred.append([2, -(inst.c + 1)])
        chk(sorted(row["amax_hi"]) == sorted(pred),
            f"mir44-C{C}-n{n}: amax_hi {row['amax_hi']} vs {pred}")
    # D6: cross-walk the 68 published fwd rows (K2366 band-log, verbatim)
    with open(os.path.join(data_dir, "fwd-68.json")) as fh:
        fwd68 = json.load(fh)
    for row in fwd68:
        C, n = row["c"], row["n"]
        cs = convs(C, max(n, 2))
        q1 = cs[n - 1]
        q2 = vadd(cs[n - 1], cs[n])
        inst = Inst(q1, q2, f"fwd68-C{C}-n{n}")
        chk(inst.Tplus == F(row["t_high"][0], row["t_high"][1]),
            f"fwd68-C{C}-n{n}: t_high")
        chk(F(-(inst.T2 + inst.tau), 2) == F(row["t_low"][0], row["t_low"][1]),
            f"fwd68-C{C}-n{n}: t_low (K2366 origin edge)")
        chk(inst.coords(inst.pstar) == (2, 0), f"fwd68-C{C}-n{n}: (2,0)")
    # D7: C=1 golden mirror rows now DIRECT (no relabel), flagged
    for n in (3, 5, 7, 9, 11):
        cs = convs(1, 11)
        q1 = vsub(cs[n], cs[n - 1])
        q2 = cs[n]
        inst = Inst(q1, q2, f"gold-n{n}")
        chk(inst.c == 0 and inst.rho > 0, f"gold-n{n}: direct")
        chk(inst.Tplus == F(inst.S - inst.P, 2), f"gold-n{n}: Tplus")
    return len(mir44["rows"]), len(fwd68)


# ---------- part E: domain-independence demo ----------

def part_e(sel, R=30):
    for inst in sel:
        t = inst.tag
        pts = [(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
        binders = inst.binders()
        for p in binders:
            chk(max(abs(p[0]), abs(p[1])) <= R, f"{t}: binder in box")
        refl = [vsub(vadd(inst.q1, inst.q2), p) for p in binders]
        for p in refl:
            chk(max(abs(p[0]), abs(p[1])) <= R, f"{t}: refl binder in box")
        fpos = [inst.f_of(p) for p in pts if inst.B_direct(p) > 0]
        fmin = min(fpos)
        chk(fmin == inst.Tplus, f"{t}: box-min==Tplus ({fmin})")
        bset = set(binders)
        fmin2 = min(inst.f_of(p) for p in pts
                    if inst.B_direct(p) > 0 and p not in bset)
        chk(fmin2 > inst.Tplus, f"{t}: box-min-wo-binder > Tplus")
        fmin3 = min(inst.f_of(p) for p in pts if inst.B_direct(p) >= 3)
        chk(fmin3 > inst.Tplus, f"{t}: rows-x>=3 min > Tplus")
        fneg = [inst.f_of(p) for p in pts if inst.B_direct(p) < 0]
        fmax = max(fneg)
        chk(fmax == -inst.Tplus, f"{t}: box-max-B<0 == -Tplus")
        rset = set(refl)
        fmax2 = max(inst.f_of(p) for p in pts
                    if inst.B_direct(p) < 0 and p not in rset)
        chk(fmax2 < -inst.Tplus, f"{t}: box-max-wo-refl < -Tplus")


# ---------- instance families ----------

def build_instances():
    instances = []
    # metallic mirror (K2369 family)
    for C in range(1, 13):
        cs = convs(C, 11)
        for n in range(1, 12, 2):
            q1 = vsub(cs[n], cs[n - 1])
            instances.append(Inst(q1, cs[n], f"mir-C{C}-n{n}"))
    # metallic fwd (K2366 family)
    for C in range(1, 13):
        cs = convs(C, 10)
        for n in range(2, 11, 2):
            q1 = cs[n - 1]
            instances.append(Inst(q1, vadd(q1, cs[n]), f"fwd-C{C}-n{n}"))
    # metallic bwd (K2366 family)
    for C in range(1, 9):
        cs = convs(C, 6)
        for n in range(2, 7, 2):
            q1 = vsub(cs[n - 1], cs[n])
            instances.append(Inst(q1, cs[n - 1], f"bwd-C{C}-n{n}"))
    # unit basis pairs
    for tt in range(-5, 6):
        instances.append(Inst((tt, 1), (tt + 1, 1), f"unit-t{tt}"))
    # slope family q1=(1,0), d=(k,-1)
    for k in range(-5, 6):
        q1 = (1, 0)
        d = (k, -1)
        instances.append(Inst(q1, vadd(q1, d), f"slope-k{k}"))
    # high-rho family: small basis pairs with rho > 1/2 (deterministic)
    cnt = 0
    for q1x in range(-6, 7):
        for q1y in range(-6, 7):
            if gcd2(q1x, q1y) != 1 or (q1x, q1y) == (0, 0):
                continue
            for dx in range(-6, 7):
                for dy in range(-6, 7):
                    if gcd2(dx, dy) != 1 or (dx, dy) == (0, 0):
                        continue
                    if q1x * dy - q1y * dx != -1:
                        continue
                    q1 = (q1x, q1y)
                    q2 = (q1x + dx, q1y + dy)
                    inst = Inst(q1, q2, f"hi-q{q1x}{q1y}-d{dx}{dy}")
                    if inst.rho > F(1, 2):
                        instances.append(inst)
                        cnt += 1
                        if cnt >= 40:
                            break
                if cnt >= 40:
                    break
            if cnt >= 40:
                break
        if cnt >= 40:
            break
    # seeded random basis pairs
    rng = LCG(20261215)
    made = 0
    while made < 400:
        d = (rng.rand(-6, 6), rng.rand(-6, 6))
        if gcd2(d[0], d[1]) != 1:
            continue
        cands = []
        for qx in range(-8, 9):
            for qy in range(-8, 9):
                if (qx, qy) == (0, 0):
                    continue
                if qx * d[1] - qy * d[0] == -1:
                    cands.append((qx, qy))
        if not cands:
            continue
        q1 = cands[rng.next() % len(cands)]
        t = rng.rand(-2, 2)
        q1 = vadd(q1, vsmul(t, d))
        q2 = vadd(q1, d)
        if max(abs(q1[0]), abs(q1[1]), abs(q2[0]), abs(q2[1])) > 24:
            continue
        instances.append(Inst(q1, q2, f"rnd-{made}"))
        made += 1
    return instances


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    out_path = sys.argv[2] if len(sys.argv) > 2 else "output/unimod-thigh-log.json"

    instances = build_instances()
    fam_counts = {}
    for inst in instances:
        fam = inst.tag.split("-")[0]
        fam_counts[fam] = fam_counts.get(fam, 0) + 1

    pre_checks, pre_fails = CHECKS, FAILS
    part_a(instances)
    a_checks, a_fails = CHECKS - pre_checks, FAILS - pre_fails

    pre_checks, pre_fails = CHECKS, FAILS
    part_b(instances, xmax=64)
    b_checks, b_fails = CHECKS - pre_checks, FAILS - pre_fails

    pre_checks, pre_fails = CHECKS, FAILS
    part_c(instances)
    c_checks, c_fails = CHECKS - pre_checks, FAILS - pre_fails

    pre_checks, pre_fails = CHECKS, FAILS
    nmir, nfwd = part_d(data_dir)
    d_checks, d_fails = CHECKS - pre_checks, FAILS - pre_fails

    pre_checks, pre_fails = CHECKS, FAILS
    sel = []
    for inst in instances:
        if inst.tag in ("mir-C2-n3", "fwd-C1-n2", "unit-t3"):
            sel.append(inst)
    for pref in ("hi-", "rnd-"):
        for inst in instances:
            if inst.tag.startswith(pref):
                ps = inst.pstar
                pr = vsub(vadd(inst.q1, inst.q2), ps)
                if max(max(abs(ps[0]), abs(ps[1])),
                       max(abs(pr[0]), abs(pr[1]))) <= 25:
                    sel.append(inst)
                    break
    part_e(sel)
    e_checks, e_fails = CHECKS - pre_checks, FAILS - pre_fails

    result = {
        "theorem": "UNIMOD-THIGH",
        "instances": len(instances),
        "families": fam_counts,
        "part_a_identities": {"checks": a_checks, "failures": a_fails},
        "part_b_diff_lemma": {"checks": b_checks, "failures": b_fails},
        "part_c_row1_binder": {"checks": c_checks, "failures": c_fails},
        "part_d_subsumption": {
            "checks": d_checks,
            "failures": d_fails,
            "mirror44_rows": nmir,
            "fwd68_rows": nfwd,
        },
        "part_e_domain_demo": {
            "checks": e_checks,
            "failures": e_fails,
            "selected": [i.tag for i in sel],
        },
        "totals": {"checks": CHECKS, "failures": FAILS},
        "float_used": False,
        "deterministic": "LCG seed 20261215",
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(result, fh, sort_keys=True, indent=1)
        fh.write("\n")
    if FAIL_MSGS:
        print("FAILURES (first 40):")
        for msg in FAIL_MSGS:
            print("  " + msg)
    status = "UNIMODTHIGH_OK" if FAILS == 0 else "UNIMODTHIGH_FAIL"
    print(f"{status} checks={CHECKS} failures={FAILS}")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
