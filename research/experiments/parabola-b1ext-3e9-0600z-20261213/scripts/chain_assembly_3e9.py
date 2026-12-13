#!/usr/bin/env python3
# chain_assembly_3e9.py — machine check of the a priori chain assembly,
# extended from KMAX=1e9 (0400z, chain_assembly_1e9.py) to KMAX=3e9
# (0600z long-term lane session, 2026-12-13, post-reset recovery).
#
# Claim: the b1ext chunk sweeps (published pin b1fast_scan_bigint.mjs,
# sha256 4813109f...) cover k = 1e9+1..3e9 in two chunks with complete
# board accounting (verify_chunks_3e9.py V1) and the Theorem D exact
# g_not_div_N class count (V3). Exactly TWO new moment survivors appear:
#   k = 1663807492 (S = +-167,550,400, sumsq = 27234319390826109946655036963963455167438970846035004032096270)
#   k = 2389840764 (S = +-437,476,003, sumsq = 343540347547232062522041987948250783009853218504246591655630473)
# The first survives q=2 with the unique parity-balanced distribution
# (c_even,c_odd) = (k/2,k/2) (published pin hybrid_q2_cubic.mjs re-run) and is
# KILLED at q=3 by the K2237 b-resultant pipeline through the published
# third-party xcheck_k2237.py (q3_verdict_driver.py, calibration ALL_OK);
# the second is KILLED at q=2. Together with the published kill ledger for
# k <= 1e9 (K2223/K2227/K2228/K2230/K2231/K2235/K2236), every boundary board
# n_b(k) for k = 5..3e9 is killed, so the a priori chain
#     "n >= n_b(s-1)  =>  s(n) >= s"
# is gapless for every s = 13..3e9+1, with final anchor n >= n_b(3e9).
#
# n_b monotonicity: checked ANALYTICALLY plus machine-sampled (the full
# 0400z-style incremental loop over 5..3e9 is ~3e9 iterations, too slow in
# Python; the analytic argument: n_b(k) = floor((C(k,3)+k-2+eps(k))/2) with
# eps(k) = 1 if k = 1 mod 4 else 0, and C(k+1,3) - C(k,3) = C(k,2) >= 6 for
# k >= 4, so the numerator grows by >= C(k,2) + 1 - 1 >= 6 per step and the
# floor can absorb at most 1, hence n_b(k+1) > n_b(k) for all k >= 4).
# Machine sampling: full loop 4..1e5, every residue class mod 4 and mod 7
# near each decade boundary 1e6..3e9, and 10^4 seeded-random samples.
from math import comb
import random, sys

SURVIVORS_OLD = {4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887,
                 22576, 25723, 25884, 34095, 2837612, 4616155}  # published sweep 4..94,906,268
SURVIVORS_1E9 = {115965452}                                    # 0400z sweep 94,906,269..1e9
SURVIVORS_EXT = {1663807492, 2389840764}                        # THIS SESSION sweep (1e9,3e9]
HYBRID_KILLED_OLD = {8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887,
                     22576, 25723, 25884, 34095, 2837612, 4616155}  # K2227/K2228/K2230/K2231
HYBRID_KILLED_1E9 = {115965452}                                 # 0400z (q=3, 2 impl)
HYBRID_KILLED_EXT = {1663807492, 2389840764}                    # THIS SESSION (q=3 / q=2)
KMAX = 3_000_000_000
KPUB = 94_906_268
K1E9 = 1_000_000_000

def killed(k):
    if k == 4:
        return False           # real saturated 4-sets exist on board(3)
    if k == 5:
        return True            # complete enumeration (saturated 0)
    if k in (HYBRID_KILLED_OLD | HYBRID_KILLED_1E9 | HYBRID_KILLED_EXT):
        return True
    if k % 4 == 1:
        return 9 <= k <= KMAX  # K2223 budget-0 paper proof
    if k <= KPUB:
        return k not in SURVIVORS_OLD
    if k <= K1E9:
        return k not in SURVIVORS_1E9
    return k not in SURVIVORS_EXT

