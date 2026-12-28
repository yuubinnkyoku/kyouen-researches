#!/usr/bin/env python3
"""verify_mw.py - machine verification for Theorem MW (mixed bound-2 layer).

Engine pin 447f639d. Published results used: BND(K3640), AO/K3641, DS/K3644,
DST/K3646, D1/D2/D5/D7 (PROOF-DST), ST/K3643, M/R/S-lines (K3654).

New universal claims (PROOF-MW.md):
  N1 : z=1, mixed X, d=s-3>=1  -> H != 1 xor sigma
  MW2: z=2, X has token>=2, d in {s-2, s-1} (>=1) -> H = sigma
  MW1: z=1, mixed X, d=s-3>=1 -> H = sigma, except X=(2,1^k) k>=2 or (3,1): H=2
  MW0: z=0, mixed X, d=s-4>=1 -> H = sigma, except X=(2,1^k) k>=3: H=1 xor sigma
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H, partitions

BAD = 0
def bad(msg):
    global BAD
    BAD += 1
    print("BAD:", msg)

def sig(X):
    return sum(X) % 2

SMAX = 14

def mixed(X):
    return 1 in X and max(X) >= 2

def has2(X):
    return max(X) >= 2 if X else False

def children(R, X, z):
    """yield (option_value, child (R,X,z))"""
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            yield (H(R - 1, Y, z), (R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            yield (H(R - 1, Y, z + 1), (R - 1, Y, z + 1))
    if z >= 1:
        yield (1 ^ H(R - 1, X, z - 1), (R - 1, X, z - 1))

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- K3654 lines re-verification ----------
print("== L0: K3654 M/R/S lines (k<=40) ==")
for k in range(0, 41):
    if H(2 * k + 2, (2,) + (1,) * k, 2) != k % 2:
        bad(f"M({k}) != k%2")
    if k >= 1 and H(2 * k + 1, (2,) + (1,) * k, 1) != 2:
        bad(f"R({k}) != 2")
    if k >= 1 and H(2 * k, (2,) + (1,) * k, 0) != 1 ^ (k % 2):
        bad(f"S({k}) != 1^(k%2)")
print("L0 done")

# ---------- N1 ----------
print("== N1: z=1, mixed, d=s-3>=1: H != 1 xor sigma ==")
cnt = 0
for s in range(4, SMAX + 1):
    for X in partitions(s):
        if not mixed(X):
            continue
        d = s - 3
        v = H(s + d, X, 1)
        cnt += 1
        if v == 1 ^ sig(X):
            bad(f"N1 violated: X={X} z=1 d={d} v={v}")
print(f"N1 done: {cnt} cells")

# ---------- MW2 ----------
print("== MW2: z=2, X has token>=2, d in {s-2,s-1} (>=1): H = sigma ==")
cnt = 0
for s in range(2, SMAX + 1):
    for X in partitions(s):
        if not has2(X):
            continue
        for d in (s - 2, s - 1):
            if d < 1:
                continue
            v = H(s + d, X, 2)
            cnt += 1
            # two documented small-s exceptions (C-child at d=0, outside D1/D7)
            if X == (2,) and d == 1:
                if v != 2: bad(f"MW2 exc (2)@d=1: {v} != 2")
            elif X == (3,) and d == 1:
                if v != 0: bad(f"MW2 exc (3)@d=1: {v} != 0")
            elif v != sig(X):
                bad(f"MW2 violated: X={X} z=2 d={d} v={v} sigma={sig(X)}")
print(f"MW2 done: {cnt} cells")

# ---------- MW1 ----------
print("== MW1: z=1, mixed, d=s-3>=1: sigma except (2,1^k) k>=2 / (3,1) -> 2 ==")
cnt = 0
for s in range(4, SMAX + 1):
    for X in partitions(s):
        if not mixed(X):
            continue
        d = s - 3
        v = H(s + d, X, 1)
        cnt += 1
        twos = X.count(2)
        isE1 = (twos == 1 and max(X) == 2 and len(X) >= 3)  # (2,1^k), k>=2
        is31 = (X == (3, 1))
        if isE1 or is31:
            if v != 2:
                bad(f"MW1 exception X={X} should be 2, got {v}")
        else:
            if v != sig(X):
                bad(f"MW1 generic X={X} should be sigma={sig(X)}, got {v}")
print(f"MWO done: {cnt} cells")

# ---------- MW0 ----------
print("== MW0: z=0, mixed, d=s-4>=1: sigma except (2,1^k) k>=3 -> 1 xor sigma ==")
cnt = 0
for s in range(5, SMAX + 1):
    for X in partitions(s):
        if not mixed(X):
            continue
        d = s - 4
        v = H(s + d, X, 0)
        cnt += 1
        twos = X.count(2)
        isE1 = (twos == 1 and max(X) == 2 and len(X) >= 4)  # (2,1^k), k>=3
        if isE1:
            if v != 1 ^ sig(X):
                bad(f"MW0 exception X={X} should be 1^sigma={1^sig(X)}, got {v}")
        else:
            if v != sig(X):
                bad(f"MW0 generic X={X} should be sigma={sig(X)}, got {v}")
print(f"MW0 done: {cnt} cells")

# ---------- KERNEL: option-level verification of the hand proof ----------
print("== KERNEL A: MW2(i) z=2, o=1 (d=s-1) ==")
# predicted: A2-child (z=2, o=0): DS-stable -> 1^sigma
#            B-child (mixed): (z=3, o=0): DST-stable -> 1^sigma
#            C-child: mixed: (z=1, o=2): D5 -> sigma -> option 1^sigma
#                    no-1s : (z=1, o=2): D1 -> child in {sigma, 2} -> option in {1^sigma, 3}
cnt = 0
for s in range(3, SMAX + 1):
    for X in partitions(s):
        if not has2(X):
            continue
        d = s - 1
        R = s + d
        z = 2
        v = H(R, X, z)
        opts = list(children(R, X, z))
        cnt += 1
        for val, (Rc, Y, zc) in opts:
            sc = sum(Y)
            if zc == 2:  # A2 child (z preserved), o=0: DS-stable (any Y incl all-ones)
                if val != 1 ^ sig(X):
                    bad(f"MW2i A2-child X={X}: {val} != {1^sig(X)}")
            elif zc == 3:  # B child (or A on 1 with z+1)
                if val != 1 ^ sig(X):
                    bad(f"MW2i B-child X={X}: {val} != {1^sig(X)}")
            elif zc == 1:  # C child
                if val not in (1 ^ sig(X), 3):
                    bad(f"MW2i C-option X={X}: {val} not in ({1^sig(X)},3)")
            else:
                bad(f"MW2i unexpected child X={X} zc={zc}")
        if v != sig(X) or v != mex({o[0] for o in opts}):
            bad(f"MW2i X={X}: v={v} sigma={sig(X)}")
print(f"KERNEL A done: {cnt} cells")

print("== KERNEL B: MW2(ii) z=2, o=2 (d=s-2) ==")
# predicted: A2-child (z=2, o=1): MW2(i) -> 1^sigma;  X=(2,1^b): all-ones child -> 2
#            B-child (mixed): (z=3, o=1): DST -> 1^sigma (s>=5); X=(2,1^b): M-line child
#            C-child: (z=1, o=3): N1 -> child in {sigma, 2} -> option in {1^sigma, 3}
cnt = 0
for s in range(3, SMAX + 1):
    for X in partitions(s):
        if not has2(X):
            continue
        d = s - 2
        if d < 1:
            continue
        R = s + d
        z = 2
        v = H(R, X, z)
        opts = list(children(R, X, z))
        cnt += 1
        isE1 = mixed(X) and X.count(2) == 1 and max(X) == 2
        for val, (Rc, Y, zc) in opts:
            if zc == 2:  # A2 child: (z=2, o=1)
                if X == (3,):  # A2 child is the exception cell H(3,(2),2)=2
                    if val != 2:
                        bad(f"MW2ii (3) A2-child: {val} != 2")
                elif isE1:  # all-ones child (1^(b+1)) @ z=2, d=k''-1: K3641 -> 2
                    if val != 2:
                        bad(f"MW2ii E A2-child X={X}: {val} != 2")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW2ii A2-child X={X}: {val} != {1^sig(X)}")
            elif zc == 3:  # B child (z=3, o=1): DST s'>=4; finite edges
                if X == (3, 1):  # B-child (3)@z=3,d=2: finite edge value 2
                    if val != 2:
                        bad(f"MW2ii (3,1) B-child: {val} != 2")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW2ii B-child X={X}: {val} != {1^sig(X)}")
            elif zc == 1:  # C child: N1 -> option in {1^sigma, 3}
                if X == (3,):  # exception cell: C-child (3)@z=1,d=0 -> 0 -> option 1
                    if val != 1:
                        bad(f"MW2ii (3) C-option: {val} != 1")
                elif val not in (1 ^ sig(X), 3):
                    bad(f"MW2ii C-option X={X}: {val} not in ({1^sig(X)},3)")
            else:
                bad(f"MW2ii unexpected child X={X} zc={zc}")
        expected = 0 if X == (3,) else sig(X)
        if v != expected or v != mex({o[0] for o in opts}):
            bad(f"MW2ii X={X}: v={v} expected={expected}")
print(f"KERNEL B done: {cnt} cells")

print("== KERNEL C: MW1 z=1, o=3 (d=s-3), mixed ==")
# generic: A2 (z=1, o=2): D5 -> 1^sigma; B (z=2, o=2): MW2 -> 1^sigma;
#          C (z=0, o=4): MW0 -> sigma -> option 1^sigma
# X=(2,1^b): A2: all-ones z=1 (K3641) -> sigma; B: M(b-1) -> 1^sigma; C: MW0 -> 1^sigma -> option sigma
# X=(3,1): A2: (2,1) z=1 o=2: D5 -> 1^sigma(=1); B: (3) z=2 o=2: ST P(2) -> sigma(=0); C: (3,1) z=0 d=0 -> 0 -> option 1
cnt = 0
for s in range(4, SMAX + 1):
    for X in partitions(s):
        if not mixed(X):
            continue
        d = s - 3
        R = s + d
        z = 1
        v = H(R, X, z)
        opts = list(children(R, X, z))
        cnt += 1
        isE1 = X.count(2) == 1 and max(X) == 2 and len(X) >= 3
        is31 = X == (3, 1)
        for val, (Rc, Y, zc) in opts:
            if zc == 1:  # A2 child (z=1, o=2)
                if isE1:  # all-ones child
                    if val != sig(X):
                        bad(f"MW1 E A2-child X={X}: {val} != sigma {sig(X)}")
                elif is31:  # (2,1) D5 -> sigma(2,1)=1 = 1^sigma(3,1)
                    if val != 1 ^ sig(X):
                        bad(f"MW1 (3,1) A2-child: {val} != {1^sig(X)}")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW1 A2-child X={X}: {val} != {1^sig(X)}")
            elif zc == 2:  # B child (z=2, o=2)
                if isE1:
                    if val != 1 ^ sig(X):
                        bad(f"MW1 E B-child X={X}: {val} != {1^sig(X)}")
                elif is31:  # (3) z=2, d=1: ST P(2): value 0 = sigma(3,1)
                    if val != sig(X):
                        bad(f"MW1 (3,1) B-child: {val} != sigma {sig(X)}")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW1 B-child X={X}: {val} != {1^sig(X)}")
            elif zc == 0:  # C child (z=0, o=4)
                if isE1 and len(X) >= 4:  # MW0 exception -> 1^sigma -> option sigma
                    if val != sig(X):
                        bad(f"MW1 E C-option X={X}: {val} != sigma {sig(X)}")
                elif isE1:  # (2,1,1): C-child at d=0: finite edge value 1 -> option 0
                    if val != 0:
                        bad(f"MW1 (2,1,1) C-option: {val} != 0")
                elif is31:  # (3,1) z=0, d=0: finite edge value 1 -> option 0
                    if val != 0:
                        bad(f"MW1 (3,1) C-option: {val} != 0")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW1 C-option X={X}: {val} != {1^sig(X)}")
            else:
                bad(f"MW1 unexpected child X={X} zc={zc}")
        expected = 2 if (isE1 or is31) else sig(X)
        if v != expected or v != mex({o[0] for o in opts}):
            bad(f"MW1 X={X}: v={v} expected={expected}")
print(f"KERNEL C done: {cnt} cells")

print("== KERNEL D: MW0 z=0, o=4 (d=s-4), mixed ==")
# generic: A2 (z=0, o=3): D2 -> 1^sigma; B (z=1, o=3): MW1 -> 1^sigma
# X=(2,1^b) b>=3: A2: all-ones z=0 (K3641) -> sigma; B: (2,1^(b-1)) z=1 o=3: MW1 exception -> 2
cnt = 0
for s in range(5, SMAX + 1):
    for X in partitions(s):
        if not mixed(X):
            continue
        d = s - 4
        R = s + d
        z = 0
        v = H(R, X, z)
        opts = list(children(R, X, z))
        cnt += 1
        isE1 = X.count(2) == 1 and max(X) == 2 and len(X) >= 4
        for val, (Rc, Y, zc) in opts:
            if zc == 0:  # A2 child (z=0, o=3)
                if isE1:  # all-ones z=0 child: K3641 -> sigma(X)
                    if val != sig(X):
                        bad(f"MW0 E A2-child X={X}: {val} != sigma {sig(X)}")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW0 A2-child X={X}: {val} != {1^sig(X)}")
            elif zc == 1:  # B child (z=1, o=3): MW1 of X minus one 1
                Yl = list(X)
                Yl.remove(1)
                Y1 = tuple(sorted(Yl, reverse=True))
                if isE1:  # (2,1^(b-1)): MW1 exception -> 2
                    if val != 2:
                        bad(f"MW0 E B-child X={X}: {val} != 2")
                elif Y1 == (3, 1):  # X=(3,1,1): B-child is the (3,1) spike -> 2
                    if val != 2:
                        bad(f"MW0 (3,1,1)-type B-child X={X}: {val} != 2")
                else:
                    if val != 1 ^ sig(X):
                        bad(f"MW0 B-child X={X}: {val} != {1^sig(X)}")
            else:
                bad(f"MW0 unexpected child X={X} zc={zc}")
        expected = (1 ^ sig(X)) if isE1 else sig(X)
        if v != expected or v != mex({o[0] for o in opts}):
            bad(f"MW0 X={X}: v={v} expected={expected}")
print(f"KERNEL D done: {cnt} cells")

# ---------- FINITE EDGES ----------
print("== EDGES: cells cited in PROOF-MW.md ==")
edges = [
    ("M(1)=H(5,(2,1),2)=1", H(5, (2, 1), 2), 1),
    ("M(2)=H(6,(2,1,1),2)=0", H(6, (2, 1, 1), 2), 0),
    ("(3,1)@z=1,d=1 -> 2", H(5, (3, 1), 1), 2),
    ("(2,1,1)@z=1,d=1 -> 2", H(5, (2, 1, 1), 1), 2),
    ("(3,1)@z=0,d=0 -> 1", H(4, (3, 1), 0), 1),
    ("(2,1,1)@z=0,d=0 -> 1", H(4, (2, 1, 1), 0), 1),
    ("(2,2)@z=2,d=3 -> 0", H(7, (2, 2), 2), 0),
    ("(3)@z=2,d=2 -> 1", H(5, (3,), 2), 1),
    ("(4)@z=2,d=3 -> 0", H(7, (4,), 2), 0),
    ("(2)@z=2,d=1 -> 2 (MW2 exc)", H(3, (2,), 2), 2),
    ("(3)@z=2,d=1 (o=2) -> 0 (MW2 exc)", H(4, (3,), 2), 0),
    ("(3)@z=2,d=2 (o=1) -> 1", H(5, (3,), 2), 1),
    ("(3)@z=3,d=2 -> 2 ((3,1) B-child edge)", H(5, (3,), 3), 2),
    ("(2,1)@z=1,d=1 (D5) -> 1", H(4, (2, 1), 1), 1),
    ("(3)@z=1,d=0 -> 0", H(3, (3,), 1), 0),
    ("S(3)=H(6,(2,1,1,1),0)=0", H(6, (2, 1, 1, 1), 0), 0),
    ("R(2)=H(5,(2,1,1),1)=2", H(5, (2, 1, 1), 1), 2),
]
for desc, got, exp in edges:
    if got != exp:
        bad(f"edge {desc}: engine={got} expected={exp}")
print(f"EDGES done: {len(edges)} cells")

# ---------- CENSUS (observation only, NOT a theorem claim) ----------
print("== CENSUS (observation): bound-3 layer exceptions, s<=13 ==")
for z, o in ((2, 3), (1, 4), (0, 5)):
    exc = []
    n = 0
    for s in range(o + 1, 14):
        for X in partitions(s):
            if not mixed(X):
                continue
            d = s - o
            if d < 1:
                continue
            v = H(s + d, X, z)
            n += 1
            if v != sig(X):
                exc.append((X, v))
    print(f"z={z} o={o}: {n} cells, {len(exc)} exceptions: {exc[:14]}")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
