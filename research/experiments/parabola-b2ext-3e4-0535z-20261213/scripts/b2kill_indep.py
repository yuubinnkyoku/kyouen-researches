"""Independent root-free kill verifier for budget-2 boards (K2234 extension).

Completely different code path from b2scan.py / b2scan_fast.py:
NO Tonelli-Shanks, NO Hensel root lifting, NO CRT class machinery, NO root
enumeration. For each S it only decides SOLVABILITY of

    w^2 = Xi(S) + S*D   (mod 2D),   w = S (mod 2)

using the classical per-prime-power criteria (necessary AND sufficient):

  odd p^v || 2D, c = p^t*u (t capped at v, p does not divide u):
      solvable  <=>  t >= v  or  (t even and Legendre(u, p) = 1)
  2^a || 2D, c = 2^t*u (u odd):
      solvable  <=>  t >= a  or  (t even and (s=a-t <= 1 or
                   (s == 2 and u = 1 mod 4) or (s >= 3 and u = 1 mod 8)))
  parity fold (all solutions of w^2 = c mod 2^a share one parity):
      t >= a          -> w even  -> need S even
      t = 0 (< a)     -> w odd   -> need S odd
      t >= 2 even     -> w even  -> need S even
      (t odd < a      -> no solutions at all)

A board is INDEP-KILLED iff for every S in [0, Smax] at least one of these
necessary conditions fails (then no witness (S, w) can exist, so the board is
killed by the K2234 paper lemma unconditionally). If some S passes all
solvability criteria the board is INDEP-OPEN (survival still has to be shown
by an explicit witness; kills can also rest on the window/range logic which
this checker does not implement).

The criteria are iff for solvability, so INDEP-KILLED <=> "no S passes the
congruence+fold stage of b2scan/b2scan_fast". Cross-checked against the main
scans on k = 5..1000 (published range) and (1000, 10^4].

Usage: b2kill_indep.py KLO KHI LOGFILE
"""
import sys
from math import comb

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2

def factorize(n):
    f = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p,0)+1; n //= p
        p += 1 if p == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def solvable_2part(c, a):
    """(solvable mod 2^a, parity_of_w or None). c >= 0 reduced mod 2^a."""
    m = 1 << a
    c %= m
    t = 0
    cc = c
    while cc % 2 == 0 and t < a:
        cc //= 2; t += 1
    if t >= a:
        return (True, 0)          # w = 0 mod 2^{ceil(a/2)} -> even
    if t % 2 == 1:
        return (False, None)
    u = cc
    s = a - t
    if s == 1:
        ok = True                 # y^2 = u mod 2, u odd -> y = 1
    elif s == 2:
        ok = (u % 4 == 1)
    else:
        ok = (u % 8 == 1)
    if not ok:
        return (False, None)
    # parity: t = 0 -> w odd; t >= 2 -> w even
    return (True, 1 if t == 0 else 0)

def solvable_oddpart(c, p, v):
    """Solvability of w^2 = c mod p^v (odd p), by valuation+Legendre only."""
    pv = p**v
    c %= pv
    t = 0
    cc = c
    while cc % p == 0 and t < v:
        cc //= p; t += 1
    if t >= v:
        return True
    if t % 2 == 1:
        return False
    u = cc % p
    if u == 0:
        return True   # cannot happen (u coprime to p), defensive
    return pow(u, (p-1)//2, p) == 1

def indep_scan_board(k):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    fac = factorize(M2)
    a2 = fac.get(2, 0)
    odd_pp = [(p, v) for p, v in fac.items() if p != 2]
    passing_S = []
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0:
            continue   # range fail (cannot happen: |e1| <= 6n-6 for S <= Smax)
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        c = (Xi + S*d) % M2
        ok2, par = solvable_2part(c, a2)
        if not ok2:
            continue
        if par != S % 2:
            continue   # parity fold fail
        okall = True
        for (p, v) in odd_pp:
            if not solvable_oddpart(c, p, v):
                okall = False
                break
        if not okall:
            continue
        passing_S.append(S)
        break   # one passing S is enough: board cannot be killed by this checker
    if passing_S:
        return ("INDEP-OPEN", passing_S[0])
    return ("INDEP-KILL", None)

def main():
    klo = int(sys.argv[1]); khi = int(sys.argv[2])
    logf = open(sys.argv[3], "a")
    kills = 0; opens = []
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, s = indep_scan_board(k)
        if v == "INDEP-KILL":
            kills += 1
        else:
            opens.append(k)
        if k % 500 == 1 or k >= khi-4:
            logf.write(f"progress k={k} indep_kills={kills} open_count={len(opens)}\n"); logf.flush()
    logf.write(f"FINAL range=({klo},{khi}] indep_kills={kills} indep_open_count={len(opens)}\n"); logf.flush()
    with open(logf.name + ".open", "a") as sf:
        sf.write(f"range=({klo},{khi}] indep_open={opens}\n")
    logf.close()

if __name__ == "__main__":
    main()
