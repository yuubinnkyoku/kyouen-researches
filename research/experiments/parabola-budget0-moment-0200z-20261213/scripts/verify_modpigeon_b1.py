#!/usr/bin/env python3
# verify_modpigeon_b1.py — independent cross-check of the moment-constrained
# exact-accounting residue pigeonhole kills (0200z session, 2026-12-13).
#
# The JS scanner modpigeon_b1.mjs kills a budget-1 board (k, n_max(k)) at
# modulus q when NO residue distribution c of T (sum c_r = k, c_r <= B_r)
# satisfies all of:
#   (a) sum_r c_r * r       = S        (mod q)   [moment: S = sum(T)]
#   (b) sum_r c_r * r^2     = sum(t^2) (mod q)   [moment]
#   (c) tri[s] = ext[-s] + [s == sum(u) mod q] for all s   [exact accounting]
#       tri = 3-subset sum-residue counts (closed form in the JS scanner;
#       ELEMENT EXPANSION + itertools.combinations here), ext = B - c,
#       sum(u) = S*k(k-3)/2.
#
# This verifier uses a structurally different enumeration:
#   * small q: full enumeration of distributions by explicit recursion;
#   * (16,287) q=10/11: DP-pruned DFS (reimplemented here independently)
#     with element-expansion triple counts at the leaves;
#   * sanity: the three REAL saturated 4-sets on board(3) are checked at the
#     integer level (no enumeration): their actual distributions must pass
#     (a),(b),(c) at every q, and the exact accounting is verified directly
#     against the integer multisets.
import sys
from itertools import combinations
from math import comb

def n_max_b1(k):
    return (comb(k, 3) + k - 2) // 2

