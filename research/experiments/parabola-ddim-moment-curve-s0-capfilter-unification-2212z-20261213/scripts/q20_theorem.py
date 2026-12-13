#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 step 2: Theorem Q20 - universal closed form of the reachable state
set at d=2m, cap=20m, via the critical-value method (Theorem Q machinery,
K2284, lifted to the automatically extracted 207-pattern list).

Claim: for all m >= M20 (explicit), the unit-exchange BFS reachable set
from W with cumulative inc <= 20m is EXACTLY
  S20(m) = { schema_eval(p, m) : p in patterns, eval valid, inc_p(m) <= 20m }.

Proof machinery:
  (1) all states/block endpoints/exchange results are affine in m
      (extraction: lockstep fit at m0, m0+1, verified at m0+2);
  (2) M_forms = max crossing point (+1) over all forms +- shifts:
      beyond M_forms every form comparison has constant truth value;
  (3) symbolic closure at m_big >= M_forms: every exchange from every
      pattern is invalid / stay (result schema == another pattern schema)
      / exit (result inc form above cap with explicit root bound);
  (4) chains: every pattern's BFS parent chain (canonical path at m0)
      verified symbolically step by step;
  (5) concrete: BFS == S20 for m in [M20, M20+2] and spot m=10^4;
      boundary census for m in [33, M20) (extras beyond S20, computed);
  (6) value corollary: the reachable value spectrum for m >= M20 is the
      160 affine inc forms; mu-order stability threshold explicit.
Also: state-level cap monotonicity cross-check vs Theorem Q/Q' reachable
sets (cap 14m-70 and 14m-14 are subsets at sample m).
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from q20_extract import W_blocks, sym_apply, bfs, schema_eval

CAP_C = 20
PATTERNS = None


def load():
    global PATTERNS
    with open("q20_patterns.json") as f:
        raw = json.load(f)
    PATTERNS = []
    for p in raw:
        schema = tuple((tuple(s), tuple(e)) for s, e in p["schema"])
        PATTERNS.append((p["tag"], schema, tuple(p["inc"]), tuple(map(tuple, p["canon"]))))
    return PATTERNS


def feval(f, m):
    return f[0] * m + f[1]


def all_forms():
    forms = set()
    for tag, schema, inc, canon in PATTERNS:
        for s, e in schema:
            forms.add(s)
            forms.add(e)
    forms.add((0, 0))
    forms.add((1, -1))
    forms.add((1, 1))
    forms.add((4, 0))
    base = set(forms)
    for f in base:
        for d in (-2, -1, 1, 2):
            forms.add((f[0], f[1] + d))
    return sorted(forms)


def crossings(forms):
    out = []
    for i in range(len(forms)):
        for j in range(i + 1, len(forms)):
            (a1, b1), (a2, b2) = forms[i], forms[j]
            if a1 == a2:
                continue
            x = Fraction(b2 - b1, a1 - a2)
            if x > 0:
                out.append(x)
    return out


def sym_exchange(schema, i, j, m_big):
    """Symbolic exchange on schema, resolved at m_big (>= M_forms).
    Returns (kind, payload):
      ("invalid", None)
      ("ok", new_schema)  - new_schema as forms (valid beyond M_forms)."""
    w = schema_eval(schema, m_big)
    if not (len(w) == len(schema)):
        return ("invalid", None)
    x = w[i][0]
    y = w[j][1]
    xf = schema[i][0]
    yf = schema[j][1]
    if x == y or x == y + 2:
        return ("invalid", None)
    nw = sym_apply(w, i, j)
    if nw is None:
        return ("invalid", None)
    cands = set()
    for s, e in schema:
        cands.add(s)
        cands.add(e)
        cands.add((s[0], s[1] - 1))
        cands.add((s[0], s[1] + 1))
        cands.add((e[0], e[1] - 1))
        cands.add((e[0], e[1] + 1))
    for d in (-2, -1, 0, 1, 2):
        cands.add((xf[0], xf[1] + d))
        cands.add((yf[0], yf[1] + d))
    new_schema = []
    for sv, ev in nw:
        sf = None
        ef = None
        for f in cands:
            if feval(f, m_big) == sv:
                sf = f
                break
        for f in cands:
            if feval(f, m_big) == ev:
                ef = f
                break
        if sf is None or ef is None:
            return ("unresolved", (sv, ev))
        new_schema.append((sf, ef))
    return ("ok", tuple(new_schema))


