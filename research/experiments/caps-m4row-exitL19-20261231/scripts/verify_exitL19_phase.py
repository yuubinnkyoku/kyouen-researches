#!/usr/bin/env python3
"""verify_exitL19_phase.py — CAPS cross-divisor m=4 row L(19)=(19,1), d=2 side:
the twelfth finite-v PHASE-TRANSITION EXIT theorem EXITL19-P. L(19) exits
for v in [2,3] with e(v) = 41, 108 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Twelfth instance of the phase transition; the boundary
REPEATS at v=4 — the v_A terminal value plateau begins, exactly as the
universal v_A(a) theorem (K8310) predicts for a=19 (v_A(a) = 4 for all
a >= 18). SIXTH CONSECUTIVE VSTAR-A HIT; the 2-element finite class is
MAINTAINED for the first time (support 12 instances, a=8..19). e(2) = 41:
the 39+3 prediction FAILS — a +2 glitch lands at a=19 (surviving glitches
a = 12, 15, 17, 19, intervals 3, 2, 2; the e(2) increment law remains
un-predicted, grade: observation). THE ZERO FRONT ADVANCES: v=2 moves
{0,1} -> {0,1,2} (d_0(4,2) = d_1(4,2) = d_2(4,2) = 0, first 3-level front)
— the K8314 advance prediction lands TWO STEPS LATE and the a=17..18
"freeze" hypothesis is refuted; v=3 KEEPS {0} (third instance). Num(4,2) =
Num(4,3) = 0 seeds both single crossings from equality at t=4. m(2) = 15
= a-4 (EIGHTH support point, a=12..19); m(3) = 17 (sequence 10, 11, 13,
14, 15, 16, 16, 17 — resumes increasing, = a-2). m(4) = a stays DEAD: v=4
keeps the all-positive U-up structure (k = 0..20, second instance). e(3) =
108 (previous 101, +7). A20(3) = -11124838729 < 0 < A20(4) = +22833257639
(sign flip stays at v=4).

THEOREM EXITL19-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L19) = 30 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-19)C(N-1,t-1)
             - 2C(N-19,t) - (t-1)C(N-19,t-1)            (raw, 3 base levels)
    V*D* = C(N-19,t-1)*NumL19 + 30*D*,  D* = t(tv)(tv-1)...(tv-17) > 0
    NumL19 = A20(v) t^20 + ... (degree 20 in t; closed form below)
    A20(v) = 2v^3(v+1)^15 - (v+1)^18 - v^18
           = 12v^17 + 57v^16 + 94v^15 - 330v^14 - 2562v^13 - 8554v^12
             - 18954v^11 - 30888v^10 - 38610v^9 - 37752v^8 - 29094v^7
             - 17654v^6 - 8358v^5 - 3030v^4 - 814v^3 - 153v^2 - 18v - 1
    A20 < 0 for v in [2,3], A20 > 0 for v >= 4.  D^20 NumL19 = 20!*A20(v).

  (a) Lemma U19-up (v >= 4): d_k(v) := D^k NumL19(4,v) > 0 for k = 0..20
      and D^20 = 20!*A20(v) > 0. Ascending induction => NumL19 increasing and
      positive => V >= 30 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U19-down (v in [2,3]): m(v) = 15 (v=2), 17 (v=3).
      Descending induction above m; single crossings below.
      NumL19 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 advances to {0,1,2},
      v=3 keeps {0} (both seed single crossings from equality at t=4).
  (c) Assembly: chain R(t) = C(N-19,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H19(t,v) = (tv-18)t^18 - (t+1)(t+2)^18 >= 0;
      base C > 29 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A20(v) = A_a(v), a=19 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 12); hardcoded table cross-checked
      against build_NumL_a(19).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^20 constant + t^20 lead + t^0 zero; G3 U19-up (v >= 4);
G4 U19-down (v in [2,3]) + chain H19; G5 assembly + phase-boundary contrast;
G6 lead structure (A20 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 12).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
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

DEFS = (1, 19)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L19)."""
    N = t * (w - 1)
    return (30 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 19) * C(N - 1, t - 1)
            - 2 * C(N - 19, t) - (t - 1) * C(N - 19, t - 1))

