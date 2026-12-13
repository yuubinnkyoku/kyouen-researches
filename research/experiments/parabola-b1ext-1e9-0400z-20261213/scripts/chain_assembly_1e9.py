#!/usr/bin/env python3
# chain_assembly_1e9.py — machine check of the a priori chain assembly,
# extended from KMAX=94,906,268 (0315z, chain_assembly_large.py) to
# KMAX=1,000,000,000 (0400z long-term lane session, 2026-12-13).
#
# Claim (this session's K-item): the budget-1 moment-integrality sweep by
# direct quadratic-congruence solving, carried in BigInt beyond the JS
# Number limit D <= 2^53-1 (b1fast_scan_bigint.mjs; published Python pin
# b1fast_scan.py unmodified, native ints), covers k = 94,906,269..10^9
# (678,820,299 budget-1 boards) with the two implementations in exact
# agreement (totals, per-chunk counts, sampled verdict-by-verdict windows,
# and the single survivor record). Exactly ONE new moment survivor appears:
# k = 115,965,452 (S = +-10,614,118, sum(t^2) = 217618272811422009401577228183261292196169365559805574),
# which the q=2 cubic-solver leaves with the unique balanced distribution
# c = [57982726, 57982726] and which is KILLED at q=3 by the moment-constrained
# exact-accounting check (two independent implementations: hybrid_q3_big.mjs
# JS port + q3_check.py fresh Python). Together with the published kill
# ledger for k <= 94,906,268 (K2223/K2227/K2228/K2230/K2231), every boundary
# board n_b(k) for k = 5..10^9 is killed, so the a priori chain
#     "n >= n_b(s-1)  =>  s(n) >= s"
# is gapless for every s = 13..10^9+1.
#
# Kill ledger (each entry a published unconditional result unless noted):
#   * k % 4 == 1, k >= 9  : K2223 budget-0 moment lemma, paper proof
#     (ceiling removed by K2229).
#   * k = 5               : complete enumeration of board(7), saturated 0.
#   * k in HYBRID_KILLED  : K2227/K2228/K2230/K2231 hybrid kills.
#   * k = 115965452       : THIS SESSION q=3 hybrid kill (2 implementations).
#   * other k % 4 != 1    : moment-integrality sweep (published to 94,906,268;
#     this session's BigInt sweep 94,906,269..10^9, 2 implementations).
#
# KMAX boundary: the published JS Number solver is exact only while
# D(k) = k^2-5k+8 <= 2^53-1, i.e. k <= 94,906,268 (checked below, matching
# chain_assembly_large.py). This session's sweep lifts that bound by carrying
# D, c, D' and the isqrt in BigInt (JS) / native ints (Python); KMAX = 10^9 is
# simply the sweep ceiling, and D(10^9) > 2^53-1 is recorded below.
#
# Chain semantics (as published): killing n_b(k) removes saturated k-sets for
# ALL n >= n_b(k) (at n_b(k) by the kill, above by the naive pigeonhole);
# n_b strictly increasing (machine-checked over the full range 5..10^9 by
# incremental binomial updates below), so column (n_b(s-1), s) is covered by
# the kills of all k' <= s-1.
from math import comb
import sys

SURVIVORS_OLD = {4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887,
                 22576, 25723, 25884, 34095, 2837612, 4616155}  # published sweep 4..94,906,268
SURVIVORS_NEW = {115965452}                                    # this session's sweep 94,906,269..10^9
HYBRID_KILLED_OLD = {8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887,
                     22576, 25723, 25884, 34095, 2837612, 4616155}  # K2227/K2228/K2230/K2231
HYBRID_KILLED_NEW = {115965452}                                # this session (q=3, 2 implementations)
KMAX = 1_000_000_000
KPUB = 94_906_268  # published JS-Number ceiling

def killed(k):
    if k == 4:
        return False           # real saturated 4-sets exist on board(3)
    if k == 5:
        return True            # complete enumeration (saturated 0)
    if k in HYBRID_KILLED_OLD or k in HYBRID_KILLED_NEW:
        return True
    if k % 4 == 1:
        return 9 <= k <= KMAX  # K2223 budget-0 paper proof
    if k <= KPUB:
        return k not in SURVIVORS_OLD
    return k not in SURVIVORS_NEW

