"""Budget-1 moment sweep via quadratic-congruence direct solve (K2231 algorithm,
independent Python implementation with native big ints -> valid beyond KMAX).
Kill rule = published pin rule: exists integer S with |S| <= Smax,
D | N + 2A*S^2, and sum(t^2) = (N + 2A S^2)/D satisfying parity Q = S (mod 2).
Smax uses the tight 3n-3 bound (published pin convention).
Usage: b1sweep.py KLO KHI STATEFILE LOGFILE
"""
import sys
from math import comb, gcd, isqrt

def scan(k):
    n = (comb(k,3) + k - 2)//2
    d = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    g = gcd(2*A, d)
    if N % g != 0:
        return ("KILL", "g-div")
    Dp = d // g
    Smax = 2*(3*n-3)//(k*(k-3))
    c = (-(N//g) * pow((2*A)//g, -1, Dp)) % Dp if Dp > 1 else 0
    survivors = []
    if Dp == 1:
        # every S is a congruence solution
        for S in range(0, Smax+1):
            num = N + 2*A*S*S
            if num % d == 0:
                Q = num // d
                if Q % 2 == S % 2:
                    survivors.append((S, Q))
                    if S > 0:
                        survivors.append((-S, Q))
    else:
        j = 0
        while c + j*Dp <= Smax*Smax:
            v = c + j*Dp
            s = isqrt(v)
            if s*s == v and s <= Smax:
                for S in ({s} if s == 0 else {s, -s}):
                    num = N + 2*A*S*S
                    if num % d == 0:
                        Q = num // d
                        sp = S % 2
                        if Q % 2 == sp:
                            survivors.append((S, Q))
            j += 1
    if survivors:
        return ("SURVIVE", survivors)
    return ("KILL", "cong")

def main():
    klo = int(sys.argv[1]); khi = int(sys.argv[2])
    statefile = sys.argv[3]; logfile = sys.argv[4]
    done_upto = 0
    try:
        with open(statefile) as f:
            done_upto = int(f.read().strip())
    except Exception:
        pass
    kills = 0; surv = []
    with open(logfile, "a") as log:
        for k in range(max(klo, done_upto+1), khi+1):
            if k % 4 == 1:
                continue
            verdict, info = scan(k)
            if verdict == "SURVIVE":
                surv.append(k)
                n = (comb(k,3)+k-2)//2
                log.write(f"SURVIVE k={k} n={n} cands={info}\n"); log.flush()
            else:
                kills += 1
            if k % 100000 == 0 or k == khi:
                with open(statefile, "w") as f:
                    f.write(str(k))
                log.write(f"progress k={k} kills={kills} survivors={surv}\n"); log.flush()
        log.write(f"FINAL range=({klo},{khi}] kills={kills} survivors={surv}\n"); log.flush()

if __name__ == "__main__":
    main()