# ------------------------------------------------ L(19) machinery ----------
NUML19_TPOLY = [
    [0],                                                        # t^0
    [121645100408832000, 0],                                         # t^1
    [-431565146817638400, -419053447011225600, 0],                        # t^2
    [668609730341153280, 1268230491828633600, 640769359446120960, 0],          # t^3
    [-610116075740491776, -1738224258714717696, -1651191934935232512, -584324456830490880, 0],  # t^4
    [371384787345228000, 1416152212783641792, 2003197722839820864, 1279066859147520000, 358433822407634784, 0],  # t^5
    [-161429736530118960, -771880593482266032, -1458541715235734592, -1370195570988472032, -665372491018514352, -157696819427872512, 0],  # t^6
    [52260903362512720, 300520699048762928, 711996651528223008, 890002437229746080, 626728588377809680, 248013946097478912, 51716901931932752, 0],  # t^7
    [-12953636989943896, -87019503202417624, -248059459822999784, -388245668325102648, -361768908598585336, -204276986190789512, -68859037068461640, -12955943941724784, 0],  # t^8
    [2503858755467550, 19235893192458124, 64098770572064384, 120664527598783896, 140427328327354796, 104204112814481680, 49262633256183984, 14586908460991984, 2518330016224022, 0],  # t^9
    [-381922055502195, -3301289978317279, -12588293696381650, -27702756568664684, -38731907169407634, -35769768708310546, -22045062769502864, -8990962958779100, -2392074811704435, -383340055249008, 0],  # t^10
    [46280647751910, 444361118678191, 1907505822741805, 4804739363991710, 7849041421541320, 8691593385765290, 6636703825814062, 3496825118295080, 1257622811941210, 305925868157624, 45883291463438, 0],  # t^11
    [-4465226757381, -47129720393782, -224831123225709, -637722187206104, -1192171840729298, -1540784594916996, -1406869770019714, -913341442530088, -420072829013409, -135451633314998, -30556528534818, -4315139124972, 0],  # t^12
    [342252511900, 3937189950876, 20655199490640, 65126590954854, 137093187039380, 202623960327360, 215561162545872, 166744819930260, 93858931714548, 38260644487780, 11203606745760, 2372970098226, 316980104584, 0],  # t^13
    [-20692933630, -257584896146, -1473271602244, -5109761942402, -11956911619224, -19891113103290, -24171154099092, -21730689797388, -14506433458374, -7176804959038, -2621261931860, -704027116546, -141676543008, -17966379228, 0],  # t^14
    [973941900, 13038361034, 80712691906, 305257149834, 785753535476, 1452632525344, 1985098633518, 2034820671312, 1573273198068, 917275761402, 402189625838, 132507700234, 32892834156, 6372894290, 769496008, 0],  # t^15
    [-34916946, -500053880, -3329618042, -13631325274, -38262344848, -77792065806, -118056230292, -135892492164, -119470494858, -80275374036, -41108461394, -16009474754, -4765186972, -1099064134, -208760070, -24060564, 0],  # t^16
    [920550, 14038208, 100004312, 440412490, 1338151920, 2966054000, 4947224464, 6316287406, 6221538180, 4733611740, 2772169400, 1243041254, 426492976, 113728440, 24420320, 4696630, 517810, 0],  # t^17
    [-16815, -271943, -2062914, -9719962, -31767350, -76200180, -138482344, -194103702, -211627416, -179729550, -118358240, -59876934, -23021362, -6718796, -1543200, -306250, -64845, -6852, 0],  # t^18
    [190, 3247, 26121, 131056, 458212, 1181910, 2323076, 3543878, 4233528, 3965676, 2895750, 1625286, 684268, 208138, 43716, 6530, 1082, 414, 42, 0],  # t^19
    [-1, -18, -153, -814, -3030, -8358, -17654, -29094, -37752, -38610, -30888, -18954, -8554, -2562, -330, 94, 57, 12, 0],  # t^20 = A20(v)
]
A20_CS = [-1, -18, -153, -814, -3030, -8358, -17654, -29094, -37752, -38610, -30888, -18954, -8554, -2562, -330, 94, 57, 12, 0]   # v^0..v^18 (v^18 coeff 0)

