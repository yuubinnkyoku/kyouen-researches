#!/usr/bin/env python3
"""Final verification of every lemma shape used in the DST proof tree.
Run: python3 verify_final.py   (engine.py pin 447f639d)
All counts must be 0-bad for publication. s<=18, z<=12."""
from engine import H, partitions

S_MAX = 18

def check(name, cond_fn, smin=1, smax=S_MAX):
    n = 0; bad = 0; ex = []
    for s in range(smin, smax + 1):
        for X in partitions(s):
            for d, ok in cond_fn(s, X):
                n += 1
                if not ok:
                    bad += 1
                    if len(ex) < 5: ex.append((s, X, d))
    print(f"{name}: cells={n} bad={bad} {ex if bad else ''}")
    return bad

def main():
    total = 0

    # D1: z=1, X has a token>=2, d=s-2: value != 1 xor sigma
    def d1(s, X):
        if not any(x >= 2 for x in X): return []
        d = s - 2
        if d < 1: return []
        return [(d, H(s + d, X, 1) != 1 - (s % 2))]
    total += check("D1 z=1 bound-1 safety (token>=2)", d1)

    # D2: z=0, X has token>=2 (not all-ones), d=s-3: value == sigma
    def d2(s, X):
        if not any(x >= 2 for x in X): return []
        d = s - 3
        if d < 1: return []
        return [(d, H(s + d, X, 0) == s % 2)]
    total += check("D2 z=0 bound-1 value=sigma (mixed+no1s)", d2)

    # D3: z=0, no-1s, s>=5, d=s-4: value == sigma
    def d3(s, X):
        if 1 in X or s < 5: return []
        d = s - 4
        if d < 1: return []
        return [(d, H(s + d, X, 0) == s % 2)]
    total += check("D3 z=0 bound-2 no1s value=sigma", d3)

    # D4: z=0, no-1s, s>=6, d=s-5: value == sigma
    def d4(s, X):
        if 1 in X or s < 6: return []
        d = s - 5
        if d < 1: return []
        return [(d, H(s + d, X, 0) == s % 2)]
    total += check("D4 z=0 bound-3 no1s value=sigma", d4)

    # D5: z=1, mixed, d=s-2: value == sigma
    def d5(s, X):
        if not (1 in X and any(x >= 2 for x in X)): return []
        d = s - 2
        if d < 1: return []
        return [(d, H(s + d, X, 1) == s % 2)]
    total += check("D5 z=1 bound-1 mixed value=sigma", d5)

    # D6 (M1'): X=(2^{k-1},1) s odd >=5, z=1, d=s-3: value != 1 xor sigma
    def d6(s, X):
        if s < 5 or s % 2 == 0: return []
        if X[-1] != 1 or X[:-1] != (2,) * (len(X) - 1): return []
        d = s - 3
        return [(d, H(s + d, X, 1) != 1 - (s % 2))]
    total += check("D6 M1' (2^j,1) z=1 bound-2 avoid", d6)

    # D7 (T1n): z=1, no-1s, s>=5, d in [s-4, s-3]: value == sigma
    def d7(s, X):
        if 1 in X or s < 5: return []
        out = []
        for d in range(max(1, s - 4), s - 2):
            out.append((d, H(s + d, X, 1) == s % 2))
        return out
    total += check("D7 T1n z=1 no1s [s-4,s-3] value=sigma", d7)

    # D8 (W2''): z=2, s>=5, d in [s-3, s-1]: value != 1 xor sigma (ALL X)
    def d8(s, X):
        if s < 5: return []
        out = []
        for d in range(max(1, s - 3), s):
            out.append((d, H(s + d, X, 2) != 1 - (s % 2)))
        return out
    total += check("D8 W2'' z=2 tail [s-3,s-1] avoid (all X)", d8)

    # P2z(3): z=3, s=3, d>=3: value == sigma
    def p2z3(s, X):
        if s != 3: return []
        return [(d, H(s + d, X, 3) == s % 2) for d in range(3, 8)]
    total += check("P2z(3) s=3 z=3 d>=3 stable", p2z3)

    # P2z general: z>=4, s=z, d>=z: stable
    def p2z(s, X):
        out = []
        for z in range(4, 13):
            if s != z: continue
            for d in range(z, z + 3):
                out.append((d, H(s + d, X, z) == s % 2))
        return out
    total += check("P2z(z) s=z z=4..12 stable", p2z)

    # OV: 1<=R<=s(X), z>=R: H = 2*(R mod 2)   (spot: z in {R, R+3, 12})
    def ov(s, X):
        out = []
        for R in range(1, min(s, 12) + 1):
            for z in {R, R + 3, 12}:
                out.append((('R', R, 'z', z), H(R, X, z) == 2 * (R % 2)))
        return out
    total += check("OV spot-check (z in {R,R+3,12})", ov)

    # DST conclusion: z>=3, d >= max(1, s-2, z): value == sigma  (z<=12, s<=18)
    def dst(s, X):
        out = []
        for z in range(3, 13):
            b = max(1, s - 2, z)
            for d in range(b, min(b + 2, 40)):
                out.append(((d, z), H(s + d, X, z) == s % 2))
        return out
    total += check("DST stable region (z=3..12, s<=18)", dst)

    # DST tightness witnesses
    def wit(s, X):
        out = []
        if len(X) == 1 and s >= 4:
            for z in range(3, min(s - 2, 12) + 1):
                if z <= s <= z + 2:
                    ok = (H(s + z - 1, X, z) != s % 2) and (H(s + z, X, z) == s % 2)
                    out.append(((z,), ok))
        if 1 in X and X[:X.count(2)] == (2,) * X.count(2):
            for z in range(3, min(X.count(2), 12) + 1):
                if X.count(2) == z and s >= z + 3:
                    ok = (H(s + s - 3, X, z) != s % 2) and (H(s + s - 2, X, z) == s % 2)
                    out.append(((z,), ok))
        return out
    total += check("DST tightness witnesses (single-token + (2^z,1^k))", wit)

    # ST P(z) pattern: z>=3, m>z: z-1 in P(z)
    def pz(s, X):
        out = []
        if len(X) != 1: return out
        m = X[0]
        for z in range(3, min(m - 1, 14) + 1):
            if m <= z: continue
            ok = H(m + z - 1, (m,), z) == 1 - (m % 2)
            out.append(((z,), ok))
        return out
    total += check("ST P(z) contains z-1 (z=3..14)", pz)

    print(f"\nTOTAL BAD = {total}")
    print("ALL LEMMAS VERIFIED" if total == 0 else "FAILURES PRESENT")

if __name__ == '__main__':
    main()
