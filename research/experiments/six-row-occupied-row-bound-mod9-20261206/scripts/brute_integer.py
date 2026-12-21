#!/usr/bin/env python3
"""Integer brute-force check of the mod-9 window bound (K1728).

For all R in [0, R_MAX] and c in [-C_MAX, C_MAX], count how many of the
six values R-(c+2k)^2 (k=0..5) are perfect squares (0 included).
Assert the count is <= 4 everywhere (finite sanity check of the proved
universal claim, not a proof).  Uses a representation sieve:
R = t^2 + (c+2k)^2 is a "hit" of window slot k.
"""
import sys

def main():
    R_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
    C_MAX = 400
    overall_max = 0
    examples = []
    for c in range(-C_MAX, C_MAX + 1):
        counts = [0] * (R_MAX + 1)
        for k in range(6):
            v = c + 2 * k
            v2 = v * v
            t = 0
            while True:
                R = t * t + v2
                if R > R_MAX:
                    break
                counts[R] += 1
                t += 1
        mx = max(counts)
        if mx > overall_max:
            overall_max = mx
        if mx >= 5:
            R = counts.index(mx)
            print(f"COUNTEREXAMPLE: c={c} R={R} hits={mx}")
            sys.exit(1)
        if mx == 4 and len(examples) < 8:
            R = counts.index(4)
            chords = []
            for k in range(6):
                v = c + 2 * k
                d = R - v * v
                if d >= 0:
                    r = int(round(d ** 0.5))
                    if r * r == d:
                        chords.append((v, r))
            examples.append((R, c, chords))
        del counts
    print(f"R in [0,{R_MAX}], c in [{-C_MAX},{C_MAX}]: max hits = {overall_max}")
    print("4-hit examples (R, c, [(B, chord), ...]):")
    for R, c, chords in examples:
        print(f"  R={R} c={c} -> {chords}")
    def hits(R, c):
        n = 0
        for k in range(6):
            d = R - (c + 2 * k) ** 2
            if d >= 0:
                r = int(round(d ** 0.5))
                if r * r == d:
                    n += 1
        return n
    for R, c in [(120250, 339), (120250, -345), (2353705250, 48503)]:
        h = hits(R, c)
        print(f"known R={R} c={c}: hits={h}")
        assert h == 4, f"known profile mismatch: R={R} c={c} hits={h}"
    R = 2353705250
    worst = 0
    for c in range(48503 - 6, 48515 + 2):
        worst = max(worst, hits(R, c))
    print(f"R=2353705250: max hits over all 6-windows near its 5 chords = {worst} (expected 4)")
    assert worst == 4
    print("BRUTE-FORCE CHECK PASS (finite range; universal claim proved by mod-9 certificate).")

if __name__ == "__main__":
    main()
