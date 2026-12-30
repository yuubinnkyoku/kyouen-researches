#!/usr/bin/env python3
"""verify_j45_nalt.py — K8197 (caps j=4/5 N_alt closed forms + coverage) fail-closed verifier.

Theorems verified (see README.md for the hand proofs):
  C11  j=4:  N_alt(4,k,t) = k + (k-2)(2t-7)/(t-3)          (3<=k<=t, t>=4)
             interior rho_r = r EXACTLY (B_r = +-(k-1)!/r! * (t-3))
             boundary rho_{k-3} = (k-3)(t-3)/(2t-7) <= k-3
             chain: 2k-6 < 2k-4 < 2k-2 <= V_top
  C12  j=5:  N_alt(5,k,t) = max{V_b, V_i}                  (5<=k<=t, t>=5)
             V_b = (k-1)+(k-3)(2t-7)/(2t-8)   (boundary pair)
             V_i = (k-2)+(k-4)(5t-17)/(4t-14) (top interior pair)
             interior V_r strictly increasing: dV = 2 + a(ak-2)/((a(k-r-1)-2)(a(k-r)-2)) > 0, a=t-3
             crossover: V_i >= V_b  iff  k >= k*(t) = (12t^2-94t+181)/(t^2-9t+19)  (t>=6)
             crossover enters domain k<=t iff t>=14 (cubic t^3-21t^2+113t-181)
  C13  coverage: N_alt(j,k,t) < 3t for j=4,5 (whole domain) => C9 regime = all w>=4
  C13b row: g_4(k) > -1 (all 2<=k<=t, w>=4); g_5(k) > -4 (k>=3), g_5(2) = -4 exact
  edges: g_4(2) = -1+(t-3)/(N-3); g_5(3) = -4+Num6/(3(N-3)(N-4)); g_4(3) closed form

Standard library only. Exact int/Fraction arithmetic throughout. Fail-closed.
"""
import json
from fractions import Fraction
from math import comb, factorial

F = Fraction
checks = 0
failures = []


def check(gate, label, cond):
    global checks
    checks += 1
    if not cond:
        failures.append(f"[{gate}] {label}")


def Num6(t, j):
    return 3*t*j*j - 15*t*j + 24*t - 2*j**3 + 9*j**2 - 13*j - 6


def kappa(j, t):
    return (j-5)*(t-j+1)


def B(j, t, k, r):
    """Falling-basis partial-fraction numerator B_r (K8194 C6b / K8195 C7')."""
    if r == k-2:
        return F(-kappa(j, t)*(k-1), 1)
    if r == k-3:
        return F((k-1)*(k-2)*Num6(t, j), 6)
    u = k - r
    return F((-1)**(k-r+1) * factorial(k-1), factorial(r)) * F(
        comb(j+u-5, u-1) * ((t-3)*u - (2*j-8)), u)


def N_alt_pairs(j, t, k):
    """Definition (K8195 C9): max over adjacent nonzero pairs of (2+r)+|B_{r-1}|/|B_r|."""
    vals = []
    for r in range(1, k-1):
        b1, b0 = B(j, t, k, r), B(j, t, k, r-1)
        if b1 == 0 or b0 == 0:
            continue
        vals.append(F(2+r) + abs(b0)/abs(b1))
    return max(vals) if vals else F(0)


def g_exact(j, t, k, w):
    """g_j(k) via K8194 C6b: 11-3j + sum B_r/D_r, N = t(w-1)."""
    N = t*(w-1)
    s = F(11-3*j)
    for r in range(0, k-1):
        D = 1
        for i in range(r, k-1):
            D *= (N-3-i)
        s += B(j, t, k, r)/F(D)
    return s


def Vb(j, t, k):
    if j == 4:
        return F(k-1) + F((k-3)*(t-3), 2*t-7)
    return F(k-1) + F((k-3)*(2*t-7), 2*t-8)


def Vi(j, t, k):
    return F(k-2) + F((k-4)*(5*t-17), 4*t-14)


def Vtop4(t, k):
    return F(k) + F((k-2)*(2*t-7), t-3)


def kstar(t):
    return F(12*t*t - 94*t + 181, t*t - 9*t + 19)


