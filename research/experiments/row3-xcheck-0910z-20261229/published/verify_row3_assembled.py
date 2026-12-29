#!/usr/bin/env python3
"""verify_row3.py - Row_3 master theorem verifier.

THEOREM (Row_3 master classification, universal):
For every composition X (s>=1), sigma = s mod 2, t = 2*max(X) - B(X):

  k=1 (X=(n)):   n>=4: P(n)  [=P(t)]
                 (1,): [1,1,0,2,1,...]
                 (2,): [0,0,2,0,...]
                 (3,): [0,2,0,2,1,...]
  k=2 (X=(a,b), a>=b, t=a-b-1):
                 t>=3: P(t)
                 t==2: [2, 1-sig, 2, sig, sig, ...]
                 t==1: [sig, 2, sig, sig, ...]
                 t<=0, X!=(1,1): all-sigma
                 (1,1): [0, 2, 0, 0, ...]
  k>=3, X!=(1,1,1): P(t+2)   [P(tau<0) := all-sigma]
  (1,1,1): P(1)

P(tau,sig,.): tau<0 -> constant sig; tau>=0 -> (1-sig)*tau, then 2 at y=tau, then sig.
"""
import sys, hashlib, random, gc
sys.path.insert(0, '/home/user/work')
sys.path.insert(0, '/home/user/work/gs4')
from rowengine import row, B
import engine

