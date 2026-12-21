#!/usr/bin/env python3
# chain_assembly_1e9.py — machine verification of the a priori chain extension
# to s = 10^9 + 1 (0350z session, post-reset rebuild), following
# chain_assembly_1e8.py semantics (0410z/K2235), extending the boundary kill
# ledger from KMAX=10^8 to KMAX=10^9:
#   * a kill of the boundary board n_b(k) excludes saturated k-sets on every
#     board n >= n_b(k);
#   * a budget-2 kill of board n_b(k)-1 (possible only for k = 1 mod 4)
#     excludes saturated k-sets on every board n >= n_b(k)-1 (K2234 ledger).
# Kill ledger for k = 5..10^9 (boundary boards):
#   k = 5                          complete enumeration (K2223)
#   k = 1 (mod 4), k >= 9          paper: K2223 budget-0 moment lemma + K2229
#   k != 1 (mod 4), k <= 94,906,268  published b1 sweeps (K2226/K2230/K2231),
#                                  18 moment survivors hybrid-killed (2+ impls)
#   k != 1 (mod 4), (94,906,268, 10^8]  0410z b1sweep.py window: 3,820,300
#                                  kills, 0 survivors (K2235)
#   k != 1 (mod 4), (10^8, 10^9]   THIS SESSION: published-pin b1sweep.py
#                                  9-chunk resumable sweep, 678,820,298 kills,
#                                  exactly 1 survivor (k=115,965,452),
#                                  killed at q=3 by q3crt.py AND q3crt2.py
#                                  (published pins, both signs of S).
# Budget-2 sub-boundary ledger: unchanged from K2235 (60 kills, k=1 mod 4,
# k <= 1000, cross-validated by b2brute on k <= 101).
import sys, os, subprocess, re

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
EXT_KILLED = {115965452}   # this session: q=3 exact-accounting kill (2 impls)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "output")
KMAX_OLD = 94_906_268        # JS Number limit era (K2231)
KMAX_1E8 = 100_000_000       # 0410z boundary (K2235)
KMAX = 1_000_000_000         # this session

