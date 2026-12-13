#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem HL(K): the H+L boundary threshold of the cap-2Km census is K^2+K+1.

Setting (identical to Theorem Q20 / the q24 kit): d = 2m, W = [0..m-1] u
[m+1..4m] (relative coords, 4m stones, single hole at m), unit exchange
(block bottom x -> x-1, block top y -> y+1, sum-preserving), states kept
while cumulative inc = norm(X) - norm(W) <= cap = 2Km.

An H+L-shaped state removes two stones p < q from the left block
[0..m-1] and adds stones at -f (f >= 1) and at the hole m. Sum
preservation forces f = m - p - q.

PROVED STATEMENT (hand proof, machine-checked here):

(i)   inc = 2(m-p)(m-q).
(ii)  The state is a valid H+L witness with params (a, f, b) =
      (p, m-p-q, m-q) [and alternatively (q, m-p-q, m-p)]; the
      canonical (min-c) decomposition is the first, c = 2(m-q);
      the state lies beyond the stable c <= 2K range iff m-q >= K+1.
(iii) If m-q >= K+1 and inc <= 2Km then m <= K^2+K; equality holds
      uniquely at (p, q) = (K, K^2-1) with inc = 2Km = cap exactly.
(iv)  The fixed witness (a, f, b) = (K, 1, K+1), value form
      2(K+1)m - 2K(K+1), is cap-admissible exactly for m <= K^2+K,
      is valid for all m >= 2K+2, and realizes the extremal state
      (p, q) = (K, m-K-1) at every such m.
(v)   Corollary: for every m >= K^2+K+1, every cap-admissible
      H+L-shaped state has canonical c <= 2K (H+L boundary
      threshold K^2+K+1).

Proof of (iii): u = m-p, v = m-q; u > v >= K+1; u+v = m+f >= m+1.
Case A (2v >= m): uv >= v(v+1) >= (m/2)(m/2+1) > Km for m >= 4K-1,
and K^2+K+1 >= 4K-1 for K >= 2.
Case B (2v < m): u >= m+1-v, so uv >= v(m+1-v) >= (K+1)(m-K)
(increasing in v on [K+1, m/2]), and (K+1)(m-K) <= Km iff
m <= K^2+K. Equality forces v = K+1, u = m-K, f = 1, p = K,
q = K^2-1.

Machine checks in this script:
  P0  arithmetic identities of the hand proof (exact integers).
  P1  exhaustive (p, q) enumeration, K in [KMIN..KMAX],
      m in [1, K^2+K+GUARD]: last boundary m == K^2+K, unique
      extremal state, zero boundary states above.
  P2  witness (K,1,K+1) value form: cap-admissible iff m <= K^2+K
      (exact integer scan), canonical on [2K+2, K^2+K].
  P3  capped-BFS reachability of the extremal state at m = K^2+K
      (K in [KMIN..KMAX_BFS]): the state is reachable with
      inc == cap exactly (threshold attained in the reachable set).
  P4  cross-check vs published data: K=10 -> B119 (q20-boundary.json,
      inc [22,-220], interval m_hi 110, schema diff == the witness
      (10,1,11) at m=110).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

from q20_extract import bfs, W_blocks

KMIN = 2
KMAX = 16
KMAX_BFS = 16
GUARD = 10


def blocks_from_elements(els):
    """Sorted element list -> tuple of (s, e) blocks."""
    blocks = []
    for x in els:
        if blocks and x == blocks[-1][1] + 1:
            blocks[-1] = (blocks[-1][0], x)
        else:
            blocks.append((x, x))
    return tuple(blocks)


def state_of_witness_hl(m, a, f, b):
    """Block state of the H+L witness (a, f, b) at board parameter m."""
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    assert a in W and (m - b) in W
    W.remove(a)
    W.remove(m - b)
    assert -f not in W and m not in W
    W.add(-f)
    W.add(m)
    return blocks_from_elements(sorted(W))