def n_b(k):
    return (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2

fails = 0

# 0. boundary arithmetic
d = lambda k: k * k - 5 * k + 8
ok_pub = d(KPUB) <= 2**53 - 1 < d(KPUB + 1)
if not ok_pub:
    fails += 1
print(f"published boundary D({KPUB}) = {d(KPUB)} <= 2^53-1 = {2**53-1} < D({KPUB}+1) = {d(KPUB+1)}: "
      f"{'PASS' if ok_pub else 'FAIL'}")
print(f"this session: D({KMAX}) = {d(KMAX)} > 2^53-1 (BigInt/native-int sweep territory): "
      f"{'PASS' if d(KMAX) > 2**53 - 1 else 'FAIL'}")
if d(KMAX) <= 2**53 - 1:
    fails += 1

# 1. kill ledger: no unkilled k in 5..KMAX (set arithmetic; equivalent to the
#    published per-k loop: unkilled candidates can only be sweep survivors
#    not covered by a hybrid kill, or k=5)
unkilled = sorted((SURVIVORS_OLD | SURVIVORS_NEW) - {4} - HYBRID_KILLED_OLD - HYBRID_KILLED_NEW)
unkilled = [k for k in unkilled if 5 <= k <= KMAX and k != 5]
if unkilled:
    fails += 1
print(f"kill ledger: k=5..{KMAX} not killed: {unkilled if unkilled else 'NONE'} "
      f"{'PASS' if unkilled == [] else 'FAIL'}")

# 2. n_b strictly increasing on 5..KMAX (incremental binomials, exact ints)
c2 = comb(5, 2)
c3 = comb(5, 3)
prev = None
mono = True
for k in range(5, KMAX + 1):
    x = c3 + k - (1 if k % 4 == 1 else 2)
    nb = x // 2
    if prev is not None and nb <= prev:
        mono = False
        print(f"FAIL: n_b not increasing at k={k}")
        break
    prev = nb
    c2 += k
    c3 += c2
if not mono:
    fails += 1
print(f"n_b strictly increasing on 5..{KMAX}: {'PASS' if mono else 'FAIL'}")

# 3. chain gapless: killed(s-1) for every s = 13..KMAX+1.
#    Set arithmetic, equivalent to the per-k loop: the set of unkilled k in
#    5..KMAX is exactly (survivors - hybrid-killed - {5}) [step 1]; the chain
#    needs killed(k) only for k >= 12, so it is gapless iff no unkilled k is
#    >= 12. k = 5..11 are explicitly enumerated (5 complete enumeration,
#    8/11 hybrid, 6/7/9/10 killed by the published moment sweep: they are
#    not in SURVIVORS_OLD).
small_k = [k for k in range(5, 12) if not killed(k)]
if small_k:
    fails += 1
print(f"small k=5..11 all killed: {small_k if small_k else 'YES'} "
      f"{'PASS' if small_k == [] else 'FAIL'}")
gap_bad = [k for k in unkilled if k >= 12]
if gap_bad:
    fails += 1
print(f"chain gapless s=13..{KMAX+1} (no unkilled k>=12): "
      f"{'PASS' if gap_bad == [] else 'FAIL at k=' + str(gap_bad[:5])}")

# 4. anchor columns (n >= n_b(s-1) => s(n) >= s)
print("anchor columns (n >= n_b(s-1) => s >= s):")
for s in [13, 41, 57, 144, 1363, 2680, 7888, 22577, 25724, 25885, 34096,
          2837613, 4616156, 94906269, 115965453, KMAX + 1]:
    k = s - 1
    print(f"  n >= {n_b(k):,} -> s >= {s}   (k={k} killed: {killed(k)})")

# 5. kill arithmetic re-check: n_b(k) equals the board recorded by the sweep
for k, n in [(22576, 958742622687), (25723, 1418185232971), (25884, 1444982522483),
             (34095, 3302574522754), (2837612, 1904045538129526515),
             (4616155, 8197088439093158419),
             (115965452, 129958478442598773954675)]:
    if n_b(k) != n:
        fails += 1
        print(f"FAIL: n_b({k}) = {n_b(k)} != {n}")
print(f"hybrid board arithmetic: {'PASS' if fails == 0 else 'SEE FAILURES ABOVE'}")

print(f"# chain_assembly_1e9: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
