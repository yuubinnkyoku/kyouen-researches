#!/usr/bin/env python3
# chain_assembly_large.py — machine check of the a priori chain assembly,
# extended from KMAX=10^4 (0200z addendum 4) to KMAX=94,906,268
# (0315z session, 2026-12-13).
#
# Claim (K2231): the moment-integrality sweep over budget-1 boundary boards,
# computed by DIRECT quadratic-congruence solving of 2A*S^2 = -N (mod D)
# (b1fast_scan.mjs, no S-iteration), extended from 10^4 to KMAX with two
# independent implementations (JS Number+BigInt, Python native int) in exact
# agreement, leaves exactly 18 surviving boards; the hybrid exact-accounting
# check kills all of them except k=4. Together with the k=1 mod 4 paper side
# (K2223, ceiling removed by K2229) every boundary board n_b(k) for
# k = 5..KMAX is killed, so the a priori chain
#     "n >= n_b(s-1)  =>  s(n) >= s"
# is gapless for every s = 13..KMAX+1 = 94,906,269.
#
# Kill ledger (each entry a published unconditional result):
#   * k % 4 == 1, k >= 9  : K2223 budget-0 moment lemma, paper proof
#     (the x^2+7 = 23*2^c complete solution, K2229, removes the ceiling).
#   * k = 5               : complete enumeration of board(7), saturated 0.
#   * k in HYBRID_KILLED  : moment + exact-accounting hybrid
#     (K2227: 8,11,12,16,19,28 / K2228: 56 / K2230: 143,1362,2679,7887).
#   * k in NEW_KILLED     : K2231 hybrid kills of the new large-k sweep
#     survivors (q=2: 25723, 34095, 4616155 / q=3: 22576, 25884, 2837612).
#   * other k % 4 != 1    : moment-integrality sweep k=4..KMAX
#     (congruence solver; JS and Python implementations agree board-by-board;
#     18 survivors = SURVIVORS below, all but k=4 hybrid-killed).
#
# KMAX bound: D(k) = k^2-5k+8 is the largest Number-range quantity in the JS
# solver; D(k) <= 2^53-1 (IEEE double exactness) holds exactly up to
# KMAX = 94,906,268 and fails at KMAX+1 (checked below). The Python
# implementation uses native ints and is not bound by this, agreeing with JS
# over the whole range.
#
# Chain semantics (as in the 0200z chain_assembly.py): killing n_b(k) removes
# saturated k-sets for ALL n >= n_b(k): at n_b(k) by the kill, above it by the
# naive pigeonhole (2n+1-k > C(k,3) exterior points cannot all be covered).
# n_b is strictly increasing (machine-checked over the full range below by
# incremental binomial updates), so column (n_b(s-1), s) is covered by the
# kills of all k' <= s-1.
from math import comb

SURVIVORS = {4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887,
             22576, 25723, 25884, 34095, 2837612, 4616155}  # sweep 4..KMAX (JS+Python agree)
HYBRID_KILLED = {8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887}  # K2227/K2228/K2230
NEW_KILLED = {22576, 25723, 25884, 34095, 2837612, 4616155}  # K2231
KMAX = 94_906_268  # largest k with D(k) = k^2-5k+8 <= 2^53 - 1

def killed(k):
    if k == 4:
        return False           # real saturated 4-sets exist on board(3)
    if k == 5:
        return True            # complete enumeration (saturated 0)
    if k in HYBRID_KILLED or k in NEW_KILLED:
        return True
    if k % 4 == 1:
        return 9 <= k <= KMAX  # K2223 budget-0 paper proof
    return k not in SURVIVORS  # moment integrality (congruence sweep)

def n_b(k):
    # boundary board: last n where saturation is not excluded by the pigeonhole
    return (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2

fails = 0

# 0. KMAX bound arithmetic
d = lambda k: k * k - 5 * k + 8
ok_kmax = d(KMAX) <= 2**53 - 1 < d(KMAX + 1)
if not ok_kmax:
    fails += 1
print(f"D(KMAX) = {d(KMAX)} <= 2^53-1 = {2**53-1} < D(KMAX+1) = {d(KMAX+1)}: "
      f"{'PASS' if ok_kmax else 'FAIL'}")

# 1. kill ledger: no unkilled k in 5..KMAX
alive = []
surv_rest = SURVIVORS - {4}
hyb = HYBRID_KILLED | NEW_KILLED
for k in range(5, KMAX + 1):
    if k % 4 == 1:
        if k < 9:
            alive.append(k)          # only k=5, killed separately below
    elif k in surv_rest and k not in hyb:
        alive.append(k)
alive = [k for k in alive if k != 5]  # k=5: complete enumeration
if alive:
    fails += 1
print(f"kill ledger: k=5..{KMAX} not killed: {alive if alive else 'NONE'} "
      f"{'PASS' if alive == [] else 'FAIL'}")

# 2. n_b strictly increasing on 5..KMAX (incremental binomials, exact ints)
c2 = comb(5, 2)   # C(k,2), updated to C(k+1,2) += k
c3 = comb(5, 3)   # C(k,3), updated to C(k+1,3) += C(k+1,2)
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

# 3. chain gapless: killed(s-1) for every s = 13..KMAX+1
gap = None
for s in range(13, KMAX + 2):
    if not killed(s - 1):
        gap = s
        break
if gap:
    fails += 1
print(f"chain gapless s=13..{KMAX+1}: {'PASS' if gap is None else 'FAIL at s=' + str(gap)}")

# 4. anchor columns (n >= n_b(s-1) => s(n) >= s)
print("anchor columns (n >= n_b(s-1) => s >= s):")
for s in [13, 41, 57, 144, 1363, 2680, 7888, 22577, 25724, 25885, 34096,
          2837613, 4616156, KMAX + 1]:
    k = s - 1
    print(f"  n >= {n_b(k):,} -> s >= {s}   (k={k} killed: {killed(k)})")

# 5. hybrid kill arithmetic re-check (K2231 claims): n_b(k) equals the board
#    recorded by the congruence sweep (JSONL n field)
for k, n in [(22576, 958742622687), (25723, 1418185232971),
             (25884, 1444982522483), (34095, 3302574522754),
             (2837612, 1904045538129526515), (4616155, 8197088439093158419)]:
    if n_b(k) != n:
        fails += 1
        print(f"FAIL: n_b({k}) = {n_b(k)} != {n}")
print(f"hybrid board arithmetic: {'PASS' if fails == 0 else 'SEE FAILURES ABOVE'}")

print(f"# chain_assembly_large: total failures: {fails}")
import sys
sys.exit(0 if fails == 0 else 1)