# ---------------- G1: closed forms ----------------
n1 = 0
for t in range(4, 44):
    for k in range(3, t+1):
        check("G1", f"j4 closed t={t} k={k}", N_alt_pairs(4, t, k) == Vtop4(t, k))
        n1 += 1
for t in (50, 100):
    for k in (3, 10, 25, t):
        check("G1", f"j4 closed large t={t} k={k}", N_alt_pairs(4, t, k) == Vtop4(t, k))
        n1 += 1
for t in range(5, 45):
    for k in range(4, t+1):
        exp = Vb(5, t, k) if k == 4 else max(Vb(5, t, k), Vi(5, t, k))
        check("G1", f"j5 two-regime t={t} k={k}", N_alt_pairs(5, t, k) == exp)
        n1 += 1
for t in (60, 100):
    for k in (5, 13, 20, 40, t):
        check("G1", f"j5 two-regime large t={t} k={k}",
              N_alt_pairs(5, t, k) == max(Vb(5, t, k), Vi(5, t, k)))
        n1 += 1
# j=5 k=3: no pairs (B_{k-2}=0, range empty) -> N_alt = 0
for t in range(5, 45):
    check("G1", f"j5 k=3 N_alt=0 t={t}", N_alt_pairs(5, t, 3) == 0)
    n1 += 1
# j=4 k=2 / j=5 k=2: no pairs
for t in range(4, 20):
    check("G1", f"j4 k=2 N_alt=0 t={t}", N_alt_pairs(4, t, 2) == 0)
    check("G1", f"j5 k=2 N_alt=0 t={t}", N_alt_pairs(5, t, 2) == 0)
    n1 += 2

# ---------------- G2: proof components ----------------
n2 = 0
# (a) j=4 interior exactness: B_r = (-1)^{k-r+1}(k-1)!/r!*(t-3), rho_r = r
for t in range(4, 24):
    for k in range(4, t+1):
        for r in range(0, k-3):  # interior r <= k-4
            u = k - r
            lhs = B(4, t, k, r)
            rhs = F((-1)**(k-r+1) * factorial(k-1) * (t-3), factorial(r))
            check("G2a", f"j4 interior B t={t} k={k} r={r}", lhs == rhs)
            n2 += 1
for t in range(4, 30):
    for k in range(5, t+1):
        for r in range(1, k-3):  # interior pairs (r-1,r), r <= k-4
            b1, b0 = B(4, t, k, r), B(4, t, k, r-1)
            check("G2a", f"j4 rho_r=r t={t} k={k} r={r}", abs(b0)/abs(b1) == r)
            n2 += 1
# (b) j=4 boundary pair exact + bound
for t in range(4, 40):
    for k in range(4, t+1):
        b1, b0 = B(4, t, k, k-3), B(4, t, k, k-4)
        rho = abs(b0)/abs(b1)
        check("G2b", f"j4 boundary rho t={t} k={k}",
              rho == F((k-3)*(t-3), 2*t-7))
        check("G2b", f"j4 boundary rho<=k-3 t={t} k={k}", rho <= k-3)
        n2 += 2
# (c) j=4 dominance chain (k>=5): interior max 2k-6 < V_b <= 2k-4 < 2k-2 <= V_top
for t in range(4, 40):
    for k in range(5, t+1):
        vt, vb = Vtop4(t, k), Vb(4, t, k)
        check("G2c", f"j4 V_top>=2k-2 t={t} k={k}", vt >= 2*k-2)
        check("G2c", f"j4 V_b<=2k-4 t={t} k={k}", vb <= 2*k-4)
        check("G2c", f"j4 chain t={t} k={k}", 2*k-6 < 2*k-4 < 2*k-2 <= vt)
        n2 += 3
# (d) j=5 interior exactness: B_r = (-1)^{k-r+1}(k-1)!/r!*((t-3)(k-r)-2)
for t in range(5, 24):
    for k in range(5, t+1):
        for r in range(0, k-3):
            u = k - r
            lhs = B(5, t, k, r)
            rhs = F((-1)**(k-r+1) * factorial(k-1) * ((t-3)*u - 2), factorial(r))
            check("G2d", f"j5 interior B t={t} k={k} r={r}", lhs == rhs)
            n2 += 1
for t in range(5, 30):
    for k in range(5, t+1):
        for r in range(1, k-3):
            b1, b0 = B(5, t, k, r), B(5, t, k, r-1)
            check("G2d", f"j5 rho_r closed t={t} k={k} r={r}",
                  abs(b0)/abs(b1) == F(r*((t-3)*(k-r+1)-2), (t-3)*(k-r)-2))
            n2 += 1
