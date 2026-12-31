#!/usr/bin/env python3
"""verify_exitL21_phase.py — CAPS cross-divisor m=4 row L(21)=(21,1), d=2 side:
the fourteenth finite-v PHASE-TRANSITION EXIT theorem EXITL21-P. L(21) exits
for v in [2,3] with e(v) = 46, 123 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Fourteenth instance; the boundary REPEATS at v=4 for the
third time — the 2-element finite class is maintained three times in a row
(support 14 instances, a=8..21). EIGHTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4
for all a >= 18, K8310). THREE NEW PHENOMENA AT a=21: (i) e(2) = 46 — the
44+3 = 47 prediction FAILS, a +2 glitch lands at a=21 (surviving glitches
a = 12, 15, 17, 19, 21, intervals 3, 2, 2, 2; increment law still
un-predicted, grade: observation). (ii) THE v=3 ZERO FRONT ADVANCES for the
FIRST TIME: {0} -> {0,1} (d_0(4,3) = d_1(4,3) = 0) after four instances of
{0}. (iii) THE v=4 EQUALITY SEED: d_0(4,4) = 0 EXACTLY (Num(4,4) = 0, the
first zero in the never-exit class) — the U-up lemma generalizes to
d_0(4,v) >= 0 with equality ONLY at v=4 and d_k > 0 for k >= 1; Num(4,4) = 0
then strictly increasing (Num(5,4) > 0 since d_1 > 0). v=2 KEEPS {0,1,2}
(third instance of the 3-level front). Num(4,2) = Num(4,3) = 0 seeds both
finite single crossings from equality at t=4. m(2) = 17 = a-4 (TENTH support
point, a=12..21); m(3) = 19 (sequence 10, 11, 13, 14, 15, 16, 16, 17, 18,
19, = a-2). e(3) = 123 (previous 116, +7). A22(3) = -175285476241 < 0 <
A22(4) = +1189306731599 (sign flip stays at v=4). Degenerate region tv <= 19
grows to NINE points: (4,2),(4,3),(5,2),(5,3),(6,2),(6,3),(7,2),(8,2),(9,2).

THEOREM EXITL21-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L21) = 32 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-21)C(N-1,t-1)
             - 2C(N-21,t) - (t-1)C(N-21,t-1)            (raw, 3 base levels)
    V*D* = C(N-21,t-1)*NumL21 + 32*D*,  D* = t(tv)(tv-1)...(tv-19) > 0
    NumL21 = A22(v) t^22 + ... (degree 22 in t; closed form below)
    A22(v) = 2v^3(v+1)^17 - (v+1)^20 - v^20
           = 14v^19 + 82v^18 + 220v^17 - 85v^16 - 3128v^15 - 14008v^14
             - 38624v^13 - 77350v^12 - 119340v^11 - 145860v^10 - 143208v^9
             - 113594v^8 - 72760v^7 - 37400v^6 - 15232v^5 - 4811v^4
             - 1138v^3 - 190v^2 - 20v - 1
    A22 < 0 for v in [2,3], A22 > 0 for v >= 4.  D^22 NumL21 = 22!*A22(v).

  (a) Lemma U21-up (v >= 4): d_k(v) := D^k NumL21(4,v) > 0 for k = 1..22
      and d_0(4,v) >= 0 with equality ONLY at v=4 (Num(4,4) = 0, first
      equality seed in the never-exit class); D^22 = 22!*A22(v) > 0.
      Ascending induction => NumL21 non-negative and strictly increasing
      from t=5 => V >= 32 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U21-down (v in [2,3]): m(v) = 17 (v=2), 19 (v=3).
      Descending induction above m; single crossings below.
      NumL21 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 keeps {0,1,2}
      (third 3-level instance), v=3 ADVANCES to {0,1} (first v=3
      advance); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-21,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H21(t,v) = (tv-20)t^20 - (t+1)(t+2)^20 >= 0;
      base C > 31 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A22(v) = A_a(v), a=21 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 14); hardcoded table cross-checked
      against build_NumL_a(21).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^22 constant + t^22 lead + t^0 zero; G3 U21-up (v >= 4,
with the d_0(4)=0 equality-seed exception); G4 U21-down (v in [2,3], v=3
front advance to k_lo=2) + chain H21; G5 assembly + phase-boundary contrast;
G6 lead structure (A22 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 14).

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

DEFS = (1, 21)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L21)."""
    N = t * (w - 1)
    return (32 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 21) * C(N - 1, t - 1)
            - 2 * C(N - 21, t) - (t - 1) * C(N - 21, t - 1))

