"""caps-spine-complete-20261229 verifier (fast lane, K8087 candidate).
Fail-closed: every gate must PASS with 0 bad points, else exit 1.
Engine cross-check uses the same raw_S/Phi_ conventions as K8069/K8078/K8086.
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

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def G(N, t, d):
    """Closed form: Phi(d) - Phi(d+1)."""
    n = N - d
    return 2*comb(n, t-1) + (t-1)*comb(n, t-2) - 2

results = {}
def gate(name, ok, detail):
    results[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + " -- " + detail)
    if not ok:
        json.dump(results, open("output/spine_complete_verification.json", "w"), indent=1)
        sys.exit(1)

# ---- V1: closed form vs Phi_ difference (grid, incl. boundary d>w) ----
bad = 0; cnt = 0
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1)
        for d in range(2, w+3):
            cnt += 1
            if Phi_(N,t,w,d) - Phi_(N,t,w,d+1) != G(N,t,d):
                bad += 1
gate("V1 closed form G(d)=2C(N-d,t-1)+(t-1)C(N-d,t-2)-2 vs Phi difference",
     bad == 0, f"{cnt} pts (t=3..15, w=3..12, d=2..w+2), {bad} bad")

# ---- V2: G(2) >= 18, unique min at (t,w)=(3,3) ----
bad = 0; cnt = 0; mn = None; args = []
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1); g = G(N,t,2); cnt += 1
        if g < 18: bad += 1
        if mn is None or g < mn: mn = g; args = [(t,w)]
        elif g == mn: args.append((t,w))
gate("V2 G(2) >= 18 (unique min at (3,3) on grid)",
     bad == 0 and mn == 18 and args == [(3,3)],
     f"{cnt} pts, {bad} bad, min {mn} at {args}")

# ---- V3: G(d) >= 40 for 3 <= d <= w-1, unique min at (3,4,3) ----
bad = 0; cnt = 0; mn = None; args = []
for t in range(3, 16):
    for w in range(4, 13):
        N = t*(w-1)
        for d in range(3, w):
            g = G(N,t,d); cnt += 1
            if g < 40: bad += 1
            if mn is None or g < mn: mn = g; args = [(t,w,d)]
            elif g == mn: args.append((t,w,d))
gate("V3 G(d) >= 40 for 3<=d<=w-1 (unique min at (3,4,3) on grid)",
     bad == 0 and mn == 40 and args == [(3,4,3)],
     f"{cnt} pts, {bad} bad, min {mn} at {args}")

# ---- V4: G(w) >= 10, unique min at (3,3); second 28 ----
bad = 0; cnt = 0; mn = None; args = []
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1); g = G(N,t,w); cnt += 1
        if g < 10: bad += 1
        if mn is None or g < mn: mn = g; args = [(t,w)]
        elif g == mn: args.append((t,w))
sec = min(G(t*(w-1),t,w) for t in range(3,16) for w in range(3,13) if (t,w) != (3,3))
gate("V4 G(w) >= 10 (unique min at (3,3), second-min 28 on grid)",
     bad == 0 and mn == 10 and args == [(3,3)] and sec == 28,
     f"{cnt} pts, {bad} bad, min {mn} at {args}, second {sec}")

# ---- V5: champion chain Phi(2) > Phi(3) > ... > Phi(w) strict ----
bad = 0; cnt = 0
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1)
        for d in range(2, w):
            cnt += 1
            if Phi_(N,t,w,d) <= Phi_(N,t,w,d+1): bad += 1
gate("V5 champion chain Phi(2)>...>Phi(w) strict",
     bad == 0, f"{cnt} comparisons, {bad} bad")

# ---- V6: B(1,1) = Phi(2), B(1,1)-Phi(3) >= 18, 2115z identity ----
bad = 0; cnt = 0; mn = None; idbad = 0
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1)
        p = tuple([t-1, t-1] + [t]*(w-2))
        S = raw_S(p, t+1); b = S // 2; cnt += 1
        if b != Phi_(N,t,w,2): bad += 1
        gap = b - Phi_(N,t,w,3)
        if gap < 18: bad += 1
        if mn is None or gap < mn: mn = gap
        # S(1,1) - 2 Phi(3) = 2 G(2) = 4C(N-2,t-1) + 2(t-1)C(N-2,t-2) - 4
        if S - 2*Phi_(N,t,w,3) != 4*comb(N-2,t-1) + 2*(t-1)*comb(N-2,t-2) - 4:
            idbad += 1
gate("V6 B(1,1)=Phi(2) >= Phi(3)+18 + 2115z identity S(1,1)-2Phi(3)=2G(2)",
     bad == 0 and idbad == 0 and mn == 18,
     f"{cnt} pts, {bad} bad, {idbad} id-bad, min gap {mn}")

# ---- V7: strict monotonicity chains (t-step, w-step, d-antitone) ----
bad = 0; cnt = 0
for t in range(3, 15):
    for w in range(3, 12):
        N = t*(w-1); N2 = (t+1)*(w-1)
        for d in range(2, w+1):
            cnt += 1
            if not G(N2,t+1,d) > G(N,t,d): bad += 1      # t-step strict
for t in range(3, 16):
    for w in range(3, 11):
        N = t*(w-1); N2 = t*w
        for d in range(2, w+1):
            cnt += 1
            if not G(N2,t,d) > G(N,t,d): bad += 1        # w-step strict
for t in range(3, 16):
    for w in range(3, 13):
        N = t*(w-1)
        for d in range(2, w+1):
            cnt += 1
            if not G(N,t,d) > G(N,t,d+1): bad += 1       # d-antitone strict
gate("V7 strict monotonicity: t-step, w-step, d-antitone",
     bad == 0, f"{cnt} comparisons, {bad} bad")

# ---- V8: proof-chain polynomial identities (machine-checked) ----
# (a) n+c >= 2k+1 for d<=w-1: t(w-3) + (w-d) >= 0 with n=t(w-1)-d, c=w-1, k=t-1
ok_a = all((t*(w-3) + (w-d)) >= 1 for t in range(3,16) for w in range(3,13) for d in range(2,w))
# (b) d=w: t(w-3) >= 0
ok_b = all((t*(w-3)) >= 0 for t in range(3,16) for w in range(3,13))
# (c) n >= t on the whole domain (so C(n,t-1) > 0, strictness input)
ok_c = all((t*(w-1)-d) >= t for t in range(3,16) for w in range(3,13) for d in range(2,w+1))
# (d) corner values: G(2) at (3,3) = 2C(4,2)+2C(4,1)-2 = 18; G(3) at (3,4) = 40; G(3) at (3,3) = 10
ok_d = G(6,3,2) == 18 and G(9,3,3) == 40 and G(6,3,3) == 10
gate("V8 proof-chain identities (n+c>=2k+1, n>=t, corner values)",
     ok_a and ok_b and ok_c and ok_d,
     f"t(w-3)+(w-d)>=1: {ok_a}, t(w-3)>=0: {ok_b}, n>=t: {ok_c}, corners 18/40/10: {ok_d}")

# ---- V9: regression vs K8078 D7/D8 + K8086 L10 instances ----
# K8078 D8: Phi(3)-Phi(4) min 10 at (4,3)  -> G(3) at t=3,w=3 = 10
# K8078 D7: Phi(4)-Phi(5) min 28 at (4,4)  -> G(4) at t=3,w=4 = 28
# K8086 L10: Phi(m)-Phi(m+1) >= 28 for m>=4, w>=m (implied by V3 (w>=m+1) + V4 (w=m))
ok = G(6,3,3) == 10 and G(9,3,4) == 28
bad = 0
for m in range(4, 13):
    for w in range(m, 13):
        N = t*(w-1) if False else 3*(w-1)
        # check with t=3 corner and t=15
        for t in (3, 15):
            N = t*(w-1)
            if G(N,t,m) < 28: bad += 1
gate("V9 regression K8078 D7/D8 (10 at (4,3), 28 at (4,4)) + K8086 L10 (>=28, m>=4)",
     ok and bad == 0, f"corners ok: {ok}, L10 violations: {bad}")

json.dump(results, open("output/spine_complete_verification.json", "w"), indent=1)
print()
print("ALL GATES PASS")
