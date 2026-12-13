#!/usr/bin/env python3
# chain_ext.py — self-contained ledger + chain assembly for k = 5..K_MAX.
#
# Kill ledger (each entry re-derived HERE, no trust in external logs):
#   * k = 4            : NOT killed (real saturated 4-sets exist on board(3)).
#   * k = 1 (mod 4)    : budget-0 boundary board n_max(k): moment integrality
#                        sum(t^2) = 2n(n+1)(2n+1) / (3*D), D = k^2-5k+8
#                        is NOT an integer  ->  KILL  (K2223 argument, all k).
#   * k != 1 (mod 4)   : budget-1 boundary board n_max(k): moment candidates
#                        (congruence 2A*S^2 = -2N mod D, Tonelli-Shanks+CRT),
#                        then q=2 cubic reduction, then q=3 tri[1]-cubic
#                        (q3_feasible_tri1, validated vs brute force).
#                        moment KILL / q2 KILL / q3 KILL  ->  KILL.
#
# Chain argument (K2227 section 4, verified there for k<=40; here generalized):
#   Column C(k) = (n_max(k), k+1) claims: n >= n_max(k)  ->  s(n) >= k+1.
#   Proof: a saturated j-set at n >= n_max(k) needs j <= k (else n > n_max(j)
#   is pigeonhole-forbidden); for j < k, n >= n_max(k) > n_max(j) is likewise
#   forbidden; for j = k only n = n_max(k) remains, which the ledger kills.
#   With C(k) for EVERY k in 5..K_MAX the bound is step-free:
#     n in [n_max(k), n_max(k+1))  ->  s(n) >= k+1.
import sys
sys.path.insert(0, ".")
from b1ext2 import n_b, moment_cands, q2_feasible, q3_feasible_tri1
import time

K_MAX = 10**6

# five exceptional boards where moment/q2/q3 alone do not kill; each is killed
# by a stronger method re-derived HERE (not trusted from logs):
#   k=5  n=7   : complete enumeration of C(15,5)=3003 (0 saturated)
#   k=8  n=31  : hybrid q=8   (MITM, indep_hybrid engine)
#   k=11 n=87  : hybrid q=4
#   k=16 n=287 : hybrid q=11
#   k=19 n=493 : hybrid q=4
HYBRID_KILL_Q = {8: 8, 11: 4, 16: 11, 19: 4}

def n_max(k):
    return (k*(k-1)*(k-2)//6 + k - 1)//2

def budget0_kill(k, n):
    """k = 1 mod 4: moment integrality kill (K2223)."""
    D = k*k - 5*k + 8
    num = 2*n*(n+1)*(2*n+1)
    return num % (3*D) != 0

def enum_kill_k5():
    """k=5 n=7: complete enumeration. A saturated 5-set is 'safe' (no zero-sum
    4-subset) and every exterior point blocked by some triple summing to -p."""
    from itertools import combinations
    board = list(range(-7, 8))
    sat = 0
    for T in combinations(board, 5):
        T = list(T)
        if not all(sum(q4) != 0 for q4 in combinations(T, 4)):
            continue
        tset = set(T)
        sat_ok = True
        for p in board:
            if p in tset: continue
            if not any(sum(t3) == -p for t3 in combinations(T, 3)):
                sat_ok = False; break
        if sat_ok: sat += 1
    return sat == 0

def hybrid_kill(k, n, q):
    """k in HYBRID_KILL_Q: MITM hybrid at the kill q; 0 feasible -> KILL."""
    src = open("indep_hybrid.py").read()
    head = src.split("# ---------- 1.")[0]
    ns = {}
    exec(head, ns)
    tot = 0
    for (S, sq) in ns['moment_cands'](k, n):
        cpos, _ = ns['count_feasible_mitm'](k, n, q, S, sq)
        tot += cpos
        if S != 0:
            cmn, _ = ns['count_feasible_mitm'](k, n, q, -S, sq)
            tot += cmn
    return tot == 0

def main():
    t0 = time.time()
    kills = 0
    survivors = []
    b0_checked = b1_checked = 0
    # exceptional boards first (stronger kill methods, re-derived here)
    t0 = time.time()
    assert enum_kill_k5(), "k=5 enumeration: saturated set found?!"
    kills += 1
    print(f"# k=5 n=7: complete-enumeration KILL re-derived [{time.time()-t0:.1f}s]")
    for k, q in sorted(HYBRID_KILL_Q.items()):
        t0 = time.time()
        n = n_max(k)
        assert hybrid_kill(k, n, q), f"k={k}: hybrid q={q} NOT killed?!"
        kills += 1
        print(f"# k={k} n={n}: hybrid q={q} KILL re-derived [{time.time()-t0:.1f}s]")
    t0 = time.time()
    for k in range(5, K_MAX+1):
        if k == 5 or k in HYBRID_KILL_Q:
            continue    # already killed above by stronger methods
        n = n_max(k)
        assert n == n_b(k), f"n_max != n_b at k={k}"
        if k % 4 == 1:
            b0_checked += 1
            if budget0_kill(k, n):
                kills += 1
            else:
                survivors.append((k, n, "budget0-INTEGER"))
        else:
            b1_checked += 1
            D = k*k - 5*k + 8
            A = k*k*(k-3)*(k-3)//4 - (k-2)
            N = n*(n+1)*(2*n+1)//3
            from math import gcd
            a = (2*A) % D; b = (-2*N) % D; g = gcd(a, D)
            if b % g != 0:
                kills += 1; continue          # gcd kill
            cands = moment_cands(k, n, D, A, N)
            if not cands:
                kills += 1; continue          # moment kill
            if not any(q2_feasible(k, n, S, sq) for (S, sq) in cands):
                kills += 1; continue          # q=2 kill
            if all(not q3_feasible_tri1(k, n, S, sq) for (S, sq) in cands):
                kills += 1; continue          # q=3 kill
            survivors.append((k, n, f"OPEN cands={cands}"))
    print(f"# ledger k=5..{K_MAX}: kills={kills} survivors={len(survivors)} "
          f"(budget0 checked {b0_checked}, budget1 checked {b1_checked}) "
          f"[{time.time()-t0:.1f}s]")
    for (k, n, why) in survivors:
        print(f"# SURVIVOR k={k} n={n}: {why}")
    if survivors:
        print("# chain NOT step-free: survivors above block columns")
        sys.exit(1)
    # step-free chain: column C(k) needs only the k-boundary kill (argument above)
    print("# every k in 5..%d killed at its boundary n_max(k) -> chain step-free:" % K_MAX)
    print("#   n in [n_max(k), n_max(k+1))  ->  s(n) >= k+1   for all 5 <= k <= %d" % K_MAX)
    nK = n_max(K_MAX)
    nK1 = n_max(K_MAX+1)
    print(f"# in particular: n >= {nK}  ->  s(n) >= {K_MAX+1}   (until n_max({K_MAX+1})={nK1})")
    # budget-0 is unbounded (K2223): for k = 1 mod 4 beyond K_MAX the columns
    # still hold, so the chain continues on that subsequence without end:
    k1 = K_MAX + ((1 - K_MAX) % 4)     # smallest k = 1 mod 4 above K_MAX
    print(f"# budget-0 subsequence continues unbounded: next column k={k1}, "
          f"n >= {n_max(k1)} -> s(n) >= {k1+1}, etc. (K2223, all k = 1 mod 4)")
    sys.exit(0)

if __name__ == "__main__":
    main()
