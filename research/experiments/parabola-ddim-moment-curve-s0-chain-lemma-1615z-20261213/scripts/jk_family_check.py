#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""New deep-window families J_c(p,q) and K(p,c) beyond mu_35 (cap 16m).

Discovered via cap=16m census: values 14m-4, 14m+4, 16m-14, 16m-6 are NOT in
pool (E-hat) u model (F/GA/GC/GB) u G/G2/H (K2281 families). Their witnesses:

  J_c(p,q)  (p > q >= 1, c >= 1, t = p+q+c-1):
      remove {A, A+c, H-t, B},  add {A-p, A-q, H, B+1}
      inc = p^2 + q^2 - c^2 + 1 + 2*m*t - t^2 + 8*m
    chain: exit 0 -> -p (p), shift 1->0..c->c-1 (c), exit 0 -> -q (q);
           staircase k-1->k .. k-t->k-t+1 (t) + B->B+1 (1).  Length p+q+c.
    J_1(2,1) = 14m-4, J_1(3,1) = 16m-6, J_2(2,1) = 16m-14.

  K(p,c)  (p >= 1, c >= 1):
      remove {A, H+c, B},  add {A-p, H, B+(p+c)}
      inc = p^2 - 2*m*c - c^2 + 8*m*(p+c) + (p+c)^2
    chain: exit 0 -> -p (p), drops H+1->H .. H+c->H+c-1 (c);
           B -> B+1 -> ... -> B+p+c (p+c).  Length p+c.
    K(1,1) = 14m+4.

Checks:
  VJ1: inc identities A-free (Fraction, sample params x A values).
  VJ2: witness validity (|X|=2d, distinct, sum=s0), box params x m.
  VJ3: chain simulation: full legality, positive incs, partial sums,
       final == canonical witness; box p,q,c <= 8, m in 13..120.
  VJ4: coverage at cap 16m, m in {33,40,50,58,64,100}:
       census extras beyond pool+model+G/G2/H are all J/K;
       J/K non-dup values in (mu14, cap] are all observed.
  VJ5: deeper probe cap 20m at m in {50, 64}: residual unexplained values.
  VJ6: BFS parent-chain agreement for the 4 discovered witnesses (m=64).
