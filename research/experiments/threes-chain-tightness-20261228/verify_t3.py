#!/usr/bin/env python3
"""verify_t3.py - verification of Theorem T3 (the (3^z,2^j,1^k) C-chain closed
form), Lemma BTT (TW beyond-top universal) and the auxiliary laws E/h/g.
Run: python3 verify_t3.py   (engine.py pin 447f639d)
All checks must be 0-bad for publication."""
from engine import H

def X3(z, j, k):
    return tuple([3]*z + [2]*j + [1]*k)

def T3(z, j, k, w):
    return H(4*z + 3*j + 2*k + w - 3, X3(z, j, k), w)

def T(z, k, w):
    """TW family cell (K3654)."""
    return H(3*z + 2*k + w - 3, tuple([2]*z + [1]*k), w)

def sigma(z, j, k):
    return (3*z + 2*j + k) % 2

def wstar(z, j):
    return j + 2*max(z - 1, 0)

def claim(z, j, k, w):
    s = sigma(z, j, k)
    ws = wstar(z, j)
    if (z, j, k, w) == (0, 1, 0, 0):
        return 0  # degenerate R=0 cell (TW exception)
    if (z, j, k, w) == (1, 0, 0, 0):
        return 1  # degenerate R=1 cell
    if w < ws: return 1 ^ s
    if w == ws: return 2
    return s

def check(name, cond, counter):
    bad = 0; n = 0; ex = []
    for args in counter:
        n += 1
        if not cond(*(args if isinstance(args, tuple) else (args,))):
            bad += 1
            if len(ex) < 5: ex.append(args)
    print(f"{name}: cells={n} bad={bad} {ex if bad else ''}")
    return bad