def moment_cands(k, n):
    D = k*k - 5*k + 8
    A = (k*k*(k-3)*(k-3))//4 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = (6*n)//(k*(k-3))
    out = []
    for S in range(0, Smax+1):
        num = N + 2*A*S*S
        if num % D == 0 and (num//D) % 2 == S % 2:
            out.append((S, num//D))
    return out

def board_counts(n, q):
    B = [0]*q
    for p in range(-n, n+1):
        B[p % q] += 1
    return B

def tri_counts_expansion(c, q):
    """3-subset sum-residue counts by explicit element expansion."""
    els = []
    for r in range(q):
        els.extend([r]*c[r])
    t = [0]*q
    for a, b, d in combinations(range(len(els)), 3):
        t[(els[a]+els[b]+els[d]) % q] += 1
    return t

def dist_ok(c, q, B, S, sq):
    Smod = S % q
    sqmod = sq % q
    sumod = sum(c[r]*r for r in range(q)) % q
    if sumod != Smod: return False
    sqm = sum(c[r]*(r*r) for r in range(q)) % q
    if sqm != sqmod: return False
    su = (S * k_user * (k_user-3) // 2) % q
    tri = tri_counts_expansion(c, q)
    for s in range(q):
        ext = B[(q-s) % q] - c[(q-s) % q]
        if tri[s] != ext + (1 if s == su else 0):
            return False
    return True

def count_feasible_full(k, n, q, cands):
    """Full enumeration (small q only)."""
    B = board_counts(n, q)
    assert sum(B) - k == comb(k, 3) - 1, "not budget-1"
    cnt = 0
    c = [0]*q
    def rec(idx, rem):
        nonlocal cnt
        if idx == q-1:
            if rem <= B[idx]:
                c[idx] = rem
                for (S, sq) in cands:
                    if dist_ok(c, q, B, S, sq):
                        cnt += 1
                c[idx] = 0
            return
        for v in range(0, min(rem, B[idx])+1):
            c[idx] = v
            rec(idx+1, rem-v)
        c[idx] = 0
    rec(0, k)
    return cnt

def count_feasible_pruned(k, n, q, cands):
    """DP-pruned enumeration with element-expansion tri counts at leaves."""
    B = board_counts(n, q)
    assert sum(B) - k == comb(k, 3) - 1, "not budget-1"
    # reach[idx][cnt] = set of (sm, sqm) achievable with residues idx..q-1
    reach = [None]*(q+1)
    reach[q] = [set() for _ in range(k+1)]
    reach[q][0].add((0, 0))
    for idx in range(q-1, -1, -1):
        reach[idx] = [set() for _ in range(k+1)]
        for cnt in range(k+1):
            cur = reach[idx][cnt]
            for v in range(0, min(cnt, B[idx])+1):
                tail = reach[idx+1][cnt-v]
                for (s1, s2) in tail:
                    cur.add(((s1 + v*idx) % q, (s2 + v*idx*idx) % q))
    cnt_total = 0
    c = [0]*q
    def rec(idx, cnt, sm, sqm):
        nonlocal cnt_total
        if idx == q:
            if cnt != k: return
            for (S, sq) in cands:
                if sm == S % q and sqm == sq % q and dist_ok(c, q, B, S, sq):
                    cnt_total += 1
            return
        cap = min(k-cnt, B[idx])
        for v in range(0, cap+1):
            ncnt = cnt+v
            nsm = (sm + v*idx) % q
            nsqm = (sqm + v*idx*idx) % q
            # prune: tail must reach the required (S, sq) residues for SOME cand
            need = any(((S % q - nsm) % q, (sq % q - nsqm) % q) in reach[idx+1][k-ncnt] for (S, sq) in cands)
            if not need: continue
            c[idx] = v
            rec(idx+1, ncnt, nsm, nsqm)
            c[idx] = 0
    rec(0, 0, 0, 0)
    return cnt_total

fails = 0
k_user = None  # set per case for dist_ok's sum(u)

# --- sanity 1: REAL saturated 4-sets on board(3), integer level ------------
board3 = list(range(-3, 4))
real_T = [(-3,-2,-1,3), (-3,-2,1,2), (-3,-1,1,2)]
for T in real_T:
    k, n = len(T), 3
    k_user = k
    S = sum(T); sq = sum(t*t for t in T)
    ext = [p for p in board3 if p not in T]
    triples = list(combinations(T, 3))
    u_sum_expected = S * k * (k-3) // 2
    # find the actual unused triple over all injections
    unused_sums = set()
    blocks = {p: [t for t in triples if sum(t) == -p] for p in ext}
    def inject(items, used=()):
        if not items:
            yield used; return
        p, rest = items[0], items[1:]
        for t in blocks[p]:
            if t not in used:
                yield from inject(rest, used + (t,))
    for inj in inject(sorted(ext)):
        unused = [t for t in triples if t not in inj]
        assert len(unused) == 1
        unused_sums.add(sum(unused[0]))
    ok1 = unused_sums == {u_sum_expected}
    if not ok1: fails += 1
    # exact accounting at every q, integer level
    bad_q = []
    for q in range(2, 13):
        B = board_counts(n, q)
        c = [0]*q
        for t in T: c[t % q] += 1
        if not dist_ok(c, q, B, S, sq):
            bad_q.append(q)
    if bad_q: fails += 1
    print(f"sanity T={T}: unused-sums={sorted(unused_sums)}=={u_sum_expected}:{ok1}, "
          f"exact-accounting all q=2..12: {'PASS' if not bad_q else 'FAIL at ' + str(bad_q)}")

# --- kill claims ------------------------------------------------------------
cases = [
    (8, 31, 8, 'full'),    # killed at q=8 (JS)
    (11, 87, 4, 'full'),   # killed at q=4
    (12, 115, 3, 'full'),  # killed at q=3
    (16, 287, 11, 'pruned'),  # killed at q=11
    (19, 493, 4, 'full'),  # killed at q=4
    (28, 1651, 2, 'full'), # killed at q=2
]
for k, n, q, mode in cases:
    k_user = k
    assert n == n_max_b1(k), f"k={k}: n mismatch"
    cands = moment_cands(k, n)
    if mode == 'full':
        cnt = count_feasible_full(k, n, q, cands)
    else:
        cnt = count_feasible_pruned(k, n, q, cands)
    ok = (cnt == 0)
    if not ok: fails += 1
    print(f"k={k} n={n} q={q}: python feasible={cnt} -> {'KILL confirmed' if ok else '*** NOT A KILL ***'} "
          f"(S-cands={cands})")

# --- consistency: (16,287) q=10 must have >=1 (JS found 1) ------------------
k_user = 16
cnt = count_feasible_pruned(16, 287, 10, moment_cands(16, 287))
ok = cnt >= 1
if not ok: fails += 1
print(f"consistency k=16 n=287 q=10: python feasible={cnt} (>=1: {ok})")

print(f"# verify_modpigeon_b1: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
