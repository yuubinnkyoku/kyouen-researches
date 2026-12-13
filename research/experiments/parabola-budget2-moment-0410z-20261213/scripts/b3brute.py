"""Independent budget-3 checker: direct (S,u1,u2) enumeration, no congruence
machinery at all. O(Smax * U^2) per board - only for small k.
Usage: b3brute.py KLO KHI"""
import sys
from math import comb
from b2_core import qmin_qmax

def n_b(k): return (comb(k,3) + k - 1)//2

def check(k):
    n = n_b(k) - 1
    d = k*k - 5*k + 8
    W3 = n*(n+1)*(2*n+1)//3
    U = 3*n - 3
    Smax = (6*(3*n-3))//(k*(k-3))
    for S in range(0, Smax+1):
        e = S*k*(k-3)//2
        Xc = W3 - (k-2)*S*S
        try:
            Qmin, Qmax = qmin_qmax(k, n, S)
        except RuntimeError:
            continue
        for u1 in range(-U, U+1):
            for u2 in range(-U, U+1):
                u3 = e - u1 - u2
                if abs(u3) > U:
                    continue
                num = Xc + u1*u1 + u2*u2 + u3*u3
                if num % (d//2) != 0:
                    continue
                Q = num // (d//2)
                if Q < Qmin or Q > Qmax or Q % 2 != S % 2:
                    continue
                return ("SURVIVE", (S, u1, u2, u3, Q))
    return ("KILL", None)

if __name__ == "__main__":
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    for k in range(klo, khi+1):
        if k % 4 == 1 or k < 6:
            continue
        v, w = check(k)
        print(f"k={k} {v} {w if w else ''}", flush=True)
