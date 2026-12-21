#!/usr/bin/env python3
"""Window-bound optimality scan across moduli (K1728 generalization).

For window size W (values c, c+2, ..., c+2(W-1)) and modulus M, define
    hits(M, W) = max over (R mod M, c mod M) of
        #{ k in 0..W-1 : (R - (c+2k)^2) mod M in SQ(M) }
where SQ(M) = { x*x mod M : x in Z/M } (0 included).
Since every integer square reduces to a square mod M, for ANY M:
    (actual #squares among the W values) <= hits(M, W).
So the best universal bound from this method is  h(W) = min over M of hits(M,W).

Known anchors: W=6 -> M=9 gives 4 (K1728). Actual 7-point circles on 6xm
(R=130 family, chords 3,7,9,11) have 4 squares among the 6 window values,
so hits(M,6) >= 4 for every M; hence h(6) = 4 exactly iff no M gives < 4.
"""
import sys

def squares_mod(M):
    return { (x * x) % M for x in range(M) }

def maxhits(M, W):
    SQ = squares_mod(M)
    best = 0
    for R in range(M):
        for c in range(M):
            n = 0
            for k in range(W):
                v = (c + 2 * k) % M
                if (R - v * v) % M in SQ:
                    n += 1
            if n > best:
                best = n
    return best

def main():
    M_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    W_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    print(f"scan: M in [2,{M_MAX}], W in [1,{W_MAX}]")
    print(f"{'W':>3} {'h(W)':>5} {'best M(s) (hits<=h)':>40}")
    for W in range(1, W_MAX + 1):
        # min over M of maxhits(M, W)
        h = None
        bestM = []
        perM = []
        for M in range(2, M_MAX + 1):
            mh = maxhits(M, W)
            perM.append((M, mh))
            if h is None or mh < h:
                h = mh
                bestM = [M]
            elif mh == h:
                bestM.append(M)
        bstr = ','.join(str(m) for m in bestM[:8])
        print(f"{W:>3} {h:>5} {bstr:>40}")
        # full per-M line for small W of interest
        if W in (5, 6, 7, 8, 9):
            s = ' '.join(f"{M}:{mh}" for M, mh in perM)
            print(f"     perM: {s}")
    print("done")

if __name__ == "__main__":
    main()
