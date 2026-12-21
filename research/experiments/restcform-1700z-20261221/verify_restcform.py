#!/usr/bin/env python3
"""verify_restcform.py — Closed forms of the rest-method C/j and D/j^2 coefficients
====================================================================================
K2788 next-task 6 / new K item (restcform-1700z-20261221 kit)

CLAIMS (PROVED-level derivations, algebraic Taylor identities, hand-checkable):

  rest_n(j) := j^n * (T_lo(j, x_trunc_{n-2}) - 1)
             = G'(c0)*e_n  +  C_n/j  +  D_n/j^2  +  O(j^-3)

  (1)  C_n = G'(c0)*e_{n+1} + H'(c0)*e_n
  (2)  D_n = G'(c0)*e_{n+2} + H'(c0)*e_{n+1} + (K'(c0) - H''(c0)*gamma)*e_n

Derivation (exact Taylor difference; T_lo = exact crossing function,
T_lo(j, x*(j)) = 1 identically, x_trunc through d_{n-2}, so
Delta = x* - x_trunc = d_{n-1}/j^{n-1} + d_n/j^n + ...):

  T_lo(x_trunc) - 1 = -T_lo_x(x*)*Delta - T_lo_xx(x*)*Delta^2/2 - ...
    (Delta^2 term is O(j^-n): negligible for the first three coefficients)
  T_lo_x(j, x*) = d/dc [F + G(c)/j + H(c)/j^2 + K(c)/j^3 + ...]_{c=c*(j)}
     = G'/j + H'/j^2 + (H''*d_1 + K')/j^3 + O(j^-4)
       (F' = 0: F == 1; G'' = 0: G is degree-1 in b, b linear in c;
        c* = c0 + d_1/j + ..., d_1 = -gamma)
  j^n * T_lo_x * Delta, collecting powers:
    j^0 : -G'*d_{n-1}                       = G'*e_n          (d_k = -e_{k+1}, k>=3)
    j^-1: -(G'*d_n + H'*d_{n-1})            = G'*e_{n+1} + H'*e_n          = C_n
    j^-2: -(G'*d_{n+1} + H'*d_n + (H''*d_1+K')*d_{n-1})
                                           = G'*e_{n+2} + H'*e_{n+1} + (K' - H''*gamma)*e_n = D_n

Numerical confirmation: n = 15, 16, 17 against the raw rest(j) tables of the
published kits (e15/e16/e17, prec130), n = 18 consistency check (e19 unknown).
C is extracted from the sharpest (lowest-noise) window (1e6,3e6) with the
D-bias correction C_fit = C + D_pred*(1/j1+1/j2); the residual is then at the
rounding limit of the published 10-decimal rest values (+-7.5e-5 in C).

All constants are published values (K2761 gamma, K2762 delta, e4fourth kit
K2764-lineage letter derivatives, e15/e16/e17/e18 closed forms).
"""
from decimal import Decimal, getcontext
getcontext().prec = 60

# ---------- published constants ----------
GAMMA = Decimal("0.93990088737540188632766609997492143703057774806324933")          # K2761
DELTA = Decimal("-1.2862120714677410069545066397167123518198587146139121")          # K2762
E4    = Decimal("1.9357585188332613287586244979242837274891261655393655")           # e4fourth
E5    = Decimal("-3.1300811251019384960442384532284390890981282987576949")         # e5fifth
Gp    = Decimal("-0.074395788593062676853374817592873340636156868746985838694")     # K2764
Hp    = Decimal("0.10980022525777598164920614144038803442453603376909453")         # K2764
Hpp   = Decimal("0.03670870846319728620480172281827977038260562250653183")         # e4fourth
Kp    = Decimal("-0.1298971062027692684952237046969015218599991338847331")         # e4fourth
Kpp   = Decimal("-0.1077577687989616623405682047459905348147009247859153")         # e5fifth
Lp    = Decimal("0.10195686687661557083613560959641467884468381582782904")         # e5fifth
Mc0   = Decimal("0.80029108750687785034437112478574151691699946881235852")         # e5fifth
E15   = Decimal("-1892.666967806056450244795589704896388337220061134146196988292564")
E16   = Decimal("3848.580036247850418437643186716410373840776285944717393561830582")
E17   = Decimal("-7873.960365210100973153766113503501259751013951274642517369471705")
E18   = Decimal("16197.627780249951723701437811524120213512472107495753802059868723")
E19_TREND = Decimal("-33482.77")   # e18 kit: e19_j 3-point trend [COMPUTED]

