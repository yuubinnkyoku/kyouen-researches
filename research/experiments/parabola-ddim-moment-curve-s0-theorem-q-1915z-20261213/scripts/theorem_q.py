#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem Q: universal closed form of the reachable state set, d=2m, cap=14m-70.

Claim: for all m >= M (explicit), the unit-exchange BFS reachable set from W
with inc <= cap = 14m-70 is EXACTLY the 41-pattern set S(m) of s41_patterns.

Proof machinery (critical-value method):
  (1) All states, block endpoints, and exchange results are affine in m.
  (2) Collect every affine form appearing anywhere (pattern points, W endpoints,
      +-1/+-2 shifts); compute all pairwise crossing points -> M_forms.
      For m >= M_forms every comparison between forms has constant truth value.
  (3) Symbolic block algebra resolved at m_big >= M_forms:
      for each pattern state and each unit exchange (x block bottom -> x-1,
      y block top -> y+1): either invalid, or result schema == another pattern
      schema ("stay"), or inc(result) - cap is a polynomial with positive
      leading coefficient ("exit") with explicit root bound.
  (4) Chains: BFS parent chains verified symbolically -> every pattern state
      is reachable for all m >= M.
  (5) Concrete BFS == S at every m in [22, M] (finite complete enumeration)
      and at m in {M, M+1, M+2, 10^5} (consistency).
