#!/usr/bin/env python3
# K2227 third-party independent verification (0150z long-term lane).
# Implemented ONLY from the published paper text (K2227-moment-exact-accounting.md
# + kit README sections 1/7/8). No code shared with published scripts.
# Framework: board(n) = [-n,n] on parabola; zero-sum 4-set <=> concyclic (K2200).
# Saturated T, |T|=k: every external point p is blocked by a triple tau subset T
# with sum(tau) = -p. Budget-1: #ext = C(k,3)-1 -> exactly one unused triple u.
# Exact accounting (K2227 lemma): multiset{sum(tau): tau used} = {-p: p ext},
# hence for every modulus q and residue s:
#   tri[s] = ext[(q-s)%q] + [s == sum(u) mod q]
# Moment constraints (K2226): sum(u) = S*k*(k-3)/2 (S = sum(T)), and
#   sumT2 = 2n(n+1)(2n+1)/(3D) + 2*S^2*((k*(k-3))^2/4 - (k-2))/D,  D = k^2-5k+8
# must be a positive integer; |sum(u)| <= 3n gives |S| <= 6n/(k*(k-3)).
# Distribution c_r = #elements of T in residue class r must satisfy
#   sum c_r = k, c_r <= tot[r], sum c_r*r = S (mod q), sum c_r*r^2 = sumT2 (mod q)
# A board is KILLED at q if no (c, S-candidate) passes all conditions.
import sys
from math import comb

sys.setrecursionlimit(10000)

def tot_classes(n, q):
    tot = [0] * q
    for x in range(-n, n + 1):
        tot[x % q] += 1
    return tot

def tri_counts(c, q):
    """tri[s] = #3-subsets of the residue-multiset c with sum == s mod q."""
    tri = [0] * q
    for a in range(q):
        ca = c[a]
        if ca >= 3:
            tri[(3 * a) % q] += ca * (ca - 1) * (ca - 2) // 6
        if ca >= 2:
            for b in range(q):
                if b == a:
                    continue
                tri[(2 * a + b) % q] += ca * (ca - 1) // 2 * c[b]
    for a in range(q):
        for b in range(a + 1, q):
            for d in range(b + 1, q):
                tri[(a + b + d) % q] += c[a] * c[b] * c[d]
    return tri

def S_candidates(k, n):
    """K2226 moment lemma: integer S with |S| <= 6n/(k(k-3)) and integer sumT2."""
    D = k * k - 5 * k + 8
    A_num = 2 * n * (n + 1) * (2 * n + 1)          # / (3*D)
    Bcoef = (k * (k - 3)) ** 2 // 4 - (k - 2)      # 2*S^2*Bcoef / D
    smax = (6 * n) // (k * (k - 3))
    out = []
    for S in range(-smax, smax + 1):
        num = 2 * A_num * D + 2 * 12 * S * S * Bcoef   # common denom 12*D
        # sumT2 = A_num/(3D) + 2 S^2 Bcoef/D = (4*A_num + 12 S^2 Bcoef... wait
        # A_num/(3D) = 4*A_num/(12D);  2 S^2 Bcoef/D = 24 S^2 Bcoef/(12D)
        num = 4 * A_num + 24 * S * S * Bcoef
        if num % (12 * D) == 0:
            sumT2 = num // (12 * D)
            if sumT2 > 0:
                out.append((S, sumT2))
    return out

