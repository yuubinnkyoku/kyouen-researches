#!/usr/bin/env python3
"""CAPS w>=4 winner map (fast lane, kit caps-w4-b22window-20261229).

MAIN THEOREM (winner map, universal): for all w >= 4, q >= 5 (t = q-1 >= 4),
with T1(w) from K8068 (T1(3)=9, T1(4)=17, T1(w)=2w^2-6w+10 for w>=5):

    below-Phi(3) tier over all d>=2 classes M
      = B(q-4, q-2)   (rung (3,1))  if t <  T1(w)   [ladder wins]
      = B(2,2)                      if t >= T1(w)   [B(2,2) window, INFINITE]

i.e. the B(2,2) window for w>=4 exists and equals q >= T1(w)+1, answering
K8061 observation D's open question ("w>=4 B(2,2) window? larger q open") and
K8067's declared non-claim. At q=4 (t=3) there is a universal TIE
B(3,1) = B(2,2) (both achieve M).

Assembly: K8069 BT = M = max{L, B(2,2)} (unconditional) + K8069 case map
(a_min = q-3 iff t < T1(w), else q-4; L = B(a_min-1) = B(3,1) resp. B(4,1))
+ the two comparison lemmas proved here:

  LEMMA D3 (K8053 Delta-identity, reused): S(3,1) - S(2,2) = (t-3)C(N-3,t-3)
    >= 0, = 0 iff t = 3.  (4-step Pascal derivation re-verified vs engine.)
  LEMMA D4 (NEW, universal): S(4,1) - S(2,2) <= -2 for all w >= 4, t >= 4,
    i.e. B(4,1) < B(2,2) ALWAYS at w >= 4 (no exception, no tie).
      Delta4 = -3C(N-4,t-1) - (t+2)C(N-4,t-2) + (t-6)C(N-4,t-3)
               + (t-4)C(N-4,t-4) - 1
             = A*H4(w,t)/den4 - 1,  A = C(N-4,t-1) >= 1,
      den4 = (N-t-2)(N-t-1)(N-t) > 0,
      H4 = -t^4 w^2 + 5t^4 w - 5t^4 - 3t^3 w^3 + 17t^3 w^2 - 40t^3 w + 26t^3
           + 11t^2 w^2 - 23t^2 w + 37t^2 - 20tw - 10t + 24.
      Proof: d2H4/dw2 = -2t^2(t^2+9tw-17t-11) < 0 on the domain (so dH4/dw
      strictly decreasing in w); dH4/dw(4,t) = -t(3t^3+48t^2-65t+20) with
      u-expansion (u=t-4) 3u^3+84u^2+463u+720 all-positive, so < 0; hence
      H4 strictly decreasing in w, H4(w,t) <= H4(4,t) = -(t-1)(t^3+55t^2
      -66t+24) with u-expansion of the cubic all-positive -> H4 < 0.
  LEMMA D4-3 (NEW, w=3 dichotomy): H4(3,t) = (t-1)(t^3-21t^2+46t-24);
    the cubic has a single root in (18,19) (decreasing to t~12.8, increasing
    after; cubic(18) = -168 < 0 < 128 = cubic(19)), so
    Delta4(3,t) <= -2 for 4 <= t <= 18 and Delta4(3,t) >= 2 for t >= 19
    (magnitude chain: H4 >= 2304, den4 = t(t-1)(t-2) <= t^3,
    A = C(2t-4,t-1) >= 2^(2t-4)/(2t-3), R(t) = 2^(2t-4)*2304/((2t-3)t^3)
    increasing with R(19) >= 3).
    -> w=3 blocks 0-1 winner map: q=4 tie; q in [5,9]: ladder B(q-4,q-2);
    q in [10,19]: B(2,2); q in [20,27]: ladder B(q-5,q-2).
    (Upgrades K8061 observation D's first B(2,2) window + cross(4)=20 to
    theorem grade. Blocks >= 2 need rung (5,1)+ vs B(2,2), still open.)

  LEMMA S11 (companion): S(1,1) - 2*Phi(3) = 4C(N-2,t-1) + 2(t-1)C(N-2,t-2)
    - 4 >= 36, equality iff (q,w) = (4,3); B-margin B(1,1) - Phi(3) >= 18.
    (2x K8058 Phi-decrease identity at d=2 + corner evaluation.)

Gates (fail-closed):
  W1  deficiency-coordinate closed form S(x,y) vs engine (grid, x>=1);
      plus d=1 champion regression S(0,1) == Phi(1) (x=0 is out of the
      closed form's scope: the t-stone is full, not deficient).
  W2  Delta3 identity (t-3)C(N-3,t-3) vs engine (grid) [K8053 regression].
  W3  Delta4 pure N-4 basis closed form vs engine + vs K8058 W mixed form.
  W4  rational normalization Delta4+1 == A*H4/den4 (exact Fractions, grid)
      + declared H4 polynomial identity (exact evaluation).
  W5  den4 > 0 on domain (algebraic + grid).
  W6  d2H4/dw2 < 0 on domain (exact poly + bound chain).
  W7  dH4/dw(4,t) < 0: u-expansion coefficients all positive + grid.
  W8  H4(4,t) < 0: factorization + cubic u-expansion all positive + grid.
  W9  conclusion: Delta4 <= -2 exact scan (w=4..30, t=4..120); rational
      G4 < 0 scan (w=4..60, t=4..5000); engine B(4,1) < B(2,2) spot grid.
  W10 w=3 dichotomy: H4(3,t) factorization; cubic single root in (18,19)
      (derivative root bounds 12 < r2 < 13 exact); sign table; Delta4(3,t)
      exact <= -2 on [4,18], >= 2 on [19,400]; magnitude chain R(t) exact.
  W11 winner map by full enumeration (~99 races): max below Phi(3) over all
      d>=2 classes == case-map prediction (w>=4 regions + w=3 blocks 0-1);
      achiever identity per region.
  W13 S11 champion margin: identity vs engine (grid); >= 36 scan;
      equality iff (4,3); corner proof pieces (t=3 closed form 2N(N-3),
      t>=4 termwise bounds).
  W14 q=4 universal tie: Delta3(t=3) == 0 -> B(3,1) == B(2,2) engine
      (w=3..20); M at q=4 == B(2,2) == B(0,3) (enumeration, small w).
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")

fails = []
def gate(name, ok, detail=""):
    if not ok:
        fails.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")
    else:
        print(f"pass {name}: {detail}")
    return ok

# ---------------- engine (conventions identical to caps-nt-universal-20261229) ----
def raw_S(p, q):
    t = q - 1
    k = sum(p)
    D = [r for r in p if r <= t - 1]
    h = sum(1 for r in p if r == t)
    caps = sum(2*comb(k-ri, t) + ri*comb(k-ri, t-1) - 2*h for ri in D)
    return caps + sum(D)

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return raw_S(p, q) // len(D)

def ndefic(p, q):
    return sum(1 for r in p if r <= q - 2)

def profiles(w, q):
    t = q - 1
    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))
            if p != (t,)*w:
                yield p
            return
        for v in range(min(maxv, t) + 1):
            yield from rec(prefix + [v], v, left - 1)
    yield from rec([], t, w)

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def defic_profile(x, y, q, w):
    """(x,y) deficiency coordinates -> stones (t-x, t-y, (q-1)^{w-2})."""
    t = q - 1
    return tuple(sorted([t-x, t-y] + [t]*(w-2)))

def S_xy(N, t, w, x, y):
    """Closed form of raw_S for deficiency-coord profile (x,y), any w>=3."""
    return (2*comb(N-y, t) + (t-x)*comb(N-y, t-1) - 2*(w-2) + (t-x)
            + 2*comb(N-x, t) + (t-y)*comb(N-x, t-1) - 2*(w-2) + (t-y))

def T1(w):
    return {3: 9, 4: 17}.get(w, 2*w*w - 6*w + 10)

def H4_poly(w, t):
    return (-t**4*w**2 + 5*t**4*w - 5*t**4 - 3*t**3*w**3 + 17*t**3*w**2
            - 40*t**3*w + 26*t**3 + 11*t**2*w**2 - 23*t**2*w + 37*t**2
            - 20*t*w - 10*t + 24)

def den4(N, t):
    return (N-t-2)*(N-t-1)*(N-t)

def Delta4_pure(N, t):
    return (-3*comb(N-4, t-1) - (t+2)*comb(N-4, t-2)
            + (t-6)*comb(N-4, t-3) + (t-4)*comb(N-4, t-4) - 1)

def Delta4_mixed(N, t):
    # K8058 W + 2C(N-2,t-1) + 6  (CF1)
    W = (-5*comb(N-4, t-1) - (t+6)*comb(N-4, t-2)
         + (t-8)*comb(N-4, t-3) + (t-4)*comb(N-4, t-4) - 7)
    return W + 2*comb(N-2, t-1) + 6

report = {"gates": {}}

# ---------------- W1: deficiency-coordinate closed form vs engine ----------
n = {"checked": 0, "bad": 0}
for q in range(5, 31):
    t = q - 1
    for w in range(3, 16):
        N = t*(w-1)
        for (x, y) in [(3, 1), (4, 1), (2, 2), (1, 1), (2, 1), (0, 1)]:
            e = raw_S(defic_profile(x, y, q, w), q)
            # closed form S_xy is valid for deficiency coords x >= 1 (both
            # leading stones < t, so both in D and h = w-2).  x = 0 means the
            # first stone equals t (full): the profile is the d=1 CHAMPION
            # (t, t-1, t^{w-2}) and S = Phi(1) exactly.
            c = S_xy(N, t, w, x, y) if x >= 1 else Phi_(N, t, w, 1)
            n["checked"] += 1
            if e != c:
                n["bad"] += 1
                print("W1 fail", q, w, x, y, e, c)
gate("W1 S(x,y) deficiency-coordinate closed form vs engine", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["W1"] = n

# ---------------- W2: Delta3 identity (K8053 regression) --------------------
n = {"checked": 0, "bad": 0, "min_pos": None, "zeros": []}
for q in range(4, 41):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        d3_engine = (raw_S(defic_profile(3, 1, q, w), q)
                    - raw_S(defic_profile(2, 2, q, w), q))
        d3_cf = (t-3)*comb(N-3, t-3)
        n["checked"] += 1
        if d3_engine != d3_cf:
            n["bad"] += 1
            print("W2 fail", q, w, d3_engine, d3_cf)
        if d3_cf == 0:
            n["zeros"].append((q, w))
        elif n["min_pos"] is None or d3_cf < n["min_pos"]:
            n["min_pos"] = d3_cf
ok = (n["bad"] == 0 and n["zeros"] == [(4, w) for w in range(3, 41)]
      and n["min_pos"] is not None and n["min_pos"] >= 2)
gate("W2 Delta3 == (t-3)C(N-3,t-3), zero iff t=3, min positive >= 2", ok,
     f"{n['checked']} pts, {n['bad']} bad, zeros t=3 only ({len(n['zeros'])} ws), "
     f"min positive={n['min_pos']}")
report["gates"]["W2"] = {**n, "zeros": f"{len(n['zeros'])} pts, all t=3"}

# ---------------- W3: Delta4 closed forms vs engine -------------------------
n = {"checked": 0, "bad": 0}
for q in range(5, 41):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        d4_engine = (raw_S(defic_profile(4, 1, q, w), q)
                    - raw_S(defic_profile(2, 2, q, w), q))
        n["checked"] += 1
        if not (d4_engine == Delta4_pure(N, t) == Delta4_mixed(N, t)):
            n["bad"] += 1
            print("W3 fail", q, w, d4_engine, Delta4_pure(N, t), Delta4_mixed(N, t))
gate("W3 Delta4 pure N-4 basis == engine == K8058 W mixed form", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["W3"] = n

# ---------------- W4: rational normalization --------------------------------
n = {"checked": 0, "bad": 0}
for w in range(3, 16):
    for t in range(4, 61):
        N = t*(w-1)
        A = comb(N-4, t-1)
        g = Fraction(H4_poly(w, t), den4(N, t))
        n["checked"] += 1
        if A*g - 1 != Delta4_pure(N, t):
            n["bad"] += 1
            print("W4 fail", w, t)
gate("W4 Delta4+1 == A*H4/den4 (exact rationals)", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["W4"] = n

# ---------------- W5: denominator positivity ---------------------------------
n = {"checked": 0, "bad": 0}
for w in range(3, 61):
    for t in range(4, 301):
        N = t*(w-1)
        n["checked"] += 1
        # algebraic: N-t-2 = (w-2)t-2 >= t-2 >= 2 > 0 for w>=3, t>=4
        if not ((N-t-2) == (w-2)*t - 2 and (w-2)*t - 2 >= 2 and den4(N, t) > 0):
            n["bad"] += 1
            print("W5 fail", w, t)
gate("W5 den4 = (N-t-2)(N-t-1)(N-t) > 0 (algebraic + grid)", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["W5"] = n

# ---------------- W6: d2H4/dw2 < 0 ------------------------------------------
def d2H4_dw2(w, t):
    return -2*t*t*(t*t + 9*t*w - 17*t - 11)
n = {"checked": 0, "bad": 0}
for w in range(4, 41):
    for t in range(4, 101):
        n["checked"] += 1
        # exact: t^2+9tw-17t-11 = t(t+9w-17)-11 >= 4*(4+36-17)-11 = 81 > 0,
        # increasing in t (2t+9w-17>0) and w (9t>0)
        bracket = t*t + 9*t*w - 17*t - 11
        lb = 4*(4 + 9*4 - 17) - 11
        if not (d2H4_dw2(w, t) < 0 and bracket >= lb and lb == 81
                and (2*t + 9*w - 17) > 0):
            n["bad"] += 1
            print("W6 fail", w, t)
gate("W6 d2H4/dw2 = -2t^2(t^2+9tw-17t-11) < 0 on w>=4, t>=4", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad, corner bound 81")
report["gates"]["W6"] = n

# ---------------- W7: dH4/dw(4,t) < 0 ---------------------------------------
def dH4_dw(w, t):
    return -t*(2*t**3*w - 5*t**3 + 9*t**2*w**2 - 34*t**2*w + 40*t**2
               - 22*t*w + 23*t + 20)
def dH4_dw_at4(t):
    return -t*(3*t**3 + 48*t**2 - 65*t + 20)
def u_expand():
    # coefficients of cubic in u = t-4, exact
    u3, u2, u1, u0 = 3, 48, -65, 20  # 3t^3+48t^2-65t+20
    # (u+4)^3 = u^3+12u^2+48u+64 ; (u+4)^2 = u^2+8u+16
    cu3 = u3
    cu2 = 12*u3 + u2
    cu1 = 48*u3 + 8*u2 + u1
    cu0 = 64*u3 + 16*u2 + 4*u1 + u0
    return (cu3, cu2, cu1, cu0)
n = {"checked": 0, "bad": 0}
coef = u_expand()
for t in range(4, 301):
    n["checked"] += 1
    if not (dH4_dw(4, t) == dH4_dw_at4(t) < 0):
        n["bad"] += 1
        print("W7 fail", t)
ok = n["bad"] == 0 and all(c > 0 for c in coef) and coef == (3, 84, 463, 720)
gate("W7 dH4/dw(4,t) = -t(3t^3+48t^2-65t+20) < 0, u-exp all positive", ok,
     f"{n['checked']} pts, {n['bad']} bad, u-exp {coef}")
report["gates"]["W7"] = {**n, "u_expansion": list(coef)}

# ---------------- W8: H4(4,t) < 0 --------------------------------------------
def H4_at4(t):
    return -(t-1)*(t**3 + 55*t**2 - 66*t + 24)
n = {"checked": 0, "bad": 0}
# u-expansion of the cubic at u=t-4: u^3+67u^2+422u+704 (all positive)
u3, u2, u1, u0 = 1, 55, -66, 24
cu3 = u3
cu2 = 12*u3 + u2
cu1 = 48*u3 + 8*u2 + u1
cu0 = 64*u3 + 16*u2 + 4*u1 + u0
coef8 = (cu3, cu2, cu1, cu0)
for t in range(4, 301):
    n["checked"] += 1
    if not (H4_poly(4, t) == H4_at4(t) < 0):
        n["bad"] += 1
        print("W8 fail", t, H4_poly(4, t), H4_at4(t))
    # cubic strictly increasing for t>=1: 3t^2+110t-66 > 0
    if not (3*t*t + 110*t - 66 > 0):
        n["bad"] += 1
        print("W8 monotonicity fail", t)
ok = n["bad"] == 0 and all(c > 0 for c in coef8) and coef8 == (1, 67, 422, 704)
gate("W8 H4(4,t) = -(t-1)(t^3+55t^2-66t+24) < 0, cubic u-exp all positive", ok,
     f"{n['checked']} pts, {n['bad']} bad, u-exp {coef8}")
report["gates"]["W8"] = {**n, "u_expansion": list(coef8)}

# ---------------- W9: conclusion scans ---------------------------------------
n = {"exact_scan": 0, "bad_exact": 0, "rat_scan": 0, "bad_rat": 0,
     "engine_pts": 0, "bad_engine": 0}
for w in range(4, 31):
    for t in range(4, 121):
        N = t*(w-1)
        n["exact_scan"] += 1
        if Delta4_pure(N, t) > -2:
            n["bad_exact"] += 1
            print("W9 exact fail", w, t, Delta4_pure(N, t))
for w in range(4, 61):
    for t in range(4, 5001):
        N = t*(w-1)
        n["rat_scan"] += 1
        if H4_poly(w, t) >= 0:
            n["bad_rat"] += 1
            print("W9 rat fail", w, t)
for (w, q) in [(4,18),(4,19),(4,25),(4,40),(5,31),(5,32),(5,50),(6,47),(6,48),
               (7,60),(7,61),(8,90),(8,91),(10,150),(10,151),(12,220),(15,300)]:
    t = q-1; N = t*(w-1)
    b41 = b_value(defic_profile(4, 1, q, w), q)
    b22 = b_value(defic_profile(2, 2, q, w), q)
    n["engine_pts"] += 1
    if not (b41 < b22 and Delta4_pure(N, t) == raw_S(defic_profile(4,1,q,w), q)
            - raw_S(defic_profile(2,2,q,w), q)):
        n["bad_engine"] += 1
        print("W9 engine fail", w, q)
ok = (n["bad_exact"] == 0 and n["bad_rat"] == 0 and n["bad_engine"] == 0)
gate("W9 Delta4 <= -2 (exact w<=30,t<=120), H4<0 (rat w<=60,t<=5000), engine B(4,1)<B(2,2)", ok,
     f"exact {n['exact_scan']} pts ({n['bad_exact']} bad), rat {n['rat_scan']} pts "
     f"({n['bad_rat']} bad), engine {n['engine_pts']} pts ({n['bad_engine']} bad)")
report["gates"]["W9"] = n

# ---------------- W10: w=3 dichotomy ----------------------------------------
n = {"poly_pts": 0, "bad_poly": 0, "sign_pts": 0, "bad_sign": 0,
     "chain_pts": 0, "bad_chain": 0}
def cubic3(t):
    return t**3 - 21*t**2 + 46*t - 24
# derivative roots of cubic3: (42 +- sqrt(1212))/6; 12 < r2 < 13 exactly:
# sqrt(1212): 30^2=900 < 1212 < 1296=36^2 -> r2 in (12, 13), exact integer bounds
assert 30**2 < 1212 < 36**2
r2_bounds_ok = (42+30)/6 == 12 and (42+36)/6 == 13  # r2 in (12,13)
for t in range(3, 1001):
    N = 2*t
    n["poly_pts"] += 1
    if H4_poly(3, t) != (t-1)*cubic3(t):
        n["bad_poly"] += 1
        print("W10 poly fail", t)
for t in range(4, 401):
    N = 2*t
    d4 = Delta4_pure(N, t)
    n["sign_pts"] += 1
    if t <= 18 and d4 > -2:
        n["bad_sign"] += 1; print("W10 sign fail low", t, d4)
    if t >= 19 and d4 < 2:
        n["bad_sign"] += 1; print("W10 sign fail high", t, d4)
# corner values and monotonicity structure
corner_ok = (cubic3(3) == -48 and cubic3(13) == -778 and cubic3(18) == -168
             and cubic3(19) == 128 and r2_bounds_ok)
# magnitude chain for t >= 19: Delta4+1 = A*G >= R(t) >= R(19) >= 3
def R_chain(t):
    A_lb = Fraction(2**(2*t-4), 2*t-3)   # C(2t-4,t-1) >= 2^(2t-4)/(2t-3)
    H4_lb = 2304                          # H4(3,t) >= 18*128 for t>=19
    den_ub = t**3                        # t(t-1)(t-2) <= t^3
    return A_lb * H4_lb / den_ub
chain_ok = True
prev = None
for t in range(19, 60):
    n["chain_pts"] += 1
    R = R_chain(t)
    # verify A_lb itself: C(2t-4,t-1) >= 2^(2t-4)/(2t-3)
    if Fraction(comb(2*t-4, t-1), 1) < Fraction(2**(2*t-4), 2*t-3):
        chain_ok = False; print("W10 A_lb fail", t)
    # verify H4 lower bound and den upper bound exactly
    if H4_poly(3, t) < 2304 or den4(2*t, t) > t**3:
        chain_ok = False; print("W10 bounds fail", t)
    if prev is not None and R <= prev:
        chain_ok = False; print("W10 R not increasing", t)
    prev = R
if not (R_chain(19) >= 3):
    chain_ok = False; print("W10 R(19) < 3")
# growth ratio argument: R(t+1)/R(t) = 4(2t-3)t^3/((2t-1)(t+1)^3) > 1 for t>=19
ratio_ok = all(
    Fraction(4*(2*t-3)*t**3, (2*t-1)*(t+1)**3) > 1 for t in range(19, 200))
# closed-form bound valid for ALL t >= 19: (2t-3)/(2t-1) >= 35/37,
# (t/(t+1))^3 >= (19/20)^3, so ratio >= 4*35*19^3/(37*20^3) > 1
ratio_bound = Fraction(4*35*19**3, 37*20**3)
ratio_ok = ratio_ok and ratio_bound > 1
ok = (n["bad_poly"] == 0 and n["bad_sign"] == 0 and corner_ok and chain_ok
      and ratio_ok)
gate("W10 w=3 dichotomy: H4(3,t)=(t-1)(t^3-21t^2+46t-24), root in (18,19), Delta4<=-2 / >=2, chain", ok,
     f"poly {n['poly_pts']} pts ({n['bad_poly']} bad), sign {n['sign_pts']} pts "
     f"({n['bad_sign']} bad), corners ok={corner_ok}, chain {n['chain_pts']} pts "
     f"ok={chain_ok}, ratio ok={ratio_ok}")
report["gates"]["W10"] = n

# ---------------- W11: winner map by enumeration ----------------------------
def predicted_M(w, q):
    t = q - 1
    if w >= 4:
        if t < T1(w):
            return ("ladder31", b_value(defic_profile(3, 1, q, w), q),
                    defic_profile(3, 1, q, w))
        else:
            return ("b22", b_value(defic_profile(2, 2, q, w), q),
                    defic_profile(2, 2, q, w))
    else:
        if q == 4:
            return ("tie", None, None)
        if q < 10:
            return ("ladder31", b_value(defic_profile(3, 1, q, w), q),
                    defic_profile(3, 1, q, w))
        if q < 20:
            return ("b22", b_value(defic_profile(2, 2, q, w), q),
                    defic_profile(2, 2, q, w))
        if q < 28:
            return ("ladder41", b_value(defic_profile(4, 1, q, w), q),
                    defic_profile(4, 1, q, w))
        return ("beyond", None, None)

races = [(w, q) for w in range(4, 8) for q in range(5, 13)]
races += [(4, q) for q in range(13, 31)]
races += [(5, q) for q in range(13, 34)]
races += [(3, q) for q in range(5, 28)]
races += [(9, 5), (10, 5), (12, 5), (15, 5), (20, 5)]
n11 = {"races": 0, "bad": 0, "w3_races": 0, "w3_bad": 0}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    below = None; achievers = set()
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b < P3 and (below is None or b > below):
            below = b; achievers = {p}
        elif b == below:
            achievers.add(p)
    kind, M, ach = predicted_M(w, q)
    if kind in ("beyond", "tie"):
        continue
    n11["races"] += 1
    if w == 3:
        n11["w3_races"] += 1
    ok = (below == M) and (ach in achievers)
    if not ok:
        n11["bad"] += 1
        if w == 3:
            n11["w3_bad"] += 1
        print(f"W11 fail w={w} q={q}: below={below} M={M} ach={ach} achievers={sorted(achievers)[:4]}")
ok = n11["bad"] == 0
gate("W11 winner map by full enumeration (w>=4 case map + w=3 blocks 0-1)", ok,
     f"{n11['races']} races, {n11['bad']} bad (w=3: {n11['w3_races']} races, {n11['w3_bad']} bad)")
report["gates"]["W11"] = n11

# ---------------- W13: S11 champion margin ----------------------------------
def S11_cf(N, t):
    return 4*comb(N-2, t-1) + 2*(t-1)*comb(N-2, t-2) - 4
n = {"checked": 0, "bad": 0, "min": None, "argmin": None}
for q in range(4, 41):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        # S(1,1) = 2*Phi(2) (champion, integer sum)
        s11_engine = raw_S(defic_profile(1, 1, q, w), q)
        ok = (s11_engine == 2*Phi_(N, t, w, 2)
              and s11_engine - 2*P3 == S11_cf(N, t))
        n["checked"] += 1
        if not ok:
            n["bad"] += 1
            print("W13 fail", q, w)
        val = S11_cf(N, t)
        if n["min"] is None or val < n["min"]:
            n["min"] = val; n["argmin"] = (q, w)
# corner proof pieces: t=3 -> 2N(N-3) (min 36 at N=6); t>=4 termwise >= 166
corner_ok = True
for w in range(3, 41):
    N = 3*(w-1)
    if S11_cf(N, 3) != 2*N*(N-3):
        corner_ok = False; print("W13 t=3 form fail", w)
    if 2*N*(N-3) < 36:
        corner_ok = False; print("W13 t=3 min fail", w)
for t in range(4, 41):
    for w in range(3, 41):
        N = t*(w-1)
        # termwise: C(N-2,t-1) >= C(N-2,3) >= C(6,3)=20; C(N-2,t-2) >= C(N-2,2) >= 15
        if not (comb(N-2, t-1) >= 20 and comb(N-2, t-2) >= 15):
            corner_ok = False; print("W13 termwise fail", t, w)
        if S11_cf(N, t) < 166:
            corner_ok = False; print("W13 t>=4 bound fail", t, w)
ok = (n["bad"] == 0 and n["min"] == 36 and n["argmin"] == (4, 3) and corner_ok)
gate("W13 S11 champion margin: identity vs engine, >= 36, equality iff (4,3)", ok,
     f"{n['checked']} pts, {n['bad']} bad, min={n['min']} at {n['argmin']}, corners ok={corner_ok}")
report["gates"]["W13"] = {**n, "corner_ok": corner_ok}

# ---------------- W14: q=4 universal tie ------------------------------------
n = {"checked": 0, "bad": 0, "enum_w": 0, "enum_bad": 0}
for w in range(3, 21):
    q = 4; t = 3; N = t*(w-1)
    b31 = b_value(defic_profile(3, 1, q, w), q)
    b22 = b_value(defic_profile(2, 2, q, w), q)
    n["checked"] += 1
    # Delta3(t=3) = 0 identically -> S equal -> B equal (both d=2)
    if not (b31 == b22 and (t-3)*comb(N-3, t-3) == 0):
        n["bad"] += 1
        print("W14 tie fail", w, b31, b22)
# enumeration: M at q=4 (small w) == B(2,2) == B(0,3)
for w in range(3, 8):
    q = 4; t = 3; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    below = None
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b < P3 and (below is None or b > below):
            below = b
    b22 = b_value(defic_profile(2, 2, q, w), q)
    b03 = b_value(defic_profile(3, 1, q, w), q)  # at q=4 rung (3,1) = (0,3)
    n["enum_w"] += 1
    if not (below == b22 == b03):
        n["enum_bad"] += 1
        print("W14 enum fail", w, below, b22, b03)
ok = n["bad"] == 0 and n["enum_bad"] == 0
gate("W14 q=4 universal tie B(3,1)=B(2,2) (all w), M = B(2,2) = B(0,3)", ok,
     f"{n['checked']} ws, {n['bad']} bad; enum {n['enum_w']} ws, {n['enum_bad']} bad")
report["gates"]["W14"] = n

# ---------------- summary ---------------------------------------------------
all_pass = len(fails) == 0
report["all_pass"] = all_pass
report["fails"] = fails
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "w4_b22window_verification.json"), "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if all_pass:
    print("ALL GATES PASS")
else:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