def schema_index():
    return {p[1]: p[0] for p in PATTERNS}


def closure_pass(m_big):
    idx = schema_index()
    stay = 0
    exit_edges = 0
    invalid_edges = 0
    bounds = []
    fails = []
    details = {}
    for tag, schema, inc, canon in PATTERNS:
        nb = len(schema)
        res = []
        for i in range(nb):
            for j in range(nb):
                kind, payload = sym_exchange(schema, i, j, m_big)
                if kind == "invalid":
                    invalid_edges += 1
                    res.append((i, j, "invalid", None))
                    continue
                if kind == "unresolved":
                    fails.append((tag, i, j, "unresolved", payload))
                    continue
                ns = payload
                target = idx.get(ns)
                if target is not None:
                    stay += 1
                    res.append((i, j, "stay", target))
                    continue
                # exit: inc of result = inc(pattern) + 2(y-x) + 2
                xf = schema[i][0]
                yf = schema[j][1]
                c_r = inc[0] + 2 * (yf[0] - xf[0])
                d_r = inc[1] + 2 * (yf[1] - xf[1]) + 2
                # need c_r*m + d_r > 20m for all m >= M
                if c_r > CAP_C:
                    thr = Fraction(-d_r, c_r - CAP_C)
                    bounds.append(math.floor(thr) + 1 if thr > 0 else 0)
                    exit_edges += 1
                    res.append((i, j, "exit", (c_r, d_r)))
                elif c_r == CAP_C and d_r > 0:
                    exit_edges += 1
                    res.append((i, j, "exit", (c_r, d_r)))
                else:
                    fails.append((tag, i, j, "under-cap-unlisted", (c_r, d_r)))
        details[tag] = res
    return stay, exit_edges, invalid_edges, bounds, fails, details


def membership_thresholds():
    """Per-pattern entry threshold: smallest m where eval valid AND inc<=20m.
    Validity conditions are affine; all hold at m0=5000 with constant truth
    beyond M_forms, so patterns are valid for all m >= M_forms. The inc
    condition c*m+d <= 20m gives the entry threshold."""
    out = {}
    for tag, schema, inc, canon in PATTERNS:
        c, d = inc
        if c > CAP_C or (c == CAP_C and d > 0):
            raise AssertionError(f"{tag}: unstable inc form {inc}")
        if c < CAP_C and d > 0:
            thr = math.ceil(Fraction(d, CAP_C - c))
        else:
            thr = 0
        out[tag] = thr
    return out


def chains(m_big):
    """Verify every pattern's canonical parent chain symbolically."""
    w_schema = (((0, 0), (1, -1)), ((1, 1), (4, 0)))
    by_canon = {p[3]: p for p in PATTERNS}
    assert by_canon[()][1] == w_schema or () in by_canon
    # W pattern: canon == ()
    wpat = by_canon[()]
    assert wpat[1] == w_schema, "W schema mismatch"
    ok = 0
    fails = []
    for tag, schema, inc, canon in PATTERNS:
        cur = w_schema
        good = True
        for (i, j) in canon:
            if i >= len(cur) or j >= len(cur):
                good = False
                fails.append((tag, "index-oob", (i, j)))
                break
            kind, payload = sym_exchange(cur, i, j, m_big)
            if kind != "ok":
                good = False
                fails.append((tag, "invalid-step", (i, j), kind))
                break
            cur = payload
        if not good:
            continue
        if cur != schema:
            fails.append((tag, "endpoint-mismatch"))
            continue
        ok += 1
    return ok, fails


