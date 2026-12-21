#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lemma C (universal constructive chain lemma) machine cross-check.

Register (d,k) = (2m, m), relative coords A = 0:
  W = [0..k-1] u [k+1..4m]   (hole at k, B = 4m = 2d)

Canonical chains, all steps legal unit exchanges (block bottom x -> x-1,
block top y -> y+1) with positive step increment:

  G(p,q,x), 1<=p<q, x>=1, 2x+p+q < k, s = x+p+q:
    downs: exit 0 -> -q   (q moves)
           exit 1 -> -p   (1+p moves)
           shift 2..x down by 1 (x-1 moves)      [holes {0,1} -> {0,x}]
    ups:   staircase k-1->k, k-2->k-1, ..., k-s->k-s+1   (s moves)

  G2(p,q;x1,x2), 1<=x1<x2, 1<=p<q, x1+x2+p+q+x2 < k, s = x1+x2+p+q:
    downs: exit 0 -> -q, exit 1 -> -p,
           hole-1 cascade to x2 (moves 2->1, 3->2, ..., x2->x2-1; x2-1 moves),
           hole-0 cascade to x1 (moves 1->0, 2->1, ..., x1->x1-1; x1 moves)
                                    [holes {0,1} -> {x1,x2}]
    ups:   staircase (s moves)

  H(p;x1), p>=1, x1>=0, 2*x1+p <= k, p+x1 >= 2, L = p+x1:
    downs: exit 0 -> -p  (p moves),
           hole-0 cascade to x1 (1->0, ..., x1->x1-1; x1 moves)
                                    [hole {0} -> {x1}]
    ups:   staircase of L-1 moves + B -> B+1

Checks:
  V1: all valid params, m in 13..30 (relative coords, full legality sim).
  V2: deep m 31..120 with params p,q,x,x1,x2 <= 8.
  V3: random valid params, m in 121..300.
  V4: absolute coords at the 16 census samples: chain built with the actual
      A = min(candidate(2m,m)); final set == repo canonical_witness.
  V5: BFS agreement: canonical chain == BFS parent chain (m=58, cap 16m)
      for the 8 tags observed in K2281.
  V6: step-increment decomposition for the merged-index family tags.