# ------------------------------------------------ L(21) machinery ----------
NUML21_TPOLY = [
    [0],  # t^0
    [51090942171709440000, 0],  # t^1
    [-186244810780170240000, -181976233880512512000, 0],  # t^2
    [298631902863216384000, 570545458085035008000, 289288419406743398400, 0],  # t^3
    [-284093315901811468800, -814555530690643008000, -780348317982779865600, -275865010267773818880, 0],  # t^4
    [181664979520697076096, 696630702747780308736, 993652300578185789184, 640005677035391333376, 178147197011037098880, 0],  # t^5
    [-83637381699544802976, -401986820117958787296, -765336622760360913024, -726231847708527339456, -355455150117864700320, -83171714498784240192, 0],  # t^6
    [28939583397335447760, 167235663941851505440, 398951518669890300624, 503487385376428682016, 358596241614875495024, 142780262849687280576, 29219309042611862304, 0],  # t^7
    [-7744654310169576800, -52279304781760420304, -149990517056751161920, -236863833041339352720, -223280772321709912640, -127635325358082830320, -43178426174865908464, -7929405135469131520, 0],  # t^8
    [1634980697246583456, 12622127379998693104, 42320636805924520592, 80342387879769858704, 94555997072685464144, 71123367981586686064, 34059725298744859696, 10088492825712266240, 1691790550292097192, 0],  # t^9
    [-276019109275035346, -2397828692491178822, -9198901184976008140, -20408106593335106280, -28842886376674985724, -27005058351511578276, -16905046231972364432, -6986747481946345960, -1852184849000643066, -287131454111373924, 0],  # t^10
    [37600535086859745, 362896805330873190, 1567298542616227863, 3979058283118722414, 6568607484494474874, 7373091788202153468, 5723988773083534590, 3070213010206479228, 1119252741985259349, 270040902407354364, 39045845320341678, 0],  # t^11
    [-4154823851430525, -44092330753522428, -211645803368615967, -605035737717516768, -1142734684829729862, -1496799952168372488, -1390011320213783358, -920614454901475152, -432188446314623193, -141300774037266012, -31441355883152358, -4268713841231190, 0],  # t^12
    [373100999802531, 4316704182299392, 22790913978843738, 72428317675806378, 154024478362138813, 230692300268125410, 249642085906313100, 197228573779313076, 113754701741497245, 47494709319165108, 14108270072244634, 2927238614788488, 375097911654024, 0],  # t^13
    [-27188611869881, -340499581289288, -1960455532624498, -6854209117072330, -16203884089282461, -27316672379037756, -33769842735498012, -31030434602267100, -21275846701325931, -10850027084032136, -4078635629032250, -1112286017945674, -217271454313108, -26385220425376, 0],  # t^14
    [1599718388730, 21553917134500, 134357320702442, 512355254811764, 1332612067627282, 2496858022776260, 3471939832279490, 3639633912878964, 2895273016771278, 1747782189065484, 796964380802590, 272264874106940, 68744974886822, 12757521581864, 1473164862132, 0],  # t^15
    [-75289668850, -1085639476832, -7281859220986, -30068393021216, -85304141514202, -175816458267320, -271582705639674, -319902365162952, -289775670257502, -202295944234384, -108605389345310, -44625478701232, -13949306921966, -3283840856536, -584490712812, -64359130740, 0],  # t^16
    [2792167686, 42891120360, 307920906432, 1368281729724, 4203445114848, 9448492217892, 16048246446960, 20981983258236, 21324015506508, 16907647581396, 10451508683616, 5019990835860, 1866490722096, 536016511884, 118336526448, 20436116160, 2150927856, 0],  # t^17
    [-79721796, -1299350574, -9938071548, -47269772076, -156272824428, -380322955656, -704253408768, -1011719825844, -1139813372412, -1011764978796, -707717737584, -388957773204, -167307326004, -56243296536, -14841712368, -3087923724, -526238706, -53054508, 0],  # t^18
    [1689765, 29116870, 236294871, 1197436446, 4237270740, 11095888440, 22238265420, 34806423288, 43037734038, 42267456660, 32990882210, 20401875780, 9943193988, 3801972888, 1143363900, 275051160, 54154605, 9399996, 909486, 0],  # t^19
    [-25025, -454436, -3898927, -20963936, -79030960, -221479400, -477448468, -808298456, -1087726198, -1170327600, -1007576570, -691590328, -375619556, -159811288, -52833620, -13663240, -2891921, -540652, -103966, -9670, 0],  # t^20
    [231, 4408, 39854, 226538, 906051, 2704530, 6237096, 11350152, 16503294, 19290648, 18140564, 13662220, 8155342, 3790524, 1334568, 342312, 61659, 8544, 1518, 536, 48, 0],  # t^21
    [-1, -20, -190, -1138, -4811, -15232, -37400, -72760, -113594, -143208, -145860, -119340, -77350, -38624, -14008, -3128, -85, 220, 82, 14, 0],  # t^22
]
A22_CS = [-1, -20, -190, -1138, -4811, -15232, -37400, -72760, -113594, -143208, -145860, -119340, -77350, -38624, -14008, -3128, -85, 220, 82, 14, 0]   # v^0..v^20 (v^20 coeff 0)
def A22(v):
    return (14*v**19 + 82*v**18 + 220*v**17 - 85*v**16 - 3128*v**15 - 14008*v**14
            - 38624*v**13 - 77350*v**12 - 119340*v**11 - 145860*v**10 - 143208*v**9
            - 113594*v**8 - 72760*v**7 - 37400*v**6 - 15232*v**5 - 4811*v**4
            - 1138*v**3 - 190*v**2 - 20*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL21(t, v):
    r = 0
    for k in range(22, -1, -1):
        r = r * t + pval(NUML21_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(20):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL21 at t via binomial sum (k <= 22)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL21(t + j, v)
        else:
            s -= comb(k, j) * NumL21(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL21(4, v) as v-polynomial, k = 0..22.
def _build_dk():
    cs = list(NUML21_TPOLY)
    res = []
    for k in range(23):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 46, 3: 123}
M_TABLE = {2: 17, 3: 19}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 31 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 21, t - 1) * NumL21(t, v) + 31 * Dstar(t, v) >= 0

# H21(t, v) = (tv-20)t^20 - (t+1)(t+2)^20 as t-poly at fixed v (ascending)
def H21_cs(v):
    h = [0]*22
    b20 = [comb(20, j) * 2**(20 - j) for j in range(21)]   # (t+2)^20
    for j in range(21):
        h[j + 1] += b20[j]
        h[j] += b20[j]
    cs = [0]*22
    cs[21] += v
    cs[20] += -20
    for j in range(22):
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

@gate("G2_lemma_P_L21")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(21), K8303 G6)
    built = build_NumL_a(21)
    assert len(built) == len(NUML21_TPOLY), (len(built), len(NUML21_TPOLY))
    for k in range(len(NUML21_TPOLY)):
        assert built[k] == NUML21_TPOLY[k], (k, built[k], NUML21_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(21, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 21
            assert n - t + 1 == t * v - 20, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL21(t, v) + 32 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^22 lead: A22(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML21_TPOLY[22], v) == A22(v), v
        assert A22(v) == 2*v**3*(v+1)**17 - (v+1)**20 - v**20, v
        CHECKS[0] += 2
    # D^22 constant
    for v in range(1, 15):
        assert dNum(4, v, 22) == 1124000727777607680000 * A22(v), v
        assert dNum(9, v, 22) == dNum(4, v, 22), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL21(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U21up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 23):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=21: d_0(4) = 0 EXACTLY (Num(4,4) = 0, first equality
    # seed in the never-exit class) — d_0 positivity starts from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    CHECKS[0] += 1
    nb = positive_forall_ge(D_K_CS[0], 5)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 23):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^22 > 0 for v >= 4
    nbA = positive_forall_ge(A22_CS, 4)
    BOUNDS["up_A22_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A22(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    for v in range(5, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 23):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 22):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 seeds from EXACT EQUALITY Num(4,4) = 0 — first equality seed in
    # the never-exit class; strictly increasing from t=5 since d_1 > 0)
    for v in range(4, 41):
        prev = NumL21(4, v)
        if v == 4:
            assert prev == 0, v
        else:
            assert prev > 0, v
        for t in range(5, 301):
            cur = NumL21(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 32 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 32, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U21down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=21: v=2 KEEPS {0,1,2}
        # (third instance of the 3-level front); v=3 ADVANCES to {0,1}
        # (d_0 = d_1 = 0, FIRST v=3 advance after four instances of {0});
        # Num(4,v) = 0 for both seeds the single crossing Num >= 0 on
        # [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    assert v == 2, (v, 2)
                    k_lo = 3
                else:
                    assert v in (2, 3), (v, 1)
                    k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 23):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A22(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 23):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML21_TPOLY[k], v) for k in range(23)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML21_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL21(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL21(e, v) >= 0 and NumL21(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML21_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H21 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 31 D* at t0
        hcs = H21_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 21
        assert C(n0, t0 - 1) > 31 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 21
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 20), (v, t)
            assert Dstar(t + 1, v) * t**21 <= Dstar(t, v) * (t + 1) * (t + 2)**20, (v, t)
            assert (t * v - 20) * t**20 >= (t + 1) * (t + 2)**20, (v, t)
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
        assert E_TABLE[v] == {2: 46, 3: 123}[v]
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
    # phase-boundary contrast: v=3 exits at 123; v=4 never exits
    assert below_fast(123, 3) and not below_fast(124, 3)
    CHECKS[0] += 2
    for t in (124, 1240, 12400):
        assert NumL21(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8317 G2; independence check for a=21.)"""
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
    # A22 = A_a with a=21: structural form already asserted in G2; here the
    # v*(21) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A22(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A22(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A22(2) == -11 * 3**17 - 2**20, A22(2)
    assert A22(3) == -10 * 4**17 - 3**20, A22(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=21: v^20 -> 0, v^19 -> 14)
    assert A22_CS[20] == 0 and A22_CS[19] == 14, A22_CS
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
