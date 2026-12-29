#!/usr/bin/env python3
"""caps-d3ladder-20261229 verifier (fast lane, K8078/K8079 candidates).

Fail-closed machine verification of:
  General-d structure (K8079 candidate):
    G1  MON  exact single-entry increment identity (dS >= 1), all d
    G2  DGEN S_d(3,1^{d-1}) - S_d(2,2,1^{d-2}) = (t-3)C(N-d-1,t-3), d=2..7
    G3  RU-d / SUB-d finite enumeration (d=3,4,5)
  d=3 ladder and Phi(4) tier (K8078 candidate):
    D1  S3(a) closed form vs engine, full range incl. champion = 3*Phi(3)
    D2  dS3(a) identity, >= 19 (corner (3,3,0))
    D3  D4(0) closed form vs engine, corner values
    D4  R31: D4(t-2) identity + branch bounds
    D5  S4(a) closed form vs engine, full range incl. champion = 4*Phi(4)
    D6  d=4 top margin identity >= 106
    D7  Phi4-Phi5 identity >= 28
    D8  Phi3-Phi4 identity >= 10
    D9  Phi non-increasing in d + step identity >= 0
    D10 B(3,1,1) <= Phi(4)-4: D4(t-3) identity >= 12 + ratio positivity
    D11 B(3,1,1) >= Phi(5)+5: S3(t-3)-3*Phi(5) identity >= 16
    D12 46-margin: 4*S3(t-3)-3*S4(t-2) identity >= 46
    D13 no-tie vs Phi(4) finite scan (labeled) + gap-structure data
    D14 TIER4 assembly finite check (full enumeration d>=3)
    D15 full d>=2 below-Phi(4) tier map (finite observation data)

Engine conventions identical to caps-nt-universal-20261229 / K8069:
  raw_S(p,q) = sum_{ri in D}[2C(k-ri,t) + ri*C(k-ri,t-1) - 2h] + sum(D)
  k = sum(p), D = [r <= t-1], h = #{r = t}, B = floor(raw_S/|D|)
  Phi(d) = 2C(N-d+1,t) + (t-1)C(N-d+1,t-1) - 2(w-d) + (t-1)
  N = t(w-1), t = q-1.  Ladder rung (a, q-2, ...) deficient values (t-a, 1, ...).
"""
import json, sys
from math import comb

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

def mkprof(dvals, q, w):
    """dvals: deficient values (t - r), length d <= w."""
    t = q - 1
    rows = [t - x for x in dvals] + [t]*(w - len(dvals))
    return tuple(sorted(rows, reverse=True))

def dvals_of(p, q):
    t = q - 1
    return sorted([t - r for r in p if r <= t-1], reverse=True)

# ---- closed forms (subject of the kit) ----
def S3_lad(N, t, w, a):
    return (2*comb(N-2,t) + a*comb(N-2,t-1) + a
            + 4*comb(N-t+a-1,t) + 2*(t-1)*comb(N-t+a-1,t-1)
            + 2*t - 2 - 6*(w-3))
def dS3_id(N, t, w, a):
    m = N - t + a - 1
    return comb(N-2,t-1) + 4*comb(m,t-1) + 2*(t-1)*comb(m,t-2) + 1
def D4_0_cf(N, t, w):
    return (4*comb(N-3,t) + (3*t-5)*comb(N-3,t-1)
            - 4*comb(N-t-1,t) - 2*(t-1)*comb(N-t-1,t-1) + t + 5)
def S4_lad(N, t, w, a):
    m = N - t + a - 2
    return (2*comb(N-3,t) + a*comb(N-3,t-1)
            + 6*comb(m,t) + 3*(t-1)*comb(m,t-1)
            - 8*(w-4) + a + 3*t - 3)

