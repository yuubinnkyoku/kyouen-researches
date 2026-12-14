#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structure the 833 one-off residual states beyond families Q/Q~.

The published boundary decomposition (K2288 addendum 3) fits families
over pairs (m, m+1) with integer-slope affine schemas, so any state
family that lives on a single parity class (or whose block endpoints
carry half-integer slopes in m) is structurally invisible to the fit
and lands in the one-off pool.  Families Q/Q~ (K2296) were the first
such: 36 of the 833 one-offs are their members.

Method (structure-based, NOT canon-path based -- canon paths have
m-dependent length for chain-length-varying families like Q, so path
matching fails even on Q itself; control-verified):
  two one-off states X at m and Y at m+2 with equal block count define
  a shift vector delta (per block-side).  A SAME-PARITY CHAIN is a
  maximal sequence X(m), X+delta(m+2), X+2*delta(m+4), ... with every
  member a one-off at its m.  Constant delta means every block
  endpoint is affine in m with slope delta/2 (half-integer slopes
  allowed -- exactly the regime the (m, m+1) integer-slope pair-fit
  cannot see).

Stages:
  C0: control -- with all 833 one-offs, the method must rediscover
      Q (len 19, even) and Q~ (len 17, odd) with their known shifts.
  T1: regenerate the boundary decomposition verbatim, remove the 36
      Q/Q~ members.
  T2: build all maximal same-parity chains over the remaining 797.
  T3: for every chain: endpoints are affine by construction (assert);
      fit inc exactly (affine, else quadratic) and assert on all
      members; algebraic inc cross-check per member.
  T4: absorption accounting; chains of length >= 3 are reported as
      candidate single-parity families (length-2 chains are weak
      evidence and listed separately).

Epistemic status: computed (finite complete enumeration on
[1, 111), machine-verified per m).  Chains are observed presence,
NOT proved presence intervals; no universal claims are made here.
The m >= 111 theorem (K2288) is unaffected.
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
import q20_theorem
import q20_smallm
from q20_extract import bfs, schema_eval
from q20_boundary import presence_interval
from cap_threshold_curve import Q_state, Qt_state, inc_algebraic

M20 = 111
CAP_C = 20


def decompose():
    """Verbatim boundary decomposition: oneoff[m], stateinc[m]."""
    families = q20_smallm.fit(1)
    for k, (schema, fam) in enumerate(sorted(families.items())):
        fam["tag"] = f"B{k:03d}"
    assert len(families) == 426
    oneoff = {}
    stateinc = {}
    for m in range(1, M20):
        seen, par = bfs(m, CAP_C * m)
        S = q20_theorem.S20(m)
        ex = set(seen) - S
        assert not (S - set(seen)), f"m={m}: S20 not reachable"
        pred = set()
        for schema, fam in families.items():
            iv = presence_interval(schema, fam["inc"])
            if iv is None:
                continue
            lo, hi = iv
            if lo <= m <= hi:
                ev = schema_eval(schema, m)
                valid = all(s <= e for s, e in ev) and all(
                    ev[k2][1] + 2 <= ev[k2 + 1][0]
                    for k2 in range(len(ev) - 1))
                if valid:
                    pred.add(ev)
        resid = ex - pred
        assert not (pred - ex), f"m={m}: phantom states"
        oneoff[m] = resid
        stateinc[m] = seen
    n = sum(len(v) for v in oneoff.values())
    assert n == 833, n
    return oneoff, stateinc


def delta_between(X, Y):
    if len(X) != len(Y):
        return None
    d = []
    for (s1, e1), (s2, e2) in zip(X, Y):
        d.append(s2 - s1)
        d.append(e2 - e1)
    return tuple(d)


def shift(state, d):
    return tuple((s + d[2 * i], e + d[2 * i + 1])
                 for i, (s, e) in enumerate(state))


def build_chains(oneoff):
    """All maximal same-parity chains (member tuples), len >= 2."""
    chains = set()
    for m in range(1, M20 - 2):
        for X in oneoff.get(m, ()):
            for Y in oneoff.get(m + 2, ()):
                if len(Y) != len(X):
                    continue
                d = delta_between(X, Y)
                members = [(m, X)]
                cur_m, cur = m, X
                while True:
                    nxt = shift(cur, d)
                    if nxt in oneoff.get(cur_m + 2, set()):
                        members.append((cur_m + 2, nxt))
                        cur_m += 2
                        cur = nxt
                    else:
                        break
                cur_m, cur = m, X
                back = tuple(-x for x in d)
                while True:
                    prv = shift(cur, back)
                    if prv in oneoff.get(cur_m - 2, set()):
                        members.insert(0, (cur_m - 2, prv))
                        cur_m -= 2
                        cur = prv
                    else:
                        break
                if len(members) >= 2:
                    chains.add(tuple(members))
    return chains