Conclusion: reachable == S for all m >= 22.
"""
import sys
from fractions import Fraction
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import blocks_of
from s41_patterns import patterns, state_of, W_of

CAP_C, CAP_D = 14, -70          # cap(m) = 14m - 70
M_MEMBERSHIP = 38               # all 41 patterns valid & inc <= cap


# ---------- polynomial arithmetic (coeff list, index = degree) ----------

def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def psub(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def peval(a, m):
    r = 0
    for c in reversed(a):
        r = r * m + c
    return r


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def cauchy_bound(a):
    """Upper bound on the real roots of polynomial a (a[-1] != 0)."""
    a = trim(list(a))
    if len(a) <= 1:
        return 0
    lead = a[-1]
    mx = max(abs(Fraction(c, lead)) for c in a[:-1]) if any(a[:-1]) else Fraction(0)
    return 1 + mx


def sum_squares_poly(s, e):
    """sum_{t=s}^{e} t^2 with s,e affine forms (alpha,beta) -> poly in m."""
    def f2p(f):
        return [f[1], f[0]]

    def cum(n):  # n poly -> sum_{t=0}^{n} t^2 as Fraction-coeff poly
        p = trim(pmul(pmul(n, padd(n, [1])), padd(pmul([2], n), [1])))
        return [Fraction(c, 6) for c in p]

    S = cum(f2p(e))                    # sum 0..e
    Sm1 = cum(psub(f2p(s), [1]))       # sum 0..(s-1)
    out = []
    for i in range(max(len(S), len(Sm1))):
        x = (S[i] if i < len(S) else Fraction(0)) - (Sm1[i] if i < len(Sm1) else Fraction(0))
        out.append(x)
    return out


def poly_frac_to_int(fr):
    """If all coeffs integral, return int poly; else return None."""
    out = []
    for c in fr:
        if c.denominator != 1:
            return None
        out.append(c.numerator)
    return trim(out)


# ---------- affine forms and schemas ----------

def feval(f, m):
    return f[0] * m + f[1]


def fit_form(v0, v1, m0):
    """Fit (alpha,beta) from values at m0 and m0+1."""
    al = v1 - v0
    be = v0 - al * m0
    assert al * m0 + be == v0 and al * (m0 + 1) + be == v1
    return (al, be)


def schema_of(pattern, m0):
    """Block schema of a pattern at m0: list of ((sa,sb),(ea,eb))."""
    tag, R, P = pattern
    st = state_of(m0, R, P)
    assert st is not None, (tag, m0)
    st1 = state_of(m0 + 1, R, P)
    b0 = blocks_of(st)
    b1 = blocks_of(st1)
    assert len(b0) == len(b1), (tag, len(b0), len(b1))
    schema = []
    for (s0, e0), (s1, e1) in zip(b0, b1):
        sf = fit_form(s0, s1, m0)
        ef = fit_form(e0, e1, m0)
        schema.append((sf, ef))
    return schema


def schema_eval(schema, m):
    return [(feval(s, m), feval(e, m)) for s, e in schema]


def norm_poly_of_schema(schema):
    """norm of the state as polynomial in m (Fraction coeffs)."""
    total = [Fraction(0)]
    for sf, ef in schema:
        blk = sum_squares_poly(sf, ef)
        for i in range(len(blk)):
            if i < len(total):
                total[i] = total[i] + blk[i]
            else:
                total.append(blk[i])
    return total


# ---------- form family & crossings ----------

def all_forms(patterns_list):
    forms = set()
    for tag, R, P in patterns_list:
        for f in R:
            forms.add(f)
        for f in P:
            forms.add(f)
    # W endpoints and shifts
    forms.add((-2, 0))   # A
    forms.add((-1, 0))    # H
    forms.add((2, 0))     # B
    base = set(forms)
    for f in base:
        for d in (-2, -1, 1, 2):
            forms.add((f[0], f[1] + d))
    return sorted(forms)


def crossings(forms):
    """All positive crossing points (ceil) between distinct forms."""
    out = []
    for i in range(len(forms)):
        for j in range(i + 1, len(forms)):
            (a1, b1), (a2, b2) = forms[i], forms[j]
            if a1 == a2:
                continue
            x = Fraction(b2 - b1, a1 - a2)
            if x > 0:
                import math
                out.append(math.ceil(x))
    return out


# ---------- symbolic block algebra (resolved at m_big) ----------

def blocks_at(schema, m):
    return [(feval(s, m), feval(e, m)) for s, e in schema]


def in_range(v, s, e):
    return s <= v <= e


def apply_exchange(schema, x, y, m):
    """Symbolically apply x->x-1, y->y+1 to schema at m.
    Returns (ok, new_schema) ; ok=False if invalid (collision)."""
    bottoms = [s for s, e in schema]
    tops = [e for s, e in schema]
    if x not in bottoms or y not in tops:
        return False, None
    if x == y:
        return False, None
    if (x[0], x[1] - 1) == (y[0], y[1] + 1):
        return False, None
    xv, yv = feval(x, m), feval(y, m)
    assert xv != yv
    # validity: x-1 not an existing element (except y), y+1 not existing (except x)
    x1v, y1v = xv - 1, yv + 1
    for s, e in schema:
        sv, ev = feval(s, m), feval(e, m)
        if sv <= x1v <= ev and x1v != yv:
            return False, None
        if sv <= y1v <= ev and y1v != xv:
            return False, None
    # remove both x and y (cut points), piecewise
    pts = []
    for s, e in schema:
        sv, ev = feval(s, m), feval(e, m)
        cuts = sorted(set(c for c in (xv, yv) if sv <= c <= ev))
        lo = sv
        for c in cuts:
            if lo <= c - 1:
                pts.append((lo, c - 1))
            lo = c + 1
        if lo <= ev:
            pts.append((lo, ev))
    # add points x-1, y+1
    for f in ((x[0], x[1] - 1), (y[0], y[1] + 1)):
        v = feval(f, m)
        merged = False
        for i, (s, e) in enumerate(pts):
            if v == s - 1:
                pts[i] = (v, e)
                merged = True
                break
            if v == e + 1:
                pts[i] = (s, v)
                merged = True
                break
        if merged:
            pts.sort()
            i = 0
            while i < len(pts) - 1:
                if pts[i][1] + 1 == pts[i + 1][0]:
                    pts[i] = (pts[i][0], pts[i + 1][1])
                    pts.pop(i + 1)
                else:
                    i += 1
        else:
            pts.append((v, v))
            pts.sort()
    # rebuild schema forms: each new endpoint is an old endpoint or x+-1/y+-1
    cand = []
    for s, e in schema:
        cand.append(s)
        cand.append(e)
    for f in ((x[0], x[1] - 1), (y[0], y[1] + 1), (x[0], x[1] + 1), (y[0], y[1] - 1)):
        cand.append(f)
    new_schema = []
    for sv, ev in pts:
        sf = None
        ef = None
        for f in cand:
            if feval(f, m) == sv:
                sf = f
                break
        for f in cand:
            if feval(f, m) == ev:
                ef = f
                break
        assert sf is not None and ef is not None, (sv, ev, pts)
        new_schema.append((sf, ef))
    return True, new_schema


def schema_equal(a, b):
    return a == b


def main():
    pats = patterns()
    assert len(pats) == 41, len(pats)
    print(f"patterns: {len(pats)}")

    # ---- (1) schemas ----
    m0 = 10 ** 6
    schemas = {}
    for p in pats:
        schemas[p[0]] = schema_of(p, m0)
    print(f"schemas extracted: {len(schemas)}")

    # ---- (2) crossings ----
    forms = all_forms(pats)
    cr = crossings(forms)
    M_forms = max(cr) if cr else 0
    M_forms = max(M_forms, M_MEMBERSHIP, 22)
    print(f"forms: {len(forms)}, crossings: {len(cr)}, M_forms={M_forms}")

    # ---- (3) closure (two passes: provisional then final) ----
    def closure_pass(m_big):
        stay = 0
        exit_edges = 0
        invalid_edges = 0
        bounds = []
        fails = []
        details = {}
        for tag, R, P in pats:
            schema = schemas[tag]
            bottoms = [s for s, e in schema]
            tops = [e for s, e in schema]
            res = []
            for x in bottoms:
                for y in tops:
                    ok, ns = apply_exchange(schema, x, y, m_big)
                    if not ok:
                        invalid_edges += 1
                        res.append((x, y, "invalid", None))
                        continue
                    # membership?
                    target = None
                    for tg2, sch2 in schemas.items():
                        if schema_equal(ns, sch2):
                            target = tg2
                            break
                    if target is not None:
                        stay += 1
                        res.append((x, y, "stay", target))
                        continue
                    # exit: inc poly vs cap
                    incf = norm_poly_of_schema(ns)
                    incW = norm_poly_of_schema(schemas["W"])
                    diff = []
                    for i in range(max(len(incf), len(incW))):
                        a = incf[i] if i < len(incf) else Fraction(0)
                        b = incW[i] if i < len(incW) else Fraction(0)
                        diff.append(a - b)
                    while len(diff) > 1 and diff[-1] == 0:
                        diff.pop()
                    # diff should be degree <= 1 (bounded perturbation)
                    if len(diff) > 2:
                        fails.append((tag, x, y, "degree>1", diff))
                        continue
                    dcap = list(diff)
                    while len(dcap) < 2:
                        dcap.append(Fraction(0))
                    dcap[0] = dcap[0] - CAP_D
                    dcap[1] = dcap[1] - CAP_C
                    while len(dcap) > 1 and dcap[-1] == 0:
                        dcap.pop()
                    if len(dcap) == 2:
                        lead = dcap[1]
                        if lead <= 0:
                            fails.append((tag, x, y, "nonpositive lead", dcap))
                            continue
                        # root bound: diff - cap = lead*m + const > 0 for m > -const/lead
                        const = dcap[0]
                        thr = Fraction(-const, lead)
                        import math
                        bounds.append(math.ceil(thr) if thr > 0 else 0)
                        exit_edges += 1
                        res.append((x, y, "exit", None))
                    else:
                        if dcap[0] > 0:
                            exit_edges += 1
                            res.append((x, y, "exit", None))
                        else:
                            fails.append((tag, x, y, "const<=cap", dcap))
            details[tag] = res
        return stay, exit_edges, invalid_edges, bounds, fails, details

    stay, exit_edges, invalid_edges, bounds, fails, details = closure_pass(M_forms)
    print(f"pass1 @m_big={M_forms}: stay={stay} exit={exit_edges} invalid={invalid_edges} "
          f"fails={len(fails)} maxbound={max(bounds) if bounds else 0}")
    for f in fails[:10]:
        print("  FAIL:", f)
    if fails:
        print("CLOSURE FAIL")
        return 1
    M_final = max([M_forms] + bounds + [M_MEMBERSHIP])
    # consistency re-pass at m_big = M_final
    stay2, exit2, inv2, bounds2, fails2, _ = closure_pass(M_final)
    assert (stay, exit_edges, invalid_edges) == (stay2, exit2, inv2), "pass mismatch"
    assert not fails2
    print(f"pass2 @m_big={M_final}: identical outcomes OK")

    # ---- (4) chains ----
    # BFS with parents at m = 100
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

    mchain = 100
    Wc, seenc, parentc = bfs_parents(mchain, CAP_C * mchain + CAP_D)
    # map states to tags
    tag_of = {}
    for tag, R, P in pats:
        st = state_of(mchain, R, P)
        tag_of[st] = tag
    assert set(tag_of) == seenc, (len(tag_of), len(seenc))
    chain_ok = 0
    chain_fail = []
    for st, tag in tag_of.items():
        if tag == "W":
            chain_ok += 1
            continue
        cur = st
        steps = []
        while cur != Wc:
            w, x, y = parentc[cur]
            steps.append((tag_of[w], x, y, tag_of[cur]))
            cur = w
        good = True
        for (utag, x, y, vtag) in steps:
            usch = schemas[utag]
            # x must be a bottom, y a top (as forms)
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
            ok, ns = apply_exchange(usch, xf, yf, M_final)
            if not ok or not schema_equal(ns, schemas[vtag]):
                good = False
                chain_fail.append((tag, utag, x, y, "mismatch"))
                break
        if good:
            chain_ok += 1
    print(f"chains: {chain_ok}/41 verified symbolically (fail={len(chain_fail)})")
    for f in chain_fail[:5]:
        print("  CHAIN FAIL:", f)

    # ---- (5) concrete verification ----
    # closure concretely at m in {M_final, M_final+1, M_final+2, 10**5} and
    # BFS == S for all m in [22, M_final+2]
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

    bad = 0
    mlo, mhi = 22, M_final + 2
    for m in range(mlo, mhi + 1):
        cap = CAP_C * m + CAP_D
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
            print(f"  m={m}: BFS!=S (bfs={len(seen)} S={len(Sm)})")
            bad += 1
    for m in [10 ** 5]:
        cap = CAP_C * m + CAP_D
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
            print(f"  m={m}: BFS!=S (bfs={len(seen)} S={len(Sm)})")
            bad += 1
    print(f"concrete BFS==S for m in [{mlo},{mhi}] + {{10^5}}: "
          f"{'PASS' if bad == 0 else f'FAIL ({bad})'}")

    # ---- (6) corollary: value spectrum and mu-index ----
    vals = {}
    for tag, R, P in pats:
        if tag == "W":
            continue
        st = state_of(M_final, R, P)
        inc = norm_of(st) - norm_of(W_of(M_final))
        # affine inc from schema
        incf = norm_poly_of_schema(schemas[tag])
        incW = norm_poly_of_schema(schemas["W"])
        diff = []
        for i in range(max(len(incf), len(incW))):
            a = incf[i] if i < len(incf) else Fraction(0)
            b = incW[i] if i < len(incW) else Fraction(0)
            diff.append(a - b)
        while len(diff) > 1 and diff[-1] == 0:
            diff.pop()
        assert len(diff) <= 2 and peval([int(c) for c in diff], M_final) == inc, (tag, diff, inc)
        c = int(diff[1]) if len(diff) == 2 else 0
        d = int(diff[0])
        vals.setdefault((c, d), []).append(tag)
    print(f"distinct affine values: {len(vals)}")
    # order stability threshold
    vlist = sorted(vals.keys())
    order_thr = 0
    binding = None
    for i in range(len(vlist)):
        for j in range(i + 1, len(vlist)):
            (c1, d1), (c2, d2) = vlist[i], vlist[j]
            # need c1 m + d1 < c2 m + d2 for the sorted order to hold
            if c1 == c2:
                assert d1 < d2
                continue
            # flip point: (c2-c1) m = d1-d2
            thr = Fraction(d1 - d2, c2 - c1)
            import math
            t = math.ceil(thr) if thr > 0 else 0
            if t > order_thr:
                order_thr = t
                binding = (vlist[i], vlist[j])
    print(f"mu-order stability threshold: m >= {order_thr} (binding: {binding})")
    mu = sorted(vals.keys(), key=lambda t: (t[0], t[1]))
    # verify order at m >= order_thr is by (c,d) lex
    mtest = max(order_thr, M_final) + 10
    assert sorted(c * mtest + d for c, d in mu) == [c * mtest + d for c, d in mu]
    print(f"mu2..mu{len(mu)+1} closed form (m >= {max(order_thr, M_final)}):")
    for i, (c, d) in enumerate(mu):
        print(f"  mu{i+2} = {c}m{d:+d}")

    print(f"THEOREM Q: M_final={M_final}, membership>={M_MEMBERSHIP}, "
          f"order>={order_thr}, concrete range [22,{mhi}] PASS={bad==0}, "
          f"chains={chain_ok}/41, closure stay/exit/invalid={stay}/{exit_edges}/{invalid_edges}")
    print("ALL THEOREM Q CHECKS DONE" if (bad == 0 and chain_ok == 41 and not fails) else "THEOREM Q INCOMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