# (e) j=5 interior V_r strictly increasing: dV identity
for t in range(5, 40):
    for k in range(6, t+1):
        for r in range(1, k-4):  # pairs r and r+1 both interior: r+1 <= k-4
            a = t-3
            vr = F(2+r) + F(r*((t-3)*(k-r+1)-2), (t-3)*(k-r)-2)
            vr1 = F(2+r+1) + F((r+1)*((t-3)*(k-r)-2), (t-3)*(k-r-1)-2)
            dV = vr1 - vr
            rhs = F(2) + F(a*(a*k-2), (a*(k-r-1)-2)*(a*(k-r)-2))
            check("G2e", f"j5 dV identity t={t} k={k} r={r}", dV == rhs)
            check("G2e", f"j5 dV>0 t={t} k={k} r={r}", dV > 0)
            n2 += 2
# (f) j=5 boundary pair exact
for t in range(5, 40):
    for k in range(4, t+1):
        b1, b0 = B(5, t, k, k-3), B(5, t, k, k-4)
        check("G2f", f"j5 boundary rho t={t} k={k}",
              abs(b0)/abs(b1) == F((k-3)*(2*t-7), 2*t-8))
        n2 += 1
# (g) crossover identity, PROOF-GRADE polynomial coefficient comparison in t.
#     Claim: (V_i - V_b)*(4t-14)*(2t-8) == 2k(t^2-9t+19) - (24t^2-188t+362)
#     as polynomials in (k, t). LHS expands to k*A(t) + C(t) with
#     A(t) = (5t-17)(2t-8) - (2t-7)(4t-14),  C(t) = -4(5t-17)(2t-8) + 3(2t-7)(4t-14) - (4t-14)(2t-8)
#     Verify A(t) == 2(t^2-9t+19) and C(t) == -(24t^2-188t+362) as exact int polynomials.


def poly_mul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def poly_add(p, q):
    n = max(len(p), len(q))
    p = p + [0]*(n-len(p))
    q = q + [0]*(n-len(q))
    return [a+b for a, b in zip(p, q)]


def poly_scale(p, c):
    return [c*a for a in p]


# polynomials in t, ascending coefficients
p5t17 = [-17, 5]; p2t8 = [-8, 2]; p2t7 = [-7, 2]; p4t14 = [-14, 4]
A = poly_add(poly_mul(p5t17, p2t8), poly_scale(poly_mul(p2t7, p4t14), -1))
A_target = poly_scale([19, -9, 1], 2)
check("G2g", "crossover A(t)==2(t^2-9t+19)", A == A_target); n2 += 1
C = poly_add(poly_add(poly_scale(poly_mul(p5t17, p2t8), -4),
                      poly_scale(poly_mul(p2t7, p4t14), 3)),
             poly_scale(poly_mul(p4t14, p2t8), -1))
C_target = poly_scale([362, -188, 24], -1)
check("G2g", "crossover C(t)==-(24t^2-188t+362)", C == C_target); n2 += 1
# t^2-9t+19 > 0 for t >= 6 (exhaustive int check + monotone from t>=5)
for t in range(6, 400):
    check("G2g", f"t^2-9t+19>0 t={t}", t*t-9*t+19 > 0); n2 += 1
# crossover winner prediction on grid
for t in range(6, 66):
    ks = kstar(t)
    for k in range(5, t+1):
        wi = Vi(5, t, k) >= Vb(5, t, k)
        check("G2g", f"crossover winner t={t} k={k}", wi == (k >= ks))
        n2 += 1
for t in range(5, 6):  # t=5: V_b always wins in domain
    for k in range(5, t+1):
        check("G2g", f"t=5 Vb wins k={k}", Vb(5, t, k) > Vi(5, t, k))
        n2 += 1
# (h) domain entry of crossover: cubic t^3-21t^2+113t-181 >= 0 iff t >= 14
for t in range(6, 60):
    cub = t**3 - 21*t*t + 113*t - 181
    ks = kstar(t)
    check("G2h", f"cubic sign t={t}", (cub >= 0) == (ks <= t) == (t >= 14))
    n2 += 1