def fit_affine(pts):
    if len(pts) < 2:
        return None
    (m1, v1), (m2, v2) = pts[0], pts[1]
    a = Fraction(v2 - v1, m2 - m1)
    b = Fraction(v1) - a * m1
    for (mm, vv) in pts:
        if a * mm + b != vv:
            return None
    return (a, b)


def fit_quadratic(pts):
    if len(pts) < 3:
        return None
    (x1, y1), (x2, y2), (x3, y3) = pts[0], pts[1], pts[2]
    d = (x1 - x2) * (x1 - x3) * (x2 - x3)
    if d == 0:
        return None
    A = Fraction(y1 * (x2 - x3) + y2 * (x3 - x1) + y3 * (x1 - x2), d)
    B = Fraction(y1 * (x3 * x3 - x2 * x2) + y2 * (x1 * x1 - x3 * x3)
                 + y3 * (x2 * x2 - x1 * x1), -d)
    C = Fraction(y1 * x2 * x3 * (x2 - x3) + y2 * x1 * x3 * (x3 - x1)
                 + y3 * x1 * x2 * (x1 - x2), d)
    for (mm, vv) in pts:
        if A * mm * mm + B * mm + C != vv:
            return None
    return (A, B, C)


def fit_cubic(pts):
    """Exact cubic fit (Lagrange on the first 4 points), verified on all.

    inc = norm(state) - norm(W) with affine endpoints is a degree-<=3
    polynomial in m (Faulhaber), so cubic is the natural closure.
    """
    if len(pts) < 4:
        return None
    xs = [p[0] for p in pts[:4]]
    ys = [Fraction(p[1]) for p in pts[:4]]
    coeffs = [Fraction(0)] * 4
    for i in range(4):
        num = [Fraction(1)]
        den = Fraction(1)
        for j in range(4):
            if j == i:
                continue
            num = poly_mul(num, (Fraction(-xs[j]), Fraction(1)))
            den *= (xs[i] - xs[j])
        for k in range(len(num)):
            coeffs[k] += num[k] * ys[i] / den
    for (mm, vv) in pts:
        acc = Fraction(0)
        for c in reversed(coeffs):
            acc = acc * mm + c
        if acc != vv:
            return None
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    return tuple(coeffs)


def poly_mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def chain_info(members, stateinc):
    ms = [m for (m, st) in members]
    par = ms[0] % 2
    assert all(mm % 2 == par for mm in ms)
    nb = len(members[0][1])
    assert all(len(st) == nb for (_, st) in members)
    # endpoints affine with slope delta/2 (by construction); verify
    d0 = delta_between(members[0][1], members[1][1])
    for i in range(len(members) - 1):
        assert delta_between(members[i][1], members[i + 1][1]) == d0
    ep_forms = []
    for b in range(nb):
        for side in range(2):
            pts = [(m, st[b][side]) for (m, st) in members]
            f = fit_affine(pts)
            assert f is not None, "endpoint not affine (impossible)"
            ep_forms.append(f)
    incs = [(m, stateinc[m][st]) for (m, st) in members]
    for (m, st) in members:
        assert inc_algebraic(st, m) == stateinc[m][st]
    inc_fit = fit_affine(incs)
    inc_kind = "affine"
    if inc_fit is None:
        inc_fit = fit_quadratic(incs)
        inc_kind = "quadratic" if inc_fit is not None else "unfitted"
    if inc_fit is None:
        inc_fit = fit_cubic(incs)
        inc_kind = "cubic" if inc_fit is not None else "unfitted"
    return {
        "len": len(members),
        "parity": "even" if par == 0 else "odd",
        "ms": ms,
        "blocks": nb,
        "delta": list(d0),
        "endpoint_forms": [[str(a), str(b)] for (a, b) in ep_forms],
        "inc_kind": inc_kind,
        "inc_form": None if inc_fit is None else [str(x) for x in inc_fit],
    }