"""
import sys
import random

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of


def g_val(m, p, q, x):
    return 2 * (x + p + q) * (m - x) - 2 * p * q


def g2_val(m, p, q, x1, x2):
    u = x1 + x2
    s = p + q
    return p * p + q * q + m * m - x1 * x1 - x2 * x2 - (m - u - s) ** 2


def h_val(m, p, x1):
    d = 2 * m
    return p * p + m * m + 4 * d + 1 - x1 * x1 - (m + 1 - p - x1) ** 2


def W_rel(m):
    return set(range(0, m)) | set(range(m + 1, 4 * m + 1))


def chain_G(p, q, x, m):
    s = x + p + q
    downs = []
    cur = 0
    for _ in range(q):
        downs.append((cur, cur - 1))
        cur -= 1
    cur = 1
    for _ in range(1 + p):
        downs.append((cur, cur - 1))
        cur -= 1
    for i in range(2, x + 1):
        downs.append((i, i - 1))
    assert len(downs) == s, (len(downs), s)
    ups = [(m - 1 - j, m - j) for j in range(s)]
    return downs, ups


def chain_G2(p, q, x1, x2, m):
    s = x1 + x2 + p + q
    downs = []
    cur = 0
    for _ in range(q):
        downs.append((cur, cur - 1))
        cur -= 1
    cur = 1
    for _ in range(1 + p):
        downs.append((cur, cur - 1))
        cur -= 1
    for i in range(2, x2 + 1):
        downs.append((i, i - 1))
    for i in range(1, x1 + 1):
        downs.append((i, i - 1))
    assert len(downs) == s, (len(downs), s)
    ups = [(m - 1 - j, m - j) for j in range(s)]
    return downs, ups


def chain_H(p, x1, m):
    L = p + x1
    B = 4 * m
    downs = []
    cur = 0
    for _ in range(p):
        downs.append((cur, cur - 1))
        cur -= 1
    for i in range(1, x1 + 1):
        downs.append((i, i - 1))
    assert len(downs) == L, (len(downs), L)
    ups = [(m - 1 - j, m - j) for j in range(L - 1)] + [(B, B + 1)]
    return downs, ups


def witness_G_rel(m, p, q, x):
    S = W_rel(m)
    return (S - {0, x, m - x - p - q}) | {-p, -q, m}


def witness_G2_rel(m, p, q, x1, x2):
    S = W_rel(m)
    return (S - {x1, x2, m - x1 - x2 - p - q}) | {-p, -q, m}


def witness_H_rel(m, p, x1):
    S = W_rel(m)
    B = 4 * m
    return (S - {x1, m + 1 - p - x1, B}) | {-p, m, B + 1}


def simulate(m, downs, ups, witness, family_val, label, errors):
    """Full legality simulation in relative coords. Returns step incs."""
    S = W_rel(m)
    n = 4 * m
    if len(S) != n:
        errors.append((label, "W size"))
        return None
    base_norm = sum(t * t for t in S)
    incs = []
    total = 0
    for j, ((df, dt), (uf, ut)) in enumerate(zip(downs, ups)):
        if df not in S:
            errors.append((label, "down_from not in S", j, df))
            return None
        if uf not in S:
            errors.append((label, "up_from not in S", j, uf))
            return None
        if dt in S:
            errors.append((label, "down_to occupied", j, dt))
            return None
        if ut in S:
            errors.append((label, "up_to occupied", j, ut))
            return None
        if df == uf:
            errors.append((label, "same removed point", j))
            return None
        if dt == ut:
            errors.append((label, "target collision", j))
            return None
        inc = 2 * (uf - df + 1)
        if inc <= 0:
            errors.append((label, "non-positive step inc", j, inc))
            return None
        total += inc
        if total > family_val:
            errors.append((label, "partial sum exceeds family value", j, total, family_val))
            return None
        S = (S - {df, uf}) | {dt, ut}
        if len(S) != n:
            errors.append((label, "size broken", j))
            return None
        incs.append(inc)
    if S != witness:
        errors.append((label, "final set != canonical witness"))
        return None
    fin_norm = sum(t * t for t in S)
    if fin_norm - base_norm != family_val:
        errors.append((label, "total inc mismatch", fin_norm - base_norm, family_val))
        return None
    if sum(incs) != family_val:
        errors.append((label, "step inc sum mismatch"))
        return None
    return incs


def valid_G(m, p, q, x):
    return 1 <= p < q and x >= 1 and 2 * x + p + q < m


def valid_G2(m, p, q, x1, x2):
    return 1 <= x1 < x2 and 1 <= p < q and x1 + x2 + p + q + x2 < m


def valid_H(m, p, x1):
    return p >= 1 and x1 >= 0 and 2 * x1 + p <= m and p + x1 >= 2


def check_G(m, p, q, x, errors):
    downs, ups = chain_G(p, q, x, m)
    wit = witness_G_rel(m, p, q, x)
    return simulate(m, downs, ups, wit, g_val(m, p, q, x), f"G({p},{q},{x})@m={m}", errors)


def check_G2(m, p, q, x1, x2, errors):
    downs, ups = chain_G2(p, q, x1, x2, m)
    wit = witness_G2_rel(m, p, q, x1, x2)
    return simulate(m, downs, ups, wit, g2_val(m, p, q, x1, x2), f"G2({p},{q};{x1},{x2})@m={m}", errors)


def check_H(m, p, x1, errors):
    downs, ups = chain_H(p, x1, m)
    wit = witness_H_rel(m, p, x1)
    return simulate(m, downs, ups, wit, h_val(m, p, x1), f"H({p};{x1})@m={m}", errors)


def v0(errors):
    """Candidate relative structure W = [0..m-1] u [m+1..4m] for m in 5..300."""
    for m in range(5, 301):
        d = 2 * m
        s0 = (d - m) % (2 * d)
        W = candidate(d, s0)
        A = min(W)
        if set(t - A for t in W) != W_rel(m):
            errors.append(("V0", "candidate structure", m))
            return 0
    return 296


def v1(errors):
    cnt = {"G": 0, "G2": 0, "H": 0}
    for m in range(5, 31):
        for x in range(1, m):
            for p in range(1, m):
                for q in range(p + 1, m):
                    if not valid_G(m, p, q, x):
                        continue
                    check_G(m, p, q, x, errors)
                    cnt["G"] += 1
        for x1 in range(1, m):
            for x2 in range(x1 + 1, m):
                for p in range(1, m):
                    for q in range(p + 1, m):
                        if not valid_G2(m, p, q, x1, x2):
                            continue
                        check_G2(m, p, q, x1, x2, errors)
                        cnt["G2"] += 1
        for p in range(1, m + 1):
            for x1 in range(0, m + 1):
                if not valid_H(m, p, x1):
                    continue
                check_H(m, p, x1, errors)
                cnt["H"] += 1
    return cnt


def v2(errors, mlo=31, mhi=120, P=8):
    cnt = 0
    for m in range(mlo, mhi + 1):
        for x in range(1, P + 1):
            for p in range(1, P + 1):
                for q in range(p + 1, P + 1):
                    if valid_G(m, p, q, x):
                        check_G(m, p, q, x, errors)
                        cnt += 1
        for x1 in range(1, P + 1):
            for x2 in range(x1 + 1, P + 1):
                for p in range(1, P + 1):
                    for q in range(p + 1, P + 1):
                        if valid_G2(m, p, q, x1, x2):
                            check_G2(m, p, q, x1, x2, errors)
                            cnt += 1
        for p in range(1, P + 1):
            for x1 in range(0, P + 1):
                if valid_H(m, p, x1):
                    check_H(m, p, x1, errors)
                    cnt += 1
    return cnt


def v3(errors, trials=3000, seed=20261213):
    rng = random.Random(seed)
    cnt = 0
    for _ in range(trials):
        m = rng.randint(121, 300)
        fam = rng.choice(["G", "G2", "H"])
        if fam == "G":
            while True:
                x = rng.randint(1, m // 2)
                p = rng.randint(1, max(1, m // 2 - 1))
                q = rng.randint(p + 1, m // 2)
                if valid_G(m, p, q, x):
                    break
            check_G(m, p, q, x, errors)
        elif fam == "G2":
            while True:
                x1 = rng.randint(1, m // 3)
                x2 = rng.randint(x1 + 1, m // 3 + 1)
                p = rng.randint(1, max(1, m // 3 - 1))
                q = rng.randint(p + 1, m // 3)
                if valid_G2(m, p, q, x1, x2):
                    break
            check_G2(m, p, q, x1, x2, errors)
        else:
            while True:
                p = rng.randint(1, m // 2)
                x1 = rng.randint(0, m // 2)
                if valid_H(m, p, x1):
                    break
            check_H(m, p, x1, errors)
        cnt += 1
    return cnt


def v4(errors):
    """Absolute-coordinate check against repo canonical_witness."""
    sys.path.insert(0, ".")
    from chain_extract import canonical_witness
    samples = [13, 15, 19, 21, 25, 30, 33, 40, 50, 58, 64, 100, 150, 200, 250, 300]
    tags = [
        ("G", (1, 2, 2)), ("G", (1, 2, 3)), ("G", (1, 3, 2)), ("G", (2, 3, 2)),
        ("G", (1, 3, 1)), ("G", (1, 4, 1)), ("G", (2, 3, 1)), ("G", (1, 2, 1)),
        ("G2", (1, 2, 1, 2)), ("H", (1, 2)), ("H", (2, 1)), ("H", (3, 0)),
        ("H", (1, 1)), ("H", (2, 0)),
    ]
    cnt = 0
    for m in samples:
        d = 2 * m
        s0 = (d - m) % (2 * d)
        Wabs = candidate(d, s0)
        A = min(Wabs)
        # sanity: relative structure of the repo candidate
        Wrel_repo = set(t - A for t in Wabs)
        if Wrel_repo != W_rel(m):
            errors.append(("V4", "candidate rel structure mismatch", m))
            continue
        for fam, params in tags:
            if fam == "G":
                p, q, x = params
                if not valid_G(m, p, q, x):
                    continue
                downs, ups = chain_G(p, q, x, m)
                wit_rel = witness_G_rel(m, p, q, x)
                tag = f"G({p},{q},{x})"
            elif fam == "G2":
                p, q, x1, x2 = params
                if not valid_G2(m, p, q, x1, x2):
                    continue
                downs, ups = chain_G2(p, q, x1, x2, m)
                wit_rel = witness_G2_rel(m, p, q, x1, x2)
                tag = f"G2({p},{q};{x1},{x2})"
            else:
                p, x1 = params
                if not valid_H(m, p, x1):
                    continue
                downs, ups = chain_H(p, x1, m)
                wit_rel = witness_H_rel(m, p, x1)
                tag = f"H({p};{x1})"
            # absolute-coordinate simulation
            S = set(Wabs)
            n = 4 * m
            ok = True
            for j, ((df, dt), (uf, ut)) in enumerate(zip(downs, ups)):
                dfa, dta, ufa, uta = df + A, dt + A, uf + A, ut + A
                if dfa not in S or ufa not in S or dta in S or uta in S:
                    errors.append(("V4", "step legality", m, tag, j))
                    ok = False
                    break
                if dfa == ufa or dta == uta:
                    errors.append(("V4", "step collision", m, tag, j))
                    ok = False
                    break
                S = (S - {dfa, ufa}) | {dta, uta}
                if len(S) != n:
                    errors.append(("V4", "size", m, tag, j))
                    ok = False
                    break
            if not ok:
                continue
            repo_wit = canonical_witness(m, tag)
            if tuple(sorted(S)) != repo_wit:
                errors.append(("V4", "final != repo canonical_witness", m, tag))
                continue
            if S != {t + A for t in wit_rel}:
                errors.append(("V4", "abs/rel witness mismatch", m, tag))
                continue
            cnt += 1
    return cnt, len(samples) * len(tags)


def v5(errors):
    """BFS agreement at m=58 (cap 16m) for the K2281 observed tags."""
    from chain_extract import bfs_parents, canonical_witness
    m = 58
    W, parent = bfs_parents(m, 16 * m)
    tags = ["G(1,2,2)", "G(1,2,3)", "G2(1,2;1,2)", "G(1,3,2)",
            "H(1;2)", "H(2;1)", "H(3;0)", "G(2,3,2)"]
    A = min(W)
    res = {}
    for tag in tags:
        X = canonical_witness(m, tag)
        if X not in parent:
            res[tag] = "NOT REACHABLE"
            errors.append(("V5", "BFS cannot reach witness", tag))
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
        # canonical chain steps in absolute coords
        if tag.startswith("G2("):
            pq, xx = tag[3:-1].split(";")
            p, q = map(int, pq.split(","))
            x1, x2 = map(int, xx.split(","))
            downs, ups = chain_G2(p, q, x1, x2, m)
        elif tag.startswith("G("):
            p, q, x = map(int, tag[2:-1].split(","))
            downs, ups = chain_G(p, q, x, m)
        else:
            p, x1 = map(int, tag[2:-1].split(";"))
            downs, ups = chain_H(p, x1, m)
        canon_steps = []
        for (df, dt), (uf, ut) in zip(downs, ups):
            canon_steps.append((sorted([df + A, uf + A]), sorted([dt + A, ut + A])))
        res[tag] = "MATCH" if canon_steps == bfs_steps else "DIFFERS"
    return res


def v6():
    """Step-increment decomposition for merged-index family tags (m=58)."""
    m = 58
    tags = [
        ("G(1,2,2)", ("G", (1, 2, 2))),
        ("F(1,3)=G(1,3,1)", ("G", (1, 3, 1))),
        ("G(1,2,3)", ("G", (1, 2, 3))),
        ("G2(1,2;1,2)", ("G2", (1, 2, 1, 2))),
        ("G(1,3,2)", ("G", (1, 3, 2))),
        ("F(2,3)=G(2,3,1)", ("G", (2, 3, 1))),
        ("F(1,4)=G(1,4,1)", ("G", (1, 4, 1))),
        ("H(1;2)", ("H", (1, 2))),
        ("H(2;1)", ("H", (2, 1))),
        ("H(3;0)", ("H", (3, 0))),
        ("GA=H(1;1)", ("H", (1, 1))),
        ("GC=H(2;0)", ("H", (2, 0))),
        ("GB=F(2)=G(1,2,1)", ("G", (1, 2, 1))),
    ]
    out = []
    for name, (fam, params) in tags:
        errs = []
        if fam == "G":
            p, q, x = params
            incs = check_G(m, p, q, x, errs)
            val = g_val(m, p, q, x)
        elif fam == "G2":
            p, q, x1, x2 = params
            incs = check_G2(m, p, q, x1, x2, errs)
            val = g2_val(m, p, q, x1, x2)
        else:
            p, x1 = params
            incs = check_H(m, p, x1, errs)
            val = h_val(m, p, x1)
        status = "OK" if incs is not None and not errs else "FAIL"
        out.append((name, val, incs, status))
    return out


def main():
    errors = []
    print("== V0: candidate relative structure, m in 5..300")
    c0 = v0(errors)
    print(f"  V0 registers: {c0}  {'PASS' if not errors else 'FAIL'}")

    print("== V1: all valid params, m in 5..30 (relative coords)")
    cnt = v1(errors)
    print(f"  V1 chains: G={cnt['G']} G2={cnt['G2']} H={cnt['H']} "
          f"total={cnt['G']+cnt['G2']+cnt['H']}  {'PASS' if not errors else 'FAIL'}")
    e1 = len(errors)
    for e in errors[:5]:
        print("   ", e)

    print("== V2: deep m 31..120, params <= 8")
    c2 = v2(errors)
    print(f"  V2 chains: {c2}  errors so far +{len(errors)-e1}")
    e2 = len(errors)
    for e in errors[e1:e1+5]:
        print("   ", e)

    print("== V3: random valid params, m in 121..300 (3000 trials)")
    c3 = v3(errors)
    print(f"  V3 chains: {c3}  errors so far +{len(errors)-e2}")
    e3 = len(errors)
    for e in errors[e2:e2+5]:
        print("   ", e)

    print("== V4: absolute coords vs repo canonical_witness, 16 census samples")
    c4, tot4 = v4(errors)
    print(f"  V4 chains checked: {c4} (of {tot4} tag-sample pairs; invalid params skipped) "
          f" errors +{len(errors)-e3}")
    e4 = len(errors)
    for e in errors[e3:e3+5]:
        print("   ", e)

    print("== V5: BFS agreement at m=58 (cap 16m)")
    res5 = v5(errors)
    for tag, r in res5.items():
        print(f"  {tag}: {r}")

    print("== V6: step-increment decomposition at m=58")
    for name, val, incs, status in v6():
        if incs is None:
            print(f"  {name}: {status}")
        else:
            print(f"  {name}: total={val} steps={len(incs)} incs={incs} {status}")

    print()
    if errors:
        print(f"LEMMA C CHECK: FAIL ({len(errors)} errors)")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print("LEMMA C CHECK: ALL PASS")


if __name__ == "__main__":
    main()
