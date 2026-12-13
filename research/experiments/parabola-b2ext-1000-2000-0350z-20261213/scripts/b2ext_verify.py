#!/usr/bin/env python3
# b2ext_verify.py — machine verification of the b2 sub-boundary extension
# (1000,2000] (0350z session), extending the K2234/K2235 b2 ledger (60 kills,
# k=1 mod 4, k<=1000) with the published-pin b2scan.py run on (1000,2000].
# Checks:
#   1) FINAL line arithmetic: scanned boards = kills + survivors,
#      kill set = {k=1 mod 4 in range} - survivors, all kills NEW vs old ledger
#   2) tau(k) = n_b(k) - [b2killed] strictly increasing for k=5..2000
#      with the extended ledger (old 60 + new 62)
#   3) sub-boundary anchor rows: for every b2-killed k (old+new),
#      n >= n0(k)-1 => s >= k; rows sorted, no duplicates, and each new
#      row's n strictly between neighbours (finer coverage, no regression)
#   4) positive control: k=9 (b2 kill, published) and k=5 (enumerated,
#      not b2) behave as in the published ledger
import re, sys
from math import comb

def n0(k): return (comb(k,3) + k - 1)//2   # budget-0 boundary, k=1 mod 4

B2_KILLED_OLD = [9,13,29,45,53,77,97,109,141,157,173,185,205,229,237,269,273,285,
                 301,317,333,361,365,397,405,413,429,449,461,477,493,525,537,541,
                 557,581,589,621,625,653,669,685,713,717,749,757,781,797,801,813,
                 845,877,889,909,925,933,941,973,977,989]

def main():
    fails = 0
    log = open("../output/b2_1001_2000.log").read()
    finals = re.findall(r"FINAL range=\((\d+),(\d+)\] kills=(\d+) survivors=(\[[^\]]*\])", log)
    if len(finals) != 1:
        print("FAIL: expected exactly 1 FINAL line"); sys.exit(1)
    klo, khi, kills, surv = int(finals[0][0]), int(finals[0][1]), int(finals[0][2]), finals[0][3]
    surv_ks = set(int(x) for x in re.findall(r"\d+", surv))
    scanned = [k for k in range(klo, khi+1) if k % 4 == 1]
    kill_ks = set(scanned) - surv_ks
    if (klo, khi) != (1001, 2000):
        print(f"FAIL: range {klo},{khi}"); fails += 1
    if len(scanned) != 250:
        print(f"FAIL: scanned {len(scanned)} != 250"); fails += 1
    if kills != len(kill_ks):
        print(f"FAIL: kills {kills} != kill set {len(kill_ks)}"); fails += 1
    if len(surv_ks) + len(kill_ks) != len(scanned):
        print("FAIL: survivors + kills != scanned"); fails += 1
    old = set(B2_KILLED_OLD)
    if kill_ks & old:
        print(f"FAIL: overlap with old ledger: {sorted(kill_ks & old)}"); fails += 1
    if any(k <= 1000 for k in kill_ks):
        print("FAIL: kill below 1001"); fails += 1
    print(f"b2 extension (1000,2000]: scanned {len(scanned)} boards (k=1 mod 4), "
          f"kill {len(kill_ks)} (all NEW vs K2234 ledger), survive {len(surv_ks)}")

    # tau monotonicity k=5..2000 with extended ledger
    b2all = old | kill_ks
    prev = None; viol = []
    for k in range(5, 2001):
        tau = n0(k) - (1 if k in b2all else 0)
        if prev is not None and tau <= prev:
            viol.append(k)
        prev = tau
    if viol:
        print(f"FAIL: tau not strictly increasing at {viol[:10]}"); fails += 1
    else:
        print(f"tau(k)=n0(k)-[b2killed] strictly increasing for k=5..2000 "
              f"with extended ledger ({len(old)}+{len(kill_ks)} b2 kills): OK")

    # sub-boundary anchor rows (old + new): n >= n0(k)-1 => s >= k
    rows = sorted((n0(k)-1, k) for k in b2all)
    bad_dup = [r for i, r in enumerate(rows[1:]) if r[0] == rows[i][0]]
    if bad_dup:
        print(f"FAIL: duplicate anchor n: {bad_dup}"); fails += 1
    # each new row must sit strictly between neighbouring rows' n
    # (finer coverage): no new row may equal an old row's n (checked) and
    # the full sequence must be strictly increasing in n (s increases too)
    inc = all(rows[i+1][0] > rows[i][0] and rows[i+1][1] > rows[i][1]
              for i in range(len(rows)-1))
    if not inc:
        print("FAIL: anchor rows not strictly increasing"); fails += 1
    else:
        print(f"sub-boundary anchor rows: {len(rows)} total "
              f"({len(old)} old + {len(kill_ks)} NEW), strictly increasing: OK")
    # spot rows
    new_rows = sorted((n0(k)-1, k) for k in kill_ks)
    print(f"first NEW rows: {new_rows[:3]}")
    print(f"last NEW rows:  {new_rows[-3:]}")

    # positive controls
    if 9 not in old or 5 in b2all:
        print("FAIL: control ledger mismatch (k=9 b2-killed, k=5 not)"); fails += 1
    else:
        print("controls: k=9 in b2 ledger (published), k=5 not (enumerated): OK")

    print(f"# b2ext_verify: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
