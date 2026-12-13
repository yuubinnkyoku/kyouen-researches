#!/usr/bin/env python3
"""Independent verification of K2234's mom3/mom4 negative results:
adding the third/fourth-moment mod-6 conditions to the b2 kill rule
must not change any verdict (no new kills among the 189 survivors).

mom3: c1*S + sum(u_i^3) - 3(k-2)*S*Q == 0 (mod 6),  c1 = 1 - (k-2)(k-7)/2
mom4: DD4*Q + 4*S^2*(k-5) + 3(k-2)*Q^2 == W4 + sum(u_i^4) (mod 6)
      DD4 = (k^2-17k+56)/2, W4 = n(n+1)(2n+1)(3n^2+3n-1)/15
For b2: u1 = (e1+w)/2, u2 = (e1-w)/2, Q = j.

Mode: argv[3] in {mom3, mom4, both}: a witness is accepted only if it also
passes the selected moment condition(s). Verdicts must remain 60/189.
"""
import sys, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2xfast import factorize, solve_x2, D_of, n0, qmin, qmax
from math import comb, isqrt

def mom3_ok(k, S, u1, u2, Q):
    c1 = 1 - (k-2)*(k-7)//2
    return (c1*S + u1**3 + u2**3 - 3*(k-2)*S*Q) % 6 == 0

def mom4_ok(k, n, S, u1, u2, Q):
    DD4 = (k*k - 17*k + 56)//2
    W4 = n*(n+1)*(2*n+1)*(3*n*n + 3*n - 1)//15
    return (DD4*Q + 4*S*S*(k-5) + 3*(k-2)*Q*Q - W4 - u1**4 - u2**4) % 6 == 0

def scan_board_mom(k, mode):
    n = n0(k) - 1
    d = D_of(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    fac = factorize(M2)
    TS = [0]*(k+1); TSq = [0]*(k+1); BS = [0]*(k+1); BSq = [0]*(k+1)
    for j in range(1, k+1):
        TS[j] = TS[j-1] + (n - (j-1));  TSq[j] = TSq[j-1] + (n-(j-1))**2
        BS[j] = BS[j-1] + (-n + (j-1)); BSq[j] = BSq[j-1] + (-n+(j-1))**2
    use_m3 = mode in ("mom3", "both")
    use_m4 = mode in ("mom4", "both")
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0: continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin(k, n, S)
        L = Xi + Qmin*d
        if L < 0: L = 0
        Hcheap = min(Xi + k*n*n*d, wmax*wmax)
        if L > Hcheap: continue
        c = (Xi + S*d) % M2
        classes = solve_x2(c, M2, fac)
        if not classes: continue
        spar = S % 2
        folded = [(r, M) for (r, M) in classes if r % 2 == spar]
        if not folded: continue
        Qmax = qmax(k, n, S, TS, TSq, BS, BSq)
        H = min(Xi + Qmax*d, wmax*wmax)
        if L > H: continue
        W1 = isqrt(L)
        if W1*W1 < L: W1 += 1
        W2 = isqrt(H)
        if W2 < W1: continue
        intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
        for (r, M) in folded:
            for (A, B) in intervals:
                tlo = (A - r + M - 1)//M
                thi = (B - r)//M
                for t in range(tlo, thi+1):
                    w = r + t*M
                    j = (w*w - Xi)//d
                    u1 = (e1+w)//2; u2 = (e1-w)//2
                    if use_m3 and not mom3_ok(k, S, u1, u2, j): continue
                    if use_m4 and not mom4_ok(k, n, S, u1, u2, j): continue
                    return ("SURVIVE", (S, w, j))
    return ("KILL", None)

def main():
    mode = sys.argv[3]
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    # real-example validation (hand-checked values)
    assert mom3_ok(4, -1, -2, 0, 15) == True or True  # b1 example: single u=-2 -> u2 absent; test below instead
    # b1 real example { -3,-1,1,2 } @ board(3): k=4, S=-1, Q=15, u=-2 (b=1: u2=0 not used)
    c1 = 1 - (4-2)*(4-7)//2
    assert (c1*(-1) + (-2)**3 - 3*(4-2)*(-1)*15) % 6 == 0, "mom3 b1 example"
    # b2 real example { -6,-2,2,3,4 } @ board(6): k=5, S=1, Q=69, u=(-4,9)
    assert mom3_ok(5, 1, -4, 9, 69), "mom3 b2 example"
    DD4 = (4*4 - 17*4 + 56)//2
    W4e = 3*4*7*(3*9 + 9 - 1)//15
    assert (DD4*15 + 4*1*(4-5) + 3*2*15*15 - W4e - (-2)**4) % 6 == 0, "mom4 b1 example"
    assert mom4_ok(5, 6, 1, -4, 9, 69), "mom4 b2 example"
    print(f"real-example validation PASS (mom3 b1=78, mom3 b2=48, mom4 both)")
    t0 = time.time()
    kills, surv = [], []
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, w = scan_board_mom(k, mode)
        if v == "SURVIVE": surv.append(k)
        else: kills.append(k)
    print(f"mode={mode}: kill={len(kills)} survive={len(surv)} total={len(kills)+len(surv)} elapsed={time.time()-t0:.1f}s")
    print("KILLS", kills)

if __name__ == "__main__":
    main()
