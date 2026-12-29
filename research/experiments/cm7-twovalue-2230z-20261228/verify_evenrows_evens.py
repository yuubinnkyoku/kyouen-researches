#!/usr/bin/env python3
"""verify_evenrows_evens.py - EVEN-s even-row law candidate:
T_s(m even in [4, s], j, z) = ECHO(s-1-2*floor(j/2), j%2)  (m-INDEPENDENT),
for even s, R >= 1, all z, both bands. Also characterize the m=2 row
deviations (count + first examples) for the record.
Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def evenrow(s, j, z):
    w = s - 1 - 2*(j // 2)
    b = j % 2
    if w < 0:
        return b
    if z > w:
        return b
    return 2 if (z - w) % 2 == 0 else 0

def main():
    ZCAP = 46
    JMAX = 14
    core = [6, 8, 10, 12, 14, 16, 18]
    hold = [20, 22]
    tot = bad = 0
    fails = []
    m2tot = m2bad = 0
    m2ex = []
    for s in core + hold:
        sbad = sn = 0
        for m in range(4, s + 1, 2):
            for j in range(0, min(JMAX, s // 2 + 5) + 1):
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1:
                        continue
                    sn += 1
                    v = evenrow(s, j, z)
                    e = T(s, m, j, z)
                    if v != e:
                        sbad += 1
                        if len(fails) < 8:
                            fails.append((s, m, j, z, v, e))
        tot += sn; bad += sbad
        # m=2 row: count deviations from evenrow
        s2b = s2n = 0
        for j in range(0, min(JMAX, s // 2 + 5) + 1):
            for z in range(0, s + ZCAP + 1):
                R = 2 + 2*j + z - s
                if R < 1:
                    continue
                s2n += 1
                if evenrow(s, j, z) != T(s, 2, j, z):
                    s2b += 1
                    if len(m2ex) < 10:
                        m2ex.append((s, j))
        m2tot += s2n; m2bad += s2b
        print(f"s={s:2d} [{'core' if s in core else 'HOLD'}] m>=4 even rows: {sn} cells BAD={sbad} | m=2: {s2n} cells dev={s2b}")
    print(f"TOTAL m>=4: {tot} cells BAD={bad} | m=2: {m2tot} cells dev={m2bad}")
    for f in fails: print("  FAIL", f)
    print("m=2 deviation (s, j) firsts:", m2ex)

if __name__ == "__main__":
    main()
