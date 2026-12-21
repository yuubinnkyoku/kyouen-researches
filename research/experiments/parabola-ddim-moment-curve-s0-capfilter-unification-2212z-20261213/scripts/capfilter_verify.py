#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem U1 (cap-filter unification): for all m >= 111,

    S41(m) == S20(m) intersect {inc <= 14m - 70}
    S54(m) == S20(m) intersect {inc <= 14m - 14}

where S41/S54 are the closed-form families of Theorem Q / Q'
(K2284, proved for m >= 22 / m >= 50) and S20 is the 207-pattern
family of Theorem Q20 (K2288, proved for m >= 111), all in the same
d = 2m register with W = candidate(2m, m) (K2284 absolute coords
[A..B] = [-2m..2m], hole at H = -m; the q20 kit's relative coords are
absolute + 2m, so an affine form (alpha, beta) translates to
(alpha + 2, beta)).

Proof structure (what this script machine-checks):

  (subset) reachable(m, C1) ⊆ reachable(m, C2) for C1 <= C2 (any
  valid path at C1 is valid at C2); inc is a state function and the
  cumulative inc along any path telescopes to inc(X) (each step adds
  2(y-x)+2 = the norm difference), so every X in reachable(m, C) has
  inc(X) <= C. With Q (m >= 22), Q' (m >= 50), Q20 (m >= 111):
  S41(m) ⊆ S20(m) and inc <= 14m-70 on S41(m); same for S54.

  (superset, per-pair Lemma U) at m = 111 the filtered S20 set has
  exactly 41 (resp. 54) states and EQUALS S41(m) (+2m) as sets (C1);
  the equality is a bijection of explicit affine interval-union
  patterns; each matched pair agrees at the two consecutive points
  111, 112 and the pair's boundary-form crossing bound M* is
  <= 111 (C2), so by Lemma U (K2291's affine set identity: constant
  order + two-point agreement => identical boundary forms) the pair
  agrees for ALL m >= M*.

  (filter constancy, C3) the filtered member set itself is constant
  for m >= 111: for every S20 pattern the predicate
  "valid(m) and inc_P(m) <= cap(m)" is constant on [111, inf).
  Membership inc_P(m) <= cap(m) is an affine comparison
  (c-14)m + (d+70) <= 0 (resp. (c-14)m + (d+14) <= 0): its flip
  threshold is computed exactly and must lie outside (111, inf) for
  flips that change membership on [111, inf). Validity order
  constancy: per-pattern schema-form crossing bound M_v <= 111
  (machine), so validity is constant on [111, inf) (checked at 111).

  (corroboration, C4) direct unit-exchange BFS at cap 14m-70 and
  14m-14 for m in {111, 112, 150}: the reachable set equals the
  filtered S20 set as stone sets (independent of the matching).

  (value spectra, C5) the 40 moved matched S41 patterns carry 34
  distinct inc forms (K2284 section 3: mu_2..mu_35 for m >= 45) and
  the 13 S54 extras carry exactly the 13 published forms
  14m-60, 14m-56, ..., 14m-14 (47 distinct total for S54).

Checks (all must pass): C0 inventory, C1 two-point set equality,
C2 per-pair M* <= 111 + bijection, C3 filter constancy, C4 BFS,
C5 spectra, G0-G3 monotone-chain (Theorem U2). Output: stdout log +
capfilter_unification.json.

Theorem U2 (cap filter, general): for all m >= 111 and every
0 <= C <= 20m,
    reachable(m, C) == S20(m) intersect {inc <= C}.
Proof: (subset) inc is a state function; the cumulative inc along
any path telescopes to inc(X), so X in reachable(m, C) implies
inc(X) <= C, and reachable(m, C) subset reachable(m, 20m) = S20(m)
by Q20. (superset) the canonical parent chains of the 207 patterns
(q20 kit: proved valid step-by-step for m >= m_big = 111, re-run
here as G0) have step increments that are affine forms; G1 checks
each step form is >= 0 for all m >= 111 (value at 111 >= 0 and
lead >= 0 or root <= 111 - order constancy), so the cumulative inc
along a chain is non-decreasing and every prefix is <= the final
inc = inc(X) (telescoping re-verified as forms in G2). Hence X is
reachable at cap C whenever inc(X) <= C. G3 corroborates at finite
m: for every distinct inc value C in the S20(111) spectrum,
BFS(111, C) == filtered S20(111, C), plus spot checks at 112, 150.