RESULTS = {}
FAILED = []
def gate(name, ok, detail):
    RESULTS[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS" if ok else "FAIL"), name, "--", detail)
    if not ok:
        FAILED.append(name)

# ================= G1: MON =================
import itertools
n_pts = 0; bad = 0; mn = None
for q in range(4, 13):
    t = q - 1
    for w in range(2, 9):
        for d in range(1, min(w, 4)+1):
            for vals in itertools.product(range(0, t), repeat=min(d, 3)):
                rows = list(vals[:min(d,3)]) + [t-1]*(d-min(d,3)) + [t]*(w-d)
                if any(r > t-1 for r in rows): continue
                p = tuple(sorted(rows, reverse=True))
                k = sum(p)
                D = [r for r in p if r <= t-1]
                if len(D) != d: continue
                for i in range(w):
                    if p[i] <= t-2:
                        p2 = tuple(sorted([p[j] + (1 if j == i else 0) for j in range(w)], reverse=True))
                        r1 = p[i]
                        dS_id = 1 + comb(k-r1, t-1)
                        Dl = list(D); Dl.remove(r1)
                        for r in Dl:
                            dS_id += 2*comb(k-r, t-1) + r*comb(k-r, t-2)
                        dS_eng = raw_S(p2, q) - raw_S(p, q)
                        n_pts += 1
                        if dS_eng != dS_id or dS_eng < 1:
                            bad += 1
                        mn = dS_eng if mn is None else min(mn, dS_eng)
gate("G1 MON exact increment identity (dS = 1 + C(k-r1,t-1) + sum_others[...]) and dS >= 1",
     bad == 0, f"{n_pts} pts, {bad} bad, min dS = {mn}")

# ================= G2: DGEN =================
n_pts = 0; bad = 0
for d in range(2, 8):
    for q in range(5, 26):
        t = q - 1
        for w in range(d, d+7):
            N = t*(w-1)
            pA = mkprof([3] + [1]*(d-1), q, w)
            pB = mkprof([2, 2] + [1]*(d-2), q, w)
            lhs = raw_S(pA, q) - raw_S(pB, q)
            rhs = (t-3)*comb(N-d-1, t-3)
            n_pts += 1
            if lhs != rhs:
                bad += 1
gate("G2 DGEN identity S_d(3,1^{d-1}) - S_d(2,2,1^{d-2}) = (t-3)C(N-d-1,t-3), d=2..7",
     bad == 0, f"{n_pts} pts, {bad} bad")

# ================= G3: RU-d / SUB-d enumeration =================
bad = 0; races = 0
for d in (3, 4, 5):
    for (q, w) in [(6,5),(7,5),(8,5),(6,6),(8,6),(9,6),(7,7),(10,6),(8,7),(6,8),(10,5),(12,4)]:
        if w < d: continue
        t = q-1
        profs = profiles(w, q)
        mx = None; mxs = None
        for p in profs:
            if ndefic(p, q) != d: continue
            dv = dvals_of(p, q)
            B = b_value(p, q)
            if dv == [1]*d: continue
            if mx is None or B > mx: mx = B
            if dv == [2] + [1]*(d-1): continue
            if mxs is None or B > mxs: mxs = B
        b_ru = b_value(mkprof([2]+[1]*(d-1), q, w), q)
        b_sub = b_value(mkprof([3]+[1]*(d-1), q, w), q)
        races += 1
        if mx != b_ru or mxs != b_sub:
            bad += 1
gate("G3 RU-d (max non-champ = B(2,1^{d-1})) / SUB-d (max excl. champ+top = B(3,1^{d-1})) enumeration d=3,4,5",
     bad == 0, f"{races} races, {bad} bad")

# ================= D1: S3 closed form =================
n_pts = 0; bad = 0
for q in range(4, 40):
    t = q - 1
    for w in range(3, 21):
        N = t*(w-1)
        P3 = Phi_(N,t,w,3)
        for a in range(0, t):
            p = mkprof([t-a, 1, 1], q, w)
            if raw_S(p, q) != S3_lad(N,t,w,a): bad += 1
            n_pts += 1
        if S3_lad(N,t,w,t-1) != 3*P3: bad += 1
gate("D1 S3(a) closed form vs engine (full range) + champion S3(t-1) = 3*Phi(3)",
     bad == 0, f"{n_pts} rung pts + champions, {bad} bad")

# ================= D2: dS3 =================
n_pts = 0; bad = 0; mn = None
for q in range(4, 40):
    t = q - 1
    for w in range(3, 21):
        N = t*(w-1)
        for a in range(0, t-1):
            ds = S3_lad(N,t,w,a+1) - S3_lad(N,t,w,a)
            if ds != dS3_id(N,t,w,a) or ds < 19: bad += 1
            mn = ds if mn is None else min(mn, ds)
            n_pts += 1
gate("D2 dS3(a) identity >= 19 (min at corner (t,w,a)=(3,3,0))",
     bad == 0, f"{n_pts} pts, {bad} bad, min dS3 = {mn}")

# ================= D3: D4(0) =================
n_pts = 0; bad = 0
for q in range(4, 40):
    t = q - 1
    for w in range(3, 21):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        d0 = 3*P4 - S3_lad(N,t,w,0)
        if d0 != D4_0_cf(N,t,w): bad += 1
        n_pts += 1
c33 = D4_0_cf(3*2, 3, 3); c34 = D4_0_cf(3*3, 3, 4)
gate("D3 D4(0) = 3*Phi(4)-S3(0) closed form vs engine grid; corners (3,3)->20, (3,4)->68",
     bad == 0 and c33 == 20 and c34 == 68, f"{n_pts} pts, {bad} bad, D4(0)|(3,3)={c33}, D4(0)|(3,4)={c34}")

# ================= D4: R31 =================
n_pts = 0; bad = 0
for q in range(4, 60):
    t = q - 1
    for w in range(3, 25):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        lhs = 3*P4 - S3_lad(N,t,w,t-2)
        rhs = 7 - comb(N-3,t-1) - (t-2)*comb(N-3,t-2)
        ok = (lhs == rhs)
        if w >= 4: ok = ok and (lhs <= -14)
        elif t == 3: ok = ok and (lhs == 1)
        else: ok = ok and (lhs <= -23)
        if not ok: bad += 1
        n_pts += 1
gate("D4 R31: D4(t-2) = 7 - C(N-3,t-1) - (t-2)C(N-3,t-2); w>=4: <= -14, w=3&t=3: = 1, w=3&t>=4: <= -23",
     bad == 0, f"{n_pts} pts, {bad} bad")

# ================= D5: S4 closed form =================
n_pts = 0; bad = 0
for q in range(5, 30):
    t = q - 1
    for w in range(4, 15):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        for a in range(0, t):
            p = mkprof([t-a, 1, 1, 1], q, w)
            if raw_S(p, q) != S4_lad(N,t,w,a): bad += 1
            n_pts += 1
        if S4_lad(N,t,w,t-1) != 4*P4: bad += 1
gate("D5 S4(a) closed form vs engine (full range) + champion S4(t-1) = 4*Phi(4)",
     bad == 0, f"{n_pts} rung pts + champions, {bad} bad")

# ================= D6: d=4 top margin =================
n_pts = 0; bad = 0; mn = None
for q in range(4, 45):
    t = q - 1
    for w in range(4, 22):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        lhs = 4*P4 - S4_lad(N,t,w,t-2)
        rhs = 7*comb(N-4,t-1) + (3*t-2)*comb(N-4,t-2) + 1
        if lhs != rhs or lhs < 106: bad += 1
        mn = lhs if mn is None else min(mn, lhs)
        n_pts += 1
gate("D6 4*Phi(4) - S4(t-2) = 7C(N-4,t-1) + (3t-2)C(N-4,t-2) + 1 >= 106 (min at (4,4))",
     bad == 0, f"{n_pts} pts, {bad} bad, min = {mn}")

# ================= D7: Phi4 - Phi5 =================
n_pts = 0; bad = 0; mn = None
for q in range(4, 45):
    t = q - 1
    for w in range(4, 22):
        N = t*(w-1)
        lhs = Phi_(N,t,w,4) - Phi_(N,t,w,5)
        rhs = 2*comb(N-4,t-1) + (t-1)*comb(N-4,t-2) - 2
        if lhs != rhs or lhs < 28: bad += 1
        mn = lhs if mn is None else min(mn, lhs)
        n_pts += 1
gate("D7 Phi(4)-Phi(5) = 2C(N-4,t-1) + (t-1)C(N-4,t-2) - 2 >= 28 (min at (4,4))",
     bad == 0, f"{n_pts} pts, {bad} bad, min = {mn}")

# ================= D8: Phi3 - Phi4 =================
n_pts = 0; bad = 0; mn = None
for q in range(4, 45):
    t = q - 1
    for w in range(3, 22):
        N = t*(w-1)
        lhs = Phi_(N,t,w,3) - Phi_(N,t,w,4)
        rhs = 2*comb(N-3,t-1) + (t-1)*comb(N-3,t-2) - 2
        if lhs != rhs or lhs < 10: bad += 1
        mn = lhs if mn is None else min(mn, lhs)
        n_pts += 1
gate("D8 Phi(3)-Phi(4) = 2C(N-3,t-1) + (t-1)C(N-3,t-2) - 2 >= 10 (min at (4,3))",
     bad == 0, f"{n_pts} pts, {bad} bad, min = {mn}")

# ================= D9: Phi non-increasing in d =================
n_pts = 0; bad = 0
for q in range(4, 30):
    t = q - 1
    for w in range(3, 13):
        N = t*(w-1)
        for d in range(3, w):
            lhs = Phi_(N,t,w,d) - Phi_(N,t,w,d+1)
            rhs = 2*comb(N-d,t-1) + (t-1)*comb(N-d,t-2) - 2
            if lhs != rhs: bad += 1
            # universal bound: N-d >= t-1 for d <= w (t>=3,w>=3) so C(N-d,t-1) >= 1
            if comb(N-d,t-1) < 1: bad += 1
            if lhs < 0: bad += 1
            n_pts += 1
gate("D9 Phi(d)-Phi(d+1) = 2C(N-d,t-1)+(t-1)C(N-d,t-2)-2 >= 0 with C(N-d,t-1) >= 1 (Phi non-increasing in d)",
     bad == 0, f"{n_pts} pts, {bad} bad")

# ================= D10: B(3,1,1) <= Phi(4)-4 =================
n_pts = 0; bad = 0; mn = None; mnloc = None
for q in range(4, 60):
    t = q - 1
    for w in range(3, 25):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        lhs = 3*P4 - S3_lad(N,t,w,t-3)
        rhs = 4*comb(N-4,t-1) + (t+1)*comb(N-4,t-2) - (t-3)*comb(N-4,t-3) + 8
        # integer-exact positivity of the negative term:
        # (t+1)C(N-4,t-2) >= (t-3)C(N-4,t-3) since C ratio = (N-t-1)/(t-2) and (t+1)(t(w-2)-1) >= (t-3)(t-2)
        pos_ok = (t+1)*(t*(w-2)-1) >= (t-3)*(t-2)
        if lhs != rhs or lhs < 12 or not pos_ok: bad += 1
        if mn is None or lhs < mn: mn = lhs; mnloc = (q,w)
        # engine cross-check of the conclusion
        b311 = b_value(mkprof([3,1,1], q, w), q)
        if b311 > P4 - 4: bad += 1
        n_pts += 1
gate("D10 D4(t-3) = 4C(N-4,t-1)+(t+1)C(N-4,t-2)-(t-3)C(N-4,t-3)+8 >= 12 -> B(3,1,1) <= Phi(4)-4 (rung (3,1,1) never exceeds Phi(4))",
     bad == 0, f"{n_pts} pts, {bad} bad, min D4(t-3) = {mn} at {mnloc}")

# ================= D11: B(3,1,1) >= Phi(5)+5 =================
n_pts = 0; bad = 0; mn = None
for q in range(4, 45):
    t = q - 1
    for w in range(4, 22):
        N = t*(w-1)
        P5 = Phi_(N,t,w,5)
        lhs = S3_lad(N,t,w,t-3) - 3*P5
        rhs = 2*comb(N-4,t-1) + (2*t-4)*comb(N-4,t-2) + (t-3)*comb(N-4,t-3) - 14
        if lhs != rhs or lhs < 16: bad += 1
        mn = lhs if mn is None else min(mn, lhs)
        n_pts += 1
gate("D11 S3(t-3)-3*Phi(5) = 2C(N-4,t-1)+(2t-4)C(N-4,t-2)+(t-3)C(N-4,t-3)-14 >= 16 -> B(3,1,1) >= Phi(5)+5",
     bad == 0, f"{n_pts} pts, {bad} bad, min = {mn}")

# ================= D12: 46-margin =================
n_pts = 0; bad = 0; mn = None; mnloc = None
for q in range(4, 45):
    t = q - 1
    for w in range(4, 22):
        N = t*(w-1)
        lhs = 4*S3_lad(N,t,w,t-3) - 3*S4_lad(N,t,w,t-2)
        rhs = 5*comb(N-4,t-1) + (5*t-10)*comb(N-4,t-2) + 4*(t-3)*comb(N-4,t-3) - 29
        if lhs != rhs or lhs < 46: bad += 1
        if mn is None or lhs < mn: mn = lhs; mnloc = (q,w)
        n_pts += 1
gate("D12 4*S3(t-3)-3*S4(t-2) = 5C(N-4,t-1)+(5t-10)C(N-4,t-2)+4(t-3)C(N-4,t-3)-29 >= 46 -> B(3,1,1) > B(2,1,1,1)",
     bad == 0, f"{n_pts} pts, {bad} bad, min = {mn} at {mnloc}")

# ================= D13: no-tie vs Phi(4) finite scan =================
n_pts = 0; ties = 0; mn_pos = None; mn_pos_loc = None; mx_neg = None
for q in range(4, 60):
    t = q - 1
    for w in range(3, 25):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        for a in range(0, t-1):  # non-champion rungs
            d4 = 3*P4 - S3_lad(N,t,w,a)
            n_pts += 1
            if d4 in (0, -1, -2): ties += 1
            if d4 > 0 and (mn_pos is None or d4 < mn_pos):
                mn_pos = d4; mn_pos_loc = (q, w, a)
            if d4 < 0 and (mx_neg is None or d4 > mx_neg):
                mx_neg = d4
gate("D13 no-tie vs Phi(4) finite scan (labeled finite): D4(a) not in {0,-1,-2}",
     ties == 0, f"{n_pts} rung pts, ties={ties}, min positive D4={mn_pos} at {mn_pos_loc}, max negative D4={mx_neg}")
RESULTS["D13_gap_structure_data"] = {
    "min_positive_D4": mn_pos, "at": mn_pos_loc, "max_negative_D4": mx_neg,
    "note": "d=2 NT window-skip (base>=18, step>=23, landing<=-5) has NO d=3 analogue: landings occur adjacent to the window (D4=1), yet {0,-1,-2} is never hit on this grid (finite, labeled)."}

# ================= D14: TIER4 assembly finite check =================
bad = 0; races = 0; tier_map = {}
for q in range(4, 15):
    t = q - 1
    for w in range(3, 9):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        profs = profiles(w, q)
        mx = None; arg = None
        for p in profs:
            d = ndefic(p, q)
            if d < 3: continue
            B = b_value(p, q)
            if B < P4 and (mx is None or B > mx):
                mx = B; arg = prof_name_local = str(dvals_of(p, q))
        if (q, w) == (4, 3):
            expect = b_value(mkprof([2,1,1], q, w), q)
        else:
            expect = b_value(mkprof([3,1,1], q, w), q)
        races += 1
        tier_map[f"q{q}_w{w}"] = {"tier": mx, "argmax": arg, "Phi4": P4}
        if mx != expect: bad += 1
gate("D14 TIER4 assembly finite check: max{B : d>=3, B < Phi(4)} = B(2,1,1) at (4,3), else B(3,1,1)",
     bad == 0, f"{races} races, {bad} bad")
RESULTS["D14_tier_map_d3plus"] = tier_map

# ================= D15: full d>=2 tier map (finite observation) =================
bad = 0; races = 0; full_map = {}
for q in range(4, 13):
    t = q - 1
    for w in range(3, 8):
        N = t*(w-1)
        P4 = Phi_(N,t,w,4)
        profs = profiles(w, q)
        mx = None; arg = None
        for p in profs:
            d = ndefic(p, q)
            if d < 2: continue
            B = b_value(p, q)
            if B < P4 and (mx is None or B > mx):
                mx = B; arg = str(dvals_of(p, q))
        races += 1
        full_map[f"q{q}_w{w}"] = {"tier": mx, "argmax": arg, "Phi4": P4}
gate("D15 full d>=2 below-Phi(4) tier map (finite observation, no universal claim)",
     races > 0, f"{races} races recorded; winners alternate between d=2 classes and (3,1,1)")
RESULTS["D15_full_tier_map_d2plus"] = full_map

out = {"kit": "caps-d3ladder-20261229",
       "all_pass": len(FAILED) == 0,
       "failed_gates": FAILED,
       "gates": RESULTS}
with open(__file__.replace("scripts/verify_d3ladder.py", "output/d3ladder_verification.json"), "w") as f:
    json.dump(out, f, indent=1, default=str)
print()
print("ALL GATES PASS" if not FAILED else f"FAILED: {FAILED}")
sys.exit(0 if not FAILED else 1)
