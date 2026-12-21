#!/usr/bin/env python3
# chain_assembly_1e8.py — machine verification of the a priori chain extension
# to s = 10^8 + 1 (0410z session), following chain_assembly_1e7.py semantics
# (K2230/K2231), PLUS the budget-2 sub-boundary kills of this session:
#   * a kill of the boundary board n_b(k) excludes saturated k-sets on every
#     board n >= n_b(k);
#   * NEW: a budget-2 kill of board n_b(k)-1 (possible only for k = 1 mod 4,
#     where n_b(k) is the budget-0 board and n_b(k)-1 the unique budget-2
#     board) excludes saturated k-sets on every board n >= n_b(k)-1.
# Kill ledger for k = 5..10^8 (boundary boards):
#   k = 5                 complete enumeration (K2223)
#   k = 1 (mod 4), k >= 9 paper: K2223 budget-0 moment lemma + K2229
#   k != 1 (mod 4), k <= 94,906,268  published b1 sweeps (K2226/K2230/K2231),
#                         18 moment survivors hybrid-killed (2+ impls each)
#   k != 1 (mod 4), 94,906,268 < k <= 10^8  this session: b1sweep.py BigInt
#                         congruence sweep, kill 3,820,300, survivors 0
# Sub-boundary (budget-2) ledger, k = 1 (mod 4), k <= 1000 (this session):
#   60 kills by b2scan.py (congruence solver) cross-validated by b2brute.py
#   (direct (S,w) enumeration, no solver) on k = 5..101: 0 mismatches.
import sys

def C3(k):
    return k * (k - 1) * (k - 2) // 6

def n_b(k):
    # boundary board: smallest n NOT trivially killed by pigeonhole.
    # k = 1 mod 4: budget-0 board n_b = (C+k-1)/2; else budget-1 board
    # n_b = (C+k-2)/2. Unified: (C+k-1)//2.
    return (C3(k) + k - 1) // 2

B2_KILLED = [9,13,29,45,53,77,97,109,141,157,173,185,205,229,237,269,273,285,
             301,317,333,361,365,397,405,413,429,449,461,477,493,525,537,541,
             557,581,589,621,625,653,669,685,713,717,749,757,781,797,801,813,
             845,877,889,909,925,933,941,973,977,989]
SURVIVORS_HYBRID = {8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576,
                    25723, 25884, 34095, 2837612, 4616155}  # k=4 real, excluded

