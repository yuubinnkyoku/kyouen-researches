#!/usr/bin/env python3
"""Independent third-party checker for the K2234 budget-2 moment scan.

Method (deliberately different from both published code paths):
  - b2scan.py  : factorization-based congruence solver (Tonelli-Shanks/Hensel/CRT)
  - b2brute.py : direct (S,w) enumeration
  - THIS FILE  : brute-force root scan of w^2 = c (mod 2D) over the complete
                 residue system [0, 2D)  (no factorization, no solver library)

Rule under test (published claim, K2234 / README section 2):
  board: k = 1 (mod 4), n = n0(k)-1, n0(k) = (C(k,3)+k-1)//2
  D = k^2-5k+8, W3 = n(n+1)(2n+1)//3, e1 = S*k*(k-3)/2
  For S in [0, Smax], Smax = 4(3n-3)//(k(k-3))   (S <-> -S mirror symmetry):
    wmax = 6n-6-|e1| >= 0
    Xi(S) = 2(k-2)S^2 - 2*W3 - e1^2
    Qmin/Qmax = exact min/max of sum of squares of k distinct ints in [-n,n]
                with sum S
    L = max(0, Xi + Qmin*D);  H = min(Xi + Qmax*D, wmax^2)
    w must satisfy:  w^2 = Xi + j*D (mod 2D) with j = Q exactly,
                     j in [Qmin, Qmax], j = S (mod 2),
                     w = S (mod 2), |w| <= wmax
    (fold: j = S mod 2 is encoded by the modulus 2D, since
     jD = (j mod 2)*D (mod 2D))
  SURVIVE if any (S, w) passes; else KILL (unconditional, paper lemma).
"""
from math import comb, isqrt
import itertools, random, sys

def D_of(k): return k*k - 5*k + 8
def n0(k): return (comb(k, 3) + k - 1)//2

