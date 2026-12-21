#!/usr/bin/env python3
"""perS_vacuity.py -- per-S vacuity analysis for the b2 window-needlessness
conjecture (0535z session log).

For a b2 board (k = 1 mod 4, n = n0(k)-1) and S in [0, Smax], define:
  (a)  Xi(S) + q_block(S)*d <= 0        ==> L = 0 (window lower edge at w=0)
  (b)  Xi(S) + q_ext(S)*d >= wmax(S)^2  ==> H = wmax^2 (upper edge = range)
  (c)  wmax(S) >= 2d - 1                ==> every folded class (r, M), M | 2d,
                                           has a representative in [0, wmax]
Claim (provable, session log): (a) and (b) and (c) together imply that any
SOLVABLE folded congruence at that S yields a valid witness, i.e. the
window/range stages are vacuous for such S ("auto-S").

This script counts, per board, the number of auto-S, the S values where
(a)/(b)/(c) fail or the explicit configs are unavailable, and checks:
  - every board in the sample has at least one auto-S,
  - the set of non-auto S (per board) is small and located near Smax.

Sample: all k = 1 mod 4 in [5, 2001] plus every 20th board in (2001, 3*10^4].
Usage: perS_vacuity.py OUTLOG
"""
import sys
from math import comb

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2

def q_block(k, n, S):
    a = (S - k*(k-1)//2)//k
    base = a*k + k*(k-1)//2
    r = S - base
    if not (0 <= r < k): return None
    lo, hi = a, a + k - 1
    if lo < -n or hi + 1 > n: return None
    s1 = k*a*a + a*(k-1)*k + (k-1)*k*(2*k-1)//6
    topsum = r*a + (2*k - r - 1)*r//2
    return s1 + 2*topsum + r

def q_ext(k, n, S):
    if k % 2 == 0: return None
    j0 = (k-1)//2
    if S >= n - j0 + 1 or S <= -n + j0 - 1: return None
    if abs(S) > n: return None
    TSq = j0*n*n - n*j0*(j0-1) + (j0-1)*j0*(2*j0-1)//6
    return 2*TSq + S*S

def analyze(k):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    auto = 0; nonauto = []; unavail = 0
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        qb = q_block(k, n, S)
        qe = q_ext(k, n, S)
        if qb is None or qe is None:
            unavail += 1
            continue
        a_ok = Xi + qb*d <= 0
        b_ok = Xi + qe*d >= wmax*wmax
        c_ok = wmax >= 2*d - 1
        if a_ok and b_ok and c_ok:
            auto += 1
        else:
            nonauto.append(S)
    return Smax, auto, unavail, nonauto

def main():
    out = open(sys.argv[1], "w")
    ks = [k for k in range(5, 2002) if k % 4 == 1]
    ks += [k for k in range(2021, 30001, 20) if k % 4 == 1]
    ks = sorted(set(ks))
    boards0 = 0; total_nonauto = 0; max_nonauto_S = 0
    worst = []
    for k in ks:
        Smax, auto, unavail, nonauto = analyze(k)
        total_nonauto += len(nonauto)
        if nonauto:
            max_nonauto_S = max(max_nonauto_S, max(nonauto))
            worst.append((k, len(nonauto), nonauto[:5], nonauto[-3:]))
        if auto == 0:
            boards0 += 1
            out.write(f"NO-AUTO k={k} Smax={Smax} unavail={unavail} nonauto={nonauto[:10]}\n")
    out.write(f"boards={len(ks)} boards_with_zero_auto={boards0}\n")
    out.write(f"total_nonauto_S={total_nonauto} max_nonauto_S={max_nonauto_S}\n")
    for (k, cnt, head, tail) in worst[:15]:
        out.write(f"nonauto k={k} count={cnt} head={head} tail={tail}\n")
    out.write("# perS_vacuity: done\n")
    out.close()
    print(f"boards={len(ks)} zero_auto={boards0} total_nonauto={total_nonauto} maxS={max_nonauto_S}")

if __name__ == "__main__":
    main()