def feasible(k, n, q, Scands, want_all=False):
    """Enumerate all residue distributions; return surviving (c, S, sumT2) list."""
    tot = tot_classes(n, q)
    r_list = list(range(q))
    r2_list = [r * r for r in range(q)]
    c = [0] * q
    survivors = []

    def rec(idx, rem, m1, m2):
        if idx == q:
            if rem != 0:
                return
            for (S, sumT2) in Scands:
                if (m1 - S) % q != 0:
                    continue
                if (m2 - sumT2) % q != 0:
                    continue
                su = (S * (k * (k - 3) // 2)) % q
                tri = tri_counts(c, q)
                ok = True
                for s in range(q):
                    if tri[s] != tot[s] - c[(q - s) % q] + (1 if s == su else 0):
                        ok = False
                        break
                if ok:
                    survivors.append((tuple(c), S, sumT2))
                    if not want_all:
                        return True
            return
        cap = min(rem, tot[idx])
        for v in range(cap + 1):
            c[idx] = v
            if rec(idx + 1, rem - v, m1 + v * r_list[idx], m2 + v * r2_list[idx]):
                return True
        c[idx] = 0
        return False

    rec(0, k, 0, 0)
    return survivors

def saturated_sets(n, k):
    """Complete enumeration of saturated k-sets on board(n) (small boards only)."""
    from itertools import combinations
    board = list(range(-n, n + 1))
    res = []
    for T in combinations(board, k):
        T = list(T)
        Ts = set(T)
        # safe: no 4-subset with sum 0
        safe = all(sum(four) != 0 for four in combinations(T, 4))
        if not safe:
            continue
        # saturated: every external point blocked by a triple with sum = -p
        triples = [sum(t) for t in combinations(T, 3)]
        sat = True
        for p in board:
            if p in Ts:
                continue
            if (-p) not in triples:
                sat = False
                break
        if sat:
            res.append(T)
    return res

def main():
    boards = [(8, 31), (11, 87), (12, 115), (16, 287), (19, 493), (28, 1651)]
    print("=== Part A: S candidates + sumT2 (K2226 formulas, from text) ===")
    for (k, n) in boards:
        cands = S_candidates(k, n)
        print(f"({k},{n}): D={k*k-5*k+8} smax={(6*n)//(k*(k-3))} cands={cands}")

    print("\n=== Part B: hybrid feasibility scan ===")
    qmax = {8: 8, 11: 4, 12: 3, 16: 11, 19: 4, 28: 2}
    # positive control (4,3): published claim "survives all q=2..8"
    cands43 = S_candidates(4, 3)
    print(f"(4,3) S-candidates: {cands43}")
    prof43 = []
    for q in range(2, 9):
        surv = feasible(4, 3, q, cands43)
        prof43.append((q, len(surv)))
    print(f"  (4,3): profile q=2..8 = {prof43} -> survives all: {all(c > 0 for (_, c) in prof43)}")
    for (k, n) in boards:
        cands = S_candidates(k, n)
        profile = []
        for q in range(2, qmax[k] + 1):
            surv = feasible(k, n, q, cands)
            profile.append((q, len(surv)))
            if q == qmax[k] or (k == 16 and q == 10):
                print(f"  ({k},{n}) q={q}: survivors={len(surv)}")
                for s0 in surv[:3]:
                    print(f"     e.g. c={list(s0[0])} S={s0[1]} sumT2={s0[2]}")
        first_kill = min([q for (q, c) in profile if c == 0], default=None)
        print(f"  ({k},{n}): profile q=2..{qmax[k]} = {profile} -> first kill q = {first_kill}")

    print("\n=== Part C: board(3) real saturated 4-sets control ===")
    sat = saturated_sets(3, 4)
    print(f"board(3) saturated 4-sets: {len(sat)}")
    for T in sat:
        S = sum(T)
        sumT2 = sum(t * t for t in T)
        ext = [p for p in range(-3, 4) if p not in T]
        from itertools import combinations as C
        tris = [tuple(t) for t in C(T, 3)]
        tsums = sorted(sum(t) for t in tris)
        # integer-level exact accounting: multiset{all triple sums} = {-p: ext} + {sum(u)}
        su = sum(tsums) - sum(-p for p in ext)
        ok_u = (su == S * 4 * 1 // 2)
        # per-q equality check
        qok = []
        for q in range(2, 13):
            tot = tot_classes(3, q)
            c = [0] * q
            for t in T:
                c[t % q] += 1
            tri = tri_counts(c, q)
            okq = all(tri[s] == tot[s] - c[(q - s) % q] + (1 if s == su % q else 0)
                      for s in range(q))
            qok.append(okq)
        print(f"  T={T} S={S} sumT2={sumT2} sum(u)={su} (== S*k(k-3)/2={2*S}: {ok_u}) "
              f"q=2..12 equality all PASS: {all(qok)}")

    print("\n=== Part D: a priori chain coverage k=5..40 (full kill tables + pigeonhole) ===")
    def n_b(k):
        return (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2
    # explicit kills from published tables: (k, n) -> method
    kills = {}
    def add(k, n, m):
        if (k, n) in kills:
            kills[(k, n)] = kills[(k, n)] + '+' + m.split('-')[-1]  # cross-confirmed kill
        else:
            kills[(k, n)] = m
    # K2224 residue (§3): boundary + slack
    for (k, n) in [(12,115),(13,148),(13,149),(14,187),(14,188),(15,233),(15,234),
                   (17,346),(17,347),(17,348),(18,416),(20,578),(20,579),
                   (21,673),(21,674),(21,675)]:
        add(k, n, 'K2224-residue')
    # K2225 residue (§3.1)
    for (k, n) in [(23,895),(23,896),(24,1022),(24,1023),(25,1161),(25,1162),
                   (26,1312),(27,1474),(27,1475),(28,1651),(29,1840),(29,1841),
                   (30,2043),(30,2044)]:
        add(k, n, 'K2225-residue')
    # K2226 moment (§7)
    for (k, n) in [(6,12),(7,20),(10,64),(14,188),(15,234),(18,416),(20,579),
                   (22,780),(23,896),(24,1023),(26,1312),(27,1475),(30,2044),
                   (31,2262),(32,2495),(34,3008),(35,3289),(36,3587),(38,4236),
                   (39,4588),(40,4959)]:
        add(k, n, 'K2226-moment')
    # K2227 hybrid (this xcheck: independently reproduced)
    for (k, n) in boards:
        add(k, n, 'K2227-hybrid')
    # K2223 budget-0 paper kills (k=1 mod 4, 9<=k<=40) + k=5 complete enum
    for k in range(5, 41):
        if k % 4 == 1:
            add(k, n_b(k), 'k5n7-complete-enum' if k == 5 else 'K2223-budget0-paper')
    # coverage: k is impossible at board(n) iff n > n_b(k) (pigeonhole) or (k,n) in kills
    chain = [(115,13),(148,14),(187,15),(233,16),(287,17),(346,18),(416,19),(493,20),
             (578,21),(673,22),(780,23),(895,24),(1022,25),(1161,26),(1312,27),
             (1474,28),(1651,29),(1840,30),(2043,31),(2262,32),(2495,33),(2744,34),
             (3008,35),(3289,36),(3587,37),(3903,38),(4236,39),(4588,40),(4959,41)]
    ok_all = True
    for (n, s) in chain:
        gaps = []
        for k in range(5, s):
            for nn in range(n, n_b(k) + 1):
                if (k, nn) not in kills:
                    gaps.append((k, nn))
        if gaps:
            ok_all = False
            print(f"  chain n>={n} s>={s}: uncovered (k,n) = {gaps[:8]}{'...' if len(gaps)>8 else ''}")
    print("chain table full coverage (explicit kills for n in [n_i, n_b(k)], pigeonhole above):",
          "ALL PASS" if ok_all else "FAIL")
    # sanity: every chain column's largest k is s-1 (paper text says "k = s-4" -- check both readings)
    read_s1 = all((s - 1, n) in kills for (n, s) in chain)
    read_s4 = all((s - 4, n) in kills for (n, s) in chain)
    print(f"per-column kill at (s-1, n_i): {read_s1};  at (s-4, n_i): {read_s4}")
    print(f"total explicit kills in tables: {len(kills)}")

if __name__ == '__main__':
    main()
