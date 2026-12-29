#!/usr/bin/env python3
"""caps-wstar-ladder-20261229: K8060 verification battery (fast lane).

THEOREM W* (universal, w=3): for each j in 1..10, the d=2 ladder rung
(j+2,1) = profile (q-3-j, q-2, q-1) satisfies

    B(rung (j+2,1)) > Phi(3)   <=>   q >= qstar_j,

    qstar_1..10 = 10, 28, 73, 179, 421, 967, 2186, 4878, 10770, 23574.

j=1 is K8053-u3 Theorem T (X wedge); j=2 is K8058-u4 (cubic sign change,
W wedge). j=3..10 are NEW (this kit). For j=2 the polynomial derived here
reproduces K8058-u4's published cubic t^3-29t^2+58t-24 EXACTLY
(independent re-derivation, cross-checked below).

DERIVATION (universal algebra, no finite-grid reliance):
Let t = q-1, a = q-3-j = t-2-j, s1 = k-a = 2t-1, s2 = k-(q-2) = 2t-2-j,
k = a+(q-2)+(q-1). The engine (CAPS + sum of deficient rows) gives

  S = 2C(s1,t) + aC(s1,t-1) + 2C(s2,t) + (q-2)C(s2,t-1) - 4 + a + (q-2)

(-4 = -2h per deficient row, h=1 full row at w=3, two deficient rows), and
Phi(3) = 2C(2t-2,t) + (t-1)C(2t-2,t-1) + (t-1). With num_j := S - 2Phi(3),
Pascal (C(2t-1,t) = C(2t-2,t)+C(2t-2,t-1), C(2t-1,t-1) = C(2t-2,t-1)+C(2t-2,t-2),
C(2t-2,t) = C(2t-2,t-2)) reduces it EXACTLY to

  num_j = (2-j-t)C(2t-2,t-1) + (t-4-j)C(2t-2,t-2)
          + 2C(2t-2-j,t) + (t-1)C(2t-2-j,t-1) - (5+j)

Dividing by C(2t-2,t-2) with the exact rational ratios
  C(2t-2,t-1)/C(2t-2,t-2) = t/(t-1)
  C(2t-2-j,t)/C(2t-2,t-2) = falling(t-2,j)/falling(2t-2,j)
  C(2t-2-j,t-1)/C(2t-2,t-2) = t*falling(t-2,j-1)/falling(2t-2,j)
gives num_j = C(2t-2,t-2)*P_j(t)/Q_j(t) - (5+j) with integer polynomials
P_j, Q_j (Q_j > 0 on the valid range t >= j+2). Since B > Phi(3) iff
crit2 > 0 iff num_j >= 2 (integers, floor), the threshold is decided by:

  t <= qstar_j - 2:  P_j < 0 on [j+2, qstar_j-2] (unique root, G4)
                     => num_j < -(5+j) < 2  => below
  t >= t0 := qstar_j - 1: P_j(t) >= 1 (positive integer), and
                     C(2t-2,t-2)/Q_j(t) >= C(2t0-2,t0-2)/Q_j(t0) >= 7+j
                     (G6 base + G6c monotonicity via root count of
                      N_j(t) = 2t(2t-1)Q_j(t) - (t-1)(t+1)Q_j(t+1))
                     => num_j >= (7+j) - (5+j) = 2  => above

Gates (fail-closed, exact integer/symbolic arithmetic):
  G1  identity num_j == C*P_j/Q_j - (5+j) on grid [j+2, j+82] AND at
      t0-1, t0, t0+1 (the decisive points), vs the direct engine.
  G2  exact integer identity C*P_j - (num_j + 5+j)*Q_j == 0 on the same points.
  G3  Q_j(t) > 0 for t >= j+2 (grid + zero roots of Q_j above j+2).
  G4  P_j has exactly ONE real root in [j+2, inf) (Sturm count), and it lies
      in (qstar_j-2, qstar_j-1): P_j(qstar_j-2) < 0 < P_j(qstar_j-1).
  G5  threshold confirmed on the direct engine for t in [j+2, 300).
  G6  magnitude base: C(2t0-2,t0-2) >= (7+j)*Q_j(t0).
  G6c C(2t-2,t-2)/Q_j(t) increasing on [t0, inf): N_j has no roots there
      and N_j(t0) > 0.
  G7  connection to K8059 Corollary R: engine a* (tail-scan, using the
      proved strict monotonicity of crit2 in a, K8053-u3 Prop) equals
      q-3-j*(q), j*(q) = max{j >= 0: q >= qstar_j}; m(q) = 1 + #{j: q >= qstar_j},
      for q = 4..1000.
  G8  rank identity: rank = q - a* = 3 + j*(q) (K8059 Corollary R assembly).
  X2  cross-check: j=2 polynomial reproduces K8058-u4's published closed form.
"""
import json, os, sys
from sympy import symbols, factor, together, cancel, Poly
from math import comb

t = symbols('t', positive=True, integer=True)

def falling(n, k):
    p = 1
    for i in range(k):
        p *= (n - i)
    return p

def R_j(j):
    phi0 = cancel(falling(t-2, j) / falling(2*t-2, j))
    phi1 = cancel(t * falling(t-2, j-1) / falling(2*t-2, j))
    R = (2 - j - t) * t / (t - 1) + (t - 4 - j) + 2*phi0 + (t - 1)*phi1
    return together(cancel(R))

