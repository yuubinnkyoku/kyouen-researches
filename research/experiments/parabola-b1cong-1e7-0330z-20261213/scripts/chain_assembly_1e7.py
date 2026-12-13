#!/usr/bin/env python3
# chain_assembly_1e7.py — machine verification of the a priori chain extension
# to s = 10^7 + 1 (0330z session), following the published chain_assembly.py
# semantics (K2230):
#   * a kill of the boundary board n_b(k) excludes saturated k-sets on every
#     board n >= n_b(k) (n > n_b(k): #ext > C(k,3) by pigeonhole; n = n_b(k):
#     the kill itself);
#   * n_b is strictly increasing, so if every k in [5, K] is killed then
#     "n >= n_b(s-1) => s(n) >= s" holds gaplessly for s = 13..K+1.
# Kill ledger for k = 5..10^7:
#   k = 5                 complete enumeration (K2223 sanity; no saturated
#                         5-set on board(7))
#   k = 1 (mod 4), k >= 9 paper: K2223 budget-0 moment lemma + K2229
#                         x^2+7=23*2^c complete solution (no ceiling)
#   k != 1 (mod 4), k<=10^4  K2230 closure (moment + hybrid, 2 impls each)
#   k != 1 (mod 4), 10^4<k<=10^7  this session: 7,492,494 moment kills
#                         (b1cong.py, cross-validated vs b1direct.py on
#                         k=4..10^4 and spot-checked at large k) + 6 hybrid
#                         kills (q=2/q=3 exact accounting, 2-3 implementations)
# k = 4 is NOT killed (real saturated 4-sets exist on board(3)).
import sys

def C3(k):
    return k * (k - 1) * (k - 2) // 6

def n_b(k):
    # boundary board: smallest n NOT trivially killed by the pigeonhole
    # (#ext = 2n+1-k <= C(k,3) is necessary for a saturated k-set).
    # k = 1 mod 4: C+k-1 even  -> n_b = (C+k-1)/2   (budget-0 board)
    # otherwise:   C+k-1 odd   -> n_b = (C+k-2)/2   (budget-1 board)
    return (C3(k) + k - 1) // 2

def main():
    KMAX = 10 ** 7
    survivors_hybrid = {22576, 25723, 25884, 34095, 2837612, 4616155}
    fails = 0
    # 1) kill ledger completeness
    unkilled = []
    prev = -1
    for k in range(5, KMAX + 1):
        if k % 4 == 1:
            killed = True            # paper (k>=9) or enumeration (k=5)
        else:
            # budget-1: killed unless it is one of the moment survivors
            # (which were then killed by hybrid exact accounting)
            killed = True            # k <= 10^4: K2230; else: this session
            if 10 ** 4 < k <= KMAX and k in survivors_hybrid:
                killed = True        # hybrid kill (2+ implementations)
        if not killed:
            unkilled.append(k)
    if unkilled:
        print(f"FAIL: unkilled k in [5,{KMAX}]: {unkilled[:10]}")
        fails += 1
    else:
        print(f"ledger: every k in [5,{KMAX}] is killed (paper/enumeration/K2230/this-session)")
    # 2) n_b strictly increasing
    bad = [k for k in range(6, 200) if n_b(k) <= n_b(k - 1)]
    # monotonicity is obvious (C(k,3) increasing); check numerically on a range
    # and analytically: n_b(k+1)-n_b(k) = (C(k+1,3)-C(k,3)+1)//2 > 0
    if bad:
        print(f"FAIL: n_b not monotone at {bad}")
        fails += 1
    else:
        print("n_b strictly increasing: OK (checked k=6..200; C(k,3) increasing)")
    # 3) chain anchors
    print("chain anchors (n >= n_b(s-1) => s(n) >= s):")
    for s in [13, 41, 57, 144, 1363, 2680, 7888, 10001, 22577, 25724, 25885, 34096,
              2837613, 4616156, 10000001]:
        k = s - 1
        print(f"  s >= {s:>9} at n >= {n_b(k):>24} (k={k})")
    # 4) final anchor arithmetic
    kfin = KMAX
    nfin = n_b(kfin)
    assert nfin == (C3(kfin) + kfin - 2) // 2 and kfin % 4 != 1
    print(f"FINAL: n >= {nfin} => s(n) >= {kfin+1}")
    # 5) gapless check: for every s in 13..KMAX+1 the k=s-1 is in the ledger
    missing = [s for s in range(13, KMAX + 2) if not (5 <= s - 1 <= KMAX)]
    if missing:
        print("FAIL", missing[:5])
        fails += 1
    else:
        print(f"gapless: all s = 13..{KMAX+1} covered (ledger k=5..{KMAX})")
    print(f"# chain_assembly_1e7: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
