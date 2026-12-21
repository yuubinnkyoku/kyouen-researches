#!/usr/bin/env python3
"""Curated single-modulus hunt for larger windows.

Targets: does a single modulus M achieve the final Vieta-case d+s bound?
  W=16,17,18: target 8 (K0767/K0778 final d+s <= 8; witness (2x-11)^2+(2y-11)^2=130)
  W=19,20:   target 9 (K0778 P<=18 -> d+s <= 9)
Known: M=63 gives 9 (W=16), 10 (W=17,18). Curated M list up to ~1100.
"""
import sys

def squares_mod(M):
    return { (x * x) % M for x in range(M) }

def maxhits(M, W, cap=None):
    SQ = squares_mod(M)
    SQa = [1 if r in SQ else 0 for r in range(M)]
    best = 0
    for c in range(M):
        v2 = [ ((c + 2*k) % M) ** 2 % M for k in range(W) ]
        for R in range(M):
            n = 0
            for k in range(W):
                if SQa[(R - v2[k]) % M]:
                    n += 1
                    if cap and n >= cap:
                        break
            if n > best:
                best = n
                if cap and best >= cap:
                    return best  # early exit: already >= cap, no need
    return best

def curated():
    Ms = set()
    small_primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
    for p in small_primes:
        Ms.add(p); Ms.add(p*p)
        Ms.add(9*p); Ms.add(9*p*p); Ms.add(7*p); Ms.add(11*p); Ms.add(49*p)
        Ms.add(63*p); Ms.add(99*p)
    for a in small_primes:
        for b in small_primes:
            if a < b:
                Ms.add(a*b)
    Ms = sorted(m for m in Ms if 2 <= m <= 1100)
    return Ms

def main():
    Ms = curated()
    print(f"curated moduli: {len(Ms)} in [2,1100]")
    targets = {16: 8, 17: 8, 18: 8, 19: 9, 20: 9}
    for W, tgt in targets.items():
        best = (10**9, None)
        found = []
        for M in Ms:
            # cap: stop early if hits reaches tgt+1 (we want <= tgt)
            h = maxhits(M, W, cap=tgt + 1)
            if h <= tgt:
                found.append((M, h))
                if h < best[0]:
                    best = (h, M)
        if found:
            print(f"W={W}: TARGET {tgt} ACHIEVED by single moduli: " +
                  ", ".join(f"{m}:{h}" for m, h in found[:12]))
        else:
            # report the minimum over curated set
            mn = (10**9, None)
            for M in Ms:
                h = maxhits(M, W)
                if h < mn[0]:
                    mn = (h, M)
            print(f"W={W}: no curated modulus achieves <= {tgt}; min over curated set = {mn[0]} (M={mn[1]})")
    print("done")

if __name__ == "__main__":
    main()
