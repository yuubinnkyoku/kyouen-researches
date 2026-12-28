#!/usr/bin/env python3
"""verify_gm.py - verification of Theorem GM (max-token-M C-diagonal closed
form, spike at d* = s-(2M-1)) for M = 2..6, plus exception cells and tamper.
Run: python3 verify_gm.py   (engine.py pin 447f639d)
All checks must be 0-bad for publication."""
from engine import H
import itertools

def family(comp):
    xs = []
    for t in sorted(comp, reverse=True):
        xs += [t] * comp[t]
    return tuple(xs)

def wstar(comp):
    M = max(t for t in comp if comp[t] > 0)
    sp = sum((t - 1) * comp.get(t, 0) for t in range(2, M + 1))
    return sp - 2 * (M - 2)

def sigma(comp):
    return sum(t * c for t, c in comp.items()) % 2

def Rof(comp, w):
    return sum((t + 1) * c for t, c in comp.items()) + w - 3

def claim(comp, w):
    if comp == {2: 1} and w == 0: return 0  # exception: R=0
    if comp == {3: 1} and w == 0: return 1  # exception: R=1
    ws = wstar(comp)
    s = sigma(comp)
    if w < ws: return 1 ^ s
    if w == ws: return 2
    return s

def val(comp, w):
    return H(Rof(comp, w), family(comp), w)

def grid(comps, wextra=4, wcap=19):
    for comp in comps:
        ws = wstar(comp)
        for w in range(0, min(max(ws + wextra, 3), wcap)):
            if Rof(comp, w) < 0:
                continue
            yield comp, w

def check(name, comps, wextra=4, wcap=19):
    bad = 0; n = 0; ex = []
    for comp, w in grid(comps, wextra, wcap):
        n += 1
        v = val(comp, w)
        if v != claim(comp, w):
            bad += 1
            if len(ex) < 5: ex.append((dict(comp), w, v, claim(comp, w)))
    print(f"{name}: cells={n} bad={bad} {ex if bad else ''}")
    return bad

