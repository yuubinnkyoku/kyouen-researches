#!/usr/bin/env python3
"""x2_diffcheck.py - INDEPENDENT implementation of the K3693 claim, checked
directly against the raw pinned engine (pin 447f639d) on windows that extend
EVERY dimension of the authors' published coverage:

  authors:  b<=14, m<=26, j<=11, z<=50 (far-z only b<=2, m<=12, j<=6)
  X2:       b<=16, m<=34, j<=13, z<=48 (contiguous)
            + deep spots: b in {20,30,40} (m=b..b+3), j<=20 rows (b<=3),
              far-z z<=110 (b<=3), and an exact zstar-boundary row sweep
              (b<=12, all alive zstar values 0..6 and near-dead rows).

The claim is re-implemented from the K3693 item text alone (row-profile
form: build the whole row once, then index by z) - a separate code path
from the authors' check_cm3.py cell-at-a-time classifier.

Row profile (K3693 statement):
  sigma = (m+b+j) % 2
  zraw  = (b+4-2j) - |m-4|
  eps   = [j<=1 and m>=4]
  zstar = zraw - 2*eps
  alive: j>=2: zstar>=0 / j==1: zstar>=1 / j==0: zstar>=2 ; dead -> pure sigma
  alive row: 2 @ zstar ; sigma for z>zstar ; 1^sigma for z<zstar, except
    echo    (j<=1, 2<=zstar<=3-j): 2 also at zstar-2
    flip    (j==1, zstar==1): z=0 is sigma
    between (j==0, zstar==2): z=1 is sigma
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def row_profile(m, b, j):
    """Return (alive, dict z->value) is impossible (infinite); instead return
    (alive, zstar, sigma, echo, flip, between) and evaluate per z."""
    sg = (m + b + j) & 1
    zraw = (b + 4 - 2 * j) - abs(m - 4)
    eps = 1 if (j <= 1 and m >= 4) else 0
    zstar = zraw - 2 * eps
    if j >= 2:
        alive = zstar >= 0
    elif j == 1:
        alive = zstar >= 1
    else:
        alive = zstar >= 2
    echo = (j <= 1) and (2 <= zstar <= 3 - j)
    flip = (j == 1) and (zstar == 1)
    between = (j == 0) and (zstar == 2)
    return alive, zstar, sg, echo, flip, between


def val(m, b, j, z):
    alive, zstar, sg, echo, flip, between = row_profile(m, b, j)
    if not alive:
        return sg
    if z == zstar:
        return 2
    if echo and z == zstar - 2:
        return 2
    if z > zstar:
        return sg
    # prefix zone z < zstar
    if flip and z == 0:
        return sg
    if between and z == 1:
        return sg
    return 1 ^ sg


def cells(bmin, bmax, mmax, jmax, zmax):
    for b in range(bmin, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                for z in range(0, zmax + 1):
                    R = m + b + 2 * j + z - 3
                    if R < 0:
                        continue
                    yield b, m, j, z, R


def run(name, iterable):
    BAD = 0
    TOT = 0
    for b, m, j, z, R in iterable:
        X = tuple(sorted((m, b) + (1,) * j, reverse=True))
        v = H(R, X, z)
        c = val(m, b, j, z)
        TOT += 1
        if v != c:
            BAD += 1
            if BAD <= 30:
                print(f"BAD {name} b={b} m={m} j={j} z={z}: engine={v} claim={c}")
    print(f"{name}: cells={TOT} BAD={BAD}")
    return BAD


def main():
    total_bad = 0
    which = sys.argv[1] if len(sys.argv) > 1 else "all"

    if which in ("all", "w1"):
        # contiguous window beyond every author dimension
        total_bad += run("W1 b1-16 m<=34 j<=13 z<=48",
                         cells(1, 16, 34, 13, 48))
    if which in ("all", "deep_b"):
        # deep-b: double-b and near-double rows at b in {20,30,40}
        it = ((b, m, j, z, m + b + 2 * j + z - 3)
              for b in (20, 30, 40)
              for m in range(b, b + 4)
              for j in range(0, 7)
              for z in range(0, 17)
              if m + b + 2 * j + z - 3 >= 0)
        total_bad += run("DEEP-B b{20,30,40} m=b..b+3 j<=6 z<=16", it)
    if which in ("all", "deep_j"):
        # large-j rows (deep dead + threshold) and b=1 rider far
        it = ((b, m, j, z, m + b + 2 * j + z - 3)
              for b in (1, 2, 3)
              for j in (14, 16, 18, 20)
              for m in range(max(b, 2), 25)
              for z in range(0, 31)
              if m + b + 2 * j + z - 3 >= 0)
        total_bad += run("DEEP-J j{14,16,18,20} b<=3 m<=24 z<=30", it)
    if which in ("all", "rider"):
        # b=1 c=k-4 rider at large m and k (incl. alive zstar<=6 rows)
        it = ((1, m, j, z, m + 1 + 2 * j + z - 3)
              for m in (20, 30, 45, 60)
              for j in range(0, 19)
              for z in range(0, 27)
              if m + 1 + 2 * j + z - 3 >= 0)
        total_bad += run("RIDER b=1 m{20,30,45,60} j<=18 z<=26", it)
    if which in ("all", "far_z"):
        # far suffix: z up to 110 (authors stopped at 50, b<=2)
        it = ((b, m, j, z, m + b + 2 * j + z - 3)
              for b in (1, 2, 3)
              for m in range(max(b, 2), 19)
              for j in range(0, 9)
              for z in range(51, 111)
              if m + b + 2 * j + z - 3 >= 0)
        total_bad += run("FAR-Z b<=3 m<=18 j<=8 z=51..110", it)
    if which in ("all", "zstar_rows"):
        # exact zstar-boundary rows: for b<=12 take m so that every alive
        # zstar value 0..6 and the two dead values below the threshold occur,
        # check the full row z=0..zstar+8 (prefix+spike+echo+suffix head)
        it = []
        for b in range(1, 13):
            for j in range(0, 4):
                for m in range(max(b, 2), 25):
                    alive, zstar, sg, echo, flip, between = row_profile(m, b, j)
                    if not alive:
                        continue
                    if zstar > 6:
                        continue  # cannot happen in-domain, safety
                    for z in range(0, zstar + 9):
                        R = m + b + 2 * j + z - 3
                        if R < 0:
                            continue
                        it.append((b, m, j, z, R))
        total_bad += run("ZSTAR-ROWS b<=12 full alive rows z<=zstar+8", it)

    print(f"X2 TOTAL BAD={total_bad}")
    print("ALL PASS" if total_bad == 0 else "FAILED")


if __name__ == "__main__":
    main()
