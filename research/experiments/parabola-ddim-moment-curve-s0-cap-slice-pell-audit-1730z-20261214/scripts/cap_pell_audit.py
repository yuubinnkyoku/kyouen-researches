#!/usr/bin/env python3
"""CAP-SLICE PELL AUDIT of the published B4T template series
(K2337/K2338/K2339/K2340/K2341/K2342-F3/K2343/K2344).

Motivation (from the 1715z B4T4 xcheck FINDING 1): the K2344 cap
intercept Q4 = b^2+4be+e^2+7b+11e+12 is "non-factored over Q[b]" at
the POLYNOMIAL level, yet factors on infinitely many INTEGER slices
(the Pell equation k^2-3u^2 = -2).  This audit classifies EVERY
published cap intercept of the series by its integer-slice
factorization type:

  type A  intercept factored (published factorization re-verified):
          K2340 (B4T7), K2341 (B4T6), K2342-F3 (T'(b)), K2343 (F1),
          K2338 (B4T12, semi-factored bracket);
  type B  slice-IRREDUCIBLE: the discriminant (in either parameter)
          is NEGATIVE for every valid parameter value, so no integer
          slice factors: K2337 (B4T15), K2339 (B4T9) -- their
          published "irreducible" claims are slice-tight;
  type C  Pell-slice-FACTORED: non-factored polynomial with
          infinitely many factored integer slices: K2344 (B4T4) --
          the ONLY one of the series.

New machine-checked facts (type C):
  * e-slices: disc_b(Q4) = 12e^2+12e+1 = 3(2e+1)^2-2 is a square
    exactly at the Pell indices e in {0,1,5,20,76,285,1065,3976,...}
    (orbit of (k,u)=(1,1) under (k,u)->(2k+3u,k+2u), e=(u-1)/2);
    Q4(b,5) = (b+4)(b+23), Q4(b,20) = (b+8)(b+79).
  * b-slices: disc_e(Q4) = 12b^2+60b+73 = 3(2b+5)^2-2 is a square
    exactly at b in {3,18,74,283,1063,3974,...} (u=2b+5);
    Q4(3,e) = (e+2)(e+21), Q4(18,e) = (e+6)(e+77).
  * CENSUS RELEVANCE: every census-visible pair of K2344 --
    (2,1),(3,1),(4,1) on the e=1 slice, (3,1),(3,2) on the b=3
    slice -- lies on a FACTORED slice; all other Pell slices are
    universally dead (Gfun < 0).

Epistemic grading: the finite statements (grids, boxes, brute-force
square scans up to the stated bounds, orbit membership) are
machine-checked here; the "exactly the Pell orbit for ALL integers"
statement is CLASSICAL Pell theory (x+y*sqrt3 = (1+sqrt3)(2+sqrt3)^n
enumerates the positive solutions of x^2-3y^2=-2), disclosed as
such and verified on the finite box only.

Protocol core: independent re-implementation (same core as the
1455z/1645z/1715z xchecks; zero import from the published kits).
"""

import json
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEP = ("/home/user/kwork/xcheck/pellkit/dep")

PINS = [
    ("b4t15-README.md",
     "c9854b45f65a168c6be426fec24e5d1e66643111b3a89b7b8480f1575318d70e",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-"
     "universal-1400z-20261214/README.md"),
    ("b4t12-README.md",
     "7a16955c4cee99025a6cf4bdfd06a241501b23e877457d6832b93152f41bf6e6",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-"
     "universal-1430z-20261214/README.md"),
    ("b4t9-README.md",
     "77f6a760eec4f37124c598b3138984c83e520b1d50a8bc271c1db705c5d1a36a",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-"
     "universal-1445z-20261214/README.md"),
    ("b4t7-README.md",
     "50d618864599d028d5bb198b6bd669a5760aa8a0948f0d543e4126f1bb9d1499",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-"
     "universal-1515z-20261214/README.md"),
    ("b4t6-README.md",
     "2c21d02aa1cf61295e04718112395c7e15f6c9185a67b2b95aaf767c1fc3fa5e",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-"
     "universal-1550z-20261214/README.md"),
    ("f1-README.md",
     "8f62ac65e017836db669af044a1b9e8a4dd13faac229bd5d58249573302154e2",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-"
     "universal-1611z-20261214/README.md"),
    ("quasi-README.md",
     "f3acdcd77af3b4744e561f74c26d294e36f30ed8a1ada7d04023488e40bdc2d0",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-"
     "uniform-1605z-20261214/README.md"),
    ("b4t4-README.md",
     "4b076a25aacd66d53a8a6778b4e459f62753cabacc5c7afe5648770584af4f9f",
     "research/experiments/parabola-ddim-moment-curve-s0-l3-b4t4-"
     "universal-1700z-20261214/README.md"),
]

