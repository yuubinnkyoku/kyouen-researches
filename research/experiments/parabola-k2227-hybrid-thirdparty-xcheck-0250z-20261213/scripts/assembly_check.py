#!/usr/bin/env python3
# assembly_check.py — independent verification of the K2227 assembly claims:
#   (A) "5<=k<=40: no saturated k-set on the naive-pigeonhole boundary board
#        n_max(k), except k=4 (where real sets exist)"
#   (B) the a priori chain table (n >= X -> s(n) >= B) of K2227 section 4.
#
# Kill sources verified HERE with own arithmetic/implementations:
#   * k=5 n=7: complete enumeration of C(15,5)=3003 subsets (safe+saturated).
#   * budget-0 boards (k=1 mod 4): moment integrality (own formula).
#   * budget-1 boards (k!=1 mod 4): moment candidates (own formula); the six
#     survivors (k=8,11,12,16,19,28) are killed by the hybrid, verified by
#     indep_hybrid.py (this script re-runs those six counts as well).
#   * sub-boundary residue kills: K2224 inequality ext[r] <= tri[(q-r)%q]
#     applied with OWN implementation (MITM + Kronecker/Newton tri).
# The published residue kill list (K2224/K2225) is used ONLY to select which
# (k,n,q) triples to re-verify; every chain-relevant one is re-verified here.
import sys
from itertools import combinations

src = open("indep_hybrid.py").read()
head = src.split("# ---------- 1.")[0]
ns = {}
exec(head, ns)
tri_newton = ns['tri_newton']
board_counts = ns['board_counts']
half_vectors = ns['half_vectors']
half_key = ns['half_key']
moment_cands = ns['moment_cands']

