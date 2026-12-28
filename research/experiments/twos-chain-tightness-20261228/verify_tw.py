#!/usr/bin/env python3
"""verify_tw.py - verification of Theorem TW (the (2^z,1^k) C-chain closed form)
and of every lemma shape used in its proof.
Run: python3 verify_tw.py   (engine.py pin 447f639d)
All checks must be 0-bad for publication."""
from engine import H

def Xfam(z, k):
    return tuple([2]*z + [1]*k)

def T(z, k, w):
    """Chain cell: R = 3z+2k+w-3, X = (2^z,1^k), param w."""
    return H(3*z + 2*k + w - 3, Xfam(z, k), w)

def tw_value(z, k, w):
    """Theorem TW claimed value."""
    if (z, k, w) == (1, 0, 0):
        return 0
    if w == z:
        return 2
    return 1 - (k % 2)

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

    # 1. CHAIN closed form: z<=10, k<=12, all 0<=w<=z
    cells = [(z, k, w) for z in range(1, 11) for k in range(0, 13) for w in range(0, z+1)]
    total += check("TW chain closed form (z<=10,k<=12)",
                  lambda z, k, w: T(z, k, w) == tw_value(z, k, w), cells)

    # 1b. wider k sweep at moderate z
    cells = [(z, k, w) for z in range(1, 9) for k in range(13, 25) for w in range(0, z+1)]
    total += check("TW chain wide-k (z<=8,13<=k<=24)",
                  lambda z, k, w: T(z, k, w) == tw_value(z, k, w), cells)

    # 2. QRS cluster: S(m)=H(2m,(2,1^m),0), R(m)=H(2m+1,(2,1^m),1), Q(m)=H(2m+2,(2,1^m),2)
    ms = list(range(0, 21))
    total += check("S(m) = 1^(m mod 2) for m>=1, S(0)=0",
                  lambda m: H(2*m, Xfam(1, m), 0) == (0 if m == 0 else 1 - (m % 2)), ms)
    total += check("R(m) = 2 for all m>=0",
                  lambda m: H(2*m+1, Xfam(1, m), 1) == 2, ms)
    total += check("Q(m) = m mod 2 for all m>=0",
                  lambda m: H(2*m+2, Xfam(1, m), 2) == (m % 2), ms)

    # 3. AO instances used in the proof (Theorem AO = K3641; engine cross-check)
    ms1 = list(range(1, 21))
    total += check("AO0(m)=H(2m-1,(1^{m+1}),0)=m mod 2 (m>=1)",
                  lambda m: H(2*m-1, tuple([1]*(m+1)), 0) == (m % 2), ms1)
    total += check("AO1(m)=H(2m,(1^{m+1}),1)=m mod 2",
                  lambda m: H(2*m, tuple([1]*(m+1)), 1) == (m % 2), ms)
    total += check("AO2(m)=H(2m+1,(1^{m+1}),2)=2",
                  lambda m: H(2*m+1, tuple([1]*(m+1)), 2) == 2, ms)

    # 4. direct cells cited in the proof
    direct = [
        ("B_Q(2)=H(5,(2,1),3)=1 (Q(2) B-child)", H(5, (2,1), 3) == 1),
        ("B_Q(1)=H(3,(2,),3)=0 (DST range-1 instance)", H(3, (2,), 3) == 0),
        ("B2(1)=H(6,(2,2),3)=0 (family-2 top k=1 B-child)", H(6, (2,2), 3) == 0),
        ("S(0)=H(0,(2,),0)=0", H(0, (2,), 0) == 0),
        ("R(0)=H(1,(2,),1)=2", H(1, (2,), 1) == 2),
        ("Q(0)=H(2,(2,),2)=0", H(2, (2,), 2) == 0),
    ]
    dbad = 0
    for name, ok in direct:
        if not ok:
            dbad += 1
            print("DIRECT BAD:", name)
    print(f"direct cells: {len(direct)} bad={dbad}")
    total += dbad

    # 5. beyond-top stable cells (DST instances used by the top proof), w = z+1, z+2
    cells = []
    for z in range(3, 11):
        for k in range(0, 13):
            for w in range(z+1, z+3):
                if z + k >= 3:
                    cells.append((z, k, w))
    total += check("beyond-top w=z+1,z+2 = s mod 2 (DST)",
                  lambda z, k, w: H(3*z+2*k+w-3, Xfam(z, k), w) == (2*z+k) % 2, cells)

    # 6. DST tightness corollary, extended finite range z=3..12, k=1..25 (s up to 49)
    cells = [(z, k) for z in range(3, 13) for k in range(1, 26)]
    def tight(z, k):
        s = 2*z + k
        X = Xfam(z, k)
        return H(2*s-3, X, z) == 2 and H(2*s-3, X, z) != (s % 2) and H(2*s-2, X, z) == (s % 2)
    total += check("DST tightness (2^z,1^k): d=s-3 -> 2, d=s-2 -> sigma (z<=12,k<=25)",
                  tight, cells)

    # 7. TAMPER: wrong claims must be detected (checker sensitivity)
    tamper = 0
    cells_small = [(z, k, w) for z in range(1, 8) for k in range(0, 8) for w in range(0, z+1)]
    def tampered_a(z, k, w):  # claim 2 also at w = z-1
        if (z, k, w) == (1, 0, 0): return 0
        return 2 if w >= z-1 else 1 - (k % 2)
    b = sum(1 for c in cells_small if T(*c) != tampered_a(*c))
    if b == 0: tamper += 1; print("TAMPER FAIL: w>=z-1 -> 2 not detected")
    def tampered_b(z, k, w):  # claim value = k mod 2 below top
        if (z, k, w) == (1, 0, 0): return 0
        return 2 if w == z else (k % 2)
    b = sum(1 for c in cells_small if T(*c) != tampered_b(*c))
    if b == 0: tamper += 1; print("TAMPER FAIL: below-top k mod 2 not detected")
    b = sum(1 for m in range(0, 15) if H(2*m+1, Xfam(1, m), 1) != 0)  # R(m)=0
    if b == 0: tamper += 1; print("TAMPER FAIL: R(m)=0 not detected")
    b = sum(1 for m in range(0, 15) if H(2*m+2, Xfam(1, m), 2) != (1 - (m % 2)))  # Q flipped
    if b == 0: tamper += 1; print("TAMPER FAIL: Q flip not detected")
    print(f"tamper detections: {4 - tamper}/4 detected")
    total += tamper

    print(f"\nTOTAL BAD = {total}")
    print("ALL LEMMAS VERIFIED" if total == 0 else "FAILURES PRESENT")

if __name__ == '__main__':
    main()
