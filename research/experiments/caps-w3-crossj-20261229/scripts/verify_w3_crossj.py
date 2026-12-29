#!/usr/bin/env python3
"""CAPS w=3 cross(j) theorem kit (fast lane, kit caps-w3-crossj-20261229).

MAIN THEOREM (full dichotomy, per j): for each j in {5..12}, with
t*_{m} = q*_m - 1 (K8062 rung thresholds q*_1..q*_10 =
10/28/73/179/421/967/2186/4878/10770/23574) and

    tc(j) := t*_{j-2} - 2^(j-1)      (= q*_{j-2} - 2^(j-1) - 1),

    Delta_j(3,t) = S(rung(j,1)) - S(2,2)  satisfies
      Delta_j(3,t) <= -2   for all t in [j, tc(j))
      Delta_j(3,t) >=  2   for all t >= tc(j)

i.e. B(j,1) < B(2,2) strictly below the crossing and > above, with a
single crossing at t = tc(j).  (j=4 is K8071 Lemma D4-3, tc(4)=19.)
Equivalently cross(j) := tc(j)+1 = q*_{j-2} - 2^(j-1):

    j        : 4    5    6    7    8     9     10    11     12
    cross(j) : 20   57   147  357  839   1930  4366  9746   21526

which upgrades K8061 observation D's cross family (4/20/57/147 finite
scan) to theorem grade for j=4..12 and extends it.

COROLLARY (w=3 winner map, blocks 3..10): in block m (q in
[q*_{m-1}, q*_m), ladder side L = B(m+2,1), j = m+2):

    B(2,2) wins M   for q in [q*_{m-1}, q*_m - 2^(m+1))
    ladder B(m+2,1) for q in [q*_m - 2^(m+1), q*_m)

(the B(2,2) sub-window is always nonempty: t*_{m-1} < tc(m+2)).
Together with K8071 (blocks 0-1, q < 28) and K8062 thresholds, the w=3
below-Phi(3) winner map is fully explicit for all q <= 23573.

PROOF (per j, machine-checked):
  Delta_j = A*P_j(t)/Q_j(t) + (3-j),  A = C(2t-2,t-2) >= 1,
  (X2 identity vs engine; derivation: closed form (X1) -> falling-
  factorial ratios -> cancel; P_j monic integer, Q_j integer;
  deg P_j = floor(j/2)+1, deg Q_j = floor(j/2).)
  Q_j > 0 and root-free on [j,oo) (X4 Sturm).
  P_j has exactly ONE real root in [j,oo), located in (tc-1, tc)
  (X4 Sturm interval counts); P_j(j) < 0, P_j(tc) > 0.
  Negative side (j >= 5): P_j <= -1 at integers (integer coefficients,
  no integer roots) => Delta_j <= -A/Q_j + 3-j < 3-j <= -2.
  Positive side: P_j >= 1 at integers => Delta_j >= A/Q_j + 3-j >= 2
  since A/Q_j >= j-1 on [tc,oo): base value at tc (X5 exact) +
  A/Q_j strictly increasing (N_j = 2t(2t-1)Q_j(t) - (t-1)(t+1)Q_j(t+1)
  root-free and positive on [tc,oo), X4).

Gates (fail-closed):
  X1  Delta_j closed form (2t-2 / 2t-j binomial basis) vs engine,
      j=4..12, t in [j, j+25].
  X2  rational identity A*P_j/Q_j + (3-j) == engine (exact Fractions),
      j=4..12, grid + decisive points (tc-1, tc, block edges).
  X3  declared P_j/Q_j coefficient tables match the derivation;
      P_j monic integer, deg P_j = floor((j-1)/2)+2; Q_j integer.
  X4  Sturm: roots(P_j,[j,oo)) == 1, in (tc-1,tc); roots(Q_j,[j,oo))
      == 0, Q_j(j) > 0; P_j(j) < 0; P_j(tc) > 0; roots(N_j,[tc,oo))
      == 0, N_j(tc) > 0.  Plus tc in block (t*_{j-3} < tc < t*_{j-2}).
  X5  magnitude: A(tc)/Q_j(tc) >= j-1 (exact rational), j=5..12.
  X6  engine regression: exhaustive sign scan j=5..8 (t in [j, tc]);
      decisive + block-edge points j=9..12; single sign change.
  X7  K8062 threshold regression: rung (j+2,1) below Phi(3) at
      t = q*_j - 2 and above at t = q*_j - 1, j=1..10 (engine).
  X8  winner map full enumeration (w=3): below-Phi(3) tier max and
      achiever == prediction at q in {28,56,57,73,100,147}
      (block 3 both sub-windows, block 4 start + both sub-windows).
  X9  cross table: cross(j) = q*_{j-2} - 2^(j-1), j=4..12; engine
      Delta_j <= -2 at t = cross(j)-2 and >= 2 at t = cross(j)-1;
      j=5,6 values match K8061's observed 57/147.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")
os.makedirs(OUT_DIR, exist_ok=True)

fails = []
def gate(name, ok, detail=""):
    if not ok:
        fails.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")
    else:
        print(f"pass {name}: {detail}")
    return ok

# ---------------- engine (conventions identical to caps kits) -------------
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
    t = q - 1
    return tuple(sorted([t-x, t-y] + [t]*(w-2)))

def delta_j_engine(j, tv, w=3):
    q = tv + 1
    return raw_S(defic_profile(j, 1, q, w), q) - raw_S(defic_profile(2, 2, q, w), q)

def delta_j_cf(j, tv):
    return (-2*comb(2*tv-2, tv) + (6-tv-j)*comb(2*tv-2, tv-1)
            + (tv-j)*comb(2*tv-2, tv-2)
            + 2*comb(2*tv-j, tv) + (tv-1)*comb(2*tv-j, tv-1) + 3 - j)

# ---------------- constants (K8062 published thresholds) ------------------
QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967,
         7: 2186, 8: 4878, 9: 10770, 10: 23574}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
def tc_of(j):
    return TSTAR[j-2] - 2**(j-1)
def cross_of(j):
    return QSTAR[j-2] - 2**(j-1)

# declared polynomial tables (P monic, integer coefficients, high->low)
P_TAB = {
    4:  [1, -21, 46, -24],
    5:  [1, -58, 129, -60],
    6:  [1, -150, 699, -970, 360],
    7:  [1, -360, 1695, -2344, 840],
    8:  [1, -846, 6925, -19404, 21124, -6720],
    9:  [1, -1937, 15881, -44455, 48270, -15120],
    10: [1, -4377, 55503, -261339, 559040, -521868, 151200],
    11: [1, -9757, 123677, -581579, 1242162, -1157544, 332640],
    12: [1, -21543, 391229, -2781085, 9775914, -17564012, 14705256, -3991680],
}
Q_TAB = {
    4:  [4, -10, 6],
    5:  [8, -20, 12],
    6:  [16, -80, 124, -60],
    7:  [32, -160, 248, -120],
    8:  [64, -544, 1616, -1976, 840],
    9:  [128, -1088, 3232, -3952, 1680],
    10: [256, -3328, 16256, -36992, 38928, -15120],
    11: [512, -6656, 32512, -73984, 77856, -30240],
    12: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
}

t_sym = sp.symbols('t', integer=True, positive=True)

def derive_PQ(j):
    R = (-2 + (6-t_sym-j)*t_sym/(t_sym-1) + (t_sym-j)
         + 2*FF(t_sym-2, j-2)/FF(2*t_sym-2, j-2)
         + (t_sym-1)*t_sym*FF(t_sym-2, j-3)/FF(2*t_sym-2, j-2))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t_sym); Q = sp.Poly(Q, t_sym)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

def peval(coeffs, x):
    r = 0
    for c in coeffs:
        r = r*x + c
    return r

def count_roots(coeffs, a, b):
    poly = sp.Poly(coeffs, t_sym)
    return int(sp.polys.polytools.count_roots(poly.as_expr(), a, b))

report = {"gates": {}}

# ---------------- X1: closed form vs engine -------------------------------
n = {"checked": 0, "bad": 0}
for j in range(4, 13):
    for tv in range(j, j + 26):
        n["checked"] += 1
        if delta_j_engine(j, tv) != delta_j_cf(j, tv):
            n["bad"] += 1
            print("X1 fail", j, tv)
gate("X1 Delta_j closed form vs engine (j=4..12, t in [j,j+25])",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["X1"] = n

# ---------------- X2: rational identity vs engine --------------------------
n = {"checked": 0, "bad": 0}
for j in range(4, 13):
    tc = tc_of(j)
    pts = list(range(j, j + 13))
    if j >= 5:
        pts += [TSTAR[j-3], tc-1, tc, tc+3, TSTAR[j-2]-1]
    else:
        pts += [tc-1, tc, tc+3, TSTAR[j-2]-1]
    for tv in sorted(set(p for p in pts if p >= j)):
        A = comb(2*tv-2, tv-2)
        val = Fraction(A) * Fraction(peval(P_TAB[j], tv), 1) \
              / Fraction(peval(Q_TAB[j], tv), 1) + (3 - j)
        n["checked"] += 1
        if val != delta_j_engine(j, tv):
            n["bad"] += 1
            print("X2 fail", j, tv)
gate("X2 Delta_j == A*P_j/Q_j + (3-j) exact vs engine",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["X2"] = n

# ---------------- X3: declared tables match derivation ----------------------
n = {"checked": 0, "bad": 0}
for j in range(4, 13):
    P, Q = derive_PQ(j)
    ok = ([int(c) for c in P.all_coeffs()] == P_TAB[j]
          and [int(c) for c in Q.all_coeffs()] == Q_TAB[j]
          and P.LC() == 1
          and all(c == int(c) for c in P.all_coeffs() + Q.all_coeffs())
          and P.degree() == j//2 + 1
          and Q.degree() == j//2)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("X3 fail", j, P.all_coeffs(), Q.all_coeffs())
gate("X3 declared P_j/Q_j tables match derivation (monic, integer, degrees)",
     n["bad"] == 0, f"j=4..12, {n['bad']} bad")
report["gates"]["X3"] = n

# ---------------- X4: Sturm counts ------------------------------------------
n = {"checked": 0, "bad": 0, "detail": []}
for j in range(4, 13):
    tc = tc_of(j)
    r_all = count_roots(P_TAB[j], j, sp.oo)
    r_mid = count_roots(P_TAB[j], tc-1, tc)
    q_all = count_roots(Q_TAB[j], j, sp.oo)
    q_j = peval(Q_TAB[j], j)
    p_j = peval(P_TAB[j], j)
    p_tc = peval(P_TAB[j], tc)
    # N_j = 2t(2t-1)Q(t) - (t-1)(t+1)Q(t+1)
    Qe = sp.Poly(Q_TAB[j], t_sym).as_expr()
    N = sp.expand(2*t_sym*(2*t_sym-1)*Qe - (t_sym-1)*(t_sym+1)*Qe.subs(t_sym, t_sym+1))
    Nc = [int(c) for c in sp.Poly(N, t_sym).all_coeffs()]
    n_all = count_roots(Nc, tc, sp.oo)
    n_tc = peval(Nc, tc)
    in_block = (j < 5) or (TSTAR[j-3] < tc < TSTAR[j-2])
    ok = (r_all == 1 and r_mid == 1 and q_all == 0 and q_j > 0
          and p_j < 0 and p_tc > 0 and n_all == 0 and n_tc > 0 and in_block)
    n["checked"] += 1
    n["detail"].append({"j": j, "roots_P_all": r_all, "roots_P_mid": r_mid,
                        "roots_Q_all": q_all, "roots_N_all": n_all})
    if not ok:
        n["bad"] += 1
        print("X4 fail", j, r_all, r_mid, q_all, q_j, p_j, p_tc, n_all, n_tc, in_block)
gate("X4 Sturm: P_j 1 root in [j,oo) at (tc-1,tc); Q_j root-free positive; "
     "N_j root-free positive on [tc,oo); tc in block",
     n["bad"] == 0, f"j=4..12, {n['bad']} bad")
report["gates"]["X4"] = n

# ---------------- X5: magnitude at tc ----------------------------------------
n = {"checked": 0, "bad": 0, "detail": []}
for j in range(5, 13):
    tc = tc_of(j)
    A = comb(2*tc-2, tc-2)
    mag = Fraction(A) / Fraction(peval(Q_TAB[j], tc), 1)
    ok = mag >= j - 1
    n["checked"] += 1
    n["detail"].append({"j": j, "tc": tc,
                        "mag_bitlen": mag.numerator.bit_length()})
    if not ok:
        n["bad"] += 1
        print("X5 fail", j)
gate("X5 magnitude A(tc)/Q_j(tc) >= j-1 (exact)", n["bad"] == 0,
     f"j=5..12, {n['bad']} bad; min bitlen "
     f"{min(d['mag_bitlen'] for d in n['detail'])}")
report["gates"]["X5"] = n

# ---------------- X6: engine sign regression --------------------------------
n = {"checked": 0, "bad": 0, "flips": {}}
for j in range(5, 9):  # exhaustive to tc
    tc = tc_of(j)
    prev = None; flips = 0; bad = 0
    for tv in range(j, tc + 1):
        d = delta_j_engine(j, tv)
        n["checked"] += 1
        want = (d <= -2) if tv < tc else (d >= 2)
        if not want:
            bad += 1; print("X6 fail", j, tv, d)
        s = 1 if d > 0 else (-1 if d < 0 else 0)
        if prev is not None and s != prev:
            flips += 1
        prev = s
    n["flips"][j] = flips
    if bad or flips != 1:
        n["bad"] += bad + (flips != 1)
for j in range(9, 13):  # decisive + edges
    tc = tc_of(j)
    pts = list(range(j, j + 16)) + [TSTAR[j-3], tc-2, tc-1, tc, tc+1, tc+2,
                                    TSTAR[j-2]-1]
    bad = 0
    for tv in sorted(set(p for p in pts if p >= j)):
        d = delta_j_engine(j, tv)
        n["checked"] += 1
        want = (d <= -2) if tv < tc else (d >= 2)
        if not want:
            bad += 1; print("X6 fail", j, tv, d)
    if bad:
        n["bad"] += bad
gate("X6 engine sign regression (exhaustive j=5..8 to tc; decisive j=9..12)",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad, flips "
     f"{n['flips']} (exhaustive lanes)")
report["gates"]["X6"] = n

# ---------------- X7: K8062 threshold regression ---------------------------
n = {"checked": 0, "bad": 0}
for jj in range(1, 11):
    for tv, want_above in ((QSTAR[jj] - 2, False), (QSTAR[jj] - 1, True)):
        q = tv + 1
        N = 2*tv
        phi3 = Phi_(N, tv, 3, 3)
        b_rung = b_value(defic_profile(jj + 2, 1, q, 3), q)
        above = b_rung > phi3
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("X7 fail", jj, tv, b_rung, phi3)
gate("X7 K8062 threshold regression (rung (j+2,1) vs Phi(3) at q*_j edges)",
     n["bad"] == 0, f"j=1..10, {n['checked']} pts, {n['bad']} bad")
report["gates"]["X7"] = n

# ---------------- X8: winner map full enumeration ---------------------------
def predict(q):
    """block m and winner for w=3, q >= 28. Returns (m, 'B22'|'ladder', j)."""
    t = q - 1
    m = min(k for k in range(3, 11) if q < QSTAR[k])
    # block m: q in [q*_{m-1}, q*_m); ladder side j = m+2
    j = m + 2
    if t < tc_of(j):
        return m, "B22", j
    return m, "ladder", j

n = {"checked": 0, "bad": 0, "detail": []}
for q in [28, 56, 57, 73, 100, 147]:
    t = q - 1
    N = 2*t
    phi3 = Phi_(N, t, 3, 3)
    m, side, j = predict(q)
    below = None; achievers = set()
    for p in profiles(3, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b >= phi3:
            continue
        if below is None or b > below:
            below = b; achievers = {p}
        elif b == below:
            achievers.add(p)
    want_ach = defic_profile(2, 2, q, 3) if side == "B22" \
        else defic_profile(j, 1, q, 3)
    want_val = b_value(want_ach, q)
    ok = (below == want_val and achievers == {tuple(want_ach)})
    n["checked"] += 1
    n["detail"].append({"q": q, "block": m, "side": side,
                        "M": below, "n_ach": len(achievers)})
    if not ok:
        n["bad"] += 1
        print("X8 fail", q, m, side, below, want_val, sorted(achievers)[:3])
gate("X8 winner map full enumeration (blocks 3-4, both sub-windows)",
     n["bad"] == 0, f"{n['checked']} races, {n['bad']} bad, "
     f"M values ok, achievers unique")
report["gates"]["X8"] = n

# ---------------- X9: cross table -------------------------------------------
n = {"checked": 0, "bad": 0, "table": {}}
K8061_observed = {4: 20, 5: 57, 6: 147}
for j in range(4, 13):
    c = cross_of(j)
    n["table"][j] = c
    ok = (delta_j_engine(j, c - 2) <= -2 and delta_j_engine(j, c - 1) >= 2)
    if j in K8061_observed:
        ok = ok and (c == K8061_observed[j])
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("X9 fail", j, c)
gate("X9 cross table cross(j) = q*_{j-2} - 2^(j-1), j=4..12, engine sign "
     "flip at edges; j=5,6 match K8061 observations",
     n["bad"] == 0, f"table {n['table']}, {n['bad']} bad")
report["gates"]["X9"] = n

# ---------------- write report ----------------------------------------------
report["all_pass"] = len(fails) == 0
out = os.path.join(OUT_DIR, "w3_crossj_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