FAIL = []
def check(cond, label):
    if not cond:
        FAIL.append(label)
        print(f"  FAIL: {label}")
    return cond

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(hin(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def law_row3(X, ymax):
    s = sum(X); sig = s % 2; k = len(X); t = 2*max(X) - B(X)
    def P(tau, n):
        if tau < 0: return [sig]*n
        return [(1-sig) if y < tau else (2 if y == tau else sig) for y in range(n)]
    if k == 1:
        n = X[0]
        if n >= 4: return P(n, ymax+1)
        if n == 1: return [1,1,0,2][:ymax+1] + [1]*max(0, ymax-3)
        if n == 2: return [0,0,2][:ymax+1] + [0]*max(0, ymax-2)
        if n == 3: return [0,2,0,2][:ymax+1] + [1]*max(0, ymax-3)
    if k == 2:
        a, b = X; t = a - b - 1
        if t >= 3: return P(t, ymax+1)
        if t == 2: return [2, 1-sig, 2][:ymax+1] + [sig]*max(0, ymax-2)
        if t == 1: return [sig, 2][:ymax+1] + [sig]*max(0, ymax-1)
        if X == (1,1): return [0, 2][:ymax+1] + [0]*max(0, ymax-1)
        return [sig]*(ymax+1)
    if X == (1,1,1): return P(1, ymax+1)
    return P(t+2, ymax+1)

print("=== X0: engine pin ===")
h = hashlib.sha256(open('/home/user/work/engine.py','rb').read()).hexdigest()
check(h == '952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248', f"engine sha256 {h[:12]}")
print(f"  engine.py sha256 {h[:16]}... OK")

print("=== X1: rowengine row(3,.,.) vs raw engine H(y+B-3, X, y), s<=11, y<=20 ===")
cnt = 0
for s in range(1, 12):
    for X in partitions(s):
        for y in range(0, 21):
            a = row(3, X, y)
            b = engine.H(y + B(X) - 3, X, y)
            check(a == b, f"X1 {X} y={y}: row={a} engine={b}")
            cnt += 1
engine.H.cache_clear(); row.cache_clear(); gc.collect()
print(f"  {cnt} cells checked")

print("=== X2: master law vs rowengine, ALL comps s<=16, y<=50 ===")
cnt = 0; comps = 0
for s in range(1, 17):
    for X in partitions(s):
        comps += 1
        law = law_row3(X, 50)
        for y in range(51):
            a = law[y]; b = row(3, X, y)
            check(a == b, f"X2 {X} y={y}: law={a} actual={b}")
            cnt += 1
    row.cache_clear(); gc.collect()
print(f"  {comps} comps, {cnt} cells")

print("=== X3: master law vs raw engine, ALL comps s<=12, y<=40 ===")
cnt = 0
for s in range(1, 13):
    for X in partitions(s):
        law = law_row3(X, 40)
        for y in range(41):
            a = law[y]; b = engine.H(y + B(X) - 3, X, y)
            check(a == b, f"X3 {X} y={y}")
            cnt += 1
    engine.H.cache_clear(); gc.collect()
print(f"  {cnt} cells")

print("=== X4: infinite families ===")
cnt = 0
for n in range(1, 61):
    X = (n,); law = law_row3(X, 70)
    for y in range(71):
        check(law[y] == row(3, X, y), f"X4 (n,) n={n} y={y}"); cnt += 1
for a in range(1, 41):
    for b in range(1, a+1):
        X = (a,b); law = law_row3(X, 60)
        for y in range(61):
            check(law[y] == row(3, X, y), f"X4 (a,b) {X} y={y}"); cnt += 1
    row.cache_clear(); gc.collect()
for m in range(1, 35):
    X = (m,1,1); law = law_row3(X, 60)
    for y in range(61):
        check(law[y] == row(3, X, y), f"X4 (m,1,1) m={m} y={y}"); cnt += 1
for m in range(2, 20):
    for j in range(1, 9):
        X = tuple(sorted([m]+[1]*j, reverse=True)); law = law_row3(X, 50)
        for y in range(51):
            check(law[y] == row(3, X, y), f"X4 (m,1^j) {X} y={y}"); cnt += 1
    row.cache_clear(); gc.collect()
for m in range(1, 16):
    for j in range(3, 7):
        X = (m,)*j; law = law_row3(X, 50)
        for y in range(51):
            check(law[y] == row(3, X, y), f"X4 (m^j) {X} y={y}"); cnt += 1
    row.cache_clear(); gc.collect()
for a in range(2, 31):
    for b in range(1, a):
        if a-b-1 >= 3:
            X = (a,b); law = law_row3(X, 50)
            for y in range(51):
                check(law[y] == row(3, X, y), f"X4 deep2 {X} y={y}"); cnt += 1
    row.cache_clear(); gc.collect()
print(f"  {cnt} cells")

print("=== X5: random comps s<=32, k<=7, y<=50 ===")
random.seed(202612
29)
cnt = 0
for _ in range(300):
    k = random.randint(1, 7)
    s = random.randint(k, 32)
    piles = [1]*k
    rem = s - k
    for i in range(k):
        add = random.randint(0, rem); piles[i] += add; rem -= add
    X = tuple(sorted(piles, reverse=True))
    law = law_row3(X, 50)
    for y in range(51):
        check(law[y] == row(3, X, y), f"X5 {X} y={y}"); cnt += 1
    row.cache_clear(); gc.collect()
print(f"  {cnt} cells")

print("=== X6: d>=2 class corollary: Row_3 all-sigma <=> t<=-3 (s<=16, y<=60) ===")
cnt = 0
for s in range(1, 17):
    for X in partitions(s):
        t = 2*max(X) - B(X); tau2 = s - len(X) - 2*max(X) + 4
        if t < 0 and tau2 < 0:
            as3 = all(row(3, X, y) == s % 2 for y in range(61))
            check(as3 == (t <= -3), f"X6 {X} t={t}: all-sigma={as3}")
            cnt += 1
    row.cache_clear(); gc.collect()
print(f"  {cnt} d>=2 comps checked")

print("=== X7: TAMPER tests (mutated laws must fail) ===")
LAWORIG = law_row3
def tamper(mut):
    bad = 0
    for s in range(1, 15):
        for X in partitions(s):
            law =  mut(X, 40)
            for y in range(41):
                if law[y] != row(3, X, y):
                    bad += 1; break
    return bad
def P_of(sig):
    def P(tau, n):
        if tau < 0: return [sig]*n
        return [(1-sig) if y < tau else (2 if y == tau else sig) for y in range(n)]
    return P
def mut_k3(X, ymax):
    s=sum(X); sig=s%2; k=len(X); t=2*max(X)-B(X); P=P_of(sig)
    if k>=3 and X!=(1,1,1): return P(t+1, ymax+1)
    return LAW_ORIG(X, ymax)
def mut_k6(X, ymax):
    s=sum(X); sigg=s%2; k=len(X); t=2*max(X)-B(X); P=P_of(sig)
    if k>=3 and X!=(1,1,1): return P(t+3, ymax+1)
    return LAW_ORIG(X, ymax)
def mut_k2(X, ymax):
    s=sum(X); sig=s%2; k=len(X); P=P_of(sig)
    if k==2:
        a,b=X; tt=a-b-1
        if tt>=3: return P(tt+2, ymax+1)
    return LAW_ORIG(X, ymax)
def mut_exc(X, ymax):
    if X == (1,1,1): return [1]*(ymax+1)
    return LAW_ORIG(X, ymax)
for name, m in [("k>=3 P(t+1)", mut_k3), ("k>=3 P(t+3)", mut_k3b), ("k=2 P(t+2)" , mut_k2), ("no (1,1,1) exc", mut_exc)]:
    bad = tamper(m)
    check(bad > 0, f"X7 TAMPER '{name}' undetected")
    print(f"  TAMPER '{name  {bad} comps mismatch -> {'DETECTED' if bad>0 else 'SURVIFIE!!'}")
    row.cache_clear(); gc.collect()

print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILURES")
    sys.exit(1)
print("RESULT: ALL LAYERS PASS")
