#!/usr/bin/env python3
# verify_b1moment.py — independent cross-check of the budget-1 moment lemma
# and its kill/survivor claims (0200z session, 2026-12-13).
#
# Lemma (paper): on a budget-1 board (#ext = C(k,3)-1), saturation forces an
# injection ext->triples leaving ONE unused triple u, and for EVERY injection:
#   sum(u) = S * k(k-3)/2
#   sum(t^2) = 2n(n+1)(2n+1)/(3D) + 2*S^2*(k^2(k-3)^2/4 - (k-2))/D,  D = k^2-5k+8
# with |S| <= 6n/(k(k-3)). No valid integer S => board killed.
#
# This verifier re-derives everything with Python big ints, structurally
# independent of the JS scanner, and additionally:
#   * enumerates ALL injections for the real saturated 4-sets on board(3)
#     and checks the lemma's invariants on each;
#   * brute-forces board(12) k=6 completely (177,100 subsets) to confirm the
#     moment kill (JS already did k=7 n=20 completely: 22,481,940 subsets).
import sys
from itertools import combinations
from math import comb

def n_max_budget1(k):
    # largest n with (2n+1)-k <= C(k,3)-1  (budget-1); exists iff k != 1 mod 4
    assert (comb(k, 3) + k - 1) % 2 == 1, "k = 1 mod 4 -> budget-0 board"
    return (comb(k, 3) + k - 2) // 2

def moment_scan(k, n):
    """Return list of (S, sumsq) candidates passing integrality."""
    D = k*k - 5*k + 8
    A = (k*k*(k-3)*(k-3))//4 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = (6*n)//(k*(k-3))
    out = []
    for S in range(-Smax, Smax+1):
        num = N + 2*A*S*S
        if num % D == 0:
            out.append((S, num//D))
    return out

fails = 0

# --- 1. kill claims: no integer S in range -------------------------------
kill_claims = {
    6: 12, 7: 20, 10: 64, 14: 188, 15: 234, 18: 416, 20: 579, 22: 780,
    23: 896, 24: 1023, 26: 1312, 27: 1475, 30: 2044, 31: 2262, 32: 2495,
    34: 3008, 35: 3289, 36: 3587, 38: 4236, 39: 4588, 40: 4959,
}
for k, n in sorted(kill_claims.items()):
    assert n == n_max_budget1(k), f"k={k}: n mismatch"
    cands = moment_scan(k, n)
    ok = (len(cands) == 0)
    if not ok: fails += 1
    print(f"k={k} n={n}: python candidates={cands} -> {'KILL confirmed' if ok else '*** NOT A KILL ***'}")

# --- 2. parity kill (integrality passes, parity t^2 = t mod 2 fails) -------
for k in (232,):
    n = n_max_budget1(k)
    cands = moment_scan(k, n)
    ok = all((sq % 2) != ((S % 2)) for S, sq in cands) and len(cands) > 0
    if not ok: fails += 1
    print(f"k={k} n={n}: parity-kill candidates={cands} -> {'parity KILL confirmed' if ok else '*** MISMATCH ***'}")

# --- 2b. k=7887: integrality+parity SURVIVOR (S=+-631; the v1 JS scanner
# falsely parity-killed it via Number conversion of a >2^53 sumsq — the fixed
# scanner and this verifier agree it survives) -----------------------------
k = 7887; n = n_max_budget1(k)
cands = moment_scan(k, n)
ok = sorted(cands) == [(-631, 1464056141079105932925751), (631, 1464056141079105932925751)]
if not ok: fails += 1
print(f"k={k} n={n}: survivor candidates={cands} -> {'SURVIVOR confirmed' if ok else '*** MISMATCH ***'}")

# --- 3. survivor claims ---------------------------------------------------
survivor_claims = {
    8:   (31,    {(-4, 1696), (0, 1302), (4, 1696)}),
    11:  (87,    {(-3, 12539), (3, 12539)}),
    12:  (115,   {(0, 22330)}),
    16:  (287,   {(0, 172200)}),
    19:  (493,   {(-3, 586373), (3, 586373)}),
    28:  (1651,  {(-1, 9211801), (1, 9211801)}),
}
for k, (n, exp) in sorted(survivor_claims.items()):
    assert n == n_max_budget1(k), f"k={k}: n mismatch"
    got = set(moment_scan(k, n))
    ok = (got == exp)
    if not ok: fails += 1
    print(f"k={k} n={n}: survivor S-candidates match: {ok} ({sorted(got)})")

# --- 4. lemma invariants on REAL saturated 4-sets on board(3) ------------
board3 = list(range(-3, 4))
real_T = [(-3,-2,-1,3), (-3,-2,1,2), (-3,-1,1,2)]
for T in real_T:
    k, n = len(T), 3
    S = sum(T); sq = sum(t*t for t in T)
    ext = [p for p in board3 if p not in T]
    triples = list(combinations(T, 3))
    # enumerate all injections ext -> triples with sum(tau) = -p
    # (each exterior point's blocking triples)
    blocks = {p: [tau for tau in triples if sum(tau) == -p] for p in ext}
    if any(len(v) == 0 for v in blocks.values()):
        fails += 1; print(f"T={T}: exterior point not blocked?!"); continue
    # all injections (product)
    def injections(items, chosen=(), used=()):
        if not items:
            yield chosen; return
        p, rest = items[0], items[1:]
        for tau in blocks[p]:
            if tau not in used:
                yield from injections(rest, chosen + (tau,), used + (tau,))
    unused_sums = set()
    for inj in injections(sorted(ext)):
        used = set(inj)
        unused = [tau for tau in triples if tau not in used]
        assert len(unused) == 1
        unused_sums.add(sum(unused[0]))
    # lemma: every injection's unused triple has the same sum S*k(k-3)/2
    pred = S * k * (k-3) // 2
    ok = unused_sums == {pred}
    if not ok: fails += 1
    # lemma: sum(t^2) matches the formula
    D = k*k - 5*k + 8
    A = (k*k*(k-3)*(k-3))//4 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    sq_pred = (N + 2*A*S*S) // D
    ok2 = ((N + 2*A*S*S) % D == 0) and sq_pred == sq
    if not ok2: fails += 1
    print(f"T={T}: S={S} sq={sq}: unused-sums={sorted(unused_sums)} pred={pred} "
          f"({'OK' if ok else '*** FAIL ***'}) sumsq-pred={sq_pred} ({'OK' if ok2 else '*** FAIL ***'})")

# --- 5. brute force: no saturated 6-set on board(12) ----------------------
n = 12; k = 6
board = list(range(-n, n+1))
found = 0; checked = 0
for T in combinations(board, k):
    checked += 1
    if any(sum(q) == 0 for q in combinations(T, 4)):
        continue
    inT = set(T)
    tsums = {sum(c) for c in combinations(T, 3)}
    if all((-p) in tsums for p in board if p not in inT):
        found += 1
print(f"brute force k={k} n={n}: checked={checked} saturated-found={found} "
      f"({'OK (kill confirmed)' if found == 0 else '*** CONTRADICTION ***'})")
if found: fails += 1

print(f"# verify_b1moment: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