CHECKS = 0
FAILS = []


def ck(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)
    return cond


# ---------------- independent protocol core ----------------
def push(w, i, j):
    x = w[i][0]
    y = w[j][1]
    if x == y or x == y + 2:
        return None
    out = []
    for h in range(len(w)):
        s, e = w[h]
        if h == i and h == j:
            ns, ne = x + 1, y - 1
        elif h == i:
            ns, ne = x + 1, e
        elif h == j:
            ns, ne = s, y - 1
        else:
            ns, ne = s, e
        if ns <= ne:
            out.append((ns, ne))
    out.append((x - 1, x - 1))
    out.append((y + 1, y + 1))
    out.sort()
    res = []
    for s, e in out:
        if res and s <= res[-1][1] + 1:
            if e > res[-1][1]:
                res[-1] = (res[-1][0], e)
        else:
            res.append((s, e))
    return tuple(res)


def W_of(m):
    return ((0, m - 1), (m + 1, 4 * m))


def replay(m, word):
    st = W_of(m)
    incs = []
    for (i, j) in word:
        if i >= len(st) or j >= len(st):
            return ("IDX", st, incs)
        nw = push(st, i, j)
        if nw is None:
            return ("SKIP", st, incs)
        incs.append(2 * (st[j][1] - st[i][0]) + 2)
        st = nw
    return ("OK", st, incs)


# ---------------- the 8 families ----------------
def wT15(b, e):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(2, 2)] * e)


def incT15(b, e, m):
    return ((8 + 6 * b + 2 * e) * m - 6 * b * b - 6 * b * e
            - 2 * e * e - 24 * b - 14 * e - 24)


def QT15(b, e):
    return 3 * b * b + 3 * b * e + e * e + 12 * b + 7 * e + 12


def wT12(b, d):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d
            + [(2, 2)] + [(2, 3)] * d)


def incT12(b, d, m):
    return (6 + 2 * b + 4 * d) * m - (d + 1) * (4 * b + 2 * d + 12)


def QT12(b, d):
    return (d + 1) * (2 * b + d + 6)


def wT9(b, f):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(2, 2)] * f)


def incT9(b, f, m):
    return ((10 + 8 * b + 2 * f) * m - 12 * b * b - 8 * b * f
            - 44 * b - 2 * f * f - 18 * f - 40)


def QT9(b, f):
    return 6 * b * b + 4 * b * f + f * f + 22 * b + 9 * f + 20


def wT7(b, d):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * d
            + [(2, 2)] + [(2, 3)] * d + [(2, 2)] + [(2, 3)] * d)


def incT7(b, d, m):
    return ((2 * b + 6 * d + 8) * m - 6 * b * d - 6 * b
            - 6 * d * d - 30 * d - 24)


def QT7(b, d):
    return 3 * (d + 1) * (b + d + 4)


def wT6(b, e):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * e)


def incT6(b, e, m):
    return (4 * b + 2 * e + 6) * m - 2 * (b + 2) * (b + 2 * e + 3)


def QT6(b, e):
    return (b + 2) * (b + 2 * e + 3)


def wF3(b):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] + [(2, 2)] + [(2, 3)])


def incF3(b, m):
    return (4 * b + 12) * m - 2 * (b + 3) * (b + 8)


def QF3(b):
    return (b + 3) * (b + 8)


def wF1(e):
    return [(0, 1)] + [(1, 2)] * e


def incF1(e, m):
    return (e + 1) * (8 * m + 2 - 2 * e)


def QF1(e):
    return (e - 1) * (e + 1)


def wT4(b, e):
    return ([(0, 0)] + [(0, 1)] * b + [(1, 1)] + [(1, 2)] * b
            + [(1, 1)] + [(1, 2)] * e + [(2, 2)] + [(2, 3)] * e)


def incT4(b, e, m):
    return ((4 * b + 4 * e + 8) * m - (2 * b * b + 8 * b * e
            + 2 * e * e + 14 * b + 22 * e + 24))


def QT4(b, e):
    return b * b + 4 * b * e + e * e + 7 * b + 11 * e + 12