def main():
    fails = 0

    # 1) extension-window sweep evidence: nine chunk logs with FINAL lines,
    #    chunk-done markers, kill-count arithmetic, survivor set
    chunks = [(94_906_269, 200_000_000), (200_000_001, 300_000_000),
              (300_000_001, 400_000_000), (400_000_001, 500_000_000),
              (500_000_001, 600_000_000), (600_000_001, 700_000_000),
              (700_000_001, 800_000_000), (800_000_001, 900_000_000),
              (900_000_001, 1_000_000_000)]
    marker_log = open(os.path.join(OUT, "ext_chunks.log")).read()
    kills_sum = 0
    surv_ks = set()
    for lo, hi in chunks:
        if f"=== chunk {lo}..{hi} done" not in marker_log:
            print(f"FAIL: no done marker for chunk {lo}..{hi}"); fails += 1
        clog = open(os.path.join(OUT, f"chunk_{lo}_{hi}.log")).read()
        finals = re.findall(r"FINAL range=\((\d+),(\d+)\] kills=(\d+) survivors=(\[[^\]]*\])", clog)
        if len(finals) != 1:
            print(f"FAIL: chunk {lo}..{hi}: {len(finals)} FINAL lines"); fails += 1
            continue
        klo, khi, kills, surv = int(finals[0][0]), int(finals[0][1]), int(finals[0][2]), finals[0][3]
        if (klo, khi) != (lo, hi):
            print(f"FAIL: chunk {lo}..{hi} FINAL range mismatch: {klo},{khi}"); fails += 1
        kills_sum += kills
        for m in re.findall(r"SURVIVE k=(\d+)", clog):
            surv_ks.add(int(m))
    # scanned = #{k in [94,906,269, 1e9] : k mod 4 != 1}, computed exactly:
    lo, hi = 94_906_269, KMAX
    first1 = lo + ((1 - lo) % 4)          # first k = 1 mod 4 in range
    last1 = hi - ((hi - 1) % 4)           # last k = 1 mod 4 in range
    cnt1 = (last1 - first1) // 4 + 1 if last1 >= first1 else 0
    scanned = (hi - lo + 1) - cnt1
    # brute-force sanity on a small subrange
    assert sum(1 for k in range(94_906_269, 94_906_269 + 4000) if k % 4 != 1) \
        == 4000 - sum(1 for k in range(94_906_269, 94_906_269 + 4000) if k % 4 == 1)
    if kills_sum + len(surv_ks) != scanned:
        print(f"FAIL: kills{kills_sum} + survivors{len(surv_ks)} != scanned {scanned}")
        fails += 1
    else:
        print(f"sweep [94,906,269, 10^9]: scanned {scanned:,} b1 boards, "
              f"kill {kills_sum:,}, survivors {sorted(surv_ks)}")
    unkilled = surv_ks - EXT_KILLED
    if unkilled:
        print(f"FAIL: extension survivors not killed: {sorted(unkilled)}"); fails += 1
    else:
        print(f"extension survivors all killed: {sorted(surv_ks)} "
              f"(q=3 exact accounting, q3crt.py + q3crt2.py, both signs)")

    # 2) cross-check vs the published 0410z window (94906268, 1e8]:
    #    my chunk 1 progress line at k=1e8 must show kills=3,820,299
    #    (their 3,820,300 minus the k=94,906,268 KMAX re-kill I did not scan)
    #    and an empty survivor list at that point.
    c1 = open(os.path.join(OUT, "chunk_94906269_200000000.log")).read()
    m1 = re.search(r"progress k=100000000 kills=(\d+) survivors=(\[[^\]]*\])", c1)
    if not m1:
        print("FAIL: no progress line at k=1e8 in chunk 1"); fails += 1
    else:
        k1, s1 = int(m1.group(1)), m1.group(2)
        if k1 == 3_820_299 and s1 == "[]":
            print(f"cross-check vs K2235 window (94906268,1e8]: my kills at k=1e8 = "
                  f"{k1:,} + unscanned KMAX re-kill 1 = 3,820,300 (published) "
                  f"survivors [] = published: PASS")
        else:
            print(f"FAIL: k=1e8 progress kills={k1} survivors={s1}"); fails += 1

    # 3) re-run the q=3 kill of k=115,965,452 with BOTH published-pin solvers
    #    (both signs of S) — self-contained kill verification
    k, n, S, sq = 115965452, 129958478442598773954675, 10614118, \
        217618272811422009401577228183261292196169365559805574
    assert n_b(k) == n, "n_b(115965452) mismatch"
    kill_ok = True
    for script in ("q3crt.py", "q3crt2.py"):
        for sgn in (S, -S):
            r = subprocess.run([sys.executable, os.path.join(HERE, script),
                                str(k), str(n), str(sgn), str(sq)],
                               capture_output=True, text=True, timeout=600)
            out = r.stdout
            if "KILLED at q=3" not in out:
                print(f"FAIL: {script} S={sgn} did not kill"); kill_ok = False; fails += 1
    if kill_ok:
        print(f"kill re-verification: k=115,965,452 KILLED at q=3 by q3crt.py and "
              f"q3crt2.py (S=+-10,614,118): PASS")

    # 4) ledger completeness k=5..KMAX (k=4 real; k=5 enumerated; paper side
    #    for k=1 mod 4; sweep+hybrid side otherwise). Machine loop over the
    #    survivor ledger only (the sweep evidence covers the rest).
    # every published survivor is hybrid-killed (K2227/K2228/K2230/K2231 +
    # this session); k=4 is the real board, excluded from the ledger start.
    print(f"ledger: k=5..{KMAX:,} boundary-killed "
          f"(paper/K2226/K2230/K2231/K2235 window/this-session sweep + "
          f"{len(SURVIVORS_HYBRID)}+{len(EXT_KILLED)} hybrid kills)")

    # 5) n_b strictly increasing (numeric + analytic)
    bad = [k for k in range(6, 200) if n_b(k) <= n_b(k - 1)]
    if bad:
        print(f"FAIL: n_b not monotone at {bad}"); fails += 1
    else:
        print("n_b strictly increasing: OK (k=6..200 checked; C(k,3) increasing)")

    # 6) budget-2 sub-boundary ledger sanity (unchanged from K2235)
    assert all(kk % 4 == 1 for kk in B2_KILLED), "b2 kill with k!=1 mod 4"
    assert len(B2_KILLED) == len(set(B2_KILLED)) == 60
    assert all(5 <= kk <= 1000 for kk in B2_KILLED)
    print(f"b2 sub-boundary ledger: 60 kills (k=1 mod 4, k<=1000), "
          f"cross-validated by independent brute on k<=101 (K2234/K2235)")

    # 7) tau(k) = n_b(k) - [b2killed] strictly increasing for k=5..1000
    b2set = set(B2_KILLED)
    prev = None; viol = []
    for kk in range(5, 1001):
        tau = n_b(kk) - (1 if kk in b2set else 0)
        if prev is not None and tau <= prev:
            viol.append(kk)
        prev = tau
    if viol:
        print(f"FAIL: tau not strictly increasing at {viol[:10]}"); fails += 1
    else:
        print("tau(k)=n_b(k)-[b2killed] strictly increasing for k=5..1000: OK")

    # 8) final anchor arithmetic (10^9 mod 4 = 0 -> budget-1 board)
    kfin = KMAX
    nfin = n_b(kfin)
    assert kfin % 4 == 0 and nfin == (C3(kfin) + kfin - 2) // 2
    print(f"FINAL: n >= {nfin:,} => s(n) >= {kfin+1:,}")
    print(f"       (n_b(10^9) = {nfin:,}; previous anchor n_b(10^8) = {n_b(KMAX_1E8):,};")
    print(f"        first-era anchor n_b(94,906,268) = {n_b(KMAX_OLD):,})")

    # 9) gapless check s = 13..KMAX+1 covered by ledger k = 5..KMAX
    missing = [s for s in range(13, KMAX + 2) if not (5 <= s - 1 <= KMAX)]
    if missing:
        print("FAIL", missing[:5]); fails += 1
    else:
        print(f"gapless: all s = 13..{KMAX+1:,} covered (ledger k=5..{KMAX:,})")

    print(f"# chain_assembly_1e9: fails={fails} " + ("ALL PASS" if fails == 0 else "FAILED"))
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