LAM3 = Kp - Hpp*GAMMA   # coefficient of e_n in D_n

# ---------- raw rest tables (prec130, valid points, from kit outputs) ----------
# e15 kit out-dbg-eq15.txt / e16 kit / e17 kit / e18 kit
REST15 = [(10**6, "140.8059574819"), (3*10**6, "140.8062869030"),
          (10**7, "140.8064022006"), (3*10**7, "140.8064351429")]
REST16 = [(10**6, "-286.3171383984"), (3*10**6, "-286.3178106390"),
          (10**7, "-286.3180459238"), (3*10**7, "-286.3181133666")]
REST17 = [(10**6, "585.7874211280"), (3*10**6, "585.7888008550"),
          (10**7, "585.7892837098")]                      # 3e7+ noise-garbage (kit-documented)
REST18 = [(10**5, "-1204.9925983427"), (3*10**5, "-1205.0210605575"),
          (10**6, "-1205.0310225744"), (3*10**6, "-1205.0338688882")]  # 1e7+ noise-limited

def tab(lst):
    return [(Decimal(j), Decimal(r)) for j, r in lst]

def fit3(pts):
    """least-squares A + C/j + D/j^2 (exact Decimal normal equations)."""
    S = [[Decimal(0)]*3 for _ in range(3)]; b = [Decimal(0)]*3
    for j, r in pts:
        x = [Decimal(1), Decimal(1)/j, Decimal(1)/j**2]
        for a in range(3):
            b[a] += x[a]*r
            for c in range(3): S[a][c] += x[a]*x[c]
    M = [row[:] + [b[i]] for i, row in enumerate(S)]
    for col in range(3):
        piv = max(range(col, 3), key=lambda rr: abs(M[rr][col]))
        M[col], M[piv] = M[piv], M[col]
        for rr in range(3):
            if rr != col:
                f = M[rr][col]/M[col][col]
                for cc in range(col, 4): M[rr][cc] -= f*M[col][cc]
    return [M[i][3]/M[i][i] for i in range(3)]

def pairC(pts, i, k):
    j1, r1 = pts[i]; j2, r2 = pts[k]
    return (r1 - r2)/(Decimal(1)/j1 - Decimal(1)/j2), (Decimal(1)/j1 + Decimal(1)/j2)

NPASS = NFAIL = 0
def gate(name, ok, detail=""):
    global NPASS, NFAIL
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if ok: NPASS += 1
    else: NFAIL += 1

print("=== verify_restcform: C_n and D_n closed forms (K2788 next-task 6) ===\n")
print(f"Lambda_3 = K'(c0) - H''(c0)*gamma = {LAM3}\n")

# ---- Gate A: convention check via the published j^-5 (e5) equation ----
print("Gate A: letter-derivative conventions (recompute e5 from j^-5 equation)")
e5_rec = (-Hp*E4 + Hpp*GAMMA*DELTA - Kp*DELTA + Kpp*GAMMA**2/2 - Lp*GAMMA + Mc0)/Gp
d_e5 = abs((e5_rec - E5)/E5)
gate("e5 recomputed = published e5", d_e5 < Decimal("1e-30"),
     f"rel {d_e5:.1e}  ({e5_rec:.16f} vs {E5:.16f})")

# ---- Gate B: leading term A_n = G'*e_n from 3-param fits ----
print("\nGate B: leading term A_n = G'(c0)*e_n (3-param fit on kit data)")
for n, pts, en in [(15, tab(REST15), E15), (16, tab(REST16), E16), (17, tab(REST17), E17)]:
    A, C, D = fit3(pts)
    rel = abs((A - Gp*en)/(Gp*en))
    gate(f"n={n}: A_fit = G'e_n", rel < Decimal("1e-8"), f"rel {rel:.1e}")

