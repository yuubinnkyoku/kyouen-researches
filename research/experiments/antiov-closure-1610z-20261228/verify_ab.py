#!/usr/bin/env python3
"""verify_ab.py - safety net for Lemma INV + Theorem AB (anti-OV closure).

Theorem AB (human proof in PROOF-AB.md; external inputs: OV from K3646,
E0lem trivial). For every nonempty multiset X with s = s(X) >= 1, sigma = s mod 2:

  (TL)    H(R, X, R-1)     = 1                  for all 1 <= R <= s      [in-domain band]
  (STRIP) H(s+d, X, s+d-1+k) = sigma            for all d >= 1, k >= 1  [z >= R wedge]
  (BAND)  H(s+d, X, s+d-1) = 2-sigma if d = 1, sigma if d >= 2          [out-of-domain band]

AZ is the BAND d=1 instance: H(s+1, X, s) = 2 - (s mod 2), X-independent.
Lemma INV: J = z - (R - s) + n(X) is invariant under every move (A/B/C).

Finite verification is a transcription safety net, NOT the basis of the
universal claim. engine.py pin 447f639d (raw recursion, no shortcuts).
"""
import sys, random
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

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

TOTAL_BAD = 0

def report(name, checked, bad):
    global TOTAL_BAD
    TOTAL_BAD += bad
    print(f"[{name}] checked={checked} bad={bad} -> {'PASS' if bad == 0 else 'FAIL'}")

# ---------- CHECK INV: J = z - (R-s) + n is move-invariant ----------
def J(R, X, z):
    return z - (R - sum(X)) + len(X)

random.seed(42)
bad = checked = 0
for _ in range(4000):
    n_tok = random.randint(1, 6)
    X = tuple(sorted([random.randint(1, 8) for _ in range(n_tok)], reverse=True))
    R = random.randint(1, sum(X) + 10)
    z = random.randint(0, 10)
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            checked += 1
            if J(R - 1, Y, z) != J(R, X, z): bad += 1
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            checked += 1
            if J(R - 1, Y, z + 1) != J(R, X, z): bad += 1
    if z >= 1:
        checked += 1
        if J(R - 1, X, z - 1) != J(R, X, z): bad += 1
report("INV: J = z-(R-s)+n move-invariant (4000 random states)", checked, bad)

# ---------- CHECK TL: H(R, X, R-1) = 1 for all 1 <= R <= s ----------
bad = checked = 0
for s in range(1, 17):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        for R in range(1, s + 1):
            checked += 1
            if H(R, X, R - 1) != 1:
                bad += 1
                if bad <= 6: print(f"  TL-BAD X={comp} R={R} v={H(R,X,R-1)}")
report("TL: in-domain anti-diagonal H(R,X,R-1)=1 (s<=16, all R<=s)", checked, bad)

# ---------- CHECK STRIP: H(s+d, X, s+d-1+k) = sigma (d>=1, k>=1) ----------
bad = checked = 0
for s in range(1, 15):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        sig = s % 2
        for d in range(1, 8):
            for k in range(1, 8):
                checked += 1
                v = H(s + d, X, s + d - 1 + k)
                if v != sig:
                    bad += 1
                    if bad <= 6: print(f"  STRIP-BAD X={comp} d={d} k={k} v={v} sig={sig}")
report("STRIP: z>=R wedge H(s+d,X,s+d-1+k)=sigma (s<=14, d<=7, k<=7)", checked, bad)

# ---------- CHECK BAND (incl. AZ): H(s+d, X, s+d-1) ----------
bad = checked = 0
for s in range(1, 17):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        sig = s % 2
        for d in range(1, 9):
            checked += 1
            v = H(s + d, X, s + d - 1)
            pred = (2 - sig) if d == 1 else sig
            if v != pred:
                bad += 1
                if bad <= 6: print(f"  BAND-BAD X={comp} d={d} v={v} pred={pred}")
report("BAND: H(s+d,X,s+d-1) = 2-sigma (d=1) / sigma (d>=2), s<=16, d<=8", checked, bad)

# ---------- CHECK AZ X-independence directly (value = 2 - s mod 2) ----------
bad = checked = 0
for s in range(1, 19):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        checked += 1
        if H(s + 1, X, s) != 2 - (s % 2):
            bad += 1
            if bad <= 6: print(f"  AZ-BAD s={s} X={comp}")
report("AZ: H(s+1,X,s) = 2-(s mod 2), X-independent (s<=18 all comps)", checked, bad)

# ---------- TAMPER: modified claims must be detected ----------
tamper_fail = 0
def tamper(name, fn):
    bad = checked = 0
    for s in range(1, 13):
        for comp in partitions(s):
            X = tuple(sorted(comp, reverse=True))
            sig = s % 2
            for d in range(1, 6):
                for k in range(0, 6):
                    R = s + d
                    z = R - 1 + k
                    if z < 0: continue
                    checked += 1
                    v = H(R, X, z)
                    if v != fn(s, sig, d, k, X, R, z):
                        bad += 1
    print(f"[TAMPER {name}] checked={checked} mismatches={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
    if bad == 0:
        tamper_fail += 1
    return bad

# T1: band claimed sigma everywhere (AZ exception removed)
tamper("T1: band all-sigma (no AZ exception)",
    lambda s, sig, d, k, X, R, z: sig if (k == 0 and d >= 1) else (sig if k >= 1 else None) if False else (sig if k >= 1 else (2 - sig if d == 1 else sig)) if k == 0 else sig)
# T2: AZ flipped parity (2 for s odd, 1 for s even)
def t2(s, sig, d, k, X, R, z):
    if k == 0 and d == 1: return 1 + sig  # 2 for s odd, 1 for s even -> wrong
    if k == 0 and d >= 2: return sig
    return sig
tamper("T2: AZ parity flipped", t2)
# T3: TL claimed = sigma instead of 1 (in-domain band, checked via direct cells)
bad = checked = 0
for s in range(1, 13):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        for R in range(1, s + 1):
            checked += 1
            if H(R, X, R - 1) != s % 2:
                bad += 1
print(f"[TAMPER T3: TL = sigma instead of 1] checked={checked} mismatches={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
if bad == 0:
    tamper_fail += 1
# T4: strip claimed 1 XOR sigma
bad = checked = 0
for s in range(1, 13):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        sig = s % 2
        for d in range(1, 6):
            for k in range(1, 6):
                checked += 1
                if H(s + d, X, s + d - 1 + k) != 1 ^ sig:
                    bad += 1
print(f"[TAMPER T4: strip = 1^sigma] checked={checked} mismatches={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
if bad == 0:
    tamper_fail += 1
# T5: band d>=2 claimed 2-sigma
bad = checked = 0
for s in range(1, 13):
    for comp in partitions(s):
        X = tuple(sorted(comp, reverse=True))
        sig = s % 2
        for d in range(2, 7):
            checked += 1
            if H(s + d, X, s + d - 1) != 2 - sig:
                bad += 1
print(f"[TAMPER T5: band d>=2 = 2-sigma] checked={checked} mismatches={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
if bad == 0:
    tamper_fail += 1

TOTAL_BAD += tamper_fail
print()
if TOTAL_BAD == 0:
    print("ALL LEMMAS VERIFIED, TOTAL BAD = 0")
else:
    print(f"TOTAL BAD = {TOTAL_BAD} (FAILURES PRESENT)")
    sys.exit(1)