def A20(v):
    return (12*v**17 + 57*v**16 + 94*v**15 - 330*v**14 - 2562*v**13 - 8554*v**12
            - 18954*v**11 - 30888*v**10 - 38610*v**9 - 37752*v**8 - 29094*v**7
            - 17654*v**6 - 8358*v**5 - 3030*v**4 - 814*v**3 - 153*v**2 - 18*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL19(t, v):
    r = 0
    for k in range(20, -1, -1):
        r = r * t + pval(NUML19_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(18):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL19 at t via binomial sum (k <= 20)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL19(t + j, v)
        else:
            s -= comb(k, j) * NumL19(t + j, v)
    return s

# v-polynomial arithmetic (lists, ascending)
def vadd(a, b):
    n = max(len(a), len(b)); r = [0]*n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r
def vmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i+j] += x*y
    return r
def vscale(a, c):
    return [c*x for x in a]

def tpoly_delta(cs):
    out = [None]*len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = vadd(acc, vscale(cs[i], comb(i, j)))
        out[j] = acc
    while len(out) > 1 and all(x == 0 for x in out[-1]):
        out.pop()
    return out

def tpoly_at(cs, t, v):
    r = 0
    for j, c in enumerate(cs):
        r += pval(c, v) * t**j
    return r

# D_K_CS[k] = d_k(v) = D^k NumL19(4, v) as v-polynomial, k = 0..20.
def _build_dk():
    cs = list(NUML19_TPOLY)
    res = []
    for k in range(21):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 41, 3: 108}
M_TABLE = {2: 15, 3: 17}

# ------------------------------------------------ integer polynomial kit ---
def nb_per_term(cs, want_pos):
    cs = list(cs)
    while cs and cs[-1] == 0:
        cs.pop()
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
    nb = nb_per_term(cs, True)
    for x in range(n0, nb):
        assert pval(cs, x) > 0, ("positive_forall_ge", n0, nb, x, pval(cs, x))
    return nb

CHECKS = [0]
BOUNDS = {}

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 29 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 19, t - 1) * NumL19(t, v) + 29 * Dstar(t, v) >= 0

# H19(t, v) = (tv-18)t^18 - (t+1)(t+2)^18 as t-poly at fixed v (ascending)
def H19_cs(v):
    h = [0]*20
    b18 = [comb(18, j) * 2**(18 - j) for j in range(19)]   # (t+2)^18
    for j in range(19):
        h[j + 1] += b18[j]
        h[j] += b18[j]
    cs = [0]*20
    cs[19] += v
    cs[18] += -18
    for j in range(20):
        cs[j] -= h[j]
    return cs

# ------------------------------------------------ gates ---------------------
GATES = []

def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


@gate("G1_engine_regression")
def g1():
    for t in range(4, 36):
        for w in range(4, 25):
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
            CHECKS[0] += 6

