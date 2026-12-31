#!/usr/bin/env python3
"""verify_exitL7_quadratic.py — CAPS cross-divisor m=4 row L(7)=(7,1), d=2 side:
the THIRD-INTEGER QUADRATIC EXIT theorem. L(7) is the first shape with exit
coefficient 2/3: e(v) = floor((2v^2+2v+21)/3) for all v >= 10 (delta = 0),
finite corrections delta = 2 (v∈{2,3}), 1 (v∈{4,5,6,8,9}), 0 (v=7).

THEOREM EXITL7-Q (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L7) = 18 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-7)C(N-1,t-1)
            - 2C(N-7,t) - (t-1)C(N-7,t-1)                (raw, 3 base levels)
    V*D* = C(N-7,t-1)*NumL7 + 18*D*,  D* = t(tv)(tv-1)(tv-2)(tv-3)(tv-4)(tv-5) > 0
    NumL7 = -(3v^2+3v+1)^2 t^8 + (6v^6+18v^5+90v^4+270v^3+297v^2+145v+28)t^7
          - (108v^5+387v^4+1386v^3+2202v^2+1389v+322)t^6
          + (816v^4+3168v^3+7533v^2+6691v+1960)t^5
          - (3384v^3+12075v^2+16881v+6769)t^4 + (8106v^2+20956v+13132)t^3
          - (10236v+13068)t^2 + 5040t                       (degree 8 in t)

  (a) Lemma U7 (single crossing, v >= 9): d_k(v) := D^k NumL7(4,v) > 0 for
      k = 0..7, all v >= 9 (per-term scale bounds, nb <= 9); D^8 NumL7 =
      -40320(3v^2+3v+1)^2 < 0 (constant). Ascending cascade: D^7 linear
      decreasing with d_7 > 0 at t=4 => single crossing; D^6 increasing-then-
      decreasing from d_6 > 0 => single crossing; ... => NumL7 single-peaked,
      single zero crossing => NumL7 >= 0 ⟺ [4, e_num(v)] for v >= 9.
  (b) Lemma E7 (endpoints, v >= 10): per residue r∈{0,1,2}, v = 3m+r,
      m >= m0(r) (m0 = 4 for r=0, 3 for r∈{1,2}), e_r = (2v^2+2v+c_r)/3 with
      c_r = 21 (r∈{0,2}), 20 (r=1):
      E'_r(m) = 3^8 NumL7(e_r(3m+r), 3m+r) > 0,
      F'_r(m) = 3^8 NumL7(e_r(3m+r)+1, 3m+r) < 0 — degree-18 polynomials in m,
      per-term scale bounds (nb <= 24), exact integer spot identities.
      => the single crossing is at e_r(v)+1 => e(v) = e_r(v) for v >= 10.
  (c) Finite classes v ∈ [2,9]: direct Num scans on [4, nb_tail(v)] with
      nb_tail from per-term negative-tail bound (nb <= 69): Num >= 0 ⟺ [4,e],
      e ∈ {9,13,19,26,34,44,54,66}.
  (d) Lemma R7 (sign-transfer chain): C(N-7,t-1) > 18*D* for t >= 25, v >= 2.
      Base t=25: grid v∈[2,8]; v >= 9: C(25(v+1)-7,24) >= v^24 > 109863281250*v^6
      >= 18*D*(25,v) (since 9^18 > 109863281250). Step: R(t+1) >= R(t) *
      (tv-6)t^6/((t+1)(t+2)^6) >= R(t) since (2t-6)t^6 >= (t+1)(t+2)^6 for
      t >= 20 (H(t) = 2t^7-6t^6-(t+1)(t+2)^6 >= 0, per-term bound nb = 20).
      Then: Num >= 0 => V = (C*Num + 18D*)/D* >= 18 >= 1 (below);
      Num <= -1 + chain => V*D* <= -C + 18D* < 0 (not below).
  Assembly: below ⟺ 4 <= t <= e(v) for all v >= 2, e(v) as claimed.

Gates (fail-closed):
  G1  engine regression + raw 3-level form match.
  G2  Pascal identity grid + NumL7 closed form + D^8 constant + t^8 lead.
  G3  U7: d_k identities + universal positivity (v >= 9) + step identity +
      cascade corroboration.
  G4  E7: endpoint m-polynomials: spot identities + universal signs + grids.
  G5  R7: base grid + crude bound + H(t) + per-factor step + assembled grid.
  G6  assembly: finite classes, formula == bisection (Num level v=10..200,
      V level v=10..60), contiguity, engine end-to-end, B-level.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below ⟺ B < Phi(5) ⟺ V >= 1 (proposition delta_5).
"""
import json
import sys
import time
from math import comb

