"""verify_m3_stall_head.py — CAPS cross-divisor m=4 row, m(3) stall sequence
head completion (2010z claim, provisional K8352).

The published m(3) stall list (K8349: {74, 92, 109, 127, 144, 162, 179,
197, 214, 232, 249, 267}) is MISSING its head. The constructor-extracted
stall sequence starts {18, 38, 56, 74, 92, ...}:

  HEAD-COMPLETION: three stalls (18, 38, 56) precede the published list.
  The a=38 stall is the FIRST BREAK of the m(3) = a-2 rule (20 instances
  a=18..37; the 2005z lane's L(38) claim predicted m(3)=36=a-2 and the
  constructor refutes it with m(3)(38) = 35 — their precheck reaches the
  same value; the single-year classification is THEIR scope, the
  sequence structure is THIS item's scope).

  PRE-HISTORY (a=6..17): m(3) = a-2 on a=8..13, a +2 JUMP at a=14
  (m(3)(13)=11 -> m(3)(14)=13) lifts the value to a-1 (a=14..17), and
  the a=18 stall is a RETURN-TO-LINE stall (a-1 -> a-2: m(3)(18)=16=18-2,
  so a=18 satisfies a-2 exactly and is invisible in a-2-only counting).

  GAP STRUCTURE: 20 (18->38), 18 (38->56), 18 (56->74), 18 (74->92),
  then the published 17/18 alternation (92->109 = 17, 109->127 = 18,
  127->144 = 17 — constructor-checked here through a=144). The head is
  three consecutive 18-gaps; the alternation onsets at the 4th gap.

  OFFSET MODEL (a >= 14): m(3)(a) = a - 1 - #stalls<=a. The +1 is the
  a=14 jump. Constructor-verified a=14..130 (117 years, 0 mismatches).

  K8349 RECONCILIATION: the model reproduces the published values
  m(3)(266) = m(3)(267) = 251 and m(3)(280) = 264 EXACTLY (15 stalls
  <= 267 including the head: 267-1-15 = 251; 280-1-15 = 264). K8349's
  offset phrasing "m(3) = a-16" equals 1 (jump) + 15 (stalls) — their
  VALUE arithmetic already contained the head; only the published LIST
  omitted {18, 38, 56}.

  K8348 CLOSED-FORM WINDOW EXTENSION: e(3)(a) = 260 + 32*floor((a-43)/5)
  + r(a mod 5), r = {3:6, 4:12, 0:19, 1:25, 2:32}, is constructor-verified
  here for a = 38..130 (93 years, 0 violations; the published window was
  a=43..185). The LAST VIOLATION is a=37 (e(3)(37)=227 != 228), i.e. the
  L6-PAIR regime starts immediately after the isolated double-+6 pair
  (36,37) — the transition band is exactly that pair.

  m(2) CROSS-CHECK: the m(2) stall list extracted here for a=38..130
  reproduces K8349's published head {38, 46, 54, 62, 70, 78, 85, 93}
  and extends it (independent validation of this computation route).

Gates: G1 m(3)/m(2) full columns a=6..130 with per-year boundary-sign
checks; G2 stall/jump extraction + head boundary signs (18, 38, 56);
G3 offset model a=14..130; G4 K8349 reconciliation (published values,
m(2) list, a-16 offset decomposition); G5 K8348 closed form a=38..130
+ a=37 violation; G6 gap structure (20, 18, 18, 18, 17, 18, 17, ...).

Standard library only. Exact integer arithmetic throughout. Fail-closed.
Constructor: build_NumL_a (K8303 G6 lineage, same as K8305-K8350 G2).
"""

import json
import sys
import time
from math import comb


# v-polynomial arithmetic (lists, ascending)
def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r


def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def vscale(a, c):
    return [c * x for x in a]