# ---- Gate C: C_n closed form, sharpest window with D-bias correction ----
print("\nGate C: C_n = G'e_{n+1} + H'e_n (sharpest window (1e6,3e6), D-bias corrected)")
print("        rounding limit of published 10-decimal rest data: ~7.5e-5 in C")
for n, pts, en, en1, en2 in [(15, tab(REST15), E15, E16, E17),
                             (16, tab(REST16), E16, E17, E18)]:
    Cpred = Gp*en1 + Hp*en
    Dpred = Gp*en2 + Hp*en1 + LAM3*en
    Cf, s = pairC(pts, 0, 1)                     # (1e6, 3e6)
    Cext = Cf - Dpred*s                          # D-bias correction
    Cext_raw = Cf                                 # without correction
    gate(f"n={n}: C_ext = C_pred (rounding limit)", abs(Cext - Cpred) < Decimal("2.5e-4"),
         f"ext {Cext:+.5f} vs pred {Cpred:+.5f} (diff {Cext - Cpred:+.2e})")
    gate(f"n={n}: D-bias correction improves match >3x",
         abs(Cext - Cpred)*3 < abs(Cext_raw - Cpred),
         f"raw diff {Cext_raw - Cpred:+.2e} -> corrected {Cext - Cpred:+.2e}")
# n=17: D_pred needs e19 (unknown) -> use trend; sensitivity dD/de19 = G' ~ 7e-2 => negligible
n, pts, en, en1 = 17, tab(REST17), E17, E18
Cpred = Gp*E18 + Hp*E17
# D_17 = G'e19 + H'e18 + L3*e17; e19 from the e18-kit trend (sensitivity dD/de19 = G' ~ 7e-2,
# trend uncertainty ~0.1 => D uncertainty ~7e-3 => C uncertainty ~1e-8: negligible)
Dpred = Gp*E19_TREND + Hp*E18 + LAM3*E17
Cf, s = pairC(pts, 0, 1)
Cext = Cf - Dpred*s
gate("n=17: C_ext = C_pred (D_pred uses e19 trend; e19 sensitivity ~1e-8)",
     abs(Cext - Cpred) < Decimal("2.5e-4"),
     f"ext {Cext:+.5f} vs pred {Cpred:+.5f} (diff {Cext - Cpred:+.2e})")

# ---- Gate D: raw pair fits, all clean windows ----
print("\nGate D: raw pair-fit C within 1e-3 rel of C_pred (clean windows)")
for n, pts, en, en1 in [(15, tab(REST15), E15, E16), (16, tab(REST16)[:3], E16, E17),
                        (17, tab(REST17), E17, E18)]:
    Cpred = Gp*en1 + Hp*en
    worst = Decimal(0)
    for a in range(len(pts)):
        for b in range(a+1, len(pts)):
            Cf, _ = pairC(pts, a, b)
            worst = max(worst, abs((Cf - Cpred)/Cpred))
    gate(f"n={n}: all pair fits", worst < Decimal("1e-3"), f"worst rel {worst:.1e}")

# ---- Gate E: n=18 consistency: e19 from D-corrected C18 ----
print("\nGate E: n=18 consistency (e19 3rd independent estimate)")
pts = tab(REST18)
Cf, s = pairC(pts, 2, 3)                          # sharpest window (1e6,3e6)
e20_est = E19_TREND*Decimal("-2.058")
Dpred18 = Gp*e20_est + Hp*E19_TREND + LAM3*E18
Cext18 = Cf - Dpred18*s
e19_est = (Cext18 - Hp*E18)/Gp
rel = abs((e19_est - E19_TREND)/E19_TREND)
gate("e19 from C18 (D-corrected) within 1e-4 of e19_j trend", rel < Decimal("1e-4"),
     f"e19 = {e19_est:.2f} vs trend {E19_TREND} (rel {rel:.1e})")
print(f"        (raw, uncorrected: {(Cf - Hp*E18)/Gp:.2f})")

# ---- Gate F: structure identity (algebraic) ----
print("\nGate F: C_n/(G'e_n) = e_{n+1}/e_n + H'/G' (algebraic identity, 60-digit)")
for n, en, en1 in [(15, E15, E16), (16, E16, E17), (17, E17, E18)]:
    Cpred = Gp*en1 + Hp*en
    lhs = Cpred/(Gp*en); rhs = en1/en + Hp/Gp
    gate(f"n={n}", abs(lhs - rhs) < Decimal("1e-55"), f"diff {abs(lhs-rhs):.1e}")
print(f"        H'/G' = {Hp/Gp:+.6f}  (e_n alternating => C_n alternating;")
print(f"         |C_{'{'}n+1{'}'}/C_n| ~ 2.057 = the e-ratio drift law)")

print(f"\n=== {NPASS} PASS / {NFAIL} FAIL ===")
import sys
sys.exit(0 if NFAIL == 0 else 1)
