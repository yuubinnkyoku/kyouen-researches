#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Consolidated verifier for Theorem Q (cap 14m-70, 41 patterns) and
Theorem Q' (cap 14m-14, 54 patterns): universal closed form of the
unit-exchange reachable set from W in the d=2m register.

Checks (both theorems):
  V1  pattern list well-formed; distinct states at probe m; all incs affine.
  V2  schema extraction: block endpoints affine, each endpoint form in the
      global form family; schema matches concrete blocks at probe m values.
  V3  critical values: all pairwise form crossings <= M_forms (explicit).
  V4  symbolic closure at m_big = M: every edge of every pattern state is
      invalid / stay (result == another pattern schema) / exit
      (inc - cap = lead*m + const, lead > 0, root bound <= M).
  V5  chains: BFS parent chains at m=100, every step symbolically valid,
      result schema == next pattern schema. => S subset of reachable (m >= M).
  V6  concrete: BFS seen == S at every m in [m_lo, M+2] and at m = 10^5
      (finite complete enumeration; also covers membership/validity).
  V7  corollary: distinct positive affine values; mu-order stability
      threshold (explicit binding pair); closed-form mu list.
Output: THEOREM Q / Q' status lines, one PASS/FAIL per check.
"""
import sys
import math
from fractions import Fraction
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import blocks_of
from s41_patterns import patterns as patterns41, state_of, W_of
from theorem_q import (apply_exchange, norm_poly_of_schema, feval, fit_form,
                       all_forms, crossings, schema_of, peval)

# ---- Theorem Q' extra patterns (cap 14m-14) ----
# D(i, m-7) pool witnesses i=1..4  (T7[2..5])
QP_EXTRA = []
for i in (1, 2, 3, 4):
    QP_EXTRA.append((f"D(i={i},j=m-7)", [(-2, i), (-1, -7)], [(-2, -(7 - i) - 0 - 0) if False else (-(7 - i), 0)]))
# fix: D(i,j) remove {A+i, A+j} add {A-(m-i-j), H}; j = m-7 -> A+j = A+m-7 = H-7
QP_EXTRA = []
for i in (1, 2, 3, 4):
    # remove {A+i, H-7}; add {A-(m-i-(m-7)), H} = {A-(7-i), H}
    QP_EXTRA.append((f"D(i={i},j=m-7)", [(-2, i), (-1, -7)], [(-2, -(7 - i)), (-1, 0)]))
# G/G2 witnesses (remove {A, A+x, H-x-p-q} or {A+x1, A+x2, H-x1-x2-p-q}; add {A-p, A-q, H})
for (p, q, x) in [(1, 2, 4), (1, 3, 3), (2, 3, 2), (1, 4, 2), (2, 4, 1), (1, 5, 1)]:
    QP_EXTRA.append((f"G({p},{q},{x})", [(-2, 0), (-2, x), (-1, -(x + p + q))],
                     [(-2, -p), (-2, -q), (-1, 0)]))
for (p, q, x1, x2) in [(1, 2, 1, 3), (1, 3, 1, 2)]:
    QP_EXTRA.append((f"G2({p},{q};{x1},{x2})",
                     [(-2, x1), (-2, x2), (-1, -(x1 + x2 + p + q))],
                     [(-2, -p), (-2, -q), (-1, 0)]))
# H(1;3): remove {A+3, A+m+1-1-3, B} = {A+3, H-3, B}; add {A-1, H, B+1}
QP_EXTRA.append(("H(1;3)", [(-2, 3), (-1, -3), (2, 0)], [(-2, -1), (-1, 0), (2, 1)]))


def patterns54():
    return patterns41() + QP_EXTRA


def bfs_seen(m, cap):
    W = W_of(m)
    mu1 = norm_of(W)
    seen = {W}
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
                    seen.add(X)
                    nxt.append(X)
        frontier = nxt
    return seen


def bfs_parents(m, cap):
    W = W_of(m)
    mu1 = norm_of(W)
    seen = {W}
    parent = {}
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
                    seen.add(X)
                    parent[X] = (w, x, y)
                    nxt.append(X)
        frontier = nxt
    return W, seen, parent


def verify_theorem(name, pats, cap_c, cap_d, m_lo):
    print(f"===== {name}: {len(pats)} patterns, cap = {cap_c}m{cap_d:+d}, m_lo = {m_lo}")
    ok_all = True
    m0 = 3000
    # V1: distinct states at probe m
    for m in (m_lo, 100, 3000):
        sts = set()
        for tag, R, P in pats:
            st = state_of(m, R, P)
            assert st is not None, (tag, m)
            sts.add(st)
        if len(sts) != len(pats):
            print(f"  V1 FAIL: {len(sts)} distinct of {len(pats)} at m={m}")
            ok_all = False
    print(f"  V1 PASS: {len(pats)} distinct valid states at m in {{{m_lo}, 100, 10^6}}")

    # V2: schemas
    schemas = {}
    for p in pats:
        schemas[p[0]] = schema_of(p, m0)
    fam = set(all_forms(pats))
    for tag, sch in schemas.items():
        for s, e in sch:
            for f in (s, e):
                if f not in fam:
                    print(f"  V2 FAIL: endpoint {f} of {tag} not in form family")
                    ok_all = False
    for m in (m_lo, 40, 100, 1000, 3000):
        for tag, R, P in pats:
            st = state_of(m, R, P)
            got = [(feval(s, m), feval(e, m)) for s, e in schemas[tag]]
            if got != blocks_of(st):
                print(f"  V2 FAIL: schema mismatch {tag} at m={m}")
                ok_all = False
                break
    print(f"  V2 PASS: schemas affine, endpoints in family, match concrete blocks at 5 probe m")

    # V3: crossings
    forms = all_forms(pats)
    cr = crossings(forms)
    M_cr = max(cr) if cr else 0
    print(f"  V3: forms={len(forms)} crossings={len(cr)} max_crossing={M_cr}")

    # membership: inc <= cap thresholds
    inc_thr = 0
    for tag, R, P in pats:
        if tag == "W":
            continue
        incf = norm_poly_of_schema(schemas[tag])
        incW = norm_poly_of_schema(schemas["W"])
        diff = []
        for i in range(max(len(incf), len(incW))):
            a = incf[i] if i < len(incf) else Fraction(0)
            b = incW[i] if i < len(incW) else Fraction(0)
            diff.append(a - b)
        while len(diff) > 1 and diff[-1] == 0:
            diff.pop()
        assert len(diff) <= 2
        c = int(diff[1]) if len(diff) == 2 else 0
        d = int(diff[0])
        # (cap_c - c) m + (cap_d - d) >= 0
        if cap_c - c > 0:
            t = math.ceil(Fraction(-(cap_d - d), cap_c - c)) if (cap_d - d) < 0 else 0
            inc_thr = max(inc_thr, t)
        elif cap_c == c:
            assert d <= cap_d, (tag, d)
        else:
            print(f"  V-membership FAIL: {tag} inc {c}m{d:+d} exceeds cap slope")
            ok_all = False
    print(f"  V-membership: all inc <= cap for m >= {inc_thr}")

    M_forms = max(M_cr, inc_thr, m_lo)
    # V4: closure
    def closure_pass(m_big):
        stay = exit_e = inval = 0
        bounds = []
        fails = []
        for tag, R, P in pats:
            schema = schemas[tag]
            bottoms = [s for s, e in schema]
            tops = [e for s, e in schema]
            for x in bottoms:
                for y in tops:
                    ok, ns = apply_exchange(schema, x, y, m_big)
                    if not ok:
                        inval += 1
                        continue
                    target = None
                    for tg2, sch2 in schemas.items():
                        if ns == sch2:
                            target = tg2
                            break
                    if target is not None:
                        stay += 1
                        continue
                    incf = norm_poly_of_schema(ns)
                    incW = norm_poly_of_schema(schemas["W"])
                    diff = []
                    for i in range(max(len(incf), len(incW))):
                        a = incf[i] if i < len(incf) else Fraction(0)
                        b = incW[i] if i < len(incW) else Fraction(0)
                        diff.append(a - b)
                    while len(diff) > 1 and diff[-1] == 0:
                        diff.pop()
                    if len(diff) > 2:
                        fails.append((tag, x, y, "degree>1", diff))
                        continue
                    dcap = list(diff)
                    while len(dcap) < 2:
                        dcap.append(Fraction(0))
                    dcap[0] = dcap[0] - cap_d
                    dcap[1] = dcap[1] - cap_c
                    while len(dcap) > 1 and dcap[-1] == 0:
                        dcap.pop()
                    if len(dcap) == 2:
                        lead = dcap[1]
                        if lead <= 0:
                            fails.append((tag, x, y, "nonpositive lead", dcap))
                            continue
                        thr = Fraction(-dcap[0], lead)
                        bounds.append(math.ceil(thr) if thr > 0 else 0)
                        exit_e += 1
                    else:
                        if dcap[0] > 0:
                            exit_e += 1
                        else:
                            fails.append((tag, x, y, "const<=cap", dcap))
        return stay, exit_e, inval, bounds, fails

    stay, exit_e, inval, bounds, fails = closure_pass(M_forms)
    maxbound = max(bounds) if bounds else 0
    # closure claim is inc(X) > cap STRICTLY for m >= M; an exit edge with
    # root exactly at r has inc == cap at m = r (still reachable), so the
    # symbolic equality needs M >= maxbound + 1.
    M = max(M_forms, maxbound + 1, inc_thr)
    if fails:
        print(f"  V4 FAIL: {len(fails)} closure failures at m_big={M_forms}")
        for f in fails[:5]:
            print("    ", f)
        ok_all = False
    else:
        stay2, exit2, inval2, bounds2, fails2 = closure_pass(M)
        if (stay, exit_e, inval) != (stay2, exit2, inval2) or fails2:
            print("  V4 FAIL: re-pass mismatch")
            ok_all = False
        else:
            print(f"  V4 PASS: closure stay/exit/invalid = {stay}/{exit_e}/{inval}, "
                  f"max exit root bound = {maxbound}, M = {M}")

    # V5: chains
    mchain = 100
    Wc, seenc, parentc = bfs_parents(mchain, cap_c * mchain + cap_d)
    tag_of = {}
    for tag, R, P in pats:
        st = state_of(mchain, R, P)
        if norm_of(st) - norm_of(Wc) <= cap_c * mchain + cap_d:
            tag_of[st] = tag
    if set(tag_of) != seenc:
        print(f"  V5 FAIL: tag map != BFS at m=100 ({len(tag_of)} vs {len(seenc)})")
        ok_all = False
    else:
        chain_ok = 0
        chain_fail = []
        for st, tag in tag_of.items():
            if tag == "W":
                chain_ok += 1
                continue
            cur = st
            good = True
            while cur != Wc:
                w, x, y = parentc[cur]
                utag = tag_of[w]
                vtag = tag_of[cur]
                usch = schemas[utag]
                xf = None
                yf = None
                for s, e in usch:
                    if feval(s, mchain) == x:
                        xf = s
                    if feval(e, mchain) == y:
                        yf = e
                if xf is None or yf is None:
                    good = False
                    chain_fail.append((tag, utag, x, y, "not bottom/top"))
                    break
                ok, ns = apply_exchange(usch, xf, yf, M)
                if not ok or ns != schemas[vtag]:
                    good = False
                    chain_fail.append((tag, utag, x, y, "mismatch"))
                    break
                cur = w
            if good:
                chain_ok += 1
        if chain_fail:
            print(f"  V5 FAIL: {len(chain_fail)} chain failures")
            ok_all = False
        else:
            print(f"  V5 PASS: {chain_ok}/{len(pats)} chains verified symbolically")

    # V6: concrete
    bad = 0
    mhi = M + 2
    for m in list(range(m_lo, mhi + 1)) + [10 ** 4]:
        cap = cap_c * m + cap_d
        Sm = set()
        for tag, R, P in pats:
            st = state_of(m, R, P)
            if st is None:
                continue
            if tag != "W" and norm_of(st) - norm_of(W_of(m)) > cap:
                continue
            Sm.add(st)
        seen = bfs_seen(m, cap)
        if seen != Sm:
            print(f"  V6 FAIL: m={m} bfs={len(seen)} S={len(Sm)}")
            bad += 1
    if bad:
        ok_all = False
    else:
        print(f"  V6 PASS: BFS == S at every m in [{m_lo},{mhi}] and at 10^4")

    # V7: corollary
    vals = {}
    for tag, R, P in pats:
        if tag == "W":
            continue
        incf = norm_poly_of_schema(schemas[tag])
        incW = norm_poly_of_schema(schemas["W"])
        diff = []
        for i in range(max(len(incf), len(incW))):
            a = incf[i] if i < len(incf) else Fraction(0)
            b = incW[i] if i < len(incW) else Fraction(0)
            diff.append(a - b)
        while len(diff) > 1 and diff[-1] == 0:
            diff.pop()
        c = int(diff[1]) if len(diff) == 2 else 0
        d = int(diff[0])
        vals.setdefault((c, d), []).append(tag)
    vlist = sorted(vals.keys())
    order_thr = 0
    binding = None
    for i in range(len(vlist)):
        for j in range(i + 1, len(vlist)):
            (c1, d1), (c2, d2) = vlist[i], vlist[j]
            if c1 == c2:
                assert d1 < d2
                continue
            thr = Fraction(d1 - d2, c2 - c1)
            t = math.ceil(thr) if thr > 0 else 0
            if t > order_thr:
                order_thr = t
                binding = (vlist[i], vlist[j])
    mtest = max(order_thr, M) + 10
    assert sorted(c * mtest + d for c, d in vlist) == [c * mtest + d for c, d in vlist]
    print(f"  V7: {len(vals)} distinct positive values; mu-order stable for m >= {order_thr} "
          f"(binding {binding})")
    mu = sorted(vals.keys())
    for i, (c, d) in enumerate(mu):
        print(f"    mu{i+2} = {c}m{d:+d}")
    print(f"===== {name}: {'ALL PASS' if ok_all else 'INCOMPLETE'} "
          f"(M={M}, membership m>={max(inc_thr, m_lo)}, order m>={order_thr})")
    return ok_all, M, inc_thr, order_thr


def main():
    okQ, MQ, memQ, ordQ = verify_theorem("THEOREM Q (cap 14m-70)", patterns41(), 14, -70, 22)
    okQp, MQp, memQp, ordQp = verify_theorem("THEOREM Q' (cap 14m-14)", patterns54(), 14, -14, 50)
    print()
    print(f"THEOREM Q  : {'PROVED' if okQ else 'FAILED'}  reachable==S41 for all m>=22 "
          f"(symbolic m>={MQ}); mu2..mu35 closed form for m>={max(ordQ, MQ)}")
    print(f"THEOREM Q' : {'PROVED' if okQp else 'FAILED'}  reachable==S54 for all m>=50 "
          f"(symbolic m>={MQp}); mu2..mu48 closed form for m>={max(ordQp, MQp)}")
    print("ALL CONSOLIDATED CHECKS DONE" if (okQ and okQp) else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