def main():
    q20_theorem.load()
    assert len(q20_theorem.PATTERNS) == 207

    print("== T1: boundary decomposition regeneration (verbatim)")
    oneoff, stateinc = decompose()
    print("  families 426 + one-offs 833, 0 phantoms (asserted)")

    print("== C0: control -- rediscover Q/Q~ with structure-based chains")
    chains_all = build_chains(oneoff)
    q_chains = [c for c in chains_all
                if any(st == Q_state(m) for (m, st) in c)]
    qt_chains = [c for c in chains_all
                 if any(st == Qt_state(m) for (m, st) in c)]
    q_best = max(q_chains, key=len) if q_chains else None
    qt_best = max(qt_chains, key=len) if qt_chains else None
    assert q_best is not None and len(q_best) == 19, \
        f"Q chain not rediscovered: {len(q_best) if q_best else 0}"
    # Q~(3) is the degenerate 2-block head (the (0, h-2) block appears
    # from m=5), so the constant-block-count chain covers m=5..35 only.
    assert qt_best is not None and len(qt_best) == 16, \
        f"Q~ chain not rediscovered: {len(qt_best) if qt_best else 0}"
    assert all(st == Q_state(m) for (m, st) in q_best)
    assert all(st == Qt_state(m) for (m, st) in qt_best)
    assert qt_best[0][0] == 5 and qt_best[-1][0] == 35
    assert Qt_state(3) in oneoff[3], "Q~(3) degenerate head missing"
    print(f"  Q: len {len(q_best)} even m {q_best[0][0]}..{q_best[-1][0]}, "
          f"delta {delta_between(q_best[0][1], q_best[1][1])}")
    print(f"  Q~: len {len(qt_best)} odd m {qt_best[0][0]}.."
          f"{qt_best[-1][0]} (m=3 degenerate 2-block head is a "
          f"singleton), delta "
          f"{delta_between(qt_best[0][1], qt_best[1][1])}")
    print("  CONTROL PASS (method valid on the known families)")

    # remove Q/Q~ members (keep the pre-removal pool for ladder
    # presence checks: Q/Q~ themselves are members of it)
    oneoff_pre = {m: set(v) for m, v in oneoff.items()}
    for m in range(1, M20):
        if m % 2 == 0 and 2 <= m <= 38:
            assert Q_state(m) in oneoff[m]
            oneoff[m].discard(Q_state(m))
        if m % 2 == 1 and 3 <= m <= 35:
            assert Qt_state(m) in oneoff[m]
            oneoff[m].discard(Qt_state(m))
    n_rem = sum(len(v) for v in oneoff.values())
    assert n_rem == 797, n_rem
    print(f"  Q/Q~ removed: 36; remaining one-offs: {n_rem}")

    print("== T2: same-parity chains over the remaining 797")
    chains = build_chains(oneoff)
    sizes = {}
    for c in chains:
        sizes[len(c)] = sizes.get(len(c), 0) + 1
    print(f"  chains: {len(chains)}; size distribution: "
          f"{sorted(sizes.items())}")
    # distinct-state coverage (chains overlap: one state can sit on
    # several shift vectors)
    cov2 = set()
    cov3 = set()
    maxchain = {}
    for c in chains:
        for (m, st) in c:
            maxchain[(m, st)] = max(maxchain.get((m, st), 1), len(c))
        if len(c) >= 2:
            cov2.update(c)
        if len(c) >= 3:
            cov3.update(c)
    print(f"  distinct states on a chain len>=2: {len(cov2)} / {n_rem}")
    print(f"  distinct states on a chain len>=3: {len(cov3)} / {n_rem}")
    dist = {}
    for L in maxchain.values():
        dist[L] = dist.get(L, 0) + 1
    print(f"  per-state max chain length distribution: "
          f"{sorted(dist.items())}")

    print("== T3: exact fits per chain (len >= 3)")
    infos = []
    n_aff = n_quad = n_cub = n_unf = 0
    for c in sorted(chains, key=lambda c: (-len(c), c[0][0])):
        if len(c) < 3:
            continue
        info = chain_info(c, stateinc)
        infos.append(info)
        if info["inc_kind"] == "affine":
            n_aff += 1
        elif info["inc_kind"] == "quadratic":
            n_quad += 1
        elif info["inc_kind"] == "cubic":
            n_cub += 1
        else:
            n_unf += 1
    print(f"  chains len>=3: {len(infos)}; inc fits: affine={n_aff} "
          f"quadratic={n_quad} cubic={n_cub} unfitted={n_unf}")

    print("== T4: report")
    print(f"  chains len>=3 (candidate single-parity families): "
          f"{len(infos)}")
    for i in infos[:30]:
        inc = i["inc_form"]
        if i["inc_kind"] == "affine":
            a, b = inc
            inc_s = f"({a})m+({b})"
        elif i["inc_kind"] == "quadratic":
            inc_s = f"({inc[0]})m^2+({inc[1]})m+({inc[2]})"
        elif i["inc_kind"] == "cubic":
            inc_s = " + ".join(
                f"({c})m^{k}" if k > 1 else (f"({c})m" if k == 1 else
                                            f"({c})")
                for k, c in enumerate(inc))
        else:
            inc_s = "unfitted"
        print(f"    len={i['len']:3d} {i['parity']:4s} m={i['ms'][0]}.."
              f"{i['ms'][-1]} blocks={i['blocks']} delta={i['delta']} "
              f"inc={inc_s}")

    result = {
        "n_oneoff_total": 833,
        "n_QQtilde": 36,
        "n_remaining": 797,
        "n_chains": len(chains),
        "size_distribution": {str(k): v for k, v in sorted(sizes.items())},
        "distinct_cov_len2": len(cov2),
        "distinct_cov_len3": len(cov3),
        "per_state_max_chain_len_dist":
            {str(k): v for k, v in sorted(dist.items())},
        "inc_fits": {"affine": n_aff, "quadratic": n_quad,
                     "cubic": n_cub, "unfitted": n_unf},
        "control": {"Q_len": 19, "Qt_len": 16, "pass": True},
        "chains": infos,
    }

    # ---------- S5: the quadratic ladder L_k ----------
    print("== S5: quadratic ladder L_k (generalizes Q(k=0)/Q~(k=1))")
    print("  L_k(m) = {-k-1} u [0,(m-k)/2-2] u [(m-k)/2+1,4m],")
    print("           m = k (mod 2), canonical merge at k=0")
    print("  claimed inc = (m+k)(m+k+2)/2  [k=0: Q, k=1: Q~]")
    ladder = {}
    for k in range(0, 13):
        # algebraic inc identity wherever the state is well-formed
        alg_ok = 0
        present = []
        for m in range(1, M20):
            if m % 2 != k % 2:
                continue
            h = (m - k) // 2
            blocks = [(-k - 1, -k - 1)]
            if 0 <= h - 2:
                blocks.append((0, h - 2))
            blocks.append((h + 1, 4 * m))
            # canonical merge of consecutive-integer blocks
            merged = [blocks[0]]
            for b in blocks[1:]:
                if merged[-1][1] + 1 == b[0]:
                    merged[-1] = (merged[-1][0], b[1])
                else:
                    merged.append(b)
            st = tuple(merged)
            valid = all(s <= e for s, e in st) and all(
                st[i][1] + 2 <= st[i + 1][0] for i in range(len(st) - 1))
            if not valid:
                continue
            # inc identity inc = (k+1)^2 + m^2 - (h-1)^2 - h^2
            # = (m+k)(m+k+2)/2 requires h >= 1 (the telescoping range
            # [h-1, m-1] must be a sub-range of [0, m-1]); h = 0
            # (m = k) is a degenerate head outside the family domain.
            if h >= 1:
                assert inc_algebraic(st, m) == (m + k) * (m + k + 2) // 2, \
                    (k, m, "ladder inc identity failed")
                alg_ok += 1
            if k == 0:
                if st == Q_state(m) and st in oneoff_pre[m]:
                    present.append(m)
            elif k == 1:
                if st == Qt_state(m) and st in oneoff_pre[m]:
                    present.append(m)
            else:
                if st in oneoff[m]:
                    present.append(m)
        ladder[str(k)] = present
        pshow = str(present) if len(present) <= 40 else \
            str(present[:8])[:-1] + ", ..., " + str(present[-3:]) + "]"
        print(f"    k={k:2d}: inc identity verified on {alg_ok} m-values; "
              f"one-off presence at {len(present)} m: {pshow}")
    # consistency: ladder presence must contain the observed chains
    for k in range(2, 8):
        pk = ladder[str(k)]
        assert pk == sorted(set(pk))
    # cap-root closure: presence interval == {m = k mod 2, k+2 <= m
    # <= m_max(k)} with m_max from inc <= 20m (upper root of
    # m^2 - (38-2k)m + k(k+2) = 0); absence beyond is PROVED by
    # inc > cap (inc is a state function), presence inside computed.
    print("  cap-root closure check:")
    for k in range(0, 13):
        disc = 1444 - 160 * k
        if disc < 0:
            m_max = None
        else:
            r = ((38 - 2 * k) + math.isqrt(disc)) / 2
            m_max = int(r)
            while m_max * m_max - (38 - 2 * k) * m_max + k * (k + 2) > 0:
                m_max -= 1
            while (m_max + 2) * (m_max + 2) - (38 - 2 * k) * (m_max + 2) \
                    + k * (k + 2) <= 0 and (m_max + 2) % 2 == k % 2:
                m_max += 2
        pk = ladder[str(k)]
        if m_max is None:
            assert not pk, (k, "presence despite disc < 0")
            print(f"    k={k:2d}: disc < 0, inc > cap for all m: "
                  f"absence PROVED, presence 0")
            continue
        expected = list(range(k + 2, m_max + 1, 2))
        assert pk == expected, (k, pk[:5], expected[:5])
        print(f"    k={k:2d}: presence == all m={k} mod 2 in "
              f"[{k + 2}, {m_max}] ({len(pk)} values); absence "
              f"outside PROVED (inc > cap)")
    result["ladder_presence"] = ladder
    with open("oneoff-structure.json", "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print("ONEOFF_STRUCTURE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