# ---------- Qmin / Qmax (independent implementations) ----------
def qmin(k, n, S):
    # k distinct ints, sum S, minimize sum of squares: near-consecutive block,
    # raise the top r elements by 1 (keeps distinctness, minimal cost).
    best = None
    a0 = (S - k*(k-1)//2)//k
    for aa in (a0-1, a0, a0+1):
        base = aa*k + k*(k-1)//2
        r = S - base
        if 0 <= r < k:
            xs = list(range(aa, aa+k))
            for i in range(k-r, k):
                xs[i] += 1
            if len(set(xs)) == k and all(-n <= x <= n for x in xs) and sum(xs) == S:
                q = sum(x*x for x in xs)
                if best is None or q < best: best = q
    if best is None:
        raise RuntimeError(f"qmin none k={k} n={n} S={S}")
    return best

def qmax(k, n, S):
    # maximize: pack at the extremes, at most one interior point.
    # j values from the top (n, n-1, ...), m = k-1-j from the bottom, 1 free x;
    # plus exact all-extremes fits.
    TS = [0]*(k+1); TSq = [0]*(k+1)
    BS = [0]*(k+1); BSq = [0]*(k+1)
    for j in range(1, k+1):
        TS[j] = TS[j-1] + (n - (j-1));  TSq[j] = TSq[j-1] + (n-(j-1))**2
        BS[j] = BS[j-1] + (-n + (j-1)); BSq[j] = BSq[j-1] + (-n+(j-1))**2
    best = None
    for j in range(0, k):          # j top, k-1-j bottom, 1 free
        m = k - 1 - j
        x = S - TS[j] - BS[m]
        # top values occupy [n-j+1, n]; bottom occupy [-n, -n+m-1]
        ok = (-n <= x <= n)
        if ok and j > 0 and x >= n - j + 1: ok = False
        if ok and m > 0 and x <= -n + m - 1: ok = False
        if ok:
            q = TSq[j] + BSq[m] + x*x
            if best is None or q > best: best = q
    for j in range(0, k+1):        # all extremes, exact sum
        if TS[j] + BS[k-j] == S:
            q = TSq[j] + BSq[k-j]
            if best is None or q > best: best = q
    if best is None:
        raise RuntimeError(f"qmax none k={k} n={n} S={S}")
    return best

def brute_q(k, n, S):
    qmin_ = None; qmax_ = None
    for xs in itertools.combinations(range(-n, n+1), k):
        if sum(xs) == S:
            q = sum(x*x for x in xs)
            if qmin_ is None or q < qmin_: qmin_ = q
            if qmax_ is None or q > qmax_: qmax_ = q
    return qmin_, qmax_

def validate_q(ntrials=300):
    random.seed(20261213)
    bad = 0
    for _ in range(ntrials):
        k = random.randint(3, 6)
        n = random.randint(k, 12)
        xs = random.sample(range(-n, n+1), k)
        S = sum(xs)
        b1_, b2_ = brute_q(k, n, S)
        m1, m2 = qmin(k, n, S), qmax(k, n, S)
        if (b1_, b2_) != (m1, m2):
            bad += 1
            print("QMISMATCH", k, n, S, (m1, m2), (b1_, b2_))
    return ntrials, bad

# ---------- board scan: brute root scan mod 2D ----------
def scan_board(k, want_all_witnesses=False):
    n = n0(k) - 1
    d = D_of(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    witnesses = []
    stats = {"S": Smax+1, "range_fail": 0, "cong_fail": 0, "window_fail": 0}
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0:
            stats["range_fail"] += 1; continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin(k, n, S)
        L = Xi + Qmin*d
        if L < 0: L = 0
        Hcheap = min(Xi + k*n*n*d, wmax*wmax)
        if L > Hcheap:
            stats["range_fail"] += 1; continue
        c = (Xi + S*d) % M2
        # complete brute scan of the residue system mod 2D
        roots = [w0 for w0 in range(M2) if (w0*w0 - c) % M2 == 0]
        roots = [w0 for w0 in roots if w0 % 2 == S % 2]  # w = S (mod 2)
        if not roots:
            stats["cong_fail"] += 1; continue
        Qmax = qmax(k, n, S)
        H = min(Xi + Qmax*d, wmax*wmax)
        if L > H:
            stats["window_fail"] += 1; continue
        W1 = isqrt(L)
        if W1*W1 < L: W1 += 1
        W2 = isqrt(H)
        if W2 < W1:
            stats["window_fail"] += 1; continue
        intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
        hit = None
        for w0 in roots:
            for (A, B) in intervals:
                # smallest w = w0 + t*M2 in [A, B]
                t = (A - w0 + M2 - 1)//M2
                w = w0 + t*M2
                if A <= w <= B:
                    j = (w*w - Xi)//d
                    hit = (S, w, j, (e1+w)//2, (e1-w)//2)
                    break
                # also negative direction (w0 itself may be > B for neg interval)
                # negative interval handled by same formula since A<0: t can be negative
            if hit: break
        if hit:
            witnesses.append(hit)
            if not want_all_witnesses:
                return ("SURVIVE", witnesses, stats)
        else:
            stats["window_fail"] += 1
    if witnesses:
        return ("SURVIVE", witnesses, stats)
    return ("KILL", None, stats)

def pass_check(k, S, w, j):
    """Verify a specific published witness (S, w, j) satisfies every condition."""
    n = n0(k) - 1
    d = D_of(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    e1 = S*kk//2
    errs = []
    if abs(S) > 4*(3*n-3)//kk: errs.append("S out of range")
    wmax = 6*n - 6 - abs(e1)
    if abs(w) > wmax: errs.append(f"|w|>{wmax}")
    if w % 2 != S % 2: errs.append("w parity")
    Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
    if (w*w - Xi) % d != 0: errs.append("D does not divide w^2-Xi")
    if (w*w - Xi)//d != j: errs.append("j mismatch")
    if j % 2 != S % 2: errs.append("j parity")
    if not (qmin(k, n, S) <= j <= qmax(k, n, S)): errs.append("j out of [Qmin,Qmax]")
    # u integrality and bounds
    if (e1 + w) % 2 or (e1 - w) % 2: errs.append("u non-integer")
    u1, u2 = (e1+w)//2, (e1-w)//2
    if abs(u1) > 3*n-3 or abs(u2) > 3*n-3: errs.append("|u|>3n-3")
    return (len(errs) == 0, errs)

def main():
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    nt, bad = validate_q()
    print(f"qmin/qmax vs brute: {nt} trials, mismatches={bad}")
    kills, surv = [], []
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, w, st = scan_board(k)
        if v == "SURVIVE":
            surv.append(k)
            print(f"k={k} SURVIVE first_witness(S,w,j,u1,u2)={w[0][:3]} nWit={len(w)}")
        else:
            kills.append(k)
            print(f"k={k} KILL")
    print("KILLS", kills)
    print("SURVIVES", surv)
    print(f"counts: kill={len(kills)} survive={len(surv)} total={len(kills)+len(surv)}")

if __name__ == "__main__":
    main()