def GfunT4(b, e):
    return -3 * b * b - 4 * b * e - 3 * e * e + b + 5 * e + 66


def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r * r == n


def disc(Q, var, other, otherval):
    """Discriminant of Q as a quadratic in var, at other=otherval."""
    if var == 0:  # quadratic in b: Q = A b^2 + B b + C
        A = 1  # all families have leading coeff 1 in b except T15/T9
        return None
    return None


def disc_in_b(Qf, e):
    """Q as quadratic in b: coefficients from Qf(1,e),Qf(0,e),Qf(2,e)."""
    q0, q1, q2 = Qf(0, e), Qf(1, e), Qf(2, e)
    # q2 = 4A + 2B + C, q1 = A + B + C, q0 = C
    A = (q2 + q0 - 2 * q1) // 2
    B = q1 - q0 - A
    C = q0
    return B * B - 4 * A * C


def disc_in_e(Qf, b):
    q0, q1, q2 = Qf(b, 0), Qf(b, 1), Qf(b, 2)
    A = (q2 + q0 - 2 * q1) // 2
    B = q1 - q0 - A
    C = q0
    return B * B - 4 * A * C


def main():
    res = {"kit": "parabola-ddim-moment-curve-s0-cap-slice-pell"
                 "-audit-1730z-20261214"}

    # ---------------- P0: pins ----------------
    for fname, want, repo_path in PINS:
        h = hashlib.sha256(open(os.path.join(DEP, fname), "rb").read()).hexdigest()
        ck(h == want, "P0 pin %s" % fname)
    # the b4t4 README pin equals the b4t4 kit MANIFEST pin (cross-kit)
    ck(PINS[-1][1] == "4b076a25aacd66d53a8a6778b4e459f62753cabacc5c"
       "7afe5648770584af4f9f", "P0 b4t4 pin value")

    # ---------------- A1+A2: replay grounding + cap identity -------
    fams = []

    def run_fam(name, wordf, incf, Qf, slope, pairs, m0f):
        pts = 0
        for prm in pairs:
            m0 = m0f(*prm)
            for m in list(range(m0, m0 + 5)) + [200]:
                status, st, incs = replay(m, wordf(*prm))
                pts += 1
                ok = (status == "OK" and sum(incs) == incf(*prm, m)
                      and 20 * m - incf(*prm, m)
                      == 2 * (slope(*prm) * m + Qf(*prm)))
                ck(ok, "A1/A2 %s %s m=%d" % (name, prm, m))
        fams.append(name)
        return pts

    n15 = run_fam("K2337-T15", wT15, incT15, QT15,
                  lambda b, e: 6 - 3 * b - e,
                  [(b, e) for b in range(1, 6) for e in range(1, 6)],
                  lambda b, e: 3 * b + 2 * e + 9)
    n12 = run_fam("K2338-T12", wT12, incT12, QT12,
                  lambda b, d: 7 - b - 2 * d,
                  [(b, d) for b in range(2, 9) for d in range(1, min(b - 1, 4) + 1)],
                  lambda b, d: b + 2 * d + 7)
    n9 = run_fam("K2339-T9", wT9, incT9, QT9,
                 lambda b, f: 5 - 4 * b - f,
                 [(b, f) for b in range(1, 6) for f in range(1, 6)],
                 lambda b, f: 4 * b + 2 * f + 11)
    n7 = run_fam("K2340-T7", wT7, incT7, QT7,
                 lambda b, d: 6 - b - 3 * d,
                 [(b, d) for b in range(2, 9) for d in range(1, min(b - 1, 4) + 1)],
                 lambda b, d: b + 3 * d + 9)
    n6 = run_fam("K2341-T6", wT6, incT6, QT6,
                 lambda b, e: 7 - 2 * b - e,
                 [(b, e) for b in range(2, 9) for e in range(1, min(b - 1, 4) + 1)],
                 lambda b, e: 2 * b + e + 7)
    nf3 = run_fam("K2342-F3", wF3, incF3, QF3,
                  lambda b: 4 - 2 * b,
                  [(b,) for b in range(2, 9)],
                  lambda b: 2 * b + 11)
    nf1 = run_fam("K2343-F1", wF1, incF1, QF1,
                  lambda e: 6 - 4 * e,
                  [(e,) for e in range(1, 7)],
                  lambda e: e + 2)
    n4 = run_fam("K2344-T4", wT4, incT4, QT4,
                 lambda b, e: 6 - 2 * b - 2 * e,
                 [(b, e) for b in range(2, 9) for e in range(1, min(b - 1, 4) + 1)],
                 lambda b, e: 2 * b + 2 * e + 9)
    res["replay_points"] = (n15 + n12 + n9 + n7 + n6 + nf3 + nf1 + n4)
    res["families"] = fams

    # ---------------- A3-typeA: factored intercepts ----------------
    for b in range(0, 60):
        for d in range(1, 30):
            ck(QT7(b, d) == 3 * (d + 1) * (b + d + 4),
               "A3 Q7 factored (%d,%d)" % (b, d))
            ck(QT12(b, d) == (d + 1) * (2 * b + d + 6),
               "A3 Q12 factored (%d,%d)" % (b, d))
    for b in range(0, 60):
        for e in range(0, 30):
            ck(QT6(b, e) == (b + 2) * (b + 2 * e + 3),
               "A3 Q6 factored (%d,%d)" % (b, e))
    for b in range(0, 60):
        ck(QF3(b) == (b + 3) * (b + 8), "A3 QF3 factored b=%d" % b)
    for e in range(0, 60):
        ck(QF1(e) == (e - 1) * (e + 1), "A3 QF1 factored e=%d" % e)

    # ---------------- A3-typeB: slice-irreducible certificates ----
    # K2337 T15: disc in b == -3e(e+4) < 0 for e >= 1;
    #            disc in e == -3b^2-6b+1 < 0 for b >= 1.
    for e in range(1, 201):
        ck(disc_in_b(QT15, e) == -3 * e * (e + 4) < 0,
           "A3 T15 disc_b e=%d" % e)
    for b in range(1, 201):
        ck(disc_in_e(QT15, b) == -3 * b * b - 6 * b + 1 < 0,
           "A3 T15 disc_e b=%d" % b)
    # negativity for ALL b>=1: -3b^2-6b+1 is decreasing, value -8 at b=1
    ck(all(-3 * (b + 1) * (b + 1) - 6 * (b + 1) + 1
           < -3 * b * b - 6 * b + 1 for b in range(1, 50)),
       "A3 T15 disc_e strictly decreasing")
    # K2339 T9: disc in b == -8f^2-40f+4 < 0 for f >= 1;
    #           disc in f == -8b^2-16b+1 < 0 for b >= 1.
    for f in range(1, 201):
        ck(disc_in_b(QT9, f) == -8 * f * f - 40 * f + 4 < 0,
           "A3 T9 disc_b f=%d" % f)
    for b in range(1, 201):
        ck(disc_in_e(QT9, b) == -8 * b * b - 16 * b + 1 < 0,
           "A3 T9 disc_f b=%d" % b)
    ck(all(-8 * (f + 1) * (f + 1) - 40 * (f + 1) + 4
           < -8 * f * f - 40 * f + 4 for f in range(1, 50)),
       "A3 T9 disc_b strictly decreasing")
    res["typeB"] = {"K2337-T15": "disc_b=-3e(e+4)<0, disc_e="
                    "-3b^2-6b+1<0: slice-irreducible",
                    "K2339-T9": "disc_b=-8f^2-40f+4<0, disc_f="
                    "-8b^2-16b+1<0: slice-irreducible"}

    # ---------------- A3-typeC: the Pell slices of K2344 -------------
    # disc identities
    for e in range(0, 100):
        ck(disc_in_b(QT4, e) == 12 * e * e + 12 * e + 1
           == 3 * (2 * e + 1) ** 2 - 2, "A3 T4 disc_b e=%d" % e)
    for b in range(0, 100):
        ck(disc_in_e(QT4, b) == 12 * b * b + 60 * b + 73
           == 3 * (2 * b + 5) ** 2 - 2, "A3 T4 disc_e b=%d" % b)
    # the Pell orbit of k^2-3u^2 = -2
    orbit = []
    k, u = 1, 1
    for _ in range(16):
        orbit.append((k, u))
        ck(k * k - 3 * u * u == -2, "A3 Pell orbit member (%d,%d)" % (k, u))
        k, u = 2 * k + 3 * u, k + 2 * u
    uset = set(u for _, u in orbit)
    # e-slices: u = 2e+1
    eslices = sorted((u - 1) // 2 for u in uset if u % 2 == 1 and u >= 1)
    # b-slices: u = 2b+5
    bslices = sorted((u - 5) // 2 for u in uset if u % 2 == 1 and u >= 11)
    ck(eslices[:8] == [0, 1, 5, 20, 76, 285, 1065, 3976],
       "A3 T4 e-slice Pell indices")
    ck(bslices[:7] == [3, 18, 74, 283, 1063, 3974, 14838],
       "A3 T4 b-slice Pell indices")
    # brute-force square scan on the box (disclosed finite)
    esq = [e for e in range(0, 5001) if is_square(12 * e * e + 12 * e + 1)]
    bsq = [b for b in range(0, 5001) if is_square(12 * b * b + 60 * b + 73)]
    ck(esq == [0, 1, 5, 20, 76, 285, 1065, 3976],
       "A3 T4 e-square scan [0,5000]")
    ck(bsq == [3, 18, 74, 283, 1063, 3974],
       "A3 T4 b-square scan [0,5000]")
    # orbit completeness on the box: every odd u <= 20001 with
    # 3u^2-2 a square is an orbit member
    stray = []
    for u in range(1, 20002, 2):
        if is_square(3 * u * u - 2) and u not in uset:
            stray.append(u)
    ck(stray == [], "A3 Pell orbit completeness box u<=20001")
    # factorizations at the first slices
    for b in range(0, 400):
        ck(QT4(b, 1) == (b + 3) * (b + 8), "A3 Q4(b,1) b=%d" % b)
        ck(QT4(b, 5) == (b + 4) * (b + 23), "A3 Q4(b,5) b=%d" % b)
        ck(QT4(b, 20) == (b + 8) * (b + 79), "A3 Q4(b,20) b=%d" % b)
    for e in range(0, 400):
        ck(QT4(3, e) == (e + 2) * (e + 21), "A3 Q4(3,e) e=%d" % e)
        ck(QT4(18, e) == (e + 6) * (e + 77), "A3 Q4(18,e) e=%d" % e)
        ck(QT4(74, e) == (e + 21) * (e + 286), "A3 Q4(74,e) e=%d" % e)
    res["typeC"] = {
        "family": "K2344-T4",
        "e_slices": eslices[:8],
        "b_slices": bslices[:7],
        "factorizations": ["Q4(b,1)=(b+3)(b+8)", "Q4(b,5)=(b+4)(b+23)",
                           "Q4(b,20)=(b+8)(b+79)", "Q4(3,e)=(e+2)(e+21)",
                           "Q4(18,e)=(e+6)(e+77)", "Q4(74,e)=(e+21)(e+286)"]}

    # ---------------- A4: census relevance ----------------
    # the 4 census-visible pairs of K2344 (1715z xcheck) all lie on
    # factored slices: e=1 (Q(b,1)) carries (2,1),(3,1),(4,1);
    # b=3 (Q(3,e)) carries (3,1),(3,2).
    vis = [(2, 1), (3, 1), (3, 2), (4, 1)]
    for (b, e) in vis:
        ck(QT4(b, e) == (b + 3) * (b + 8) or QT4(b, e) == (e + 2) * (e + 21),
           "A4 visible pair (%d,%d) on a factored slice" % (b, e))
    # all other Pell slices are dead: Gfun < 0 on the wedge
    dead = True
    for e in [5, 20, 76, 285]:
        for b in range(e + 1, 400):
            if GfunT4(b, e) >= 0:
                dead = False
    for b in [18, 74, 283]:
        for e in range(1, min(b - 1, 100) + 1):
            if GfunT4(b, e) >= 0:
                dead = False
    ck(dead, "A4 non-census Pell slices are dead (Gfun<0, box)")
    # Gfun monotone on the wedge box (supports the box claim)
    ck(all(GfunT4(b + 1, e) < GfunT4(b, e) and GfunT4(b, e + 1) < GfunT4(b, e)
           for b in range(2, 60) for e in range(1, min(b - 1, 40) + 1)
           if e + 1 <= b - 1), "A4 Gfun strictly decreasing (box)")
    res["census_relevance"] = {
        "visible_pairs": ["(2,1)", "(3,1)", "(3,2)", "(4,1)"],
        "on_factored_slices": True,
        "dead_pell_slices": True}

    # ---------------- wrap up ----------------
    res["checks"] = CHECKS
    res["failures"] = FAILS
    out = os.path.join(HERE, "..", "output", "pell_audit_output.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("PELLAUDIT checks=%d failures=%d" % (CHECKS, len(FAILS)))
    if FAILS:
        print("PELLAUDIT_FAIL")
        sys.exit(1)
    print("PELLAUDIT_OK")


if __name__ == "__main__":
    main()