def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

# ------------------------------------------------ engine (K8300 kit) --------
def raw_S(rows, t):
    D = [r for r in rows if r <= t - 1]
    h = sum(1 for r in rows if r == t)
    d = len(D)
    if d == 0:
        return None
    k = sum(rows)
    total = 0
    for r in D:
        total += 2 * C(k - r, t) + r * C(k - r, t - 1) - 2 * h
    total += sum(D)
    return total

def B_of(rows, t):
    S = raw_S(rows, t)
    if S is None:
        return None
    d = sum(1 for r in rows if r <= t - 1)
    return S // d

def profile_of(deficits, t, w):
    return tuple([t - a for a in deficits] + [t] * (w - len(deficits)))

def phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def phi5(t, w):
    return phi(5, t, w)

def S_cf(defs, t, w):
    N = t * (w - 1)
    d = len(defs)
    E = sum(defs)
    s = sum(2 * C(N + a - E, t) + (t - a) * C(N + a - E, t - 1) for a in defs)
    return s - 2 * d * (w - d) + d * t - E

def V_cf(defs, t, w):
    return len(defs) * phi5(t, w) - S_cf(defs, t, w)

DEFS = (1, 7)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L7)."""
    N = t * (w - 1)
    return (18 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 7) * C(N - 1, t - 1)
            - 2 * C(N - 7, t) - (t - 1) * C(N - 7, t - 1))

# ------------------------------------------------ L(7) machinery ------------
NUML7_TPOLY = [
    [0],                                                   # t^0
    [5040],                                                # t^1
    [-13068, -10236],                                      # t^2
    [13132, 20956, 8106],                                  # t^3
    [-6769, -16881, -12075, -3384],                        # t^4
    [1960, 6691, 7533, 3168, 816],                         # t^5
    [-322, -1389, -2202, -1386, -387, -108],               # t^6
    [28, 145, 297, 270, 90, 18, 6],                        # t^7
    [-1, -6, -15, -18, -9],                                # t^8 = -(3v^2+3v+1)^2
]

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL7(t, v):
    r = 0
    for k in range(8, -1, -1):
        r = r * t + pval(NUML7_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(6):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL7 at t via binomial sum (k <= 8)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL7(t + j, v)
        else:
            s -= comb(k, j) * NumL7(t + j, v)
    return s

# d_k(v) := D^k NumL7(4, v), ascending v-coefficient lists (k = 0..7):
D_K_CS = [
    [0, 576, 4992, -55296, 135168, -147456, 98304],
    [0, 3024, -60492, 246546, -116418, -133794, 370446],
    [0, 10656, 4536, 495324, -1535292, 415044, 840420],
    [0, -20448, -384552, -1522044, -4760028, 1421388, 1210356],
    [-40320, -508608, -2764800, -6956928, -8379936, 1944000, 1118880],
    [-161280, -1507680, -5969160, -11277360, -9137160, 1429920, 645120],
    [-241920, -1872000, -6076080, -9434880, -6084720, 557280, 211680],
    [-161280, -1083600, -3039120, -4082400, -2268000, 90720, 30240],
]

# Endpoint polynomials in m (v = 3m + r), ascending m-coefficients, degree 18:
EPR = {  # r -> (m0, E' ascending, F' ascending)
    0: (4,
        [0, 350514864, -36169874460, -58316175666, -6918652352826, -20457481579542,
         -57634577008722, -102549523954896, -159069340231200, -194556708765720,
         -199681503766200, -174886916058720, -120134491359840, -74347133374368,
         -29213762431968, -11677484890368, 286518974976, 148769467776, 743847338880],
        [-264539520, -11550929184, -327287559312, -2909386430352, -32548716422496,
         -80474131622448, -208914819693984, -327247251152400, -500068779422688,
         -556505285905584, -587555887312656, -480783590383680, -365854511183328,
         -218231850570048, -117772461445824, -48208654199808, -16797174907968,
         -3868006162176, -595077871104]),
    1: (3,
        [-191262072960, -3327240144096, -25751391721920, -118955174179680,
         -373414017071232, -860759693536608, -1526967133121520, -2137493225986128,
         -2386919668398624, -2114639596387152, -1443056363240976, -689409039744576,
         -140581484013024, 108486920220480, 139357503114048, 85294494858240,
         33949743544512, 8628629131008, 1190155742208],
        [-922343490432, -14685948299376, -105129545954508, -455132908502730,
         -1360770149330334, -3042749960372142, -5343006037025502, -7586680421936880,
         -8879826462378336, -8655709676511384, -7063287900311592, -4819149826396128,
         -2732945478142752, -1270048160558880, -472776052806432, -135181856385792,
         -27616021203456, -3421697758848, -148769467776]),
    2: (3,
        [-33341304538080, -391983047608536, -2166336464708592, -7513683238365138,
         -18390476537506854, -33786961063739550, -48269170351430514, -54684636909299280,
         -49514494807580688, -35691342456957624, -20059902036934776, -8300758326509664,
         -2083780348067232, 64802929185504, 348881084930592, 180216761939712,
         52554191986944, 9074937534336, 743847338880],
        [-109756086359040, -1246972733468064, -6709053473824176, -22860580778916624,
         -55573192699554816, -102737572115287536, -150076182105214272, -177446122956312336,
         -172392305372308800, -138796412725255536, -92917312688079504, -51646351660285248,
         -23680166147374176, -8844130072088640, -2634731457004224, -605054608745472,
         -101099873314368, -11008940615424, -595077871104]),
}

# H(t) = 2t^7 - 6t^6 - (t+1)(t+2)^6, ascending t-coefficients:
H_CS = [-64, -256, -432, -400, -220, -72, -19, 1]

def e_formula(v):
    """Claimed exit: floor((2v^2+2v+21)/3) - delta(v)."""
    if 2 <= v <= 9:
        return {2: 9, 3: 13, 4: 19, 5: 26, 6: 34, 7: 44, 8: 54, 9: 66}[v]
    return (2 * v * v + 2 * v + 21 - (1 if v % 3 == 1 else 0)) // 3

def e_r_of(v, r):
    c = 21 if r in (0, 2) else 20
    return (2 * v * v + 2 * v + c) // 3

# ------------------------------------------------ integer polynomial kit ---
def nb_per_term(cs, want_pos):
    """Smallest N such that for all integer x >= N: sign(cs(x)) == want_pos.
    Sound DOMINANCE-SUM bound: |lead| x^n > sum_{j<n} |cs[j]| x^j.
    Once the dominance holds at x = N it holds for every x >= N, since each
    ratio |cs[j]| x^j / (|lead| x^n) = (|cs[j]|/|lead|) x^(j-n) is
    non-increasing in x for j < n; hence the sign is fixed for all x >= N."""
    lead = cs[-1]
    assert lead != 0 and ((lead > 0) == want_pos), ("nb_per_term lead", lead, want_pos)
    n = len(cs) - 1
    rest = [abs(c) for c in cs[:-1]]
    x = 1
    while True:
        lhs = abs(lead) * x ** n
        rhs = sum(c * x ** j for j, c in enumerate(rest))
        if lhs > rhs:
            return x
        x += 1

def positive_forall_ge(cs, n0):
    """Assert cs(x) > 0 for all integers x >= n0. Returns nb used."""
    nb = nb_per_term(cs, True)
    for x in range(n0, nb):
        assert pval(cs, x) > 0, ("positive_forall_ge", n0, nb, x, pval(cs, x))
    return nb

def negative_forall_lt(cs, n0):
    """Assert cs(x) < 0 for all integers x >= n0. Returns nb used."""
    nb = nb_per_term(cs, False)
    for x in range(n0, nb):
        assert pval(cs, x) < 0, ("negative_forall_lt", n0, nb, x, pval(cs, x))
    return nb

CHECKS = [0]
BOUNDS = {}

def check(cond, *msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError(str(msg))

# ------------------------------------------------ gates ---------------------
GATES = []

def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco

@gate("G1_engine_regression")
def g1():
    cnt = 0
    for t in range(4, 36):
        for w in range(4, 25):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            S = raw_S(rows, t)
            d = sum(1 for r in rows if r <= t - 1)
            assert S is not None and S_cf(DEFS, t, w) == S, (t, w)
            assert B_of(rows, t) == S // d, (t, w)
            vv = V_cf(DEFS, t, w)
            assert vv == 2 * phi5(t, w) - S, (t, w)
            assert vv == V_raw(t, w), (t, w)
            below_engine = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below_engine == (vv >= 1), (t, w)
            cnt += 6
    CHECKS[0] += cnt

@gate("G2_lemma_P_L7")
def g2():
    # Pascal identity on grid
    for t in range(7, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 7
            assert n - t + 1 == t * v - 6, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL7(t, v) + 18 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^8 coefficient is -(3v^2+3v+1)^2
    for v in range(1, 12):
        assert pval(NUML7_TPOLY[8], v) == -(3 * v * v + 3 * v + 1) ** 2, v
        CHECKS[0] += 1
    # D^8 constant
    for v in range(1, 12):
        assert dNum(4, v, 8) == -40320 * (3 * v * v + 3 * v + 1) ** 2, v
        assert dNum(9, v, 8) == dNum(4, v, 8), v
        CHECKS[0] += 2
    # t^0 coefficient zero (NumL7 divisible by t)
    for v in range(2, 8):
        assert NumL7(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U7_cascade")
def g3():
    # d_k identities
    for k in range(0, 8):
        for v in range(2, 40):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 9 (sound dominance bound + grid [9, nb))
    for k in range(0, 8):
        nb = positive_forall_ge(D_K_CS[k], 9)
        BOUNDS[f"d{k}_nb"] = nb
        assert nb <= 300, (k, nb)  # within grid-corroborated range
        CHECKS[0] += 1
    # direct grid corroboration
    for k in range(0, 8):
        for v in range(9, 300):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 8):
        for v in range(9, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # cascade corroboration: for v in 9..40, Num >= 0 exactly on [4, e]
    # (a priori scan cap 2v^2+60 > e(v)+20, independent of the claimed formula)
    for v in range(9, 41):
        cap = 2 * v * v + 60
        states = [1 if NumL7(t, v) >= 0 else 0 for t in range(4, cap + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans, cap)
        e = trans[0] + 3  # last t with Num >= 0
        assert e <= cap - 10, (v, e, cap)  # crossing well inside the scan
        assert NumL7(e, v) >= 0 and NumL7(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4

@gate("G4_lemma_E7_endpoints")
def g4():
    for r in range(3):
        m0, Ecs, Fcs = EPR[r]
        # spot identities: E'(m) == 3^8 * NumL7(e_r(3m+r), 3m+r) exactly
        for m in range(m0, m0 + 40):
            v = 3 * m + r
            e = e_r_of(v, r)
            assert 2 * v * v + 2 * v + (21 if r in (0, 2) else 20) == 3 * e, (r, m)
            lhs = pval(Ecs, m)
            rhs = 3 ** 8 * NumL7(e, v)
            assert lhs == rhs, (r, m)
            lhsF = pval(Fcs, m)
            rhsF = 3 ** 8 * NumL7(e + 1, v)
            assert lhsF == rhsF, (r, m)
            CHECKS[0] += 3
        # universal signs for m >= m0
        nbE = positive_forall_ge(Ecs, m0)
        nbF = negative_forall_lt(Fcs, m0)
        BOUNDS[f"E{r}_nb"] = nbE
        BOUNDS[f"F{r}_nb"] = nbF
        assert nbE <= 3001 and nbF <= 3001, (r, nbE, nbF)  # grid range
        # grid corroboration far beyond nb
        for m in range(m0, 3001):
            v = 3 * m + r
            assert pval(Ecs, m) > 0, (r, m)
            assert pval(Fcs, m) < 0, (r, m)
            CHECKS[0] += 2
        # consistency with claim: e_r(v) == e_formula(v) for in-class v >= 10
        for m in range(m0, 200):
            v = 3 * m + r
            assert e_r_of(v, r) == e_formula(v), (r, v)
            CHECKS[0] += 1

@gate("G5_lemma_R7_chain")
def g5():
    # base t=25: grid v in [2,8]
    for v in range(2, 9):
        n = 25 * (v + 1) - 7
        assert C(n, 24) > 18 * Dstar(25, v), v
        CHECKS[0] += 1
    # crude v >= 9: C >= v^24 > 109863281250 v^6 >= 18 D*(25,v)
    assert 9 ** 18 > 109863281250
    CHECKS[0] += 1
    for v in range(9, 40):
        n = 25 * (v + 1) - 7
        assert n >= 25 * v
        assert C(n, 24) >= v ** 24, v              # C(n,k) >= (n/k)^k >= v^24
        assert 18 * Dstar(25, v) <= 109863281250 * v ** 6, v
        assert v ** 18 > 109863281250, v           # => v^24 > 18 D*
        assert C(n, 24) > 18 * Dstar(25, v), v
        CHECKS[0] += 5
    # H(t) >= 0 for t >= 23 (CORRECTION: the declaration cited t >= 20, but
    # H(20) = -204977984 < 0, H(21) = -169209202 < 0, H(22) = -86932096 < 0;
    # dominance holds first at t = 23. The chain uses base t=25 and steps
    # t >= 25 >= 23, so the theorem is unaffected.)
    assert pval(H_CS, 20) < 0 and pval(H_CS, 21) < 0 and pval(H_CS, 22) < 0
    nbH = positive_forall_ge(H_CS, 23)
    BOUNDS["H_nb"] = nbH
    assert nbH == 23, nbH
    for t in range(23, 60):
        assert pval(H_CS, t) == 2 * t**7 - 6 * t**6 - (t + 1) * (t + 2)**6, t
        assert pval(H_CS, t) >= 0, t
        CHECKS[0] += 2
    # ratio pieces: C(n+v+1,t) >= C(n,t); C(n,t)*t == C(n,t-1)*(tv-6);
    # D*(t+1) <= D*(t)*(t+1)(t+2)^6/t^7; assembled step
    for v in range(2, 30):
        for t in range(25, 80):
            n = t * (v + 1) - 7
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 6), (v, t)
            assert Dstar(t + 1, v) * t ** 7 <= Dstar(t, v) * (t + 1) * (t + 2) ** 6, (v, t)
            assert (t * v - 6) * t ** 6 >= (t + 1) * (t + 2) ** 6 or v > 2, (v, t)
            # assembled ratio step (for v >= 2 with H(t) >= 0):
            if pval(H_CS, t) >= 0:
                assert (t * v - 6) * t ** 6 >= (t + 1) * (t + 2) ** 6, (v, t)
            CHECKS[0] += 5
    # assembled chain corroboration
    for v in range(2, 30):
        for t in range(25, 100):
            n = t * (v + 1) - 7
            assert C(n, t - 1) > 18 * Dstar(t, v), (v, t)
            CHECKS[0] += 1

@gate("G6_assembly")
def g6():
    # (a) finite classes v in [2,9]: direct Num scan + per-v negative tail
    for v in range(2, 10):
        cs_t = [pval(NUML7_TPOLY[k], v) for k in range(9)]
        nb = nb_per_term(cs_t, False)
        BOUNDS[f"tail_v{v}_nb"] = nb
        assert nb <= 5000, (v, nb)
        states = [1 if NumL7(t, v) >= 0 else 0 for t in range(4, nb + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans, nb)
        e = trans[0] + 3
        assert e == e_formula(v), (v, e, e_formula(v))
        # tail beyond nb: Num < 0 for all t >= nb (per-term bound) — spot check
        for t in range(nb, nb + 5):
            assert NumL7(t, v) < 0, (v, t)
        CHECKS[0] += 4 + 5
    # (b) v >= 10: formula == first Num < 0, v = 10..200 (bisection)
    for v in range(10, 201):
        hi = (2 * v * v + 3 * v) // 3 + 40
        lo = 4
        assert NumL7(lo, v) >= 0, v
        assert NumL7(hi, v) < 0, v
        while lo < hi:
            mid = (lo + hi) // 2
            if NumL7(mid, v) < 0:
                hi = mid
            else:
                lo = mid + 1
        e = lo - 1
        assert e == e_formula(v), (v, e, e_formula(v))
        assert NumL7(e, v) >= 0 and NumL7(e + 1, v) < 0, v
        CHECKS[0] += 4
    # (c) contiguity corroboration v in [10,30]: Num >= 0 exactly on [4,e]
    for v in range(10, 31):
        e = e_formula(v)
        for t in range(4, e + 1):
            assert NumL7(t, v) >= 0, (v, t)
        for t in range(e + 1, e + 20):
            assert NumL7(t, v) < 0, (v, t)
        CHECKS[0] += 1
    # (d) V-level: v = 10..60, raw V bisection == formula
    for v in range(10, 61):
        w = v + 2
        e = e_formula(v)
        assert V_raw(e, w) >= 1, (v, "V(e) >= 1 failed")
        assert V_raw(e + 1, w) < 1, (v, "V(e+1) < 1 failed")
        # bisection for independent crossing check
        hi = e + 20
        lo = 4
        while lo < hi:
            mid = (lo + hi) // 2
            if V_raw(mid, w) >= 1:
                lo = mid + 1
            else:
                hi = mid
        assert lo - 1 == e, (v, lo - 1, e)
        CHECKS[0] += 3
    # (e) V-level: finite classes v in [2,9], full scan [4,70] + tail via chain
    for v in range(2, 10):
        w = v + 2
        e = e_formula(v)
        for t in range(4, e + 1):
            assert V_raw(t, w) >= 1, (v, t)
        for t in range(e + 1, 71):
            assert V_raw(t, w) < 1, (v, t)
        CHECKS[0] += 1
    # (f) engine end-to-end at boundary points, v = 10..25
    for v in range(10, 26):
        w = v + 2
        e = e_formula(v)
        for t in [e - 2, e - 1, e, e + 1, e + 2]:
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below == (t <= e), (v, t)
            assert (V_cf(DEFS, t, w) >= 1) == (t <= e), (v, t)
            CHECKS[0] += 2
    # (g) B-level sweep small grid: t=4..40, w=4..14
    for t in range(4, 41):
        for w in range(4, 15):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 2
    # (h) theorem assertion: delta == 0 for v in [10, 200]
    for v in range(10, 201):
        assert e_formula(v) == (2 * v * v + 2 * v + 21 - (1 if v % 3 == 1 else 0)) // 3
        assert e_formula(v) == (2 * v * v + 2 * v + 21) // 3, v  # delta == 0 exactly
        CHECKS[0] += 2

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