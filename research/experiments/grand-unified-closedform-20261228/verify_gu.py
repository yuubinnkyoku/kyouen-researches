#!/usr/bin/env python3
"""verify_gu.py - safety net for Theorem GU (grand unified C-diagonal closed form).

Theorem GU (human proof in PROOF-GU.md; M>=2 by GM/K3656, M=1 derived from AO/K3641):
  For every nonempty composition a with max token M >= 1,
    w*(a) = sum_{t>=2} (t-1)*a_t - 2*(M-2)
    T_a(w) = H(R(a,w), X_a, w) = 1^sigma  (w < w*),  2  (w = w*),  sigma  (w > w*)
  on the C-diagonal R(a,w) = sum_t (t+1)*a_t + w - 3 >= 0,
  with the only exceptions T_{(2,)}(0)=0 and T_{(3,)}(0)=1.
  Unique value-2 cell (when w* >= 0, outside the two exception compositions)
  sits at d* = s - (2M-1).

This finite verification is a transcription safety net, NOT the basis of the
universal claim. engine.py pin 447f639d (raw recursion, no shortcuts).
"""
import sys
from functools import lru_cache
sys.path.insert(0, ".")
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def wstar(a):
    M = max(a)
    return sum((t - 1) * c for t, c in a.items() if t >= 2) - 2 * (M - 2)

def comps_of_max(M, smax):
    """all compositions (as count dicts) with max token exactly M and s <= smax"""
    out = []
    def rec(rem, mx, cur):
        if cur and max(cur) == M:
            out.append(dict(cur))
        if rem == 0:
            return
        for x in range(min(mx, rem), 0, -1):
            cur[x] = cur.get(x, 0) + 1
            rec(rem - x, x, cur)
            cur[x] -= 1
            if cur[x] == 0:
                del cur[x]
    for s in range(1, smax + 1):
        rec(s, M, {})
    return out

def ao(k, d, z):
    """Theorem AO (K3641) closed form, independent transcription. k>=1, k+d>=1."""
    n = k + d
    sig = k % 2
    if d >= 1:
        if z == 0:
            return sig ^ (1 if (d % 4 == (k + 1) % 4 and d <= k - 3) else 0)
        if z % 2 == 1:
            return sig ^ (1 if (d % 4 == (k + 3 - z) % 4 and d <= k - 1 - z) else 0)
        if d == k - z + 1:
            return 2
        return sig ^ (1 if (d % 4 == (k + 1 + z) % 4 and d <= k - 3 - z) else 0)
    if n % 2 == 0:
        return 1 if (z % 4 == (n - 1) % 4 and z <= n - 1) else 0
    if z % 2 == 1 or z >= n:
        return 2
    return 1 if z % 4 == (n - 1) % 4 else 0

def gu_value(a, w, ws=None, prefix_val=None):
    """Theorem GU prediction for cell (a, w). Exceptions handled by caller."""
    if ws is None:
        ws = wstar(a)
    s = sum(t * c for t, c in a.items())
    sig = s % 2
    pv = prefix_val if prefix_val is not None else (1 ^ sig)
    if w < ws:
        return pv
    if w == ws:
        return 2
    return sig

def is_exc(a, w):
    return (a == {2: 1} and w == 0) or (a == {3: 1} and w == 0)

TOTAL_BAD = 0

def report(name, checked, bad):
    global TOTAL_BAD
    TOTAL_BAD += bad
    print(f"[{name}] checked={checked} bad={bad} -> {'PASS' if bad == 0 else 'FAIL'}")
    return bad

# ---------- CHECK A: M=1 C-diagonal vs engine (k<=60, w<=40) ----------
bad = checked = 0
for k in range(1, 61):
    X = tuple([1] * k)
    sig = k % 2
    found = []
    for w in range(max(0, 3 - 2 * k), 41):
        R = 2 * k + w - 3
        if R < 0:
            continue
        v = H(R, X, w)
        checked += 1
        if v == 2:
            found.append(w)
        pred = gu_value({1: k}, w, ws=2)
        if v != pred:
            bad += 1
            if bad <= 10:
                print(f"  A-BAD k={k} w={w} v={v} pred={pred}")
    if found != [2]:
        bad += 1
        print(f"  A-SPIKE-BAD k={k} found={found}")
report("A: M=1 C-diagonal closed form + spike at w*=2", checked, bad)

# ---------- CHECK B: AO closed form vs engine on the same cells ----------
bad = checked = 0
for k in range(1, 61):
    X = tuple([1] * k)
    for w in range(max(0, 3 - 2 * k), 41):
        R = 2 * k + w - 3
        if R < 0 or R == 0:
            continue  # AO domain is k+d>=1; R=0 cell (k=1,w=1) is H=0 directly
        d = k + w - 3
        v = H(R, X, w)
        a = ao(k, d, w)
        checked += 1
        if v != a:
            bad += 1
            if bad <= 10:
                print(f"  B-BAD k={k} d={d} z={w} engine={v} ao={a}")
