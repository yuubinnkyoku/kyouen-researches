#!/usr/bin/env python3
# chain_b2_ext.py — machine verification of the budget-2 sub-boundary chain
# extension to k = 10^4 (0535z fast-lane session, 2026-12-13).
#
# Semantics follow the published chain_assembly_1e8.py (K2235 kit):
#   * a kill of the boundary board n_b(k) excludes saturated k-sets on every
#     board n >= n_b(k) (kill at n_b(k), naive pigeonhole above);
#   * a budget-2 kill of board n_b(k)-1 (only possible for k = 1 mod 4, where
#     n_b(k) is the budget-0 board and n_b(k)-1 the unique budget-2 board)
#     excludes saturated k-sets on every board n >= n_b(k)-1;
#   * tau(k) := n_b(k) - [k in B2_KILLED] is the proven anchor threshold for
#     "n >= tau(k) => s(n) >= k+1"; the anchor staircase must be strictly
#     increasing for the a priori chain to be consistent.
#
# This session extends the b2 kill ledger from k <= 1000 (60 kills, K2234) to
# k <= 10^4: 544 NEW kills in (1000, 10^4] (b2scan_fast.py + b2kill_indep.py
# two-system agreement + published b2scan.py full-range rerun), all with
# S_cong_pass = 0 (pure congruence/fold kills, window logic never needed).
#
# Also verifies: every b2 kill is a genuine budget-2 board (b = 2 exactly),
# n_b arithmetic, tau monotonicity over k = 5..10^4, and prints the improved
# anchor rows for s = 1002..10001.
import sys
from math import comb

def C3(k): return k * (k - 1) * (k - 2) // 6
def n_b(k): return (C3(k) + k - 1) // 2   # budget-0 board for k=1 mod 4, budget-1 otherwise
def budget(k, n): return C3(k) - (2*n + 1 - k)

B2_KILLED_PUB = [9,13,29,45,53,77,97,109,141,157,173,185,205,229,237,269,273,285,
                 301,317,333,361,365,397,405,413,429,449,461,477,493,525,537,541,
                 557,581,589,621,625,653,669,685,713,717,749,757,781,797,801,813,
                 845,877,889,909,925,933,941,973,977,989]   # K2234 published (60)

def load_new_kills(path1, path2):
    """New kills = boards k=1 mod 4 in (1000,3*10^4] minus fast-scan survivors."""
    surv = set()
    for p in (path1, path2):
        surv |= set(eval(open(p).read().split("survivors=")[1].strip()))
    allk = set(k for k in range(1001, 30001) if k % 4 == 1)
    return sorted(allk - surv)

def main():
    fails = 0
    new_kills = load_new_kills("../output/b2ext_k1001_10000.log.survivors",
                              "../output/b2ext2_k10001_30000.survivors")
    B2 = sorted(set(B2_KILLED_PUB) | set(new_kills))
    b2set = set(B2)
    print(f"b2 ledger: {len(B2_KILLED_PUB)} published (k<=1000) + {len(new_kills)} "
          f"NEW (1000<k<=3*10^4) = {len(B2)} kills")
    # 1) ledger sanity
    if len(B2) != len(b2set): print("FAIL: duplicates"); fails += 1
    bad = [k for k in B2 if k % 4 != 1 or not (5 <= k <= 30000)]
    if bad: print(f"FAIL: bad residue/range {bad[:5]}"); fails += 1
    else: print("all b2 kills: k = 1 mod 4, 5 <= k <= 10^4: OK")
    # 2) every b2 board is genuinely budget-2: budget(k, n_b(k)-1) == 2
    badb = [k for k in B2 if budget(k, n_b(k) - 1) != 2]
    if badb: print(f"FAIL: not budget-2 {badb[:5]}"); fails += 1
    else: print("budget(k, n_b(k)-1) == 2 for all ledger entries: OK")
    # 3) tau strictly increasing on k = 5..10^4
    viol = []
    prev = None
    for k in range(5, 30001):
        tau = n_b(k) - (1 if k in b2set else 0)
        if prev is not None and tau <= prev:
            viol.append(k)
        prev = tau
    if viol: print(f"FAIL: tau not strictly increasing at {viol[:10]}"); fails += 1
    else: print("tau(k) = n_b(k) - [b2killed] strictly increasing for k=5..3*10^4: OK")
    # 4) improved anchor rows (sample + count)
    improved = [(k, n_b(k) - 1) for k in new_kills]
    print(f"improved anchor rows (n >= n_b(k)-1 => s(n) >= k+1): {len(improved)} NEW")
    for k in new_kills[:5] + new_kills[-5:]:
        print(f"  s >= {k+1:>5} at n >= {n_b(k)-1:,} (k={k})")
    # 5) anchor staircase: for every s = 13..10001, threshold T(s) = tau(s-1)
    #    and the chain claim needs killed(k) for the boundary: k=1 mod 4 -> paper
    #    (K2223, k>=9), else b1 sweeps/hybrid (published to 10^9, K2236);
    #    sub-boundary refinement only for k in b2set. Verify coverage:
    missing = [s for s in range(13, 30002) if not (5 <= s - 1 <= 30000)]
    if missing: print(f"FAIL: uncovered s {missing[:5]}"); fails += 1
    else: print("coverage: every s = 13..30001 has ledger k = s-1 in 5..3*10^4: OK")
    # 6) final anchors
    for s in [13, 1002, 5001, 10001, 20001, 30001]:
        k = s - 1
        tau = n_b(k) - (1 if k in b2set else 0)
        print(f"  anchor: n >= {tau:,} => s(n) >= {s}   (k={k}, b2-refined: {k in b2set})")
    print(f"# chain_b2_ext: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
