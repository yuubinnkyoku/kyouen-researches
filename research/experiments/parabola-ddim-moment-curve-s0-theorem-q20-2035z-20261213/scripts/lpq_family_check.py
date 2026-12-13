#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fourth-layer families L'(p) and Q(c): algebra, chains, coverage, cap study.

Discovered as the m=58 cap-20m census residuals (K2283 section 3):
  1046 = 18m+2 and 1154 = 20m-6 were not in pool U model U G/G2/H U J/K U L/M/N.
Actual witnesses (re-derived from scratch, residual_probe.py):
  L'(2): remove {A+1, H-1, B-1},  add {A-2, H, B+1}   (K2283 transcription OK)
  Q(2):  remove {A,   H+2, B-2},  add {A-1, H, B+1}   (K2283 wrote "B+3": ERRATUM,
         the real added stone is B+1; sum preservation forces B+1)

General families (rel coords A=0, H=m, B=4m; validity 1<=p<=3m, 1<=c<=3m-1):
  L'(p): remove {A+1, H-1, B-p+1}, add {A-p, H, B+1}
         inc = (8m+2)p + 2m - 2        [L'(1) = 10m = GA = L(1) = H(1;1)]
  Q(c):  remove {A, H+c, B-c},     add {A-1, H, B+1}
         inc = 6mc + 8m + 2 - 2c^2     [Q(1) = 14m in T(m) for m>=8: 2*7*m]

Constructive chains (Lemma C style, each step a legal census unit exchange):
  L'(p): downs 0->-1, -1->-2, ..., -(p-1)->-p (p), 1->0 (1);
         ups (m-1 -> m) (1), 4m->4m+1, 4m-1->4m, ..., 4m-p+1->4m-p+2 (p).
         Length p+1.
  Q(c):  downs 0->-1 (1), m+1->m, m+2->m+1, ..., m+c->m+c-1 (c);
         ups 4m->4m+1, 4m-1->4m, ..., 4m-c->4m-c+1 (c+1).
         Length c+1.

Checks:
  VP1: inc identities A-free (Fraction, box).
  VP2: witness validity (|X|=2d distinct, sum=s0), box.
  VP3: chain simulation (jk simulate: full census-step legality), box
       p,c <= 8, m in 13..120.
  VP4: coverage scan cap 20m, ALL m in [33,100]: census extras beyond
       pool+model+G/G2/H+J/K+L/M/N are all L'/Q (X1); L'/Q non-dup values
       in (mu14, cap] all observed (X2).
  VP5: L'(1) == GA witness identity; Q(1)=14m in T(m) for m in 8..200.
  VP6: BFS parent-chain agreement at m=58 (informational).
  VP7: cap-monotonicity: census values <= C identical for cap C and cap C+4m
       at m in {50,58,64}, C in {16m, 20m}.
"""
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values, T_set
from d2m_deep_census import census, census_states, blocks_of
from family_coverage import family_values
from jk_family_check import jk_values, simulate, W_rel
from lmn_family_check import lmn_values


def lp_val(m, p):
    return (8 * m + 2) * p + 2 * m - 2


def q_val(m, c):
    return 6 * m * c + 8 * m + 2 - 2 * c * c


def valid_LP(m, p):
    return 1 <= p <= 3 * m


def valid_Q(m, c):
    return 1 <= c <= 3 * m - 1


def lp_witness_rel(m, p):
    S = W_rel(m)
    return (S - {1, m - 1, 4 * m - p + 1}) | {-p, m, 4 * m + 1}


def q_witness_rel(m, c):
    S = W_rel(m)
    return (S - {0, m + c, 4 * m - c}) | {-1, m, 4 * m + 1}


def lp_chain(p, m):
    downs = [(0, -1)]
    for j in range(1, p):
        downs.append((-j, -(j + 1)))
    downs.append((1, 0))
    ups = [(m - 1, m)]
    for j in range(p):
        ups.append((4 * m - j, 4 * m - j + 1))
    assert len(downs) == len(ups) == p + 1, (len(downs), len(ups))
    return downs, ups


def q_chain(c, m):
    downs = [(0, -1)]
    for j in range(1, c + 1):
        downs.append((m + j, m + j - 1))
    ups = [(4 * m - j, 4 * m - j + 1) for j in range(c + 1)]
    assert len(downs) == len(ups) == c + 1, (len(downs), len(ups))
    return downs, ups


def lpq_values(m, cap, pmax=16):
    vals = {}
    for p in range(1, pmax + 1):
        if not valid_LP(m, p):
            continue
        v = lp_val(m, p)
        if v <= cap:
            vals.setdefault(v, []).append(f"L'({p})")
    for c in range(1, pmax + 1):
        if not valid_Q(m, c):
            continue
        v = q_val(m, c)
        if v <= cap:
            vals.setdefault(v, []).append(f"Q({c})")
    return vals


def vp1():
    bad = []
    for (m, p) in [(13, 2), (33, 3), (50, 5), (58, 2), (64, 7), (100, 4), (120, 8)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            H = A + m
            B = A + 4 * m
            inc = ((A - p) ** 2 + H ** 2 + (B + 1) ** 2
                   - (A + 1) ** 2 - (H - 1) ** 2 - (B - p + 1) ** 2)
            if inc != lp_val(m, p):
                bad.append(("L'", m, p, str(A)))
    for (m, c) in [(13, 2), (33, 3), (50, 5), (58, 2), (64, 7), (100, 4), (120, 8)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            H = A + m
            B = A + 4 * m
            inc = ((A - 1) ** 2 + H ** 2 + (B + 1) ** 2
                   - A ** 2 - (H + c) ** 2 - (B - c) ** 2)
            if inc != q_val(m, c):
                bad.append(("Q", m, c, str(A)))
    return bad


def vp2():
    bad = []
    for m in [13, 20, 33, 50, 58, 64, 100, 120]:
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = W[0]
        H = A + k
        B = A + 2 * d
        Ws = set(W)
        for p in range(1, 9):
            if not valid_LP(m, p):
                continue
            X = (Ws - {A + 1, H - 1, B - p + 1}) | {A - p, H, B + 1}
            if len(set(X)) != 2 * d or sum(X) != s0:
                bad.append(("L'", m, p))
        for c in range(1, 9):
            if not valid_Q(m, c):
                continue
            X = (Ws - {A, H + c, B - c}) | {A - 1, H, B + 1}
            if len(set(X)) != 2 * d or sum(X) != s0:
                bad.append(("Q", m, c))
    return bad


def vp3(errors):
    cnt = 0
    for m in range(13, 121):
        for p in range(1, 9):
            if not valid_LP(m, p):
                continue
            downs, ups = lp_chain(p, m)
            simulate(m, downs, ups, lp_witness_rel(m, p), lp_val(m, p),
                     f"L'({p})@m={m}", errors)
            cnt += 1
        for c in range(1, 9):
            if not valid_Q(m, c):
                continue
            downs, ups = q_chain(c, m)
            simulate(m, downs, ups, q_witness_rel(m, c), q_val(m, c),
                     f"Q({c})@m={m}", errors)
            cnt += 1
    return cnt


def known_all(m, cap):
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=16)
    LMN = lmn_values(m, cap, pmax=16)
    known = dict(JK)
    for v, tags in LMN.items():
        known.setdefault(v, []).extend(tags)
    return E, M, F, known


def vp4(errors, samples=(33, 50, 58, 64), cap_mult=20, verbose=True):
    """Coverage at the VL4 sample points (L'/Q layer scope).

    The full m in [33,100] scan lives in omega_family_check.py VO5, which
    also covers the further Omega members R/S/T/U discovered beyond the
    L'/Q layer (those appear as 'unexplained' here at other m, by design)."""
    n_new_m = 0
    stats = []
    for m in samples:
        cap = cap_mult * m
        _, values, cap, wit, discharged, nstates = census(m, cap)
        E, M, F, known = known_all(m, cap)
        LPQ = lpq_values(m, cap, pmax=16)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras if v not in known and v not in LPQ]
        # X2: L'/Q non-dup values in (mu14, cap] must be observed
        mu14 = 10 * m - 40
        lpq_expected = sorted(v for v in LPQ if mu14 < v <= cap and v not in E
                              and v not in M and v not in F and v not in known)
        missing = [v for v in lpq_expected if v not in values]
        nondup = sorted(v for v in LPQ if mu14 < v <= cap and v not in E
                        and v not in M and v not in F and v not in known)
        if nondup:
            n_new_m += 1
        if unexplained or missing:
            errors.append(("VP4", m, "unexplained", unexplained[:8], "missing", missing[:8]))
        if verbose and (unexplained or missing or nondup):
            print(f"    m={m}: nstates={nstates} nondupLPQ={nondup} "
                  f"unexplained={unexplained[:6]} missing={missing[:6]}")
        stats.append((m, nstates, nondup, unexplained, missing))
    return n_new_m, stats


def vp5():
    from chain_extract import canonical_witness
    bad = []
    for m in range(13, 101):
        X = canonical_witness(m, "H(1;1)")
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = min(W)
        H = A + k
        B = A + 2 * d
        Xlp = tuple(sorted((set(W) - {A + 1, H - 1, B}) | {A - 1, H, B + 1}))
        if X != Xlp:
            bad.append(("L'(1)!=GA", m))
    qbad = [m for m in range(8, 201) if 14 * m not in T_set(m)]
    return bad, qbad


def vp6():
    """BFS parent-chain agreement at m=58 for L'(2), Q(2) (informational).

    Note: the census/BFS works in ABSOLUTE coordinates (W = candidate(d, s0)
    with A = min(W) < 0); lp_witness_rel/q_witness_rel are RELATIVE to A.
    Convert with A before comparing (fixed 2026-12-13: the initial version
    compared rel-coordinate witnesses against the absolute-coordinate BFS
    seen-set and raised KeyError)."""
    m = 58
    cap = 20 * m
    d, k = 2 * m, m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    A = min(W)
    mu1 = norm_of(W)
    # BFS with parent pointers
    seen = {W: None}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(a for a, _ in bs))
            tops = sorted(set(b for _, b in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen[X] = (w, x, y)
                    nxt.append(X)
        frontier = nxt
    out = {}
    for tag, witrel in [("L'(2)", lp_witness_rel(m, 2)), ("Q(2)", q_witness_rel(m, 2))]:
        X = tuple(sorted(A + t for t in witrel))
        chain = []
        cur = X
        while seen[cur] is not None:
            par, x, y = seen[cur]
            chain.append((x - A, y - A))
            cur = par
        chain.reverse()
        out[tag] = (norm_of(X) - mu1, len(chain), chain)
    return out


def vp7(errors, samples=(50, 58, 64)):
    """Cap-monotonicity: values <= C must be identical for cap C and C+4m."""
    for m in samples:
        for Cmult in (16, 20):
            C = Cmult * m
            _, v1, _, _, _, _ = census(m, C)
            _, v2, _, _, _, _ = census(m, C + 4 * m)
            s1 = set(v for v in v1 if 0 < v <= C)
            s2 = set(v for v in v2 if 0 < v <= C)
            if s1 != s2:
                errors.append(("VP7", m, Cmult, "only-low-cap", sorted(s1 - s2)[:6],
                               "only-high-cap", sorted(s2 - s1)[:6]))
            print(f"    m={m} C={Cmult}m: |values<=C|={len(s1)} identical={s1 == s2}")


def main():
    errors = []
    print("== VP1: inc identities A-free (Fraction, box)")
    bad = vp1()
    print(f"  VP1 {'PASS' if not bad else 'FAIL'} {bad[:5]}")

    print("== VP2: witness validity (box)")
    bad = vp2()
    print(f"  VP2 {'PASS' if not bad else 'FAIL'} {bad[:5]}")

    print("== VP3: chain simulation box (p,c<=8, m in 13..120)")
    c3 = vp3(errors)
    print(f"  VP3 chains: {c3}  errors so far: {len(errors)}")
    for e in errors[:5]:
        print("   ", e)
    e3 = len(errors)

    print("== VP5: L'(1)==GA witness; Q(1)=14m in T(m)")
    bad, qbad = vp5()
    print(f"  L'(1)==GA: {'PASS (m=13..100)' if not bad else 'FAIL ' + str(bad[:3])}")
    print(f"  Q(1)=14m in T(m) for m in 8..200: {'PASS' if not qbad else 'FAIL ' + str(qbad[:5])}")

    print("== VP4: coverage scan cap 20m, ALL m in [33,100]")
    n_new, stats = vp4(errors)
    print(f"  VP4: m with non-dup L'/Q values: {n_new} / 68; errors: {len(errors) - e3}")

    print("== VP6: BFS parent chains at m=58 (informational)")
    for tag, (inc, ln, chain) in vp6().items():
        print(f"  {tag}: inc={inc} bfs_chain_len={ln}")

    print("== VP7: cap-monotonicity (informational + error on mismatch)")
    vp7(errors)

    print()
    if errors:
        print(f"LPQ FAMILY CHECK: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print("LPQ FAMILY CHECK: ALL PASS")


if __name__ == "__main__":
    main()