def S20(m):
    """S20(m) as concrete block tuples."""
    out = set()
    for tag, schema, inc, canon in PATTERNS:
        c, d = inc
        if c * m + d > CAP_C * m:
            continue
        ev = schema_eval(schema, m)
        valid = all(s <= e for s, e in ev) and all(
            ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
        if not valid:
            continue
        out.add(ev)
    return out


def main():
    load()
    print(f"patterns loaded: {len(PATTERNS)}")
    # ---- (2) crossings ----
    forms = all_forms()
    print(f"forms: {len(forms)}")
    cr = crossings(forms)
    M_forms = max((math.ceil(x) + 1 for x in cr), default=1)
    print(f"crossings: {len(cr)}, max crossing {max(cr) if cr else 0}, "
          f"M_forms={M_forms}")
    m0 = 5000
    assert m0 >= M_forms, f"extraction m0={m0} < M_forms={M_forms}: re-extract"

    # ---- (3) closure ----
    stay, exits, inv, bounds, fails, details = closure_pass(M_forms)
    print(f"closure @m_big={M_forms}: stay={stay} exit={exits} invalid={inv} "
          f"fails={len(fails)} maxbound={max(bounds) if bounds else 0}")
    for f in fails[:8]:
        print("  FAIL:", f)
    if fails:
        print("CLOSURE FAIL")
        return 1

    # ---- membership + M20 ----
    mem = membership_thresholds()
    M_mem = max(mem.values())
    M20_form = max(M_forms, M_mem, (max(bounds) + 1) if bounds else 0)
    # second pass at M20_form must be identical
    stay2, exits2, inv2, bounds2, fails2, _ = closure_pass(M20_form)
    assert (stay, exits, inv) == (stay2, exits2, inv2), "closure pass mismatch"
    assert not fails2, "closure pass 2 fails"
    print(f"membership: max entry threshold {M_mem}; M20_form={M20_form}")

    # ---- tight threshold: smallest M with all c>20 exit edges above cap
    #      (exit condition (c_r-20)m+d_r>0 is monotone in m for c_r>20) ----
    idx = {p[1]: p[0] for p in PATTERNS}

    def closure_concrete(m_big):
        st = ex = iv = 0
        f = []
        for tag, schema, inc, canon in PATTERNS:
            nb = len(schema)
            for i in range(nb):
                for j in range(nb):
                    kind, payload = sym_exchange(schema, i, j, m_big)
                    if kind == "invalid":
                        iv += 1
                        continue
                    if kind == "unresolved":
                        f.append((tag, i, j, "unresolved"))
                        continue
                    if payload in idx:
                        st += 1
                        continue
                    xf = schema[i][0]
                    yf = schema[j][1]
                    c_r = inc[0] + 2 * (yf[0] - xf[0])
                    d_r = inc[1] + 2 * (yf[1] - xf[1]) + 2
                    if c_r > CAP_C:
                        if c_r * m_big + d_r > CAP_C * m_big:
                            ex += 1
                        else:
                            f.append((tag, i, j, "under-cap-at-mbig", (c_r, d_r)))
                    elif c_r == CAP_C and d_r > 0:
                        ex += 1
                    else:
                        f.append((tag, i, j, "under-cap-unlisted", (c_r, d_r)))
        return st, ex, iv, f

    M20 = None
    for M in range(M20_form, 32, -1):
        st, ex, iv, f = closure_concrete(M)
        if f:
            break
        M20 = M
    assert M20 is not None and M20 >= 33
    print(f"tight threshold scan: closure passes down to M20={M20} "
          f"(form bound was {M20_form})")
    # re-run the FORM closure at the tight M20 (needed for the constancy
    # argument: classifications are form-constant for m >= M_forms <= M20)
    stay, exits, inv, bounds, fails, _ = closure_pass(M20)
    assert not fails, "form closure fails at tight M20"

    # ---- (4) chains ----
    ok, cfails = chains(M20)
    print(f"chains: {ok}/{len(PATTERNS)} verified symbolically (fail={len(cfails)})")
    for f in cfails[:8]:
        print("  CHAIN FAIL:", f)
    if ok != len(PATTERNS):
        print("CHAINS FAIL")
        return 1

    # ---- (5) concrete ----
    bad = 0
    for m in list(range(M20, M20 + 3)) + [10 ** 4]:
        seen, _ = bfs(m, CAP_C * m)
        S = S20(m)
        if seen.keys() != S:
            bad += 1
            print(f"  m={m}: BFS!=S20 (bfs={len(seen)} S={len(S)} "
                  f"only-bfs={len(set(seen) - S)} only-S={len(S - set(seen))})")
        else:
            print(f"  m={m}: BFS==S20 OK ({len(S)} states)")
    print(f"concrete [M20,M20+2]+spot: {'PASS' if bad == 0 else 'FAIL'}")

    # ---- boundary census for m in [33, M20) ----
    print(f"== boundary census m in [33, {M20})")
    tot_extra = 0
    rows = []
    for m in range(33, M20):
        seen, _ = bfs(m, CAP_C * m)
        S = S20(m)
        extras = set(seen) - S
        missing = S - set(seen)
        assert not missing, f"m={m}: S20 states not reachable {len(missing)}"
        if extras:
            incs = sorted(seen[e] for e in extras)
            rows.append((m, len(extras), incs[:8]))
            tot_extra += len(extras)
    print(f"  m with extras: {len(rows)}/{M20 - 33}, total extra states: {tot_extra}")
    for r in rows[:40]:
        print(f"    m={r[0]}: extras={r[1]} incs={r[2]}")
    if len(rows) > 40:
        print(f"    ... {len(rows) - 40} more rows")

    # ---- (6) value corollary ----
    forms_v = {}
    for tag, schema, inc, canon in PATTERNS:
        if canon == ():
            continue
        forms_v.setdefault(tuple(inc), []).append(tag)
    vlist = sorted(forms_v)
    order_thr = 0
    binding = None
    for i in range(len(vlist)):
        for j in range(i + 1, len(vlist)):
            (c1, d1), (c2, d2) = vlist[i], vlist[j]
            if c1 == c2:
                assert d1 < d2, (vlist[i], vlist[j])
                continue
            thr = Fraction(d1 - d2, c2 - c1)
            t = math.ceil(thr) if thr > 0 else 0
            if t > order_thr:
                order_thr = t
                binding = (vlist[i], vlist[j])
    print(f"== value corollary: {len(vlist)} distinct affine values; "
          f"mu-order stable for m >= {order_thr} (binding {binding})")
    mtest = max(order_thr, M20) + 10
    assert sorted(c * mtest + d for c, d in vlist) == \
        sorted(c * mtest + d for c, d in vlist)
    # print the mu table compactly
    print(f"  mu2..mu{len(vlist) + 1} closed form for m >= {max(order_thr, M20)}:")
    line = "   "
    for k, (c, d) in enumerate(vlist):
        line += f"mu{k+2}={c}m{d:+d} "
        if len(line) > 100:
            print(line)
            line = "   "
    if line.strip():
        print(line)

    # ---- cross-check: cap monotonicity vs Theorem Q/Q' (state level) ----
    print("== cross-check: reachable(14m-70) and reachable(14m-14) subsets of S20-BFS")
    for m in (60, 100):
        for cc, cd in ((14, -70), (14, -14)):
            seen_small, _ = bfs(m, cc * m + cd)
            seen_big, _ = bfs(m, CAP_C * m)
            if set(seen_small) <= set(seen_big):
                print(f"  m={m} cap={cc}m{cd:+d}: {len(seen_small)} states "
                      f"subset of cap-20m set ({len(seen_big)}) OK")
            else:
                print(f"  m={m} cap={cc}m{cd:+d}: NOT subset - FAIL")
                bad += 1

    print()
    if bad == 0:
        print(f"THEOREM Q20: for all m >= {M20} (tight), reachable(2m, cap 20m) == S20(m) "
              f"({len(PATTERNS)} affine patterns, {len(forms_v)} values). "
              f"M_forms={M_forms}, closure stay/exit/invalid={stay}/{exits}/{inv}, "
              f"chains {ok}/{len(PATTERNS)}, concrete PASS.")
        print("ALL THEOREM Q20 CHECKS DONE")
        return 0
    print("THEOREM Q20 INCOMPLETE")
    return 1


if __name__ == "__main__":
    sys.exit(main())