def n_b(k):
    return (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2

fails = 0

# 0. boundary arithmetic
d = lambda k: k * k - 5 * k + 8
ok_pub = d(KPUB) <= 2**53 - 1 < d(KPUB + 1)
print(f"published boundary D({KPUB}) <= 2^53-1 < D({KPUB}+1): {'PASS' if ok_pub else 'FAIL'}")
if not ok_pub:
    fails += 1
print(f"D({K1E9}) = {d(K1E9)} > 2^53-1 (0400z BigInt territory): "
      f"{'PASS' if d(K1E9) > 2**53-1 else 'FAIL'}")
print(f"D({KMAX}) = {d(KMAX)} > 2^53-1 (this session BigInt territory): "
      f"{'PASS' if d(KMAX) > 2**53-1 else 'FAIL'}")
if d(KMAX) <= 2**53 - 1:
    fails += 1

# 1. kill ledger: no unkilled k in 5..KMAX
unkilled = sorted((SURVIVORS_OLD | SURVIVORS_1E9 | SURVIVORS_EXT) - {4}
                  - HYBRID_KILLED_OLD - HYBRID_KILLED_1E9 - HYBRID_KILLED_EXT)
unkilled = [k for k in unkilled if 5 <= k <= KMAX and k != 5]
if unkilled:
    fails += 1
print(f"kill ledger: k=5..{KMAX} not killed: {unkilled if unkilled else 'NONE'} "
      f"{'PASS' if unkilled == [] else 'FAIL'}")

# 2. n_b strictly increasing: full loop 4..1e5 + analytic argument + samples
prev = n_b(4)
mono = True
for k in range(5, 100_001):
    nb = n_b(k)
    if nb <= prev:
        mono = False
        print(f"FAIL: n_b not increasing at k={k}")
        break
    prev = nb
print(f"n_b strictly increasing on 4..100000 (full loop): {'PASS' if mono else 'FAIL'}")
if not mono:
    fails += 1
samples = set()
for base in [10**6, 10**7, 10**8, K1E9, 2 * 10**9, KMAX]:
    for off in range(-3, 4):
        if 5 <= base + off:
            samples.add(base + off)
rng = random.Random(20261213)
for _ in range(10_000):
    samples.add(rng.randint(5, KMAX))
bad_mono = []
for k in sorted(samples):
    if k + 1 > KMAX:
        continue
    if n_b(k + 1) <= n_b(k):
        bad_mono.append(k)
print(f"n_b strictly increasing at {len(samples)} sampled/boundary points "
      f"(decades 1e6..3e9, +-3 offsets, 10^4 seeded random): "
      f"{'PASS' if not bad_mono else 'FAIL at ' + str(bad_mono[:5])}")
if bad_mono:
    fails += 1

# 3. chain gapless: killed(s-1) for every s = 13..KMAX+1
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
          2837613, 4616156, 94906269, 115965453, K1E9 + 1,
          1663807493, 2389840765, KMAX + 1]:
    k = s - 1
    print(f"  n >= {n_b(k):,} -> s >= {s}   (k={k} killed: {killed(k)})")

# 5. kill arithmetic re-check: n_b(k) equals the boards recorded by the sweeps
for k, n in [(22576, 958742622687), (25723, 1418185232971), (25884, 1444982522483),
             (34095, 3302574522754), (2837612, 1904045538129526515),
             (4616155, 8197088439093158419),
             (115965452, 129958478442598773954675),
             (1663807492, 383820334732897613665042435),
             (2389840764, 1137432537399867440256856563)]:
    if n_b(k) != n:
        fails += 1
        print(f"FAIL: n_b({k}) = {n_b(k)} != {n}")
print(f"hybrid board arithmetic: {'PASS' if fails == 0 else 'SEE FAILURES ABOVE'}")

print(f"# chain_assembly_3e9: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
