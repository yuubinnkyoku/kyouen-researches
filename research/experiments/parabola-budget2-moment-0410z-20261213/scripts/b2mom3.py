"""Budget-2 scan + third-moment mod-6 filter (0410z).
Adds to the K2234 b2 necessary conditions the NEW mom3 condition:
  c1*S + u1^3 + u2^3 - 3*(k-2)*S*Q = 0 (mod 6),  c1 = 1-(k-2)(k-7)/2
(u1,u2) = ((e1+w)/2, (e1-w)/2), Q = (w^2-Xi)/d.
Positive control: k=5 (board 6, real saturated sets) must SURVIVE.
Periodicity: mom3 depends on w only mod L = lcm(24, 6d); with w = r + m*M2
the condition is periodic in m with period P = L/gcd(L,M2) <= 12, so each
class-interval needs only P checks.
Usage: b2mom3.py KLO KHI [LOGFILE]
"""
import sys
from math import comb, gcd, isqrt
from cong_solver import factorize, solve_x2, crt2
from b2scan import qmin_exact, qmax_exact, D, n0

def c1(k): return 1 - (k-2)*(k-7)//2

def mom3_b2(k, S, w, Q):
    e1 = S*k*(k-3)//2
    u1 = (e1+w)//2; u2 = (e1-w)//2
    return (c1(k)*S + u1**3 + u2**3 - 3*(k-2)*S*Q) % 6 == 0

def scan_board_mom3(k, detail=False):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    fac = factorize(M2)
    ordered = sorted([ (p,v) for p,v in fac.items() if p != 2 ]) + ([(2, fac[2])] if 2 in fac else [])
    fac_ordered = dict(ordered)
    L = 24
    g6 = 6*d
    while L % g6: L += 24
    P = L // gcd(L, M2)     # mom3 period in m
    witnesses2 = []   # 2nd-moment witnesses (baseline)
    witnesses3 = []   # witnesses passing mom3
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0: continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin_exact(k, n, S)
        Lw = Xi + Qmin*d
        if Lw < 0: Lw = 0
        Hcheap = min(Xi + k*n*n*d, wmax*wmax)
        if Lw > Hcheap: continue
        c = Xi + S*d
        classes = solve_x2(c, M2, fac=fac_ordered)
        if not classes: continue
        folded = []
        spar = S % 2
        for (r, M) in classes:
            if M % 2 == 0:
                if r % 2 == spar: folded.append((r, M))
            else:
                res = crt2(r, M, spar, 2)
                if res: folded.append(res)
        if not folded: continue
        Qmax = qmax_exact(k, n, S)
        H = min(Xi + Qmax*d, wmax*wmax)
        if Lw > H: continue
        W1 = isqrt(Lw)
        if W1*W1 < Lw: W1 += 1
        W2 = isqrt(H)
        if W2 < W1: continue
        intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
        for (r, M) in folded:
            for (A, Bnd) in intervals:
                mlo = (A - r + M - 1)//M
                mhi = (Bnd - r)//M
                if mlo > mhi: continue
                # baseline witness: first w
                w0 = r + mlo*M
                j0 = (w0*w0 - Xi)//d
                witnesses2.append((S, w0, j0))
                # mom3 scan over one period
                for m in range(mlo, min(mhi, mlo+P-1)+1):
                    w = r + m*M
                    j = (w*w - Xi)//d
                    if mom3_b2(k, S, w, j):
                        witnesses3.append((S, w, j))
    verdict = "SURVIVE" if witnesses3 else "KILL"
    return (verdict, witnesses3, len(witnesses2))

if __name__ == "__main__":
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    log = sys.argv[3] if len(sys.argv) > 3 else None
    out = open(log, "a") if log else sys.stdout
    kills = []; surv = []; newkills = []
    BASELINE_KILLS = {9,13,29,45,53,77,97,109,141,157,173,185,205,229,237,269,273,285,
             301,317,333,361,365,397,405,413,429,449,461,477,493,525,537,541,
             557,581,589,621,625,653,669,685,713,717,749,757,781,797,801,813,
             845,877,889,909,925,933,941,973,977,989}
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, w3, n2 = scan_board_mom3(k)
        base = "KILL" if k in BASELINE_KILLS else "SURVIVE"
        tag = ""
        if v == "KILL" and base == "SURVIVE":
            tag = " *** NEW KILL by mom3 ***"; newkills.append(k)
        line = f"k={k} n={n0(k)-1} {v} (baseline {base}, w2={n2}, w3={len(w3)}){tag}"
        print(line, flush=True); out.write(line+"\n"); out.flush()
        (surv if v == "SURVIVE" else kills).append(k)
    line = f"FINAL range=({klo},{khi}] mom3kills={len(kills)} killed={kills} survivors={len(surv)} NEWKILLS={newkills}"
    print(line); out.write(line+"\n")