def p0_identities():
    """Exact-integer checks of the arithmetic steps in the hand proof."""
    bad = 0
    for K in range(KMIN, KMAX + 1):
        # case B inequality: (K+1)(m-K) <= Km  iff  m <= K^2+K
        for m in range(1, K * K + K + GUARD + 1):
            lhs = (K + 1) * (m - K)
            rhs = K * m
            if (lhs <= rhs) != (m <= K * K + K):
                bad += 1
        # case A inequality: (m/2)(m/2+1) > Km  iff  m >= 4K-1 (m > 0)
        for m in range(1, 400):
            lhs = Fraction(m, 2) * (Fraction(m, 2) + 1)
            if (lhs > K * m) != (m >= 4 * K - 1):
                bad += 1
        # threshold comparison: K^2+K+1 >= 4K-1 iff K >= 2
        if (K * K + K + 1 >= 4 * K - 1) != (K >= 2):
            bad += 1
        # extremal state values
        mstar = K * K + K
        p, q = K, K * K - 1
        f = mstar - p - q
        if f != 1:
            bad += 1
        if 2 * (mstar - p) * (mstar - q) != 2 * K * mstar:
            bad += 1
        # witness value form: 2(K+1)m - 2K(K+1) <= 2Km iff m <= K^2+K
        c, d = 2 * (K + 1), -2 * K * (K + 1)
        for m in range(1, mstar + GUARD + 1):
            if ((c * m + d) <= 2 * K * m) != (m <= mstar):
                bad += 1
    print(f"P0 identity checks: bad={bad}")
    return bad


def p1_enumeration():
    """Exhaustive (p, q) scan: boundary H+L states with inc <= cap."""
    bad = 0
    summary = {}
    for K in range(KMIN, KMAX + 1):
        mstar = K * K + K
        mhi = mstar + GUARD
        last_m = 0
        at_last = []
        above = 0
        for m in range(1, mhi + 1):
            for q in range(1, m):
                v = m - q
                if v < K + 1:
                    continue  # canonical c = 2v <= 2K: stable range
                for p in range(0, q):
                    f = m - p - q
                    if f < 1:
                        continue
                    inc = 2 * (m - p) * (m - q)
                    if inc <= 2 * K * m:
                        if m == mstar:
                            at_last.append((p, q, f, inc))
                        elif m > mstar:
                            above += 1
                        last_m = max(last_m, m)
        ok_last = last_m == mstar
        ok_uniq = at_last == [(K, K * K - 1, 1, 2 * K * mstar)]
        ok_above = above == 0
        if not (ok_last and ok_uniq and ok_above):
            bad += 1
            print(f"  P1 FAIL K={K}: last_m={last_m} at_last={at_last} above={above}")
        summary[K] = {"mstar": mstar, "last_m": last_m,
                      "extremal": at_last, "above": above}
        print(f"  K={K:2d}: last boundary m={last_m} (predicted {mstar}), "
              f"extremal={at_last}, above-threshold count={above}")
    print(f"P1 enumeration: bad={bad}")
    return bad, summary


def p2_witness_form():
    """The fixed witness (K, 1, K+1): admissibility interval and canonicity."""
    bad = 0
    for K in range(KMIN, KMAX + 1):
        mstar = K * K + K
        a, f, b = K, 1, K + 1
        c, d = 2 * b + 0 * 0, f * f - a * a - b * b  # H+L: c=2b, d=f^2-a^2-b^2
        if (c, d) != (2 * (K + 1), -2 * K * (K + 1)):
            bad += 1
        # canonical decomposition of its state at m: p=a, q=m-b, p<q, f>=1
        for m in range(2 * K + 2, mstar + 1):
            p, q = a, m - b
            if not (0 <= p < q <= m - 1):
                bad += 1
                continue
            fm = m - p - q
            if fm != 1:
                bad += 1
            inc = 2 * (m - p) * (m - q)
            if inc != c * m + d:
                bad += 1
            # cap-admissible iff m <= mstar (already checked in P0 per m)
            if (inc <= 2 * K * m) != (m <= mstar):
                bad += 1
            # canonical: the alternative decomposition (q, f, m-p) has larger c
            if not (2 * (m - q) < 2 * (m - p)):
                bad += 1
        # above mstar the witness state is NOT cap-admissible
        for m in range(mstar + 1, mstar + GUARD + 1):
            if c * m + d <= 2 * K * m:
                bad += 1
        print(f"  K={K:2d}: witness (a,f,b)=({a},1,{b}) form {c}m{d:+d}, "
              f"canonical+admissible on [m>= {2*K+2}, {mstar}]")
    print(f"P2 witness form: bad={bad}")
    return bad


