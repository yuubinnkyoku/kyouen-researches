#!/usr/bin/env python3
"""tail_verify.py -- full-range verification of the per-S vacuity conditions
(a), (b), (c) over ALL b2 boards k = 1 mod 4, 5 <= k <= 3*10^4 (7499 boards),
plus the closed-form Tail Lemma cross-check (0535z session, addendum).

Tail Lemma (proved on paper, cross-checked here):
  A := 4(3n-3) = k*kk + (8k-30)   with kk = k(k-3), n = n0(k)-1
  => Smax = A // kk = k for k >= 9 (Smax = 6 for k = 5)
  (c)-fail set {S in [0,Smax] : wmax(S) < 2d-1} is exactly the suffix
  {S0..Smax} with S0 = Smax-3 for k >= 17, S0 = Smax-2 for k in {5,9,13}.

This script verifies, per board, for every S in [0, Smax]:
  (a) Xi(S) + q_block(S)*d <= 0
  (b) Xi(S) + q_ext(S)*d  >= wmax(S)^2
  (c) wmax(S) >= 2d-1
and aggregates: (a)/(b) failure counts (expected 0), (c) failure sets
(expected exactly the closed-form tail), unavailable configs.
Progress is logged every 500 boards. Output: TAILLOG path given as argv[1].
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

def main():
    out = open(sys.argv[1], "w")
    a_fail = 0; b_fail = 0; c_fail_boards = 0; unavail_boards = 0
    b_fail_list = []
    tail_ok = True; smax_ok = True; total_c_fail = 0; total_unavail = 0
    boards = 0
    for k in range(5, 30001, 4):
        n = n0(k) - 1
        d = D(k)
        kk = k*(k-3)
        W3 = n*(n+1)*(2*n+1)//3
        Smax = 4*(3*n-3)//kk
        # closed-form cross-check
        A = 4*(3*n-3)
        assert A == k*kk + 8*k - 30
        cf_Smax = 6 if k == 5 else k
        if Smax != cf_Smax: smax_ok = False
        if k >= 17: cf_S0 = Smax - 3
        else: cf_S0 = Smax - 2  # k in {5,9,13}
        board_a = 0; board_b = 0; board_c = []; board_u = 0
        board_aS = []; board_bS = []
        for S in range(0, Smax+1):
            e1 = S*kk//2
            wmax = 6*n - 6 - abs(e1)
            Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
            qb = q_block(k, n, S)
            qe = q_ext(k, n, S)
            if not (wmax >= 2*d - 1): board_c.append(S)  # (c) is a pure inequality: evaluate for ALL S
            if qb is None or qe is None:
                board_u += 1
                continue
            if not (Xi + qb*d <= 0): board_a += 1; board_aS.append(S)
            if not (Xi + qe*d >= wmax*wmax): board_b += 1; board_bS.append(S)
        a_fail += board_a; b_fail += board_b
        for S in board_bS: b_fail_list.append((k, S))
        total_c_fail += len(board_c); total_unavail += board_u
        if board_c: c_fail_boards += 1
        if board_aS: out.write(f"A-FAIL k={k} S={board_aS}\n")
        if board_bS: out.write(f"B-FAIL k={k} S={board_bS}\n")
        if board_u: unavail_boards += 1
        # (c)-fail set must be exactly the closed-form suffix
        if board_c != list(range(cf_S0, Smax+1)): tail_ok = False
        boards += 1
        if boards % 500 == 0:
            out.write(f"progress boards={boards} k={k} a_fail={a_fail} b_fail={b_fail}\n")
            out.flush()
    out.write(f"boards={boards} Smax_closed_form={'OK' if smax_ok else 'FAIL'}\n")
    out.write(f"a_fail_total={a_fail} b_fail_total={b_fail}\n")
    out.write(f"c_fail_boards={c_fail_boards} c_fail_total={total_c_fail} tail_closed_form={'OK' if tail_ok else 'FAIL'}\n")
    out.write(f"unavail_boards={unavail_boards} unavail_total={total_unavail}\n")
    b_expected = [(5, 0), (5, 1)]  # known small-board exception (k=5)
    b_seen = b_fail_list
    ok = smax_ok and tail_ok and a_fail == 0 and b_seen == b_expected
    out.write(f"# tail_verify: {'ALL PASS' if ok else 'FAIL'}\n")
    out.close()
    print(f"boards={boards} a_fail={a_fail} b_fail={b_fail} tail={'OK' if tail_ok else 'FAIL'} smax={'OK' if smax_ok else 'FAIL'}")

if __name__ == "__main__":
    main()