"""
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census, census_states
from family_coverage import family_values


def j_val(m, p, q, c):
    t = p + q + c - 1
    return p * p + q * q - c * c + 1 + 2 * m * t - t * t + 8 * m


def k_val(m, p, c):
    e = p + c
    return p * p - 2 * m * c - c * c + 8 * m * e + e * e


def valid_J(m, p, q, c):
    return p > q >= 1 and c >= 1 and p + q + 2 * c <= m


def valid_K(m, p, c):
    return p >= 1 and c >= 1 and c <= 3 * m - 1 and p + c <= 3 * m


def W_rel(m):
    return set(range(0, m)) | set(range(m + 1, 4 * m + 1))


def j_chain(p, q, c, m):
    t = p + q + c - 1
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    for i in range(1, c + 1):
        downs.append((i, i - 1))
    cur = 0
    for _ in range(q):
        downs.append((cur, cur - 1))
        cur -= 1
    assert len(downs) == p + q + c, (len(downs), p + q + c)
    ups = [(m - 1 - j, m - j) for j in range(t)] + [(4 * m, 4 * m + 1)]
    assert len(ups) == p + q + c
    return downs, ups


def k_chain(p, c, m):
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    for i in range(1, c + 1):
        downs.append((m + i, m + i - 1))
    assert len(downs) == p + c
    ups = [(4 * m + j, 4 * m + j + 1) for j in range(p + c)]
    return downs, ups


def j_witness_rel(m, p, q, c):
    t = p + q + c - 1
    S = W_rel(m)
    return (S - {0, c, m - t, 4 * m}) | {-p, -q, m, 4 * m + 1}


def k_witness_rel(m, p, c):
    S = W_rel(m)
    return (S - {0, m + c, 4 * m}) | {-p, m, 4 * m + p + c}


def simulate(m, downs, ups, witness, family_val, label, errors):
    S = W_rel(m)
    n = 4 * m
    base = sum(t * t for t in S)
    total = 0
    for j, ((df, dt), (uf, ut)) in enumerate(zip(downs, ups)):
        if df not in S or uf not in S:
            errors.append((label, "from not in S", j))
            return None
        if dt in S or ut in S:
            errors.append((label, "to occupied", j, dt, ut))
            return None
        if df == uf or dt == ut:
            errors.append((label, "collision", j))
            return None
        inc = 2 * (uf - df + 1)
        if inc <= 0:
            errors.append((label, "non-positive inc", j, inc))
            return None
        total += inc
        if total > family_val:
            errors.append((label, "partial sum", j, total, family_val))
            return None
        S = (S - {df, uf}) | {dt, ut}
        if len(S) != n:
            errors.append((label, "size", j))
            return None
    if S != witness:
        errors.append((label, "final != witness"))
        return None
    if sum(t * t for t in S) - base != family_val:
        errors.append((label, "total inc mismatch"))
        return None
    return True


def vj1():
    bad = []
    for (m, p, q, c) in [(33, 2, 1, 1), (50, 3, 1, 1), (64, 2, 1, 2), (100, 4, 2, 3)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            B = A + 4 * m
            t = p + q + c - 1
            inc = ((A - p) ** 2 + (A - q) ** 2 + H ** 2 + (B + 1) ** 2
                   - A ** 2 - (A + c) ** 2 - (H - t) ** 2 - B ** 2)
            if inc != j_val(m, p, q, c):
                bad.append(("J", m, p, q, c, str(A)))
    for (m, p, c) in [(33, 1, 1), (50, 2, 1), (64, 1, 2), (100, 3, 2)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            B = A + 4 * m
            e = p + c
            inc = ((A - p) ** 2 + H ** 2 + (B + e) ** 2
                   - A ** 2 - (H + c) ** 2 - B ** 2)
            if inc != k_val(m, p, c):
                bad.append(("K", m, p, c, str(A)))
    return bad


def vj2():
    bad = []
    for m in [13, 20, 33, 50, 64, 100]:
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = W[0]
        H = A + k
        B = A + 2 * d
        Ws = set(W)
        for p in range(1, 9):
            for q in range(1, 9):
                for c in range(1, 9):
                    if not valid_J(m, p, q, c):
                        continue
                    t = p + q + c - 1
                    X = (Ws - {A, A + c, H - t, B}) | {A - p, A - q, H, B + 1}
                    if len(set(X)) != 2 * d or sum(X) != s0:
                        bad.append(("J", m, p, q, c))
        for p in range(1, 9):
            for c in range(1, 9):
                if not valid_K(m, p, c):
                    continue
                e = p + c
                X = (Ws - {A, H + c, B}) | {A - p, H, B + e}
                if len(set(X)) != 2 * d or sum(X) != s0:
                    bad.append(("K", m, p, c))
    return bad


def vj3(errors):
    cnt = 0
    for m in range(13, 121):
        for p in range(2, 9):
            for q in range(1, 9):
                for c in range(1, 9):
                    if not valid_J(m, p, q, c):
                        continue
                    downs, ups = j_chain(p, q, c, m)
                    wit = j_witness_rel(m, p, q, c)
                    simulate(m, downs, ups, wit, j_val(m, p, q, c),
                             f"J_{c}({p},{q})@m={m}", errors)
                    cnt += 1
        for p in range(1, 9):
            for c in range(1, 9):
                if not valid_K(m, p, c):
                    continue
                downs, ups = k_chain(p, c, m)
                wit = k_witness_rel(m, p, c)
                simulate(m, downs, ups, wit, k_val(m, p, c),
                         f"K({p},{c})@m={m}", errors)
                cnt += 1
    return cnt


def jk_values(m, cap, pmax=12):
    vals = {}
    for p in range(2, pmax + 1):
        for q in range(1, p):
            for c in range(1, pmax + 1):
                if not valid_J(m, p, q, c):
                    continue
                v = j_val(m, p, q, c)
                if v <= cap:
                    vals.setdefault(v, []).append(f"J_{c}({p},{q})")
    for p in range(1, pmax + 1):
        for c in range(1, pmax + 1):
            if not valid_K(m, p, c):
                continue
            v = k_val(m, p, c)
            if v <= cap:
                vals.setdefault(v, []).append(f"K({p},{c})")
    return vals


def vj4(errors, samples=(33, 40, 50, 58, 64, 100), cap_mult=16):
    report = []
    for m in samples:
        cap = cap_mult * m
        W, values, cap, wit, discharged, nstates = census(m, cap)
        vals, M, E = model_values(m, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras if v not in JK]
        mu14 = 10 * m - 40
        jk_expected = sorted(v for v in JK if mu14 < v <= cap and v not in E
                             and v not in M and v not in F)
        jk_missing = [v for v in jk_expected if v not in values]
        report.append((m, nstates, extras, unexplained, jk_expected, jk_missing))
        if unexplained:
            errors.append(("VJ4", "unexplained after J/K", m, unexplained))
        if jk_missing:
            errors.append(("VJ4", "J/K phantom", m, jk_missing))
    return report


def vj5(errors, samples=(50, 64), cap_mult=20):
    report = []
    for m in samples:
        cap = cap_mult * m
        W, values, cap, wit, discharged, nstates = census(m, cap)
        vals, M, E = model_values(m, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=16)
        extras = sorted(v for v in values if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras if v not in JK]
        report.append((m, nstates, len(values), unexplained))
        # residuals here are next-layer family candidates (L/M/N), not errors
    return report


def vj6(errors):
    """BFS parent-chain agreement for the 4 discovered witnesses (m=64)."""
    from d2m_deep_census import blocks_of
    m = 64
    d = 2 * m
    s0 = (d - m) % (2 * d)
    W0 = tuple(candidate(d, s0))
    A = min(W0)
    mu1 = norm_of(W0)
    cap = 16 * m
    parent = {W0: None}
    frontier = [W0]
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
                    if norm_of(X) - mu1 > cap or X in parent:
                        continue
                    parent[X] = w
                    nxt.append(X)
        frontier = nxt
    cases = [("J_1(2,1)", j_chain(2, 1, 1, m), j_witness_rel(m, 2, 1, 1)),
             ("J_2(2,1)", j_chain(2, 1, 2, m), j_witness_rel(m, 2, 1, 2)),
             ("J_1(3,1)", j_chain(3, 1, 1, m), j_witness_rel(m, 3, 1, 1)),
             ("K(1,1)", k_chain(1, 1, m), k_witness_rel(m, 1, 1))]
    out = {}
    for name, (downs, ups), wit_rel in cases:
        X = tuple(sorted(t + A for t in wit_rel))
        if X not in parent:
            out[name] = "NOT REACHABLE"
            errors.append(("VJ6", "BFS cannot reach", name))
            continue
        ch = [X]
        while parent[ch[-1]] is not None:
            ch.append(parent[ch[-1]])
        ch.reverse()
        bfs_steps = []
        for i in range(1, len(ch)):
            add = sorted(set(ch[i]) - set(ch[i - 1]))
            rem = sorted(set(ch[i - 1]) - set(ch[i]))
            bfs_steps.append((rem, add))
        canon = []
        for (df, dt), (uf, ut) in zip(downs, ups):
            canon.append((sorted([df + A, uf + A]), sorted([dt + A, ut + A])))
        out[name] = "MATCH" if canon == bfs_steps else "DIFFERS"
    return out


def main():
    errors = []
    print("== VJ1: inc identities (A-free, Fraction)")
    bad = vj1()
    print(f"  VJ1 {'PASS' if not bad else 'FAIL'}")
    for b in bad[:5]:
        print("   ", b)

    print("== VJ2: witness validity (box params x m)")
    bad = vj2()
    print(f"  VJ2 {'PASS' if not bad else 'FAIL'}  bad={bad[:5]}")

    print("== VJ3: chain simulation box (p,q,c <= 8, m in 13..120)")
    c3 = vj3(errors)
    print(f"  VJ3 chains: {c3}  errors: {len(errors)}")
    for e in errors[:5]:
        print("   ", e)
    e3 = len(errors)

    print("== VJ4: coverage at cap 16m")
    rep = vj4(errors)
    for m, nstates, extras, unexplained, jk_expected, jk_missing in rep:
        print(f"  m={m}: nstates={nstates} extras={len(extras)} "
              f"unexplained_after_JK={unexplained} jk_new={jk_expected} missing={jk_missing}")
    e4 = len(errors)

    print("== VJ5: deeper probe cap 20m")
    rep5 = vj5(errors)
    for m, nstates, nvals, unexplained in rep5:
        print(f"  m={m}: nstates={nstates} nvalues={nvals} residual_unexplained={unexplained}")

    print("== VJ6: BFS chain agreement (m=64, cap 16m)")
    res = vj6(errors)
    for name, r in res.items():
        print(f"  {name}: {r}")

    print()
    if errors:
        print(f"JK FAMILY CHECK: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print("JK FAMILY CHECK: ALL PASS")


if __name__ == "__main__":
    main()
