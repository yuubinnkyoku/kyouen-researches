#!/usr/bin/env python3
"""check_cm3.py - claim-only classifier for the c=j-3 line, vs engine.

CLAIM (empirical classification, to be wide-verified):
Family X=(m,b,1^j), b>=1, m>=max(b,2), j>=0, z>=0, R=m+b+2j+z-3>=0.
sigma = (m+b+j) % 2.  Line: c = d-z = j-3 (d = j-3+z).

Define:
  zraw = (b+4-2j) - abs(m-4)            # the "j>=2" spike position
  eps  = 1 if (j<=1 and m>=4) else 0
  zstar = zraw - 2*eps                   # spike position of the MAIN spike
  alive: j>=2: zstar>=0 ; j==1: zstar>=1 ; j==0: zstar>=2
  echo (extra spike at zstar-2): j<=1 and zstar <= 3-j and zstar-2 >= 0
  flip (prefix parity sigma instead of 1^sigma): j==1 and zstar==1

Value:
  not alive -> sigma everywhere (pure)
  alive ->
    v(z) = 2 if z==zstar or (echo and z==zstar-2)
           1^sigma if z < zstar and not (flip and z==0... )  [prefix]
           sigma if z > zstar
    prefix cells below echo: 1^sigma as well (D rows: 1^sigma,2,1^sigma,2,sigma)
    flip: the single prefix cell z=0 (when zstar==1) is sigma instead of 1^sigma
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claim(m, b, j, z):
    sg = (m + b + j) % 2
    zraw = (b + 4 - 2*j) - abs(m - 4)
    eps = 1 if (j <= 1 and m >= 4) else 0
    zstar = zraw - 2*eps
    if j >= 2:
        alive = zstar >= 0
    elif j == 1:
        alive = zstar >= 1
    else:
        alive = zstar >= 2
    if not alive:
        return sg
    echo = (j <= 1) and (zstar <= 3 - j) and (zstar - 2 >= 0)
    flip = (j == 1) and (zstar == 1)
    if z == zstar:
        return 2
    if echo and z == zstar - 2:
        return 2
    if z > zstar:
        return sg
    # z < zstar (prefix zone)
    if flip and z == 0:
        return sg
    if j == 0 and zstar == 2 and z == 1:
        return sg  # D{0,2} rows: the between cell is sigma (observed)
    return 1 ^ sg

def main():
    bmin = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    bmax = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    mmax = int(sys.argv[3]) if len(sys.argv) > 3 else 26
    jmax = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    zmax = int(sys.argv[5]) if len(sys.argv) > 5 else 32
    BAD = 0
    TOTAL = 0
    for b in range(bmin, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                X = tuple(sorted((m, b) + (1,)*j, reverse=True))
                for z in range(0, zmax + 1):
                    R = m + b + 2*j + z - 3
                    if R < 0:
                        continue
                    v = H(R, X, z)
                    c = claim(m, b, j, z)
                    TOTAL += 1
                    if v != c:
                        BAD += 1
                        if BAD <= 30:
                            print(f"BAD b={b} m={m} j={j} z={z}: engine={v} claim={c}")
        print(f"b={b} done, cumulative cells={TOTAL} BAD={BAD}")
    print(f"TOTAL cells={TOTAL} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")

if __name__ == "__main__":
    main()