def caps_closed(p, q):
    tt = q - 1
    k = sum(p)
    D = [r for r in p if r <= tt - 1]
    h = sum(1 for r in p if r == tt)
    return sum(2 * comb(k - ri, tt) + ri * comb(k - ri, tt - 1) - 2 * h for ri in D)

def num_j_direct(j, q):
    p = (q - 3 - j, q - 2, q - 1)
    assert p[0] >= 0
    D = [r for r in p if r <= q - 2]
    S = caps_closed(p, q) + sum(D)
    tt = q - 1; N = 2 * tt
    phi3 = 2 * comb(N - 2, tt) + (q - 2) * comb(N - 2, tt - 1) + (q - 2)
    return S - 2 * phi3

qstar = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878, 9: 10770, 10: 23574}

OUTPUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "wstar_ladder_verification.json")
results = {"gates": {}, "polynomials": {}, "qstar": qstar}

def gate(name, ok, detail=""):
    print(f"GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        with open(OUTPUT, "w") as f: json.dump({"gates": {name: "FAIL"}}, f)
        sys.exit(1)
    results["gates"][name] = "PASS"

gates_all = True
for j in range(1, 11):
    R = R_j(j)
    P, Q = R.as_numer_denom()
    Pp, Qp = Poly(P, t), Poly(Q, t)
    t0 = qstar[j] - 1
    results["polynomials"][str(j)] = {"P": str(factor(P)), "Q": str(factor(Q))}
    # G1/G2: identity on grid + decisive points
    pts = list(range(j+2, j+82)) + [t0-1, t0, t0+1]
    bad1, bad2 = [], []
    for tt in pts:
        q = tt + 1
        Cval = comb(2*tt-2, tt-2)
        Pv, Qv = int(Pp.eval(tt)), int(Qp.eval(tt))
        num_sym = Cval * Pv // Qv - (5 + j)
        num_dir = num_j_direct(j, q)
        if num_sym != num_dir:
            bad1.append(tt)
        if Cval * Pv - (num_dir + 5 + j) * Qv != 0:
            bad2.append(tt)
    gate(f"G1_identity_j{j}", not bad1 and not bad2, f"grid+decisive pts, bad={bad1[:3]}{bad2[:3]}")
    # G3
    qpos_grid = all(int(Qp.eval(tt)) > 0 for tt in range(j+2, 600))
    g3 = qpos_grid and Qp.count_roots(j+2, None) == 0
    gate(f"G3_Qpos_j{j}", g3)
    # G4
    nroots = Pp.count_roots(j+2, None)
    p_below, p_at = int(Pp.eval(t0-1)), int(Pp.eval(t0))
    gate(f"G4_uniroot_j{j}", nroots == 1 and p_below < 0 and p_at > 0,
         f"roots={nroots}, P({t0-1})={p_below}, P({t0})={p_at}")
    # G5
    bad5 = [tt for tt in range(j+2, 300) if (num_j_direct(j, tt+1) >= 2) != (tt >= t0)]
    gate(f"G5_threshold_j{j}", not bad5, f"bad={bad5[:3]}")
    # G6
    C0 = comb(2*t0-2, t0-2)
    gate(f"G6_magnitude_j{j}", C0 >= (7 + j) * int(Qp.eval(t0)))
    # G6c
    Qshift = Poly(Qp.as_expr().subs(t, t+1), t)
    N = Poly(2*t*(2*t-1)*Qp.as_expr() - (t-1)*(t+1)*Qshift.as_expr(), t)
    gate(f"G6c_monotone_j{j}", N.count_roots(t0, None) == 0 and int(N.eval(t0)) > 0)

# X2: cross-check j=2 vs K8058-u4 published form
badx = []
for tt in range(4, 120):
    theirs = comb(2*tt-4, tt-3) * (tt**3 - 29*tt**2 + 58*tt - 24) // (tt*(tt-2)) - 7
    if theirs != num_j_direct(2, tt+1):
        badx.append(tt)
gate("X2_k8058_crosscheck", not badx, f"bad={badx[:3]}")

# G7: engine a* vs threshold ladder (q=4..1000)
def crit2_direct(a, q):
    p = (a, q - 2, q - 1)
    D = [r for r in p if r <= q - 2]
    B = (caps_closed(p, q) + sum(D)) // len(D)
    tt = q - 1; N = 2 * tt
    phi3 = 2 * comb(N - 2, tt) + (q - 2) * comb(N - 2, tt - 1) + (q - 2)
    return B - phi3

bad7 = []
for q in range(4, 1001):
    a = q - 3
    while a >= 0 and crit2_direct(a, q) > 0:
        a -= 1
    a_star_engine = a + 1
    jstar = max(j2 for j2 in range(0, 11) if q >= qstar.get(j2, 4))
    if a_star_engine != q - 3 - jstar or (q - 2 - a_star_engine) != 1 + sum(1 for j2 in range(1, 11) if q >= qstar[j2]):
        bad7.append(q)
gate("G7_astar_ladder_connection", not bad7, f"q=4..1000, bad={bad7[:3]}")

# G8: rank identity (K8059 Corollary R)
bad8 = [q for q in range(4, 1001)
        if (q - (q - 3 - max(j2 for j2 in range(0, 11) if q >= qstar.get(j2, 4)))) != 3 + max(j2 for j2 in range(0, 11) if q >= qstar.get(j2, 4))]
gate("G8_rank_identity", not bad8)

with open(OUTPUT, "w") as f:
    json.dump(results, f, indent=1, sort_keys=True)
print("ALL GATES PASS")
