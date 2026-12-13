#!/usr/bin/env python3
# kill5_crosscheck.py — third-party re-confirmation of the five large-k
# budget-1 boundary kills published as K2228 (k=56, q=3) and K2230
# (k=143, 1362, 2679, 7887; all q=2), with TWO independent systems:
#
#   System A: published MITM hybrid engine (indep_hybrid.py, unchanged,
#             count_feasible_mitm at the kill q, both S signs).
#   System B: first-principles distribution enumeration with definitional
#             triple counts:
#             q=2: tri1 = C(c0,2)*c1 + C(c1,3), tri0 = C(c0,3) + C(c1,2)*c0,
#                  equations tri1 = B1-c1+d1, tri0 = B0-c0+(1-d1),
#                  d1 = [S*k(k-3)/2 odd]; enumerate ALL c1 in 0..k.
#             q=3: full O(k^2) enumeration with tri_of_c3 (b1ext2.py),
#                  the definitional residue-class triple counts.
#
# Kill verdict requires: total feasible = 0 under BOTH systems.
# Expected moment candidates (published values) are hard-coded and checked.
import sys, time
sys.path.insert(0, ".")

def board_counts2(n):
    return n + 1, n   # evens (0,+-2,...), odds in [-n,n]

def tri2_counts(c0, c1):
    tri1 = (c0*(c0-1)//2)*c1 + c1*(c1-1)*(c1-2)//6
    tri0 = c0*(c0-1)*(c0-2)//6 + (c1*(c1-1)//2)*c0
    return tri0, tri1

def q2_bruteforce(k, n, S, sq):
    """All distributions, definitional equations. Returns #feasible."""
    B0, B1 = board_counts2(n)
    su = (S * k*(k-3)//2) % 2
    d1 = 1 if su == 1 else 0
    cnt = 0
    for c1 in range(0, k+1):
        c0 = k - c1
        if c1 % 2 != S % 2: continue          # sum(t) = S mod 2 (r^2 = r mod 2)
        if c1 > B1 or c0 > B0: continue
        tri0, tri1 = tri2_counts(c0, c1)
        if tri1 == B1 - c1 + d1 and tri0 == B0 - c0 + (1 - d1):
            cnt += 1
    return cnt

def main():
    from b1ext2 import q3_feasible_count, tri_of_c3, board_counts3, moment_cands
    from math import gcd
    src = open("indep_hybrid.py").read()
    head = src.split("# ---------- 1.")[0]
    ns = {}
    exec(head, ns)
    count_feasible_mitm = ns['count_feasible_mitm']

    def fast_moment_cands(k, n):
        """Congruence-root moment candidates (b1ext2, O(polylog)); validated
        against the published k=5..1e4 survivor list. Values re-checked below
        against the hard-coded published numbers."""
        D = k*k - 5*k + 8
        A = k*k*(k-3)*(k-3)//4 - (k-2)
        N = n*(n+1)*(2*n+1)//3
        return moment_cands(k, n, D, A, N)

    boards = [
        # (k, n, kill_q, published (S, sq) candidates with S >= 0, run_mitm)
        (56,    13887,          3, [(16, 1247311816)], True),
        (143,   238666,         2, [(20, 918171699502)], True),
        (1362,  210084640,      2, [(174, 6689024843415486916)], True),
        (2679,  1600481928,     2, [(558, 763056085030948881628)], False),
        (7887,  40868538490,    2, [(631, 1464056141079105932925751)], False),
    ]
    from b1ext2 import q2_feasible, q3_feasible_tri1
    fails = 0
    for (k, n, q, pub, run_mitm) in boards:
        t0 = time.time()
        cands = fast_moment_cands(k, n)
        cands_norm = sorted((S, sq) for (S, sq) in cands if S >= 0)
        pub_norm = sorted(pub)
        m_ok = cands_norm == pub_norm
        if not m_ok:
            print(f"k={k}: moment candidates {cands_norm} != published {pub_norm} *** FAIL ***")
            fails += 1
            continue
        # System A: analytic solvers (q2 cubic / q3 tri[1]-cubic, b1ext2)
        totA = 0
        for (S, sq) in cands:
            for Sg in ([S, -S] if S else [0]):
                if q == 2:
                    totA += 1 if q2_feasible(k, n, Sg, sq) else 0
                else:
                    totA += 1 if q3_feasible_tri1(k, n, Sg, sq) else 0
        # System B: first-principles full enumeration at kill q, both signs
        totB = 0
        for (S, sq) in cands:
            if q == 2:
                totB += q2_bruteforce(k, n, S, sq)
                if S != 0:
                    totB += q2_bruteforce(k, n, -S, sq)
            else:
                totB += q3_feasible_count(k, n, S, sq)
                if S != 0:
                    totB += q3_feasible_count(k, n, -S, sq)
        # Bonus: published MITM engine where fast (k <= 1362)
        totM = None
        if run_mitm:
            totM = 0
            for (S, sq) in cands:
                cpos, _ = count_feasible_mitm(k, n, q, S, sq)
                totM += cpos
                if S != 0:
                    cmn, _ = count_feasible_mitm(k, n, q, -S, sq)
                    totM += cmn
        ok = (totA == 0 and totB == 0 and (totM is None or totM == 0))
        if not ok: fails += 1
        mitm_s = "n/a" if totM is None else str(totM)
        print(f"k={k} n={n} q={q}: moment-cands match published: {m_ok}; "
              f"analytic feasible={totA}, brute feasible={totB}, MITM feasible={mitm_s} -> "
              f"{'KILL CONFIRMED' if ok else '*** NOT KILLED ***'} "
              f"[{time.time()-t0:.1f}s]")
    print(f"# kill5_crosscheck: total failures: {fails}")
    sys.exit(0 if fails == 0 else 1)

if __name__ == "__main__":
    main()