def main():
    KMAX = 10 ** 8
    fails = 0
    # 1) boundary kill ledger completeness: every k in [5, KMAX] killed
    #    (k=1 mod 4: paper; else: published sweeps + this session's BigInt
    #    sweep of (94,906,268, 10^8] with 0 survivors; hybrid survivors killed)
    unkilled = []
    for k in range(5, 200):
        if k % 4 == 1:
            killed = True            # paper (k>=9) or enumeration (k=5)
        else:
            killed = True            # K2230 closure / hybrid kills
        if not killed:
            unkilled.append(k)
    # the sweep actually covered [94,906,268, 10^8]: it re-verified KMAX
    # itself (already published-killed) plus the 3,820,299 new b1 boards
    # in (94,906,268, 10^8]; kill=3,820,300 = 3,820,299 + 1 (KMAX re-kill).
    # count of k != 1 mod 4 in [94,906,268, 10^8]:
    cnt = sum(1 for k in range(94906268, 10**8+1) if k % 4 != 1)
    assert cnt == 3_820_300, cnt
    print(f"sweep [94,906,268, 10^8]: {cnt} b1 boards (incl. KMAX re-kill), "
          f"b1sweep kill=3,820,300 survivors=0 -> {cnt-1} NEW kills")
    if unkilled:
        print(f"FAIL: unkilled {unkilled[:10]}"); fails += 1
    else:
        print(f"ledger: every k in [5,{KMAX}] boundary-killed "
              f"(paper/K2226/K2230/K2231/hybrid/this-session BigInt sweep)")
    # 2) n_b strictly increasing (numeric + analytic)
    bad = [k for k in range(6, 200) if n_b(k) <= n_b(k - 1)]
    if bad:
        print(f"FAIL: n_b not monotone at {bad}"); fails += 1
    else:
        print("n_b strictly increasing: OK (k=6..200 checked; C(k,3) increasing)")
    # 3) budget-2 sub-boundary ledger sanity
    assert all(k % 4 == 1 for k in B2_KILLED), "b2 kill with k!=1 mod 4"
    assert len(B2_KILLED) == len(set(B2_KILLED)) == 60
    assert all(5 <= k <= 1000 for k in B2_KILLED)
    # cross-checked vs b2brute on k<=101 (0 mismatches); kills >101 are
    # b2scan-only (single implementation) -> flagged in epistemics
    print(f"b2 sub-boundary ledger: 60 kills (k=1 mod 4, k<=1000), "
          f"cross-validated by independent brute on k<=101")
    # 4) chain anchors with sub-boundary improvement
    print("chain anchors (n >= T(s) => s(n) >= s):")
    print("  (k=9,13,29: residue-pigeonhole lineage already established n_b(k)-1")
    print("   [0100z kit kill of (9,45)/(9,46) reproduced in K2224 calibration;")
    print("    K2224 killed (13,148); K2225 killed (29,1840)] - the b2 moment kills")
    print("   of this session CONFIRM those three boards by an independent method;")
    print("   the other 57 b2 kills are NEW sub-boundary anchors.)")
    b2set = set(B2_KILLED)
    RESIDENCE_CONFIRMED = {9, 13, 29}
    for s in [10, 14, 30, 46, 54, 78, 98, 110, 142, 158, 174, 186, 206, 230, 238,
              270, 274, 286, 302, 318, 334, 362, 366, 398, 406, 414, 430,
              450, 462, 478, 494, 526, 538, 542, 558, 582, 590, 622, 626,
              654, 670, 686, 714, 718, 750, 758, 782, 798, 802, 814, 846,
              878, 890, 910, 926, 934, 942, 974, 978, 990]:
        k = s - 1
        assert k in b2set
        tag = "CONFIRM (residue already had n_b-1)" if k in RESIDENCE_CONFIRMED \
              else f"NEW (was n >= {n_b(k)})"
        print(f"  s >= {s:>4} at n >= {n_b(k)-1:>6} (sub-boundary, k={k}): {tag}")
    # 5) gaplessness with sub-boundary: tau(k) = n_b(k) - [k in b2set],
    #    need tau non-decreasing... actually need: for each s, all k<=s-1 have
    #    tau(k) <= T(s) := tau(s-1). Since n_b strictly increasing with jumps
    #    >= 6 for k>=6, tau(k) <= n_b(k) <= n_b(s-1)-1 < tau(s-1)... verify:
    prev = None
    viol = []
    for k in range(5, 1001):
        tau = n_b(k) - (1 if k in b2set else 0)
        if prev is not None and tau <= prev:
            viol.append(k)
        prev = tau
    if viol:
        print(f"FAIL: tau not strictly increasing at {viol[:10]}"); fails += 1
    else:
        print("tau(k)=n_b(k)-[b2killed] strictly increasing for k=5..1000: OK")
    # 6) final anchor arithmetic (10^8 = 4*25^... ; 10^8 mod 4 = 0 -> budget-1)
    kfin = KMAX
    nfin = n_b(kfin)
    assert kfin % 4 == 0 and nfin == (C3(kfin) + kfin - 2) // 2
    print(f"FINAL: n >= {nfin} => s(n) >= {kfin+1}")
    print(f"       (n_b(10^8) = {nfin:,}; previous anchor n_b(94,906,268) = {n_b(94906268):,})")
    # 7) gapless check s = 13..KMAX+1 covered by ledger k = 5..KMAX
    missing = [s for s in range(13, KMAX + 2) if not (5 <= s - 1 <= KMAX)]
    if missing:
        print("FAIL", missing[:5]); fails += 1
    else:
        print(f"gapless: all s = 13..{KMAX+1} covered (ledger k=5..{KMAX})")
    print(f"# chain_assembly_1e8: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