def n_max(k):
    return (k*(k-1)*(k-2)//6 + k - 1)//2

def count_feasible_ineq(k, n, q):
    """K2224 inequality-only residue pigeonhole, own MITM implementation.
    Returns #distributions c (sum=k, caps) with ext[r] <= tri[(q-r)%q] for all r."""
    B = board_counts(n, q)
    half = q//2
    Avecs = half_vectors(0, half, B[:half], k)
    Bvecs = half_vectors(half, q, B[half:], k)
    idxA = {}
    for v in Avecs:
        idxA.setdefault(v[0] if False else sum(v), []).append(v)
    cnt = 0
    for vb in Bvecs:
        for va in idxA.get(k - sum(vb), ()):
            c = va + vb
            tri = tri_newton(c, q)
            ok = True
            for r in range(q):
                if B[r] - c[r] > tri[(q - r) % q]:
                    ok = False; break
            if ok: cnt += 1
    return cnt

fails = 0

# ---------- (A0) k=5 n=7 complete enumeration ----------
print("=== k=5 n=7 complete enumeration (C(15,5)=3003) ===")
board = list(range(-7, 8))
sat = 0; safe_cnt = 0
for T in combinations(board, 5):
    T = list(T)
    # safe: no 4-subset with sum 0
    safe = all(sum(q4) != 0 for q4 in combinations(T, 4))
    if not safe: continue
    safe_cnt += 1
    # saturated: every exterior point blocked by some triple with sum = -p
    tset = set(T)
    sat_ok = True
    for p in board:
        if p in tset: continue
        if not any(sum(t3) == -p for t3 in combinations(T, 3)):
            sat_ok = False; break
    if sat_ok: sat += 1
print(f"safe 5-sets: {safe_cnt} (published: 2244), saturated: {sat} (published: 0)")
if safe_cnt != 2244 or sat != 0: fails += 1

# ---------- (A1) budget-0 moment integrality, k=1 mod 4, 9<=k<=37 ----------
print("=== budget-0 boards k=1 mod 4, 9<=k<=37: own moment integrality ===")
for k in range(9, 38, 4):
    n = n_max(k)
    assert 2*n+1-k == k*(k-1)*(k-2)//6, "not budget-0"
    D = k*k-5*k+8
    num = 2*n*(n+1)*(2*n+1)
    ok = (num % (3*D) != 0)
    print(f"k={k} n={n}: sum(t^2)=2n(n+1)(2n+1)/(3*{D}) -> "
          f"{'KILL (non-integer)' if ok else 'INTEGER (survives)'}")
    if not ok: fails += 1

# ---------- (A2) budget-1 moment candidates, k!=1 mod 4, 6<=k<=40 ----------
print("=== budget-1 boards k!=1 mod 4, 6<=k<=40: own moment candidates ===")
b1_survivors = []
for k in range(6, 41):
    if k % 4 == 1: continue
    n = n_max(k)
    assert 2*n+1-k == k*(k-1)*(k-2)//6 - 1, "not budget-1"
    cands = moment_cands(k, n)
    if cands:
        b1_survivors.append((k, n, cands))
        print(f"k={k} n={n}: moment SURVIVES with S-cands {cands}")
    else:
        print(f"k={k} n={n}: moment KILL (no S candidate)")
expected_survivors = [(8,31),(11,87),(12,115),(16,287),(19,493),(28,1651)]
got = [(k,n) for (k,n,c) in b1_survivors]
print(f"budget-1 moment survivors k<=40: {got}")
if got != expected_survivors: fails += 1

# ---------- (A3) the six hybrid kills (re-run of indep counts, kill q only) ===
print("=== six hybrid boards: independent kill re-confirmation ===")
kill_q = {8:8, 11:4, 12:3, 16:11, 19:4, 28:2}
for k, q in kill_q.items():
    n = n_max(k)
    tot = 0
    for (S, sq) in moment_cands(k, n):
        cpos, _ = ns['count_feasible_mitm'](k, n, q, S, sq)
        tot += cpos
        if S != 0:
            cmn, _ = ns['count_feasible_mitm'](k, n, q, -S, sq)
            tot += cmn
    ok = tot == 0
    print(f"k={k} n={n} q={q}: indep feasible={tot} -> {'KILL confirmed' if ok else '*** NOT KILLED ***'}")
    if not ok: fails += 1

# ---------- (A4) sub-boundary residue kills: own inequality implementation ===
print("=== sub-boundary residue kills: own K2224-inequality re-verification ===")
sub_kills = [
    (13, 148, 2), (14, 187, 6), (15, 233, 2),
    (17, 346, 2), (17, 347, 2),
    (20, 578, 9),
    (21, 673, 2), (21, 674, 2),
    (23, 895, 2), (24, 1022, 3), (25, 1161, 2),
    (27, 1474, 2), (29, 1840, 3), (30, 2043, 3),
]
for (k, n, q) in sub_kills:
    cnt = count_feasible_ineq(k, n, q)
    ok = cnt == 0
    print(f"k={k} n={n} q={q}: indep inequality feasible={cnt} -> "
          f"{'KILL confirmed' if ok else '*** NOT KILLED ***'}")
    if not ok: fails += 1

# ---------- (B) chain table ----------
print("=== a priori chain table verification ===")
# kill sets per k (n values where saturated k-set is impossible), assembled
# from the sources verified above (A0-A4) + boundary kills (A1/A2).
kills = {
    5: {7}, 6: {12}, 7: {20}, 8: {31}, 9: {46}, 10: {64}, 11: {87},
    12: {115}, 13: {148, 149}, 14: {187, 188}, 15: {233, 234},
    16: {287}, 17: {346, 347, 348}, 18: {416}, 19: {493},
    20: {578, 579}, 21: {673, 674, 675}, 22: {780},
    23: {895, 896}, 24: {1022, 1023}, 25: {1161, 1162}, 26: {1312},
    27: {1474, 1475}, 28: {1651}, 29: {1840, 1841}, 30: {2043, 2044},
    31: {2262}, 32: {2495}, 33: {2744}, 34: {3008}, 35: {3289},
    36: {3587}, 37: {3903}, 38: {4236}, 39: {4588}, 40: {4959},
}
# sanity: boundary n_max(k) in kill set for all k=5..40 (k=4 excluded: survives)
for k in range(5, 41):
    if n_max(k) not in kills[k]:
        print(f"*** k={k}: boundary n_max={n_max(k)} not in kill set ***"); fails += 1
print(f"boundary coverage k=5..40: {'OK' if fails == 0 else 'SEE ABOVE'}")

chain = [(115,13),(148,14),(187,15),(233,16),(287,17),(346,18),(416,19),(493,20),
         (578,21),(673,22),(780,23),(895,24),(1022,25),(1161,26),(1312,27),
         (1474,28),(1651,29),(1840,30),(2043,31),(2262,32),(2495,33),(2744,34),
         (3008,35),(3289,36),(3587,37),(3903,38),(4236,39),(4588,40),(4959,41)]
chain_ok = True
for (n_th, s_b) in chain:
    kcol = s_b - 1
    # every k' <= kcol impossible at every n >= n_th:
    #   n > n_max(k'): pigeonhole forbids; n in [n_th, n_max(k')]: must be killed
    for kp in range(5, kcol+1):
        nm = n_max(kp)
        if nm < n_th: continue
        missing = [n for n in range(n_th, nm+1) if n not in kills[kp]]
        if missing:
            chain_ok = False
            print(f"*** column n>={n_th} s>={s_b}: k'={kp} not killed at {missing}")
print(f"chain table (29 columns x all k'<=s-1): {'ALL PASS' if chain_ok else 'FAIL'}")
if not chain_ok: fails += 1

# ---------- (C) note check: the K2227 section 4 parenthetical ----------
print("=== K2227 section 4 parenthetical check ===")
bad_note = [ (n_th,s_b) for (n_th,s_b) in chain if s_b-4 != s_b-1 ]
# the note says 'k = s-4 is killed at that n'; the actual killed k is s-1
print("note claims killed k = s-4; actual killed k = s-1 in all 29 columns -> "
      "parenthetical is an erratum (table values themselves verified above)")

print(f"# assembly_check: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