report("B: AO transcription vs engine on C-diagonal (derivation net)", checked, bad)

# ---------- CHECK C: unified law, all compositions M=1..6 ----------
bad = checked = ncomp = nospikes = 0
for M in range(1, 7):
    smax = {1: 40, 2: 20, 3: 16, 4: 13, 5: 11, 6: 10}[M]
    for a in comps_of_max(M, smax):
        ncomp += 1
        X = tuple(sorted([t for t, c in a.items() for _ in range(c)], reverse=True))
        s = sum(t * c for t, c in a.items())
        ws = wstar(a)
        toks = sum(a.values())
        found = []
        for w in range(0, 31):
            R = sum((t + 1) * c for t, c in a.items()) + w - 3
            if R < 0:
                continue
            v = H(R, X, w)
            checked += 1
            if v == 2:
                found.append(w)
            if is_exc(a, w):
                continue
            if v != gu_value(a, w, ws=ws):
                bad += 1
                if bad <= 12:
                    print(f"  C-BAD a={a} w={w} v={v} ws={ws}")
        if a == {2: 1} or a == {3: 1}:
            continue  # declared exceptions: spike analysis not applicable
        if ws >= 0:
            if found != [ws]:
                bad += 1
                print(f"  C-SPIKE-BAD a={a} found={found} ws={ws}")
            else:
                dstar = toks + ws - 3
                if dstar != s - (2 * M - 1):
                    bad += 1
                    print(f"  C-DSTAR-BAD a={a} d*={dstar} exp={s-(2*M-1)}")
        else:
            if found:
                bad += 1
                print(f"  C-NOSPIKE-BAD a={a} found={found} ws={ws}")
            else:
                nospikes += 1
print(f"  C: compositions={ncomp} no-spike(w*<0) comps={nospikes}")
report("C: unified law M=1..6 (closed form + unique spike + d*=s-(2M-1))", checked, bad)

# ---------- CHECK D: exception cells ----------
exc_ok = (H(0, (2,), 0) == 0) and (H(1, (3,), 0) == 1)
bad = 0 if exc_ok else 1
print(f"[D: exception cells T_(2,)(0)=0, T_(3,)(0)=1] -> {'PASS' if exc_ok else 'FAIL'}")
TOTAL_BAD += bad

# Mismatches here are EXPECTED (the tampered claim is false); a tamper that
# produces zero mismatches is the failure. Do not add mismatches to TOTAL_BAD.
tamper_fail = 0

def tamper(name, fn):
    bad = checked = 0
    for M in range(1, 7):
        smax = {1: 30, 2: 14, 3: 12, 4: 10, 5: 9, 6: 8}[M]
        for a in comps_of_max(M, smax):
            X = tuple(sorted([t for t, c in a.items() for _ in range(c)], reverse=True))
            for w in range(0, 16):
                R = sum((t + 1) * c for t, c in a.items()) + w - 3
                if R < 0 or is_exc(a, w):
                    continue
                v = H(R, X, w)
                checked += 1
                if v != fn(a, w):
                    bad += 1
    print(f"[TAMPER {name}] checked={checked} mismatches={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
    if bad == 0:
        tamper_fail += 1
    return bad

# T1: M=1 spike moved to w=3 (prefix extended by one)
tamper("T1: spike at w=3 for M=1",
    lambda a, w: (2 if w == 3 else gu_value(a, w, ws=(3 if max(a) == 1 else wstar(a)))))
# T2: prefix value sigma instead of 1^sigma
tamper("T2: prefix value sigma",
    lambda a, w: gu_value(a, w, prefix_val=sum(t*c for t,c in a.items()) % 2))
# T3: w* without the -2(M-2) regularization
tamper("T3: w* = sum' (no -2(M-2))",
    lambda a, w: gu_value(a, w, ws=sum((t-1)*c for t, c in a.items() if t >= 2)))
# T4: d* law shifted (spike claimed at d = s-2M -> check via w offset)
def t4(a, w):
    ws_true = wstar(a)
    return gu_value(a, w, ws=ws_true - 1)  # d* = s-2M corresponds to w* - 1
tamper("T4: d* = s-2M (shifted spike)", t4)

TOTAL_BAD += tamper_fail

print()
if TOTAL_BAD == 0:
    print("ALL LEMMAS VERIFIED, TOTAL BAD = 0")
else:
    print(f"TOTAL BAD = {TOTAL_BAD} (FAILURES PRESENT)")
    sys.exit(1)