def p3_bfs_reachability():
    """Capped BFS at m = K^2+K: the extremal state is reachable, inc == cap."""
    bad = 0
    for K in range(KMIN, KMAX_BFS + 1):
        mstar = K * K + K
        cap = 2 * K * mstar
        target = state_of_witness_hl(mstar, K, 1, K + 1)
        seen, _ = bfs(mstar, cap)
        hit = target in seen
        inc_ok = hit and seen[target] == cap
        if not (hit and inc_ok):
            bad += 1
        print(f"  K={K:2d}: m*={mstar} cap={cap} states={len(seen)} "
              f"extremal reachable={hit} inc==cap={inc_ok}")
    print(f"P3 BFS reachability: bad={bad}")
    return bad


def p4_published_crosscheck():
    """K=10: B119 in the published q20-boundary.json is the extremal witness."""
    bad = 0
    K = 10
    with open("q20-boundary.json") as fh:
        data = json.load(fh)
    fam = [x for x in data["families"] if x["tag"] == "B119"]
    if len(fam) != 1:
        print("  P4 FAIL: B119 not found uniquely")
        return 1
    fam = fam[0]
    # form check
    if fam["inc"] != [2 * (K + 1), -2 * K * (K + 1)]:
        bad += 1
    # interval m_hi check
    if fam["interval"][1] != K * K + K:
        bad += 1
    # unique maximal m_hi among the 127 families
    mhis = [x["interval"][1] for x in data["families"]]
    if mhis.count(max(mhis)) != 1 or max(mhis) != K * K + K:
        bad += 1
    # schema diff at m=110 == the witness (10, 1, 11)
    m = 110
    blocks = []
    for s, e in fam["schema"]:
        blocks.append((s[0] * m + s[1], e[0] * m + e[1]))
    els = set()
    for s, e in blocks:
        els.update(range(s, e + 1))
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    removed = sorted(W - els)
    added = sorted(els - W)
    if removed != [10, m - 11] or added != [-1, m]:
        bad += 1
    print(f"  B119: inc={fam['inc']} interval={fam['interval']} "
          f"schema-diff at m=110: removed={removed} added={added} "
          f"(witness (a,f,b)=(10,1,11))")
    print(f"P4 published cross-check: bad={bad}")
    return bad


def main():
    print("== Theorem HL(K): H+L boundary threshold K^2+K+1 for cap 2Km")
    print(f"== K in [{KMIN},{KMAX}] (BFS reachability K in [{KMIN},{KMAX_BFS}])")
    bad = 0
    print("== P0: hand-proof arithmetic identities")
    bad += p0_identities()
    print("== P1: exhaustive (p,q) enumeration")
    b1, summary = p1_enumeration()
    bad += b1
    print("== P2: extremal witness (K,1,K+1) form/canonicity")
    bad += p2_witness_form()
    print("== P3: capped-BFS reachability of the extremal state at m=K^2+K")
    bad += p3_bfs_reachability()
    print("== P4: cross-check vs published q20-boundary.json (K=10, B119)")
    bad += p4_published_crosscheck()
    print("== Corollary predictions (value level, proved by P1/P2):")
    for K in (8, 14):
        mstar = K * K + K
        print(f"  cap {2*K}m (K={K}): H+L threshold {mstar+1}, "
              f"top family {2*(K+1)}m{-2*K*(K+1):+d} admissible on "
              f"[{2*K+2}, {mstar}]")
    if bad == 0:
        print("HL_GENERAL_OK")
    else:
        print(f"HL_GENERAL_BAD={bad}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