Corollaries: (i) Theorem U1 above (S41/S54 identifications, via
Q/Q'); (ii) EVERY cap c*m + d <= 20m has the closed form
reachable = filtered S20 for m >= 111 - e.g. cap 16m, closing the
m >= 111 regime of K2284's stated next task (the tight threshold
below 111 stays open per cap); (iii) the mu-spectra of all caps
are value filters of the 159 S20 forms.

Epistemic effect: Theorems Q (m >= 22), Q' (m >= 50) and Q20
(m >= 111) become facets of ONE universal family: for every
m >= 111 and each cap C in [0, 20m],
  reachable(m, C) == S20(m) intersect {inc <= C},
proved (Q/Q'/Q20 are proved; the identification is proved by the
subset argument + monotone canonical chains + per-pair Lemma U,
all machine-verified here).
"""
import json
import sys
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, ".")
import q20_theorem
from q20_extract import bfs, schema_eval
import s41_patterns
from s0_minnorm_theorem import norm_of

M0, M1 = 111, 112
CAPS = {"14m-70": (14, -70, 41, "S41"), "14m-14": (14, -14, 54, "S54")}
MS_BFS = (111, 112, 150)
MS_CORROBORATE = (200, 500, 1000)

# ---- Theorem Q' extra 13 patterns (verbatim table from
# research/experiments/parabola-ddim-moment-curve-s0-theorem-q-1915z-20261213/
# scripts/theorem_q_verify.py lines 33-52; absolute-coord forms
# (alpha, beta) -> value alpha*m + beta). ----
QP_EXTRA = []
for i in (1, 2, 3, 4):
    # remove {A+i, H-7}; add {A-(7-i), H}
    QP_EXTRA.append((f"D(i={i},j=m-7)", [(-2, i), (-1, -7)], [(-2, -(7 - i)), (-1, 0)]))
for (p, q, x) in [(1, 2, 4), (1, 3, 3), (2, 3, 2), (1, 4, 2), (2, 4, 1), (1, 5, 1)]:
    QP_EXTRA.append((f"G({p},{q},{x})", [(-2, 0), (-2, x), (-1, -(x + p + q))],
                     [(-2, -p), (-2, -q), (-1, 0)]))
for (p, q, x1, x2) in [(1, 2, 1, 3), (1, 3, 1, 2)]:
    QP_EXTRA.append((f"G2({p},{q};{x1},{x2})",
                     [(-2, x1), (-2, x2), (-1, -(x1 + x2 + p + q))],
                     [(-2, -p), (-2, -q), (-1, 0)]))
# H(1;3): remove {A+3, H-3, B}; add {A-1, H, B+1}
QP_EXTRA.append(("H(1;3)", [(-2, 3), (-1, -3), (2, 0)], [(-2, -1), (-1, 0), (2, 1)]))

# K2284 section 3: the 13 S54 extra value forms (mu_36..mu_48).
QP_EXTRA_FORMS = [(14, -60), (14, -56), (14, -54), (14, -48), (14, -44),
                  (14, -42), (14, -40), (14, -36), (14, -30), (14, -28),
                  (14, -24), (14, -16), (14, -14)]


def feval(f, m):
    return f[0] * m + f[1]


def stones_of_intervals(iv):
    s = set()
    for lo, hi in iv:
        s.update(range(lo, hi + 1))
    return s


def rel_state(m, R, P):
    """S41/S54 pattern state at m in RELATIVE coords (absolute + 2m).

    R, P are lists of (alpha, beta); absolute value alpha*m + beta;
    relative value alpha*m + beta + 2m = (alpha+2)*m + beta.
    Returns frozenset of stones, or None if degenerate (verbatim
    logic of s41_patterns.state_of)."""
    W = stones_of_intervals([(0, m - 1), (m + 1, 4 * m)])
    s = set(W)
    rv = [(a + 2) * m + b for a, b in R]
    pv = [(a + 2) * m + b for a, b in P]
    if len(set(rv)) != len(rv) or len(set(pv)) != len(pv):
        return None
    if set(rv) & set(pv):
        return None
    for v in rv:
        if v not in s:
            return None
        s.discard(v)
    for v in pv:
        if v in s:
            return None
        s.add(v)
    if len(s) != len(W):
        return None
    return frozenset(s)


def abs_state(m, R, P):
    """Same but in absolute coords (for inc computation vs W_of)."""
    W = s41_patterns.W_of(m)
    s = set(W)
    rv = [a * m + b for a, b in R]
    pv = [a * m + b for a, b in P]
    if len(set(rv)) != len(rv) or len(set(pv)) != len(pv):
        return None
    if set(rv) & set(pv):
        return None
    for v in rv:
        if v not in s:
            return None
        s.discard(v)
    for v in pv:
        if v in s:
            return None
        s.add(v)
    if len(s) != len(W):
        return None
    return frozenset(s)


def pattern_forms(R, P):
    """Boundary-form set C of a translated S41/S54 pattern state.

    W relative boundaries {(0,0),(1,-1),(1,1),(4,0)}; remove forms
    (alpha+2, beta); add forms (alpha+2, beta); splits give +-1
    translates (added by star_of)."""
    out = {(0, 0), (1, -1), (1, 1), (4, 0)}
    for a, b in R:
        out.add((a + 2, b))
    for a, b in P:
        out.add((a + 2, b))
    return out


def star_of(forms):
    out = set(forms)
    for a, b in forms:
        out.add((a, b + 1))
        out.add((a, b - 1))
    return out


def m_star(C):
    """M* = max over pairs with distinct slopes of floor(crossing)+1
    (crossing >= 0), else 0."""
    best = 0
    for f, g in combinations(sorted(C), 2):
        af, bf = f
        ag, bg = g
        if af == ag:
            continue
        cr = Fraction(bg - bf, af - ag)
        if cr >= 0:
            best = max(best, int(cr) + 1)
    return best


def pattern_state(schema, inc, m, cap_c=20):
    ev = schema_eval(schema, m)
    valid = all(s <= e for s, e in ev) and all(
        ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
    c, d = inc
    if not valid or not (0 < c * m + d <= cap_c * m):
        return None
    return ev


def filtered_s20(m, capc, capd):
    """S20(m) intersect {inc <= capc*m + capd}, as
    {tag: stone frozenset} including identity."""
    out = {}
    capv = capc * m + capd
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        c, d = inc
        v = c * m + d
        if v > capv or v < 0:
            continue
        if tag == "P000":
            out[tag] = frozenset(stones_of_intervals([(0, m - 1), (m + 1, 4 * m)]))
            continue
        ev = pattern_state(schema, inc, m)
        if ev is None:
            continue
        out[tag] = frozenset(stones_of_intervals(ev))
    return out


def main():
    q20_theorem.load()
    pats = {p[0]: p for p in q20_theorem.PATTERNS}
    results = {}
    all_ok = True

    # ---- C0: inventory ----
    p41 = s41_patterns.patterns()
    p54 = p41 + QP_EXTRA
    print("== C0: inventory")
    c0_ok = len(p41) == 41 and len(p54) == 54 and len(QP_EXTRA) == 13
    print(f"  S41 patterns {len(p41)}, S54 patterns {len(p54)}, extras {len(QP_EXTRA)}: "
          f"{'OK' if c0_ok else 'FAIL'}")
    assert c0_ok
    results["c0"] = {"s41": len(p41), "s54": len(p54)}

    for capname, (capc, capd, expect, sname) in CAPS.items():
        print(f"== cap {capname} ({sname}, expect {expect})")
        capres = {}
        # ---- C1: two-point set equality ----
        c1_ok = True
        for m in (M0, M1):
            F = filtered_s20(m, capc, capd)
            S = {}
            for tag, R, P in (p41 if sname == "S41" else p54):
                if tag == "W":
                    st = frozenset(stones_of_intervals([(0, m - 1), (m + 1, 4 * m)]))
                else:
                    st = rel_state(m, R, P)
                    if st is None:
                        continue
                    a = abs_state(m, R, P)
                    inc = norm_of(sorted(a)) - norm_of(s41_patterns.W_of(m)) if a else None
                    if inc is None or inc > capc * m + capd:
                        continue
                S[tag] = st
            eq = set(S.values()) == set(F.values()) and len(S) == expect == len(F)
            print(f"  C1 m={m}: {sname} {len(S)}, filtered S20 {len(F)}, "
                  f"equal {eq}")
            c1_ok = c1_ok and eq
            capres[f"c1_m{m}"] = {"s": len(S), "f": len(F), "eq": eq}
        print(f"  C1 two-point set equality: {'OK' if c1_ok else 'FAIL'}")
        all_ok = all_ok and c1_ok

        # ---- C2: per-pair matching + Lemma U ----
        # match at m = M0 (bijection), then per-pair M* and 112 agreement
        F111 = filtered_s20(M0, capc, capd)
        by_state = {}
        for tag, st in F111.items():
            by_state[st] = tag
        pairs = []
        c2_ok = True
        max_mstar = 0
        for tag, R, P in (p41 if sname == "S41" else p54):
            if tag == "W":
                st0 = frozenset(stones_of_intervals([(0, M0 - 1), (M0 + 1, 4 * M0)]))
                partner = by_state.get(st0)
                pairs.append(("W", partner))
                if partner != "P000" and partner is not None:
                    # identity must map to P000
                    c2_ok = False
                continue
            st0 = rel_state(M0, R, P)
            a0 = abs_state(M0, R, P)
            if st0 is None or a0 is None:
                c2_ok = False
                pairs.append((tag, None))
                continue
            inc0 = norm_of(sorted(a0)) - norm_of(s41_patterns.W_of(M0))
            if inc0 > capc * M0 + capd:
                pairs.append((tag, "OUT"))
                continue
            partner = by_state.get(st0)
            pairs.append((tag, partner))
            if partner is None or partner == "P000":
                c2_ok = False
                continue
            # per-pair Lemma U: boundary forms of both sides
            _, schema, inc, canon = pats[partner]
            C = star_of(pattern_forms(R, P) |
                        {tuple(s) for s, e in schema} | {tuple(e) for s, e in schema})
            ms = m_star(C)
            max_mstar = max(max_mstar, ms)
            if ms > M0:
                c2_ok = False
                print(f"  C2 FAIL {tag}<->{partner}: M* = {ms} > {M0}")
                continue
            # two-point agreement
            ok2 = True
            for m in (M0, M1):
                stA = rel_state(m, R, P)
                ev = pattern_state(pats[partner][1], pats[partner][2], m)
                if stA is None or ev is None or stA != frozenset(stones_of_intervals(ev)):
                    ok2 = False
            if not ok2:
                c2_ok = False
                print(f"  C2 FAIL {tag}<->{partner}: two-point disagreement")
        n_match = sum(1 for t, p in pairs if p not in (None, "OUT") and
                      (p == "P000") == (t == "W"))
        n_out = sum(1 for t, p in pairs if p == "OUT")
        print(f"  C2: matched pairs {n_match} (+{n_out} cap-out at m={M0}), "
              f"max per-pair M* = {max_mstar}: "
              f"{'OK' if c2_ok and n_match == expect else 'FAIL'}")
        c2_ok = c2_ok and n_match == expect
        all_ok = all_ok and c2_ok
        capres["c2"] = {"matched": n_match, "out": n_out, "max_mstar": max_mstar}
        capres["pairs"] = {t: p for t, p in pairs}

        # ---- C3: filter constancy on [111, inf) ----
        c3_ok = True
        worst = None
        for tag, schema, inc, canon in q20_theorem.PATTERNS:
            c, d = inc
            # membership: (c - capc) * m + (d - capd) <= 0
            a1, b1 = c - capc, d - capd
            # validity order constancy: schema-form crossings
            forms = {tuple(s) for s, e in schema} | {tuple(e) for s, e in schema}
            mv = m_star(star_of(forms | {(0, 0), (1, -1), (1, 1), (4, 0)}))
            if mv > M0:
                c3_ok = False
                worst = (tag, "validity", mv)
                print(f"  C3 FAIL {tag}: validity M_v = {mv} > {M0}")
                continue
            # membership flip threshold
            if a1 == 0:
                continue          # constant in m
            cr = Fraction(-b1, a1)
            # membership constant on [M0, inf)?  the flip point must be < M0
            # (or the pattern is on the constant side already)
            in_at_M0 = (a1 * M0 + b1 <= 0)
            if a1 < 0:
                # holds for m >= cr: if cr >= M0 and not in_at_M0 -> enters above M0
                if not in_at_M0 and cr >= M0:
                    c3_ok = False
                    worst = (tag, "enter", float(cr))
                    print(f"  C3 FAIL {tag}: enters filter at m={float(cr)} >= {M0}")
            else:
                # holds for m <= cr: if in_at_M0 and cr >= M0 -> drops above M0
                if in_at_M0 and cr >= M0:
                    c3_ok = False
                    worst = (tag, "drop", float(cr))
                    print(f"  C3 FAIL {tag}: drops out at m={float(cr)} >= {M0}")
        print(f"  C3: filter membership constant on [111, inf): "
              f"{'OK' if c3_ok else 'FAIL'}")
        all_ok = all_ok and c3_ok
        capres["c3_ok"] = c3_ok

        # ---- C5: value spectra ----
        forms_in = set()
        for tag, R, P in (p41 if sname == "S41" else p54):
            if tag == "W":
                continue
            a = abs_state(M0, R, P)
            if a is None:
                continue
            incv = norm_of(sorted(a)) - norm_of(s41_patterns.W_of(M0))
            if incv > capc * M0 + capd:
                continue
            # inc form: v = (a+2)m + b, v^2 = (a+2)^2 m^2 + 2(a+2)b m + b^2;
            # the m^2 terms cancel (slope multiset preservation), so
            # c = sum 2(a+2)b over P minus over R, d = sum b^2 diff
            cF = sum(2 * (a + 2) * b for a, b in P) - sum(2 * (a + 2) * b for a, b in R)
            dF = sum(b ** 2 for a, b in P) - sum(b ** 2 for a, b in R)
            if cF * M0 + dF != incv:
                print(f"  C5 FAIL {tag}: form {cF}m+{dF} != inc {incv} at {M0}")
                c3_ok = False
                all_ok = False
            forms_in.add((cF, dF))
        if sname == "S41":
            c5_ok = len(forms_in) == 34
            print(f"  C5: distinct S41 inc forms {len(forms_in)} (expect 34): "
                  f"{'OK' if c5_ok else 'FAIL'}")
        else:
            extra_forms = set()
            for tag, R, P in QP_EXTRA:
                cF = sum(2 * (a + 2) * b for a, b in P) - sum(2 * (a + 2) * b for a, b in R)
                dF = sum(b ** 2 for a, b in P) - sum(b ** 2 for a, b in R)
                extra_forms.add((cF, dF))
            c5_ok = (len(forms_in) == 47 and
                     sorted(extra_forms) == sorted(QP_EXTRA_FORMS))
            print(f"  C5: distinct S54 inc forms {len(forms_in)} (expect 47), "
                  f"extras match published 13: "
                  f"{'OK' if c5_ok else 'FAIL'}")
            if sorted(extra_forms) != sorted(QP_EXTRA_FORMS):
                print("   extra forms:", sorted(extra_forms))
        all_ok = all_ok and c5_ok
        capres["c5"] = {"forms": len(forms_in)}
        results[capname] = capres

    # ---- C4: BFS corroboration ----
    print("== C4: direct BFS at the two caps")
    c4_ok = True
    c4_rows = []
    for m in MS_BFS:
        for capname, (capc, capd, expect, sname) in CAPS.items():
            seen, _ = bfs(m, capc * m + capd)
            reach = {frozenset(stones_of_intervals(st)) for st in seen.keys()}
            F = filtered_s20(m, capc, capd)
            eq = reach == set(F.values())
            c4_rows.append({"m": m, "cap": capname, "bfs": len(reach),
                            "filtered": len(F), "equal": eq})
            print(f"  m={m} cap {capname}: BFS {len(reach)}, filtered S20 "
                  f"{len(F)}, equal {eq}")
            c4_ok = c4_ok and eq
    print(f"== C4: BFS == filtered S20 at {MS_BFS}: "
          f"{'OK' if c4_ok else 'FAIL'}")
    all_ok = all_ok and c4_ok
    results["c4"] = c4_rows

    # ---- extra corroboration: set equality at large m ----
    print("== C6: set equality at large m (corroboration)")
    c6_ok = True
    for m in MS_CORROBORATE:
        for capname, (capc, capd, expect, sname) in CAPS.items():
            F = filtered_s20(m, capc, capd)
            S = {}
            for tag, R, P in (p41 if sname == "S41" else p54):
                if tag == "W":
                    S[tag] = frozenset(stones_of_intervals([(0, m - 1), (m + 1, 4 * m)]))
                else:
                    st = rel_state(m, R, P)
                    if st is None:
                        continue
                    a = abs_state(m, R, P)
                    inc = norm_of(sorted(a)) - norm_of(s41_patterns.W_of(m))
                    if inc > capc * m + capd:
                        continue
                    S[tag] = st
            eq = set(S.values()) == set(F.values())
            print(f"  m={m} cap {capname}: {sname} {len(S)} == filtered {len(F)}: {eq}")
            c6_ok = c6_ok and eq
    all_ok = all_ok and c6_ok

    # ---- G0-G3: Theorem U2 (monotone canonical chains) ----
    print("== G0: canonical chains valid at m_big = 111 (kit machinery)")
    ok, fails = q20_theorem.chains(111)
    g0_ok = ok == len(q20_theorem.PATTERNS) and not fails
    print(f"  chains ok {ok}/{len(q20_theorem.PATTERNS)}, fails {len(fails)}: "
          f"{'OK' if g0_ok else 'FAIL'}")
    all_ok = all_ok and g0_ok
    results["g0"] = {"ok": ok, "fails": len(fails)}

    print("== G1: step inc forms >= 0 for all m >= 111 (monotone chains)")
    g1_ok = True
    n_steps = 0
    min_at_111 = None
    bad_steps = 0
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        if not canon:
            continue
        cur = (((0, 0), (1, -1)), ((1, 1), (4, 0)))
        for (i, j) in canon:
            xf = cur[i][0]
            yf = cur[j][1]
            sf = (2 * (yf[0] - xf[0]), 2 * (yf[1] - xf[1]) + 2)
            n_steps += 1
            v111 = sf[0] * 111 + sf[1]
            if min_at_111 is None or v111 < min_at_111:
                min_at_111 = v111
            ok_step = v111 >= 0
            if sf[0] < 0:
                # decreasing: root must be <= 111
                root = Fraction(-sf[1], sf[0])
                if root > 111:
                    ok_step = False
            if not ok_step:
                bad_steps += 1
                if bad_steps <= 5:
                    print(f"  G1 FAIL {tag}: step form {sf[0]}m+{sf[1]}")
            kind, payload = q20_theorem.sym_exchange(cur, i, j, 111)
            if kind != "ok":
                g1_ok = False
                print(f"  G1 FAIL {tag}: step ({i},{j}) not ok at m_big=111")
                break
            cur = payload
    g1_ok = g1_ok and bad_steps == 0
    print(f"  chain steps {n_steps}, negative-for-m>=111 steps {bad_steps}, "
          f"min step inc at 111 = {min_at_111}: "
          f"{'OK' if g1_ok else 'FAIL'}")
    all_ok = all_ok and g1_ok
    results["g1"] = {"steps": n_steps, "bad": bad_steps, "min_at_111": min_at_111}

    print("== G2: telescoping (sum of step forms == pattern inc form)")
    g2_ok = True
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        if not canon:
            if inc != (0, 0):
                g2_ok = False
                print(f"  G2 FAIL {tag}: empty chain but inc {inc}")
            continue
        cur = (((0, 0), (1, -1)), ((1, 1), (4, 0)))
        cs = ds = 0
        for (i, j) in canon:
            xf = cur[i][0]
            yf = cur[j][1]
            cs += 2 * (yf[0] - xf[0])
            ds += 2 * (yf[1] - xf[1]) + 2
            kind, payload = q20_theorem.sym_exchange(cur, i, j, 111)
            cur = payload
        if (cs, ds) != tuple(inc):
            g2_ok = False
            print(f"  G2 FAIL {tag}: chain sum {(cs, ds)} != inc {inc}")
    print(f"  telescoping over {sum(1 for p in q20_theorem.PATTERNS if p[3])} "
          f"chains: {'OK' if g2_ok else 'FAIL'}")
    all_ok = all_ok and g2_ok
    results["g2_ok"] = g2_ok

    print("== G3: BFS at every distinct inc value of the m=111 spectrum")
    m = 111
    F_full = filtered_s20(m, 20, 0)
    incs = sorted({q20_theorem.feval(p[2], m) for p in q20_theorem.PATTERNS
                   if feval(p[2], m) <= 20 * m and
                   pattern_state(p[1], p[2], m) is not None})
    g3_ok = True
    prev = 0
    for C in incs:
        seen, _ = bfs(m, C)
        reach = {frozenset(stones_of_intervals(st)) for st in seen.keys()}
        F = {t: s for t, s in F_full.items() if
             feval(pats[t][2], m) <= C}
        eq = reach == set(F.values())
        if not eq:
            g3_ok = False
            print(f"  G3 FAIL m=111 C={C}: BFS {len(reach)} vs filtered {len(F)}")
    print(f"  m=111: {len(incs)} distinct caps checked: "
          f"{'OK' if g3_ok else 'FAIL'}")
    # spot checks at 112, 150 with a few caps
    for m2 in (112, 150):
        F_full2 = filtered_s20(m2, 20, 0)
        incs2 = sorted({feval(p[2], m2) for p in q20_theorem.PATTERNS
                        if feval(p[2], m2) <= 20 * m2 and
                        pattern_state(p[1], p[2], m2) is not None})
        for C in incs2[::max(1, len(incs2) // 9)][:9]:
            seen, _ = bfs(m2, C)
            reach = {frozenset(stones_of_intervals(st)) for st in seen.keys()}
            F = {t: s for t, s in F_full2.items() if feval(pats[t][2], m2) <= C}
            if reach != set(F.values()):
                g3_ok = False
                print(f"  G3 FAIL m={m2} C={C}")
    print(f"  spot checks at 112, 150: {'OK' if g3_ok else 'FAIL'}")
    all_ok = all_ok and g3_ok
    results["g3"] = {"caps_checked_111": len(incs), "ok": g3_ok}

    print(f"THEOREM_U1 {'OK' if all_ok else 'FAIL'}")
    print(f"THEOREM_U2 {'OK' if all_ok else 'FAIL'} (U1 + monotone chains)")
    print("  => for all m >= 111 and every 0 <= C <= 20m:")
    print("     reachable(m, C) == S20(m) & {inc <= C}")
    print("  => S41(m) == S20(m) & {inc <= 14m-70}   (Theorem Q facet)")
    print("     S54(m) == S20(m) & {inc <= 14m-14}   (Theorem Q' facet)")
    with open("capfilter_unification.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True, default=str)
    print("written capfilter_unification.json")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