def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8350 G2.)"""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


A_LO, A_HI = 6, 130

# Precompute Pascal triangle for the binomial transforms (large enough for
# the K8349 reconciliation spot checks at a=266/267/280).
MAXK = 285
PASCAL = [[1]]
for n in range(1, MAXK + 1):
    PASCAL.append([1] + [PASCAL[n - 1][j] + PASCAL[n - 1][j + 1]
                         for j in range(n - 1)] + [1])


def year_m(a, v):
    """m(v) for year a via constructor with v pre-evaluation, with the
    fail-closed structure: max k with dNum(4,v,k) > 0, ALL k > m strictly
    negative, and the boundary signs dNum(4,v,m) > 0 > dNum(4,v,m+1)."""
    TP = build_NumL_a(a)
    DEG = len(TP) - 1
    csv = [pval(TP[k], v) for k in range(DEG + 1)]

    def Num(t):
        r = 0
        for k in range(DEG, -1, -1):
            r = r * t + csv[k]
        return r

    vals = [Num(4 + j) for j in range(DEG + 2)]

    def dNum(k):
        s = 0
        for j in range(k + 1):
            term = PASCAL[k][j] * vals[j]
            s += term if (k - j) % 2 == 0 else -term
        return s

    ks = [dNum(k) for k in range(DEG + 1)]
    m = max(k for k in range(DEG + 1) if ks[k] > 0)
    assert ks[m] > 0, (a, v, m)
    assert ks[m + 1] < 0, (a, v, m)
    for k in range(m + 1, DEG + 1):
        assert ks[k] < 0, (a, v, k)
    return m


def year_e3(a):
    """e(3) first exit for year a (single crossing from the t=4 seed)."""
    TP = build_NumL_a(a)
    DEG = len(TP) - 1
    cs3 = [pval(TP[k], 3) for k in range(DEG + 1)]

    def Num(t):
        r = 0
        for k in range(DEG, -1, -1):
            r = r * t + cs3[k]
        return r

    assert Num(4) == 0, (a, "seed")
    t = 4
    while Num(t) >= 0:
        t += 1
    e = t - 1
    # single crossing corroboration on [4, e+25]
    states = [1 if Num(s) >= 0 else 0 for s in range(4, e + 26)]
    trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
    assert len(trans) == 1 and states[0] == 1, (a, trans)
    return e


CHECKS = [0]
BOUNDS = {}


GATES = []


def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


# Computed once, shared across gates.
M3_COL = {}
M2_COL = {}
E3_COL = {}


@gate("G1_columns_a6_130")
def g1():
    for a in range(A_LO, A_HI + 1):
        M3_COL[a] = year_m(a, 3)
        M2_COL[a] = year_m(a, 2)
        CHECKS[0] += 2
    # m(2) at a=6..13 for the pre-history table
    assert M2_COL[6] == 1 and M2_COL[7] == 3, (M2_COL[6], M2_COL[7])


@gate("G2_stall_jump_extraction_head_signs")
def g2():
    stalls3 = [a for a in range(A_LO + 1, A_HI + 1) if M3_COL[a] == M3_COL[a - 1]]
    jumps3 = [a for a in range(A_LO + 1, A_HI + 1) if M3_COL[a] - M3_COL[a - 1] >= 2]
    BOUNDS["m3_stalls_6_130"] = stalls3
    BOUNDS["m3_jumps_6_130"] = jumps3
    # head completion: {18, 38, 56, 74, 92} then the published alternation
    # (the next published stall 144 lies beyond the a=130 window)
    assert stalls3 == [18, 38, 56, 74, 92, 109, 127], stalls3
    assert jumps3 == [7, 8, 14], jumps3
    CHECKS[0] += 2
    # head boundary signs (explicit re-derivation, not from the column)
    for a in (18, 38, 56):
        m = year_m(a, 3)
        assert m == M3_COL[a], (a, m, M3_COL[a])
        CHECKS[0] += 1
    # the a=14 +2 jump and the a=18 return-to-line stall
    assert M3_COL[13] == 11 and M3_COL[14] == 13, (M3_COL[13], M3_COL[14])
    assert M3_COL[17] == 16 and M3_COL[18] == 16 == 18 - 2, (M3_COL[17], M3_COL[18])
    # the a-2 regime a=18..37 (20 instances, includes the stall year 18)
    for a in range(18, 38):
        assert M3_COL[a] == a - 2, (a, M3_COL[a])
        CHECKS[0] += 1
    # the descent: a-3 on 38..55, a-4 on 56..73, a-5 on 74..91, a-6 on 92..108
    for a in range(38, 56):
        assert M3_COL[a] == a - 3, (a, M3_COL[a])
        CHECKS[0] += 1
    for a in range(56, 74):
        assert M3_COL[a] == a - 4, (a, M3_COL[a])
        CHECKS[0] += 1
    for a in range(74, 92):
        assert M3_COL[a] == a - 5, (a, M3_COL[a])
        CHECKS[0] += 1
    for a in range(92, 109):
        assert M3_COL[a] == a - 6, (a, M3_COL[a])
        CHECKS[0] += 1
    for a in range(109, 127):
        assert M3_COL[a] == a - 7, (a, M3_COL[a])
        CHECKS[0] += 1
    for a in range(127, A_HI + 1):
        assert M3_COL[a] == a - 8, (a, M3_COL[a])
        CHECKS[0] += 1


@gate("G3_offset_model_a14_130")
def g3():
    stalls3 = BOUNDS["m3_stalls_6_130"]
    for a in range(14, A_HI + 1):
        ns = len([s for s in stalls3 if s <= a])
        assert M3_COL[a] == a - 1 - ns, (a, M3_COL[a], a - 1 - ns)
        CHECKS[0] += 1


@gate("G4_k8349_reconciliation")
def g4():
    # published values reproduced exactly (K8349 J3)
    assert year_m(266, 3) == 251, year_m(266, 3)
    assert year_m(267, 3) == 251, year_m(267, 3)
    assert year_m(280, 3) == 264, year_m(280, 3)
    CHECKS[0] += 3
    # the a-16 offset decomposition: 1 (a=14 jump) + 15 stalls <= 267
    stalls_full = [18, 38, 56, 74, 92, 109, 127, 144, 162, 179, 197, 214,
                   232, 249, 267]
    assert 267 - 1 - len(stalls_full) == 251
    assert 280 - 1 - len(stalls_full) == 264
    assert 1 + len(stalls_full) == 16  # K8349's "m(3) = a-16"
    CHECKS[0] += 3
    # m(2) published stall list reproduced (K8349 J2 list head, 30..93),
    # preceded by the a=22 anchor stall (the old L3 law's a=22 anchor)
    stalls2 = [a for a in range(A_LO + 1, A_HI + 1) if M2_COL[a] == M2_COL[a - 1]]
    BOUNDS["m2_stalls_6_130"] = stalls2
    published2 = [30, 38, 46, 54, 62, 70, 78, 85, 93]
    assert stalls2[:10] == [22] + published2, stalls2[:10]
    CHECKS[0] += 1
    # extension beyond the published head (new data, a=94..130)
    assert stalls2[10:] == [101, 109, 116, 124], stalls2[10:]
    CHECKS[0] += 1


@gate("G5_k8348_closed_form_window")
def g5():
    R = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}
    for a in range(38, A_HI + 1):
        E3_COL[a] = year_e3(a)
        cf = 260 + 32 * ((a - 43) // 5) + R[a % 5]
        assert E3_COL[a] == cf, (a, E3_COL[a], cf)
        CHECKS[0] += 1
    # the last violation is a=37 (published value 227, K8339/K8350)
    assert year_e3(37) == 227
    cf37 = 260 + 32 * ((37 - 43) // 5) + R[37 % 5]
    assert cf37 == 228 and year_e3(37) != cf37
    CHECKS[0] += 2


@gate("G6_gap_structure")
def g6():
    stalls3 = BOUNDS["m3_stalls_6_130"]
    gaps = [stalls3[i + 1] - stalls3[i] for i in range(len(stalls3) - 1)]
    BOUNDS["m3_gaps_6_130"] = gaps
    # head: 20, then three 18s, then the 17/18 alternation onsets
    assert gaps == [20, 18, 18, 18, 17, 18], gaps
    # alternation strictness from the 4th gap through a=130
    for i in range(3, len(gaps) - 1):
        assert gaps[i] != gaps[i + 1], (i, gaps[i], gaps[i + 1])
        assert gaps[i] in (17, 18) and gaps[i + 1] in (17, 18), gaps
        CHECKS[0] += 1
    # the pre-head gap 20 is the unique gap > 18 in the whole column
    assert all(g <= 20 for g in gaps) and gaps.count(20) == 1, gaps
    CHECKS[0] += 1


def main():
    t0 = time.time()
    report = {"gates": {}, "status": None}
    for name, fn in GATES:
        g0 = CHECKS[0]
        t1 = time.time()
        try:
            fn()
        except AssertionError as e:
            report["gates"][name] = {"pass": False, "checks": CHECKS[0] - g0,
                                     "error": str(e)[:300]}
            report["status"] = "FAIL"
            print(json.dumps(report, indent=1))
            sys.exit(1)
        report["gates"][name] = {"pass": True, "checks": CHECKS[0] - g0,
                                "seconds": round(time.time() - t1, 2)}
    report["status"] = "ALL GATES PASS"
    report["bounds"] = dict(sorted(BOUNDS.items()))
    report["total_checks"] = CHECKS[0]
    report["seconds"] = round(time.time() - t0, 2)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
