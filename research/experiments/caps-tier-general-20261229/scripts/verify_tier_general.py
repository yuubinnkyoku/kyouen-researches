"""caps-tier-general-20261229 verifier (fast lane, K8086 candidate).

Theorem TIER-general (universal, m >= 4, w >= m, t >= 3):
  max{B(c) : d(c) >= m, B(c) < Phi(m+1)} = B(3, 1^{m-1})
Unified with TIER4 (K8078, m=3, single corner (t,w,m)=(3,3,3) -> B(2,1,1)):
  for all m >= 3 the below-Phi(m+1) tier (classes d >= m) is B(3,1^{m-1}),
  except (q,w,m) = (4,3,3).

Pieces (all universal, Pascal algebra + term-wise corner bounds):
  LAD  general d-ladder closed form S_d(a)
  I1   m*Phi(m+1) - S_m(t-2)   = (2m+1) - C(N-m,t-1) - (t-2)C(N-m,t-2)
  I2   m*Phi(m+1) - S_m(t-3)   = 2(m-1)C(N-m-1,t-1) + ((m-2)t-(m-4))C(N-m-1,t-2)
                                 - (t-3)C(N-m-1,t-3) + (2m+2)
  I3   S_m(t-3) - m*Phi(m+2)   = 2C(N-m-1,t-1) + (2t-4)C(N-m-1,t-2)
                                 + (t-3)C(N-m-1,t-3) - (4m+2)
  I4   (m+1)S_m(t-3) - m*S_{m+1}(t-2)
                             = (m+2)C(N-m-1,t-1) + (m+2)(t-2)C(N-m-1,t-2)
                               + (m+1)(t-3)C(N-m-1,t-3) - (2m^2+3m+2)
  R3m  C(N-m,t-1) + (t-2)C(N-m,t-2) >= 3m+1   (corner (3,m): (2m-3)(m-1);
       fails only for m=3, w=3 -> the TIER4 corner)
  T_m  ((m-2)t-(m-4))C(N-m-1,t-2) >= (t-3)C(N-m-1,t-3)
       (ratio (t(w-2)-m)/(t-2); u=m-2>=2 gives u^2(t-1)^2-4 >= (t-3)(t-2))
  SL_m S_m(t-3) - m*Phi(m+2) >= m              (needed w >= m+2)
  MG_m (m+1)S_m(t-3) - m*S_{m+1}(t-2) >= m(m+1) (needed w >= m+1)

Engine convention (K8069): raw_S(p,q) = sum_{r in D}[2C(k-r,t) + r*C(k-r,t-1)
- 2h] + sum(D), k = sum(p), D = [r <= t-1], h = #{r = t}, B = floor(raw_S/|D|),
Phi(d) = 2C(N-d+1,t) + (t-1)C(N-d+1,t-1) - 2(w-d) + (t-1), N = t(w-1).
"""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from math import comb

FAIL = []
GATES = {}

def gate(name, cond, detail):
    GATES[name] = {"pass": bool(cond), "detail": detail}
    if not cond:
        FAIL.append(name)
    print(("PASS " if cond else "FAIL ") + name + " -- " + detail)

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
    out = []
    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))
            if p != (t,)*w:
                out.append(p)
            return
        for v in range(min(maxv, t) + 1):
            rec(prefix + [v], v, left - 1)
    rec([], t, w)
    return out

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def S_closed(d, a, t, w):
    N = t * (w - 1)
    m_ = N - t + a - d + 2
    return (2*comb(N-d+1, t) + a*comb(N-d+1, t-1)
            + 2*(d-1)*comb(m_, t) + (d-1)*(t-1)*comb(m_, t-1)
            - 2*d*(w-d) + a + (d-1)*(t-1))

def S_engine(d, a, t, w):
    rows = [a] + [t-1]*(d-1) + [t]*(w-d)
    return raw_S(tuple(rows), t+1)

def c_m(m):
    return 2*m*m + 3*m + 2

# ---------- L1: LAD closed form vs engine + champion ----------
bad = 0; tot = 0
for d in range(2, 10):
    for w in range(d, d+6):
        for t in range(3, 14):
            for a in range(0, t):
                tot += 1
                if S_closed(d, a, t, w) != S_engine(d, a, t, w):
                    bad += 1
            N = t*(w-1)
            if S_closed(d, t-1, t, w) != d * Phi_(N, t, w, d):
                bad += 1
gate("L1 LAD general ladder closed form vs engine + S_d(t-1)=d*Phi(d)",
     bad == 0, f"{tot} rung pts + champions (d=2..9), {bad} bad")