@gate("G2_lemma_P_L19")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(19), K8303 G6)
    built = build_NumL_a(19)
    assert len(built) == len(NUML19_TPOLY), (len(built), len(NUML19_TPOLY))
    for k in range(len(NUML19_TPOLY)):
        assert built[k] == NUML19_TPOLY[k], (k, built[k], NUML19_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(19, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 19
            assert n - t + 1 == t * v - 18, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL19(t, v) + 30 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^20 lead: A20(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML19_TPOLY[20], v) == A20(v), v
        assert A20(v) == 2*v**3*(v+1)**15 - (v+1)**18 - v**18, v
        CHECKS[0] += 2
    # D^20 constant
    for v in range(1, 15):
        assert dNum(4, v, 20) == 2432902008176640000 * A20(v), v
        assert dNum(9, v, 20) == dNum(4, v, 20), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL19(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U19up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 21):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid [4, nb))
    for k in range(0, 21):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^20 > 0 for v >= 4
    nbA = positive_forall_ge(A20_CS, 4)
    BOUNDS["up_A20_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A20(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 21):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 20):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(4, 41):
        prev = NumL19(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL19(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 30 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 30, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U19down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=19: v=2 ADVANCES to {0,1,2}
        # (d_0 = d_1 = d_2 = 0, first 3-level front — the K8314 advance
        # prediction lands two steps late, refuting the a=17..18 freeze
        # hypothesis); v=3 KEEPS {0} (third instance); Num(4,v) = 0 for
        # both seeds the single crossing Num >= 0 on [4, e] from equality)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    assert v == 2, (v, 2)
                    k_lo = 3
                else:
                    assert v == 2, (v, 1)
                    k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 21):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A20(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 21):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML19_TPOLY[k], v) for k in range(21)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML19_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL19(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL19(e, v) >= 0 and NumL19(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML19_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H19 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 29 D* at t0
        hcs = H19_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 19
        assert C(n0, t0 - 1) > 29 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 19
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 18), (v, t)
            assert Dstar(t + 1, v) * t**19 <= Dstar(t, v) * (t + 1) * (t + 2)**18, (v, t)
            assert (t * v - 18) * t**18 >= (t + 1) * (t + 2)**18, (v, t)
            CHECKS[0] += 4
        # (6) window scan: below <=> t <= e on [4, max(t0, e+20)]
        hi = max(t0, e + 20)
        for t in range(4, hi + 1):
            assert below_fast(t, v) == (t <= e), (v, t)
            CHECKS[0] += 1
        # (7) V-level spot checks at the boundary
        w = v + 2
        for t in (e - 1, e, e + 1, e + 2):
            assert (V_raw(t, w) >= 1) == (t <= e), (v, t)
            CHECKS[0] += 1

@gate("G5_assembly_phase_boundary")
def g5():
    # e-table assertion
    for v in range(2, 4):
        assert E_TABLE[v] == {2: 41, 3: 108}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..3
    for v in range(2, 4):
        w = v + 2
        e = E_TABLE[v]
        for t in (e - 2, e - 1, e, e + 1, e + 2):
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below == (t <= e), (v, t)
            assert (V_cf(DEFS, t, w) >= 1) == (t <= e), (v, t)
            CHECKS[0] += 2
    # B-level sweep: t=4..40, w=4..16
    for t in range(4, 41):
        for w in range(4, 17):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            expected = (t <= E_TABLE[v]) if v <= 3 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=3 exits at 108; v=4 never exits
    assert below_fast(108, 3) and not below_fast(109, 3)
    CHECKS[0] += 2
    for t in (109, 1090, 10900):
        assert NumL19(t, 4) > 0, t
        assert below_fast(t, 4), t
        CHECKS[0] += 2
    # v >= 4 engine-level on a grid
    for v in range(4, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder builder --
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8315 G2; independence check for a=19.)"""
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
        n = max(len(p), len(q)); r = []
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

@gate("G6_lead_structure")
def g6():
    # A20 = A_a with a=19: structural form already asserted in G2; here the
    # v*(19) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A20(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A20(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A20(2) == -11 * 3**15 - 2**18, A20(2)
    assert A20(3) == -10 * 4**15 - 3**18, A20(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=19: v^18 -> 0, v^17 -> 12)
    assert A20_CS[18] == 0 and A20_CS[17] == 12, A20_CS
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
