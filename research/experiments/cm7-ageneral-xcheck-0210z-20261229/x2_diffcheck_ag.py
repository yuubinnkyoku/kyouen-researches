#!/usr/bin/env python3
"""x2_diffcheck_ag.py - INDEPENDENT classifier vs raw engine for K3717
(all-ones family slice A_t master theorem, uniform in t).

Claim (from NOTES-cm7ageneral.md statement ONLY, reimplemented here).
For all t>=0, k>=0, z>=0, R=2k+z-t>=0:  H(R, (1^k), z) =
  - k=0: empty family, 0.
  - t<=1: all rows k>=1 pure parity k%2 (dead).
  - t>=2, k=1: FIT@(t-1): 0@z<t-1, 2@z=t-1, 1@z>t-1.
  - t even >=2:
      2<=k<=t-2: staircase ECHO(w,0), w=t-1-2*floor(k/2):
                 2@{z<=w: z==w mod 2}, 0@{z<=w: z!=w mod 2}, k%2@z>w
      k=t-1:     FIT@1 (0@z=0, 2@z=1, 1@z>=2)
      k>=t:      pure parity k%2 (dead)
  - t≡1 (mod 4), t>=5:
      2<=k<=(t-1)/2: staircase ECHO(w,0) (same w)
      k>=(t+1)/2:    pure parity k%2 (dead)
  - t≡3 (mod 4), t>=3:
      2<=k<=(t-1)/2: staircase ECHO(w,0) (same w)
      k>=(t+1)/2:    FIT@((t+1)/2) alive half-line:
                 (1^s)@z<head, 2@z=head, s@z>head, head=(t+1)/2, s=k%2

Windows EXCEED the authors' cross (t=0..20, k<=t+15, z<=2t+59, 28,908
cells): here t up to 80, k up to 100, z up to 400.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H
from naive_engine import H2

def claim(t, k, z):
    if k == 0:
        return 0
    if t <= 1:
        return k % 2
    if k == 1:
        h = t - 1
        if z < h: return 0
        if z == h: return 2
        return 1
    if t % 2 == 0:
        if 2 <= k <= t - 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        if k == t - 1:
            if z < 1: return 0
            if z == 1: return 2
            return 1
        return k % 2
    if t % 4 == 1:
        if 2 <= k <= (t - 1) // 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        return k % 2
    # t % 4 == 3
    if 2 <= k <= (t - 1) // 2:
        w = t - 1 - 2 * (k // 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    h = (t + 1) // 2
    s = k % 2
    if z < h: return 1 ^ s
    if z == h: return 2
    return s

def main():
    BAD = 0
    TOT = 0
    # W1: wide t<=21, k<=80, z<=120
    t_ = 0
    for t in range(0, 22):
        for k in range(0, 81):
            for z in range(max(0, t - 2 * k), 121):
                TOT += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W1 BAD t={t} k={k} z={z}")
    print(f"W1 wide t<=21 k<=80 z<=120: cells={TOT} BAD={BAD}")
    # W2: deep-t spots t in {25,30,40,60,80}, k<=60, z<=100
    t_ = 0
    for t in (25, 30, 40, 60, 80):
        for k in range(0, 61):
            for z in range(max(0, t - 2 * k), 101):
                t_ += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W2 BAD t={t} k={k} z={z}")
    print(f"W2 deep-t t in {{25,30,40,60,80}} k<=60 z<=100: cells={t_} BAD={BAD}")
    # W3: large-k k in {50,80,100}, t<=20, z<=100
    # (k>100 makes the verbatim engine's lru_cache hold O(k)-sized tuples for
    #  O(k*(z+k)) states per t -> multi-GB; k=100 already triples the authors' k<=35)
    u = 0
    for k in (50, 80, 100):
        for t in range(0, 21):
            for z in range(max(0, t - 2 * k), 101):
                u += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W3 BAD t={t} k={k} z={z}")
    print(f"W3 large-k k in {{50,80,100}} t<=20 z<=100: cells={u} BAD={BAD}")
    # W4: far-z z in [101,400], t<=10, k<=30
    v = 0
    for z in range(101, 401):
        for t in range(0, 11):
            for k in range(0, 31):
                if t - 2 * k > z: continue
                v += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W4 BAD t={t} k={k} z={z}")
    print(f"W4 far-z 101..400 t<=10 k<=30: cells={v} BAD={BAD}")
    # W5: staircase rows dense: t in {16,20,28,36}, k<=t-2 all, z<=150
    w_ = 0
    for t in (16, 20, 28, 36):
        for k in range(0, t + 1):
            for z in range(max(0, t - 2 * k), 151):
                w_ += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W5 BAD t={t} k={k} z={z}")
    print(f"W5 staircase-dense t in {{16,20,28,36}} k<=t z<=150: cells={w_} BAD={BAD}")
    # W6: mod4 rows: t in {27,31,35,39,43} (odd >=25), k<=t, z<=120
    x = 0
    for t in (27, 31, 35, 39, 43):
        for k in range(0, t + 1):
            for z in range(max(0, t - 2 * k), 121):
                x += 1
                if claim(t, k, z) != H(2 * k + z - t, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"W6 BAD t={t} k={k} z={z}")
    print(f"W6 mod4 rows t in {{27,31,35,39,43}} k<=t z<=120: cells={x} BAD={BAD}")
    # naive differential
    d = 0
    dn = 0
    for t in range(0, 16):
        for k in range(0, 24):
            for z in range(max(0, t - 2 * k), 60):
                d += 1
                if H(2 * k + z - t, tuple([1] * k), z) != H2(2 * k + z - t, tuple([1] * k), z):
                    dn += 1
                    if dn <= 10: print(f"naive DIFF t={t} k={k} z={z}")
    print(f"naive-engine differential: cells={d} DIFF={dn}")
    total = TOT + t_ + u + v + w_ + x
    print(f"TOTAL claim-vs-engine cells={total} BAD={BAD}  naive-diff={dn}")
    print("X2 ALL PASS" if (BAD == 0 and dn == 0) else "X2 FAIL")

if __name__ == "__main__":
    main()