# cubic(14)=29>0, cubic'(14)=113>0, cubic''>0 for t>=7 -> increasing for t>=14 (general)
check("G2h", "cubic(14)=29", 14**3-21*196+113*14-181 == 29); n2 += 1
check("G2h", "cubic'(14)=113", 3*196-42*14+113 == 113); n2 += 1
for t in range(7, 200):
    check("G2h", f"cubic>=0 t={t}", 6*t-42 >= 0); n2 += 1

# ---------------- G3: coverage N_alt < 3t ----------------
n3 = 0
for t in range(4, 64):
    for k in range(3, t+1):
        check("G3", f"j4 coverage t={t} k={k}", N_alt_pairs(4, t, k) < 3*t)
        n3 += 1
for t in range(5, 64):
    for k in range(3, t+1):
        check("G3", f"j5 coverage t={t} k={k}", N_alt_pairs(5, t, k) < 3*t)
        n3 += 1
# component inequalities (cleared denominators, exact, ranges)
for t in range(4, 400):
    check("G3", f"(2t-7)/(t-3)<2 t={t}", F(2*t-7, t-3) < 2); n3 += 1
for t in range(5, 400):
    check("G3", f"(2t-7)/(2t-8)<=3/2 t={t}", F(2*t-7, 2*t-8) <= F(3, 2)); n3 += 1
    check("G3", f"(5t-17)/(4t-14)<=4/3 t={t}", F(5*t-17, 4*t-14) <= F(4, 3)); n3 += 1
# derived row bounds (k=t worst case), exact
for t in range(4, 200):
    check("G3", f"j4 V_top(k=t)<3t t={t}", Vtop4(t, t) < 3*t); n3 += 1
for t in range(5, 200):
    check("G3", f"j5 V_b(k=t)<3t t={t}", Vb(5, t, t) < 3*t); n3 += 1
    check("G3", f"j5 V_i(k=t)<3t t={t}", Vi(5, t, t) < 3*t); n3 += 1

# ---------------- G4: direct g confirmation (independent of C9 machinery) ----------------
n4 = 0
for t in range(4, 16):
    for k in range(2, t+1):
        for w in range(4, 16):
            g = g_exact(4, t, k, w)
            check("G4", f"g4>-1 t={t} k={k} w={w}", g > -1)
            n4 += 1
for t in range(5, 16):
    for k in range(2, t+1):
        for w in range(4, 16):
            g = g_exact(5, t, k, w)
            if k == 2:
                check("G4", f"g5(2)=-4 t={t} w={w}", g == -4)
            else:
                check("G4", f"g5>-4 t={t} k={k} w={w}", g > -4)
            n4 += 1

# ---------------- G5: edge exactness identities ----------------
n5 = 0
for t in range(4, 30):
    for w in range(4, 30):
        N = t*(w-1)
        check("G5", f"g4(2) edge t={t} w={w}",
              g_exact(4, t, 2, w) == F(-1) + F(t-3, N-3))
        check("G5", f"g5(2) edge t={t} w={w}", g_exact(5, t, 2, w) == -4)
        n5 += 2
for t in range(5, 30):
    for w in range(4, 30):
        N = t*(w-1)
        check("G5", f"g5(3) edge t={t} w={w}",
              g_exact(5, t, 3, w) == F(-4) + F(Num6(t, 5), 3*(N-3)*(N-4)))
        n5 += 1
for t in range(4, 30):
    for w in range(4, 30):
        N = t*(w-1)
        check("G5", f"g4(3) edge t={t} w={w}",
              g_exact(4, t, 3, w) == F(-1) + F(4*t-14, (N-3)*(N-4)) + F(2*(t-3), N-4))
        n5 += 1

report = {
    "experiment": "caps-j45-nalt-20261230",
    "k_item": "K8197",
    "all_pass": len(failures) == 0,
    "n_checks": checks,
    "n_failures": len(failures),
    "gate_counts": {"G1": n1, "G2": n2, "G3": n3, "G4": n4, "G5": n5},
    "failures": failures[:50],
}
with open(__file__.rsplit("/", 2)[0] + "/output/output_j45_nalt.json", "w") as f:
    json.dump(report, f, indent=1)
print(json.dumps({k: v for k, v in report.items() if k != "failures"}))
if failures:
    print("FIRST FAILURES:", failures[:10])
