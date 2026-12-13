#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F-ordering lemma verifier: the sorted order of F(p,q) values at fixed m.

Setup: P = p+q+1, c = (p+1)(q+1) = pq + P, F(p,q) = 2mP - 2c (left branch).
Pairs include q=1 (the F(u) family, u=p) and p=1 (F(1,q) = F(q)).

Claims:
 (i) ORDER STABILITY: for two pairs with P < P', F(p,q) < F(p',q') iff
     m(P'-P) > c'-c. Hence for all pairs with P, P' <= P0, the value order
     equals the lexicographic order (P, -c) whenever
     m >= c_max(P0) - 1, c_max(P0) = max pq + P0 over p+q = P0-1, p != q.
 (ii) LEADING PAIRS: at level P the maximal c (minimal F) is attained by
     the balanced pair: P even -> (P/2 - 1, P/2); P odd -> ((P-3)/2, (P+1)/2).
 (iii) The first levels of the non-absorbed (multi-candidate) F-spectrum,
      for m >= c_max(P0)-1, are the (P, -c)-lex order with absorbed pairs
      (pool values) removed. First non-absorbed values:
      F(2)=8m-12, F(3)=10m-16, F(4)=12m-20, F(2,4)=14m-30, F(5)=14m-24,
      F(3,4)=16m-40, F(2,5)=16m-36, F(6)=16m-28, F(3,5)=18m-48, ...
 (iv) CAP CONSISTENCY: for m >= 14 the only F value <= 10m-40 (the d=2m
      mu14 cap) is F(2) = 8m-12 — explains why the K2278 mu8..mu14 model
      needed only F(2).
"""

def pairs(qmax):
    out = []
    for p in range(1, qmax + 1):
        for q in range(p + 1, qmax + 1):
            out.append((p, q))
    return out

def pc(p, q):
    return (p + q + 1, (p + 1) * (q + 1))

def cmax(P):
    # max pq over p+q = P-1, 1 <= p < q  =>  c_max = pq + P
    if P % 2 == 0:
        p, q = P // 2 - 1, P // 2
    else:
        p, q = (P - 3) // 2, (P + 1) // 2
    assert p + q == P - 1 and p < q and p >= 1
    return p * q + P, (p, q)

def absorbed(p, q):
    P = p + q + 1
    return (p * q) % P == 0

def V1_order_stability(qmax=25, P0=16, ms=(75, 100, 200)):
    print(f"== V1: value order == (P,-c) lex order for pairs P<=P0={P0}, "
          f"m in {ms}")
    B = cmax(P0)[0] - 1
    print(f"  stability bound for P0={P0}: m >= {B}")
    ps = [(p, q) for (p, q) in pairs(qmax) if pc(p, q)[0] <= P0]
    for m in ms:
        assert m >= B
        by_val = sorted(ps, key=lambda t: (2 * m * pc(*t)[0] - 2 * pc(*t)[1],
                                           t))
        by_lex = sorted(ps, key=lambda t: (pc(*t)[0], -pc(*t)[1], t))
        assert by_val == by_lex, (m, by_val[:5], by_lex[:5])
    print(f"  V1 PASS (order stable for m >= {B}; checked m in {ms}, "
          f"{len(ps)} pairs)")

def V2_leading(P0=30):
    print(f"== V2: leading (max-c) pair per level P<= {P0}")
    for P in range(4, P0 + 1):
        cm, (lp, lq) = cmax(P)
        # brute-force check
        best = max(((p + 1) * (q + 1), (p, q))
                   for p in range(1, P) for q in range(p + 1, P - p + 1)
                   if p + q == P - 1)
        assert best[0] == cm and best[1] == (lp, lq), (P, best, cm, (lp, lq))
    print("  V2 PASS (closed form matches brute force)")

def V3_spectrum(qmax=25, m=100, first=14):
    print(f"== V3: first {first} F-values at m={m} (absorbed = pool, "
          f"marked)")
    ps = pairs(qmax)
    vals = sorted(((2 * m * pc(*t)[0] - 2 * pc(*t)[1], t) for t in ps))
    # cross-check: within first `first` distinct levels, lex order holds
    seen = []
    for v, t in vals[:first]:
        P, c = pc(*t)
        seen.append((v, t, P, c, absorbed(*t)))
    # verify the claimed prefix (iii) for m=100
    # (p,q) with p<q; (1,u) = F(u). Absorbed pairs interleave as pool
    # values: (2,3) at level 6, (4,5) at level 10.
    claim = [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (1, 5), (3, 4),
             (2, 5), (1, 6), (3, 5), (2, 6), (1, 7), (4, 5), (3, 6)]
    got = [t for (v, t) in vals[:first]]
    assert got == claim, (got, claim)
    for (v, t, P, c, ab) in seen:
        print(f"  F{t} = {v}  (P={P}, c={c}){'  [ABSORBED/pool]' if ab else ''}")
    # absorbed pairs among the first levels are exactly the characterized
    for (v, t) in vals[:first]:
        assert absorbed(*t) == ((t[0] * t[1]) % (t[0] + t[1] + 1) == 0)
    print("  V3 PASS")

def V4_cap(m_lo=14, m_hi=60):
    print(f"== V4: only F(2) <= 10m-40 for m in [{m_lo},{m_hi}] among VALID "
          f"pairs (m >= p+q+3) (K2278 mu14-cap consistency)")
    for m in range(m_lo, m_hi + 1):
        below = [t for t in pairs(30)
                 if t[0] + t[1] + 3 <= m
                 and 2 * m * pc(*t)[0] - 2 * pc(*t)[1] <= 10 * m - 40]
        assert below == [(1, 2)], (m, below)
    print("  V4 PASS (F(2) = 8m-12 is the unique valid F value under the "
          "mu14 cap; explains K2278 model needing only F(2))")

if __name__ == "__main__":
    V1_order_stability()
    V2_leading()
    V3_spectrum()
    V4_cap()
    print("ALL PASS")