# ---------- L2-L5: identities I1-I4 ----------
b1 = b2 = b3 = b4 = 0; n1 = n2 = n3 = n4 = 0
for m in range(3, 10):
    for w in range(m, m+7):
        for t in range(3, 14):
            N = t*(w-1)
            lhs = m*Phi_(N,t,w,m+1) - S_closed(m, t-2, t, w)
            rhs = (2*m+1) - comb(N-m, t-1) - (t-2)*comb(N-m, t-2)
            n1 += 1
            if lhs != rhs: b1 += 1
            lhs = m*Phi_(N,t,w,m+1) - S_closed(m, t-3, t, w)
            rhs = (2*(m-1)*comb(N-m-1, t-1) + ((m-2)*t-(m-4))*comb(N-m-1, t-2)
                   - (t-3)*comb(N-m-1, t-3) + (2*m+2))
            n2 += 1
            if lhs != rhs: b2 += 1
            lhs = S_closed(m, t-3, t, w) - m*Phi_(N,t,w,m+2)
            rhs = (2*comb(N-m-1, t-1) + (2*t-4)*comb(N-m-1, t-2)
                   + (t-3)*comb(N-m-1, t-3) - (4*m+2))
            n3 += 1
            if lhs != rhs: b3 += 1
            if w >= m+1:
                lhs = (m+1)*S_closed(m, t-3, t, w) - m*S_closed(m+1, t-2, t, w)
                rhs = ((m+2)*comb(N-m-1, t-1) + (m+2)*(t-2)*comb(N-m-1, t-2)
                       + (m+1)*(t-3)*comb(N-m-1, t-3) - c_m(m))
                n4 += 1
                if lhs != rhs: b4 += 1
gate("L2 I1 identity m*Phi(m+1)-S_m(t-2) (m=3..9)", b1 == 0, f"{n1} pts, {b1} bad")
gate("L3 I2 identity m*Phi(m+1)-S_m(t-3) (m=3..9)", b2 == 0, f"{n2} pts, {b2} bad")
gate("L4 I3 identity S_m(t-3)-m*Phi(m+2) (m=3..9)", b3 == 0, f"{n3} pts, {b3} bad")
gate("L5 I4 identity (m+1)S_m(t-3)-m*S_{m+1}(t-2), c_m=2m^2+3m+2 (m=3..9)",
     b4 == 0, f"{n4} pts, {b4} bad")

# ---------- L6: R3m bound ----------
bad = 0; mn = None; tot = 0
for m in range(4, 13):
    for w in range(m, m+9):
        for t in range(3, 26):
            N = t*(w-1)
            v = comb(N-m, t-1) + (t-2)*comb(N-m, t-2)
            tot += 1
            if v < 3*m+1: bad += 1
            if mn is None or v < mn: mn = v
    # corner exactness: (t,w)=(3,m)
    N = 3*(m-1)
    if comb(N-m, 2) + comb(N-m, 1) != (2*m-3)*(m-1):
        bad += 1
gate("L6 R3m: C(N-m,t-1)+(t-2)C(N-m,t-2) >= 3m+1 (m=4..12) + corner (2m-3)(m-1) exact",
     bad == 0, f"{tot} pts, {bad} bad, min={mn}")

# ---------- L7: T_m bracket nonnegativity + algebraic proof identity ----------
bad = 0; tot = 0
for m in range(4, 13):
    for w in range(m, m+9):
        for t in range(3, 26):
            N = t*(w-1)
            v = ((m-2)*t-(m-4))*comb(N-m-1, t-2) - (t-3)*comb(N-m-1, t-3)
            tot += 1
            if v < 0: bad += 1
# key algebraic identity of the proof: 4(t-1)^2-4 - (t-3)(t-2) == 3(t-2)(t+1)
for t in range(3, 100):
    if 4*(t-1)**2 - 4 - (t-3)*(t-2) != 3*(t-2)*(t+1):
        bad += 1
# ratio exactness spot check: C(n,k)/C(n,k-1) = (n-k+1)/k
for (n, k) in [(20, 5), (37, 9), (61, 12)]:
    if comb(n, k) * k != comb(n, k-1) * (n-k+1):
        bad += 1
gate("L7 T_m bracket >= 0 (m=4..12) + proof identity 4(t-1)^2-4-(t-3)(t-2)=3(t-2)(t+1)",
     bad == 0, f"{tot} pts, {bad} bad")

# ---------- L8: SL_m >= m (w >= m+2) ----------
bad = 0; mn = None; tot = 0
for m in range(4, 13):
    for w in range(m+2, m+2+9):
        for t in range(3, 26):
            N = t*(w-1)
            v = (2*comb(N-m-1, t-1) + (2*t-4)*comb(N-m-1, t-2)
                 + (t-3)*comb(N-m-1, t-3) - (4*m+2))
            tot += 1
            if v < m: bad += 1
            if mn is None or v < mn: mn = v
    # corner exactness (t,w)=(3,m+2): value 4m^2+6m+4
    N = 3*(m+1)
    if (2*comb(N-m-1, 2) + 2*comb(N-m-1, 1) - (4*m+2)) != 4*m*m + 6*m + 4:
        bad += 1
