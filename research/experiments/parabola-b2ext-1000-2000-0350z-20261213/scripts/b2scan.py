"""Budget-2 moment scan (K2234): k = 1 mod 4, n = n0(k)-1.
Paper lemma (proved separately): for any saturated k-set on a budget-2 board and
any valid blocking assignment, with S = sum(T), the two unused triple sums u1,u2 satisfy
  e1 := u1+u2 = S*k*(k-3)/2          (fixed)
  w  := u1-u2,  w^2 = Xi(S) + j*D    where Xi(S) = 2(k-2)S^2 - 2*W3 - e1^2,
  W3 = n(n+1)(2n+1)/3, D = k^2-5k+8, and j = Q = sum(t^2) EXACTLY.
Necessary conditions tested per S in [0,Smax] (S <-> -S mirror symmetry):
  |S| <= Smax = floor(4(3n-3)/(k(k-3)))
  |w| <= 6n-6-|e1|,  w = S (mod 2)   [k=1 mod 4 => k(k-3)/2 odd => e1 = S mod 2]
  j in [Qmin(S), Qmax(S)] (exact),  j = S (mod 2)
Folded congruence: w^2 = Xi + S*D (mod 2D)  (j integer + j = S mod 2).
A board is KILLED if no S passes all conditions (unconditional, paper lemma).
Usage: b2scan.py KLO KHI LOGFILE
"""
import sys
from math import comb, gcd, isqrt
from cong_solver import factorize, solve_x2, crt2

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2

def qmin_exact(k, n, S):
    a = (S - k*(k-1)//2)//k
    best = None
    for aa in (a-1, a, a+1):
        base = aa*k + k*(k-1)//2
        r = S - base
        if 0 <= r < k:
            xs = list(range(aa, aa+k))
            for i in range(k-r, k):
                xs[i] += 1
            if len(set(xs)) == k and all(-n <= x <= n for x in xs) and sum(xs) == S:
                q = sum(x*x for x in xs)
                if best is None or q < best: best = q
    assert best is not None
    return best

def qmax_exact(k, n, S):
    # extremes + at most one free point; O(k)
    TS = [0]*(k+1); BS = [0]*(k+1); TSq = [0]*(k+1); BSq = [0]*(k+1)
    for j in range(1, k+1):
        TS[j] = TS[j-1] + (n - (j-1)); TSq[j] = TSq[j-1] + (n-(j-1))**2
        BS[j] = BS[j-1] + (-n + (j-1)); BSq[j] = BSq[j-1] + (-n+(j-1))**2
    best = None
    for j in range(0, k):   # j top points, k-1-j bottom points, 1 free
        rem = k - 1 - j
        base = TS[j] + BS[rem]
        x = S - base
        used_hi = n - j + 1 if j > 0 else n+1      # top points are n-j+1..n
        used_lo = -n + rem - 1 if rem > 0 else -n-1  # bottom points are -n..-n+rem-1
        if -n <= x <= n and not (j > 0 and x >= used_hi) and not (rem > 0 and x <= used_lo):
            q = TSq[j] + BSq[rem] + x*x
            if best is None or q > best: best = q
    # all-extremes configurations: j top + (k-j) bottom, exact sum
    for j in range(0, k+1):
        if TS[j] + BS[k-j] == S:
            q = TSq[j] + BSq[k-j]
            if best is None or q > best: best = q
    assert best is not None
    return best

def scan_board(k, detail=False):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    fac = factorize(M2)
    # order: odd primes first (cheap kills), 2 last
    ordered = sorted([ (p,v) for p,v in fac.items() if p != 2 ]) + ([(2, fac[2])] if 2 in fac else [])
    fac_ordered = dict(ordered)
    B = (k*kk//2)**2//kk*0 + ((k*(k-3)//2)**2 - 2*(k-2))  # B = A-(k-2)
    witnesses = []
    stats = {"S_total": Smax+1, "S_range_fail": 0, "S_cong_fail": 0, "S_window_fail": 0}
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0:
            stats["S_range_fail"] += 1
            continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin_exact(k, n, S)
        # cheap upper bound for prefilter: Q <= k*n^2
        L = Xi + Qmin*d
        if L < 0: L = 0
        Hcheap = min(Xi + k*n*n*d, wmax*wmax)
        if L > Hcheap:
            stats["S_range_fail"] += 1
            continue
        c = Xi + S*d   # need w^2 = c mod 2d
        classes = solve_x2(c, M2, fac=fac_ordered)
        if not classes:
            stats["S_cong_fail"] += 1
            continue
        # fold w = S (mod 2)
        folded = []
        spar = S % 2
        for (r, M) in classes:
            if M % 2 == 0:
                if r % 2 == spar:
                    folded.append((r, M))
            else:
                res = crt2(r, M, spar, 2)
                if res: folded.append(res)
        if not folded:
            stats["S_cong_fail"] += 1
            continue
        # exact window
        Qmax = qmax_exact(k, n, S)
        H = min(Xi + Qmax*d, wmax*wmax)
        if L > H:
            stats["S_window_fail"] += 1
            continue
        W1 = isqrt(L)
        if W1*W1 < L: W1 += 1
        W2 = isqrt(H)
        if W2 < W1:
            stats["S_window_fail"] += 1
            continue
        # intervals for w: [W1, W2] and [-W2, -W1] (or [-W2, W2] if W1 == 0)
        intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
        hit = None
        for (r, M) in folded:
            for (A, Bnd) in intervals:
                mlo = -((r - A)//M) if (r - A) % M == 0 else -((r - A)//M)
                # ceil((A-r)/M):
                mlo = (A - r + M - 1)//M if M > 0 else 0
                mhi = (Bnd - r)//M
                if mlo <= mhi:
                    w = r + mlo*M
                    j = (w*w - Xi)//d
                    hit = (S, w, j, (e1+w)//2, (e1-w)//2)
                    break
            if hit: break
        if hit:
            witnesses.append(hit)
            if not detail:
                return ("SURVIVE", witnesses, stats)
        else:
            stats["S_window_fail"] += 1
    if witnesses:
        return ("SURVIVE", witnesses, stats)
    return ("KILL", None, stats)

def main():
    klo = int(sys.argv[1]); khi = int(sys.argv[2])
    logf = open(sys.argv[3], "a")
    kills = 0; surv = []
    for k in range(klo, khi+1):
        if k % 4 != 1: continue
        if k < 5: continue
        v, w, st = scan_board(k)
        if v == "SURVIVE":
            surv.append(k)
            logf.write(f"SURVIVE k={k} n={n0(k)-1} witnesses={w[:3]}\n"); logf.flush()
        else:
            kills += 1
        if k % 500 == 1 or k >= khi-4:
            logf.write(f"progress k={k} kills={kills} survivors={surv}\n"); logf.flush()
    logf.write(f"FINAL range=({klo},{khi}] kills={kills} survivors={surv}\n"); logf.flush()
    logf.close()

if __name__ == "__main__":
    main()