def main():
    total = 0

    # 1. Lemma E: empty game
    cells = [(R, z) for R in range(0, 12) for z in range(0, 10)]
    total += check("Lemma E: H(R,(),z)=0", lambda R, z: H(R, (), z) == 0, cells)

    # 2. Lemma h: single 1-token
    def h_claim(R, z):
        if R == 0: return 0
        if R == 1 and z >= 1: return 2
        return 1
    cells = [(R, z) for R in range(0, 14) for z in range(0, 11)]
    total += check("Lemma h: H(R,(1,),z) law",
                  lambda R, z: H(R, (1,), z) == h_claim(R, z), cells)

    # 3. Lemma g: two 1-tokens (corrected law incl. g(3,2)=2)
    def g_claim(R, z):
        if R == 0: return 0
        if R == 1: return 1 if z == 0 else 2
        if R == 2: return 0 if z == 0 else (1 if z == 1 else 0)
        if R == 3: return 2 if z == 2 else 0
        return 0
    cells = [(R, z) for R in range(0, 14) for z in range(0, 11)]
    total += check("Lemma g: H(R,(1,1),z) law",
                  lambda R, z: H(R, (1,1), z) == g_claim(R, z), cells)

    # 4. Lemma BTT: TW beyond-top universal
    cells = [(z, k, w) for z in range(1, 9) for k in range(0, 11)
             for w in range(z+1, z+9)]
    total += check("Lemma BTT: T(z,k,w)=k mod 2 for w>=z+1 (z<=8,k<=10)",
                  lambda z, k, w: T(z, k, w) == k % 2, cells)

    # 5. Theorem T3 main sweep (z>=1)
    cells = [(z, j, k, w) for z in range(1, 7) for j in range(0, 7)
             for k in range(0, 13)
             for w in range(0, min(wstar(z, j) + 5, 19))]
    total += check("T3 closed form (z=1..6, j<=6, k<=12)",
                  lambda z, j, k, w: T3(z, j, k, w) == claim(z, j, k, w), cells)

    # 5b. wider k at moderate z
    cells = [(z, j, k, w) for z in range(1, 5) for j in range(0, 5)
             for k in range(13, 25)
             for w in range(0, min(wstar(z, j) + 5, 19))]
    total += check("T3 wide-k (z<=4, j<=4, 13<=k<=24)",
                  lambda z, j, k, w: T3(z, j, k, w) == claim(z, j, k, w), cells)

    # 6. z=0 layer consistency with TW closed form + BTT (unified claim)
    cells = [(j, k, w) for j in range(1, 8) for k in range(0, 11)
             for w in range(0, min(j + 6, 14))]
    total += check("T3 z=0 layer = TW chain/top + BTT (unified claim)",
                  lambda j, k, w: T3(0, j, k, w) == claim(0, j, k, w), cells)

    # 7. Corollary 1: spike position d* = s-5 (z>=1) / s-3 (z=0), unique 2-cell
    bad = 0
    for z in range(1, 6):
        for j in range(0, 6):
            for k in range(0, 10):
                ws = wstar(z, j)
                for w in range(0, ws + 4):
                    if (z, j, k, w) == (1, 0, 0, 0):
                        continue  # degenerate R=1 exception (no spike)
                    v = T3(z, j, k, w)
                    is_spike = (v == 2)
                    should = (w == ws)
                    if w == ws and z + j + k + w - 3 != 3*z + 2*j + k - 5:
                        bad += 1
                    if is_spike != should:
                        bad += 1
    print(f"Corollary 1: spike uniqueness + d*=s-5 (z>=1): bad={bad}")
    total += bad

    # 8. TAMPER: wrong claims must be detected
    tamper = 0
    cells_small = [(z, j, k, w) for z in range(1, 5) for j in range(0, 5)
                   for k in range(0, 8)
                   for w in range(0, wstar(z, j) + 3)]
    def tamper1(z, j, k, w):  # spike at w*-1
        s = sigma(z, j, k); ws = wstar(z, j)
        if (z, j, k, w) in [(0,1,0,0), (1,0,0,0)]: return claim(z, j, k, w)
        if w == ws - 1: return 2
        if w < ws: return 1 ^ s
        return s
    b = sum(1 for c in cells_small if T3(*c) != tamper1(*c))
    if b == 0: tamper += 1; print("TAMPER FAIL: spike at w*-1 not detected")
    def tamper2(z, j, k, w):  # prefix = sigma
        s = sigma(z, j, k); ws = wstar(z, j)
        if (z, j, k, w) in [(0,1,0,0), (1,0,0,0)]: return claim(z, j, k, w)
        if w < ws: return s
        if w == ws: return 2
        return s
    b = sum(1 for c in cells_small if T3(*c) != tamper2(*c))
    if b == 0: tamper += 1; print("TAMPER FAIL: prefix=sigma not detected")
    def tamper3(z, j, k, w):  # suffix = 1^sigma
        s = sigma(z, j, k); ws = wstar(z, j)
        if (z, j, k, w) in [(0,1,0,0), (1,0,0,0)]: return claim(z, j, k, w)
        if w < ws: return 1 ^ s
        if w == ws: return 2
        return 1 ^ s
    b = sum(1 for c in cells_small if T3(*c) != tamper3(*c))
    if b == 0: tamper += 1; print("TAMPER FAIL: suffix=1^sigma not detected")
    def tamper4(z, j, k, w):  # w* = 2z+j (off by 2), z>=1
        s = sigma(z, j, k); ws = 2*z + j
        if w < ws: return 1 ^ s
        if w == ws: return 2
        return s
    b = sum(1 for z in range(1, 5) for j in range(0, 5) for k in range(0, 8)
            for w in range(0, 2*z + j + 3) if T3(z, j, k, w) != tamper4(z, j, k, w))
    if b == 0: tamper += 1; print("TAMPER FAIL: w*=2z+j not detected")
    print(f"tamper detections: {4 - tamper}/4 detected")
    total += tamper

    print(f"\nTOTAL BAD = {total}")
    print("ALL LEMMAS VERIFIED" if total == 0 else "FAILURES PRESENT")

if __name__ == '__main__':
    main()