gate("L8 SL_m >= m (w>=m+2, m=4..12) + corner 4m^2+6m+4 exact",
     bad == 0, f"{tot} pts, {bad} bad, min={mn}")

# ---------- L9: MG_m >= m(m+1) (w >= m+1) ----------
bad = 0; mn = None; tot = 0
for m in range(4, 13):
    for w in range(m+1, m+1+9):
        for t in range(3, 26):
            N = t*(w-1)
            v = ((m+2)*comb(N-m-1, t-1) + (m+2)*(t-2)*comb(N-m-1, t-2)
                 + (m+1)*(t-3)*comb(N-m-1, t-3) - c_m(m))
            tot += 1
            if v < m*(m+1): bad += 1
            if mn is None or v < mn: mn = v
    # corner exactness (t,w)=(3,m+1): value 2m^3+m^2-5m-2
    N = 3*m
    v = ((m+2)*comb(N-m-1, 2) + (m+2)*1*comb(N-m-1, 1) - c_m(m))
    if v != 2*m**3 + m*m - 5*m - 2:
        bad += 1
gate("L9 MG_m >= m(m+1) (w>=m+1, m=4..12) + corner 2m^3+m^2-5m-2 exact",
     bad == 0, f"{tot} pts, {bad} bad, min={mn}")

# ---------- L10: spine ----------
bad = 0; tot = 0
for m in range(4, 13):
    for w in range(m, m+9):
        for t in range(3, 26):
            N = t*(w-1)
            tot += 1
            if Phi_(N,t,w,m) - Phi_(N,t,w,m+1) < 28:
                bad += 1
# Phi non-increasing on d <= w (Kit B D9 regression)
for w in range(3, 15):
    for t in range(3, 15):
        N = t*(w-1)
        for d in range(2, w):
            if Phi_(N,t,w,d) - Phi_(N,t,w,d+1) < 0:
                bad += 1
gate("L10 spine Phi(m)-Phi(m+1) >= 28 (m>=4) + Phi non-increasing regression",
     bad == 0, f"{tot}+ pts, {bad} bad")

# ---------- L11: TIER full enumeration (m=3..5) ----------
def tier_max_enum(m, t, w):
    N = t * (w - 1)
    phi = Phi_(N, t, w, m+1)
    best = None
    for p in profiles(w, t+1):
        d = ndefic(p, t+1)
        if d < m:
            continue
        b = b_value(p, t+1)
        if b >= phi:
            continue
        if best is None or b > best:
            best = b
    return best

def B_ladder(d, a, t, w):
    return S_engine(d, a, t, w) // d

viol = 0; races = 0
for m in range(3, 6):
    for w in range(m, min(m+4, 9)):
        for t in range(3, 9):
            races += 1
            best = tier_max_enum(m, t, w)
            if m == 3 and t == 3 and w == 3:
                ok = (best == B_ladder(3, t-2, t, w))  # corner: B(2,1,1)
            else:
                ok = (best == B_ladder(m, t-3, t, w))  # B(3,1^{m-1})
            if not ok:
                viol += 1
# corner reproduction values (Kit B regression): (3,3): B(2,1,1)=Phi(4)-1, B(3,1,1)=Phi(4)-7
N = 3*2
phi4 = Phi_(N, 3, 3, 4)
if B_ladder(3, 1, 3, 3) != phi4 - 1 or B_ladder(3, 0, 3, 3) != phi4 - 7:
    viol += 1
gate("L11 TIER full enumeration m=3..5 (72 races) + TIER4 corner (4,3) regression",
     viol == 0, f"{races} races, {viol} violations")

# ---------- L12: no-tie vs Phi(m+1) (finite, labeled) ----------
ties = 0; tot = 0; minpos = None; maxneg = None
for m in range(3, 8):
    for w in range(m, m+6):
        for t in range(3, 16):
            N = t*(w-1)
            phi = Phi_(N, t, w, m+1)
            for a in range(0, t-1):
                D = m*phi - S_engine(m, a, t, w)
                tot += 1
                if -(m-1) <= D <= 0:
                    ties += 1
                if D > 0 and (minpos is None or D < minpos): minpos = D
                if D < 0 and (maxneg is None or D > maxneg): maxneg = D
gate("L12 no-tie vs Phi(m+1), D in {-(m-1)..0} (finite, labeled)",
     ties == 0, f"{tot} rungs, {ties} ties, min positive D={minpos}, max negative D={maxneg}")

# ---------- summary ----------
all_pass = len(FAIL) == 0
out = {
    "kit": "caps-tier-general-20261229",
    "all_pass": all_pass,
    "failed_gates": FAIL,
    "gates": GATES,
}
here = os.path.dirname(os.path.abspath(__file__))
outdir = os.path.join(here, "..", "output")
os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, "tier_general_verification.json"), "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print()
print("ALL GATES PASS" if all_pass else "GATES FAILED: " + ", ".join(FAIL))
sys.exit(0 if all_pass else 1)
