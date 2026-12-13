#!/usr/bin/env python3
# chain_assembly.py — machine check of the a priori chain assembly (addendum 4,
# 0200z session, 2026-12-13).
#
# Claim (K2230): with the hybrid kills of the remaining K2226 moment-sweep
# survivors, every boundary board n_b(k) for k = 5..10^4 (k != 4) is killed, so
# the a priori chain "n >= n_b(s-1) => s(n) >= s" is gapless for s = 13..10001.
#
# Kill ledger used here (each entry is a published unconditional result):
#   * k % 4 == 1, k >= 9        : K2223 budget-0 moment lemma (paper proof;
#     the x^2+7 = 23*2^c complete solution (K2229) removes the 2^200 ceiling,
#     but k <= 10^4 was already covered by the finite check).
#   * k = 5                     : complete enumeration of board(7), saturated 0.
#   * k in HYBRID_KILLED        : moment+exact-accounting hybrid
#     (K2227: 8,11,12,16,19,28 / K2228: 56 / K2230: 143,1362,2679,7887).
#   * other k % 4 != 1          : K2226 moment-integrality sweep k=4..10^4
#     (7486 kills, 12 survivors; independently reproduced by the 0150z xcheck).
# After the hybrid kills, every k = 5..10^4 is killed. (k = 4, outside this
# range, is the unique survivor: real saturated 4-sets exist on board(3).)
#
# Chain semantics: killing the boundary board n_b(k) removes saturated k-sets
# for ALL n >= n_b(k): at n_b(k) by the kill, above it by the naive pigeonhole
# (2n+1-k > C(k,3) exterior points cannot all be covered by C(k,3) triples).
# n_b is strictly increasing, so column (n_b(s-1), s) is covered by the kills
# of all k' <= s-1.
from math import comb

SURVIVORS = {4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887}  # K2226 sweep
HYBRID_KILLED = {8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887}  # K2227/K2228/K2230
KMAX = 10**4

def killed(k):
    if k == 4:
        return False           # real saturated 4-sets exist on board(3)
    if k == 5:
        return True            # complete enumeration (saturated 0)
    if k in HYBRID_KILLED:
        return True
    if k % 4 == 1:
        return 9 <= k <= KMAX  # K2223 budget-0 paper proof
    return k not in SURVIVORS  # K2226 moment integrality

def n_b(k):
    # boundary board: last n where saturation is not excluded by the pigeonhole
    return (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2

fails = 0
alive = [k for k in range(5, KMAX + 1) if not killed(k)]
if alive != []:
    fails += 1
print(f"kill ledger: k=5..{KMAX} not killed: {alive if alive else 'NONE'} "
      f"{'PASS' if alive == [] else 'FAIL'}")

mono = all(n_b(k) < n_b(k + 1) for k in range(5, KMAX))
if not mono:
    fails += 1
print(f"n_b strictly increasing on 5..{KMAX}: {'PASS' if mono else 'FAIL'}")

gap = None
for s in range(13, KMAX + 2):  # s = 13..10001
    if not killed(s - 1):
        gap = s
        break
if gap:
    fails += 1
print(f"chain gapless s=13..{KMAX + 1}: {'PASS' if gap is None else 'FAIL at s=' + str(gap)}")

print("anchor columns (n >= n_b(s-1) => s(n) >= s):")
for s in [13, 41, 57, 144, 1363, 2680, 7888, 10001]:
    k = s - 1
    print(f"  n >= {n_b(k):,} -> s >= {s}   (k={k} killed: {killed(k)})")

# hybrid kill arithmetic re-check (K2230 claims)
for k, n in [(56, 13887), (143, 238666), (1362, 210084640),
             (2679, 1600481928), (7887, 40868538490)]:
    if n_b(k) != n:
        fails += 1
        print(f"FAIL: n_b({k}) = {n_b(k)} != {n}")
print(f"hybrid board arithmetic: {'PASS' if fails == 0 else 'SEE FAILURES ABOVE'}")

print(f"# chain_assembly: total failures: {fails}")
import sys
sys.exit(0 if fails == 0 else 1)