def main():
    total = 0

    # 1. M=2: TW family (chain+top+BTT via unified claim)
    comps = [{2: z, 1: k} for z in range(1, 9) for k in range(0, 11)]
    comps = [{t: c for t, c in comp.items() if c > 0} for comp in comps]
    total += check("M=2 (TW+BTT unified, z<=8, k<=10)", comps)

    # 2. M=3: T3 family
    comps = [{3: z, 2: j, 1: k} for z in range(0, 5) for j in range(0, 5)
             for k in range(0, 11) if z + j > 0]
    comps = [{t: c for t, c in comp.items() if c > 0} for comp in comps]
    total += check("M=3 (T3, z<=4, j<=4, k<=10)", comps)

    # 3. M=4
    comps = [{4: z, 3: u, 2: j, 1: k} for z in range(0, 3)
             for u in range(0, 3) for j in range(0, 3) for k in range(0, 8)
             if z + u + j > 0]
    comps = [{t: c for t, c in comp.items() if c > 0} for comp in comps]
    total += check("M=4 (z<=2, u<=2, j<=2, k<=7)", comps)

    # 4. M=5
    comps = [{5: p, 4: z, 3: u, 2: j, 1: k}
             for p in range(1, 3) for z in range(0, 2) for u in range(0, 2)
             for j in range(0, 2) for k in range(0, 6)
             if p + z + u + j > 0 or p >= 1]
    comps = [{t: c for t, c in comp.items() if c > 0} for comp in comps]
    total += check("M=5 (p<=2, z,u,j<=1, k<=5)", comps)

    # 5. M=6 (small)
    comps = [{6: q, 3: u, 2: j, 1: k} for q in range(1, 3)
             for u in range(0, 2) for j in range(0, 2) for k in range(0, 5)]
    comps = [{t: c for t, c in comp.items() if c > 0} for comp in comps]
    total += check("M=6 (q<=2, u,j<=1, k<=4)", comps, wextra=3, wcap=15)

    # 6. Corollary 1: spike uniqueness + d* = s-(2M-1) (M=2..6)
    bad = 0; n = 0
    for M in range(2, 7):
        if M == 2:
            allc = [{2: z, 1: k} for z in range(1, 7) for k in range(0, 7)]
        elif M == 3:
            allc = [{3: z, 2: j, 1: k} for z in range(0, 4) for j in range(0, 4)
                    for k in range(0, 6) if z + j > 0]
        elif M == 4:
            allc = [{4: z, 3: u, 2: j, 1: k} for z in range(0, 2)
                    for u in range(0, 2) for j in range(0, 2) for k in range(0, 5)
                    if z + u + j > 0]
        elif M == 5:
            allc = [{5: p, 2: j, 1: k} for p in range(1, 3)
                    for j in range(0, 2) for k in range(0, 4)]
        else:
            allc = [{6: q, 1: k} for q in range(1, 3) for k in range(0, 4)]
        for comp0 in allc:
            comp = {t: c for t, c in comp0.items() if c > 0}
            Mc = max(comp)  # actual max token of this composition
            ws = wstar(comp)
            s = sum(t * c for t, c in comp.items())
            ntok = sum(comp.values())
            for w in range(0, max(ws + 3, 3)):
                if Rof(comp, w) < 0:
                    continue
                if comp == {3: 1} and w == 0:
                    continue  # declared exception: no spike at w*=0
                v = val(comp, w)
                n += 1
                if (v == 2) != (w == ws and ws >= 0):
                    bad += 1
                if w == ws and ws >= 0 and ntok + w - 3 != s - (2 * Mc - 1):
                    bad += 1
    print(f"Corollary 1: spike uniqueness + d*=s-(2M-1) (M=2..6): cells={n} bad={bad}")
    total += bad

    # 7. exception cells
    eb = 0
    if val({2: 1}, 0) != 0: eb += 1; print("EXCEPTION BAD: T_(2,)(0) != 0")
    if val({3: 1}, 0) != 1: eb += 1; print("EXCEPTION BAD: T_(3,)(0) != 1")
    print(f"exception cells: 2 bad={eb}")
    total += eb

    # 8. TAMPER: wrong claims must be detected
    tamper = 0
    def tcells():
        for comp, w in grid([{3: z, 2: j, 1: k} for z in range(1, 4)
                             for j in range(0, 3) for k in range(0, 5)],
                            wextra=3, wcap=13):
            yield comp, w
    def tamper1(comp, w):  # spike at w*-1
        if comp in [{2: 1}, {3: 1}] and w == 0: return claim(comp, w)
        ws = wstar(comp); s = sigma(comp)
        if w == ws - 1: return 2
        if w < ws: return 1 ^ s
        return s
    b = sum(1 for comp, w in tcells() if val(comp, w) != tamper1(comp, w))
    if b == 0: tamper += 1; print("TAMPER FAIL: spike at w*-1 not detected")
    def tamper2(comp, w):  # prefix = sigma
        if comp in [{2: 1}, {3: 1}] and w == 0: return claim(comp, w)
        ws = wstar(comp); s = sigma(comp)
        if w < ws: return s
        if w == ws: return 2
        return s
    b = sum(1 for comp, w in tcells() if val(comp, w) != tamper2(comp, w))
    if b == 0: tamper += 1; print("TAMPER FAIL: prefix=sigma not detected")
    def tamper3(comp, w):  # w* off by +2 (M>=3 comps only)
        ws = wstar(comp) + 2; s = sigma(comp)
        if w < ws: return 1 ^ s
        if w == ws: return 2
        return s
    b = sum(1 for comp, w in tcells() if val(comp, w) != tamper3(comp, w))
    if b == 0: tamper += 1; print("TAMPER FAIL: w*+2 not detected")
    def tamper4(comp, w):  # suffix = 1^sigma
        if comp in [{2: 1}, {3: 1}] and w == 0: return claim(comp, w)
        ws = wstar(comp); s = sigma(comp)
        if w < ws: return 1 ^ s
        if w == ws: return 2
        return 1 ^ s
    b = sum(1 for comp, w in tcells() if val(comp, w) != tamper4(comp, w))
    if b == 0: tamper += 1; print("TAMPER FAIL: suffix=1^sigma not detected")
    print(f"tamper detections: {4 - tamper}/4 detected")
    total += tamper

    print(f"\nTOTAL BAD = {total}")
    print("ALL LEMMAS VERIFIED" if total == 0 else "FAILURES PRESENT")

if __name__ == '__main__':
    main()
