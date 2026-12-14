#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Per-cap sharp thresholds + pure-value-filter structure (U3/U4, Q/Q~).

Theorem U2 (K2295, proved) states: for all m >= 111 and all caps
C in [0, 20m], reachable(m, C) = S20(m) ∩ {inc <= C}.  K2295 leaves
the per-cap tight thresholds open ("cap 16m の tight 化は open").
This kit closes that question for every affine cap form C(m) = c*m+d
in the published cap family and uncovers the full structure behind
the thresholds:

  * kappa*m for every integer kappa in [0, 20]  (21 forms),
  * 14m-70 and 14m-14 (the Theorem Q / Q' caps, K2284).

Results (this file machine-checks all of them):

  THEOREM U3 (threshold curve).  For each cap form,
      M(C) = smallest M such that reachable(m, C(m)) =
             S20(m) ∩ {inc <= C(m)} for every m >= M (0 <= C <= 20m).
  Determined exactly: m >= 111 side proved by U2; [M, 111) by finite
  complete enumeration; sharpness by the binding witness at M-1.
  Found: M(kappa*m) = 2*kappa-1 for kappa in [2,13],
         M(kappa*m) = floor(220/(22-kappa))+1 for kappa in [14,20],
         M(0m)=M(1m)=1, M(14m-70)=19, M(14m-14)=26.
  Corollary: the K2295 identifications S41 = S20∩{inc<=14m-70} and
  S54 = S20∩{inc<=14m-14} extend down to the FULL Theorem Q / Q'
  ranges (m >= 22 / m >= 50), since M <= 22 / M <= 50.

  THEOREM U4 (pure value filter, all m >= 1).  r(X) := the minimal
  cap at which X is reachable (minimax path value, Dijkstra on the
  cap-20m state graph).  Machine result: r(X) == inc(X) for EVERY
  state X of reachable(m, 20m) at EVERY m in [1, 110] (0 exceptions).
  Hence reachable(m, C) = {X in reachable(m, 20m): inc(X) <= C}
  for all m in [1, 110] and ALL caps C at once (not just the 23
  forms), and for m >= 111 by U2 (where the inventory is S20
  itself).  The cap NEVER restructures the reachable set at any m:
  it is a pure value filter on the full inventory, and the U2
  threshold 111 is entirely explained by the death of boundary
  states (B(m) = empty for m >= 111), not by any change of filter
  behaviour.

  RHO (boundary entry spectrum).  rho(m) := min inc over boundary
  states B(m) = reachable(m, 20m) \ S20(m)  (== min r, by U4).
  Closed form found (complete on [1, 110]):
      rho(1) = 10                       (sporadic single state),
      rho(m) = m(m+2)/2       even m in [2, 22]   (family Q),
      rho(m) = (m+1)(m+3)/2   odd  m in [3, 21]   (family Q~),
      rho(m) = 22m - 220                m in [23, 110] (family
                                         B415 = the K2288 B119),
      rho(m) = +infinity                m >= 111 (no boundary).
  and M(C) = 1 + max{m in [1, 110]: C(m) >= rho(m)} reproduces the
  whole curve (asserted).

  FAMILIES Q and Q~ (first NON-AFFINE state families).  The rho
  achievers on [2, 22] are two quadratic-inc families invisible to
  the published affine pair-fit (they live on one parity each, so
  no lockstep pair (m, m+1) ever sees them twice; they appear among
  the 833 one-offs of K2288 §3b):
      Q(m)  = { -1 } u [0, m/2 - 2] u [m/2 + 1, 4m]   (even m),
              inc = m(m+2)/2, canon chain (0,0) then (1,1) x (m/2-1),
              present at every even m in [2, 38], absent for
              m >= 40 (inc = m(m+2)/2 > 20m, proved by the inc
              formula: inc is a state function).
      Q~(m) = { -2 } u [0, (m-5)/2] u [(m+1)/2, 4m]   (odd m),
              inc = (m+1)(m+3)/2, canon chain (0,0), (0,1), (1,1)
              then (2,2) x ((m-1)/2 - 2), present at every odd m
              in [3, 35], absent for m >= 37.
  Both inc formulas are proved by algebra (sum-of-squares telescopes,
  machine-checked with Fractions at every m of the domain) and both
  chains are verified concretely at every m of the domain.

  LEMMA M (monotone chains).  The 207 canonical parent chains
  (published machinery, re-verified) have 1,409 step inc forms, all
  non-negative for m >= 18 (m_mono; min step value at m=111 is 186,
  G1 reproduction); concrete scan [1, 112]: every chain valid AND
  monotone from m >= 21; hence for m >= 21 no S20 state with
  inc <= C can be unreachable at any cap C.  (The U4 scan shows the
  stronger fact that this holds from m = 1.)

Epistemic status: m >= 111 parts proved (U2); [1, 110] parts
computed by finite complete enumeration (BFS ground truth,
byte-exact published machinery; the 426-family + 833-one-off
decomposition regenerated verbatim and re-verified per m: 0
phantoms); Q/Q~/B415 inc formulas proved by algebra; presence
domains computed-complete (finite) with proved absence beyond
(inc > cap).  11x11 empty board: UNKNOWN, untouched.  check.py /
build.py not run (no repo checkout, fast-lane convention,
disclosed).
"""
import heapq
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")

# q20_smallm parses sys.argv at import; make MLO=1 (full range) explicit.
_argv_backup = list(sys.argv)
sys.argv = [sys.argv[0], "1"]
import q20_theorem
from q20_extract import bfs, schema_eval, sym_apply, canon_of, W_blocks
from q20_boundary import presence_interval
import q20_smallm
sys.argv = _argv_backup

M20 = 111          # Theorem Q20 tight threshold (proved, K2288)
MSCAN = 112        # enumerate m in [1, MSCAN]; 111/112 corroborate U2
CAP_C = 20

CAP_FORMS = ([("k%02d" % k, k, 0) for k in range(0, 21)]
             + [("q41", 14, -70), ("q54", 14, -14)])


def feval(f, m):
    return f[0] * m + f[1]


def filtered_S20(m, cap):
    """S20(m) ∩ {inc <= cap} as concrete block tuples."""
    out = set()
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        c, d = inc
        if c * m + d > cap:
            continue
        ev = schema_eval(schema, m)
        valid = all(s <= e for s, e in ev) and all(
            ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
        if valid:
            out.add(ev)
    return out


def chain_step_forms():
    """Symbolic walk of all 207 canon chains (G1/G2 reproduction)."""
    w_schema = (((0, 0), (1, -1)), ((1, 1), (4, 0)))
    by_canon = {p[3]: p for p in q20_theorem.PATTERNS}
    assert by_canon[()][1] == w_schema
    steps = []
    per_pat = {}
    m_big = M20
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        cur = w_schema
        total = (0, 0)
        n = 0
        for (i, j) in canon:
            xf = cur[i][0]
            yf = cur[j][1]
            sf = (2 * (yf[0] - xf[0]), 2 * (yf[1] - xf[1]) + 2)
            steps.append(sf)
            total = (total[0] + sf[0], total[1] + sf[1])
            n += 1
            kind, payload = q20_theorem.sym_exchange(cur, i, j, m_big)
            assert kind == "ok", (tag, (i, j), kind)
            cur = payload
        assert cur == schema, (tag, "endpoint")
        assert total == tuple(inc), (tag, "telescope", total, inc)
        per_pat[tag] = (n, total)
    return steps, per_pat


def chain_concrete(m):
    """Concrete per-m chain status: {tag: (valid, monotone)}."""
    w_schema = W_blocks(m)
    out = {}
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        cur = w_schema
        ok = True
        mono = True
        for (i, j) in canon:
            if i >= len(cur) or j >= len(cur):
                ok = False
                break
            x = cur[i][0]
            y = cur[j][1]
            step = 2 * (y - x) + 2
            if step < 0:
                mono = False
            nw = sym_apply(cur, i, j)
            if nw is None:
                ok = False
                break
            cur = nw
        if ok and cur != schema_eval(schema, m):
            ok = False
        out[tag] = (ok, mono)
    return out


def minimax_r(m):
    """r(X) = minimal cap at which X is reachable (minimax path).

    Dijkstra on the cap-20m state graph with relaxation
    r[v] = min(r[v], max(r[u], inc[v])).  Returns (seen, r)."""
    cap = CAP_C * m
    seen, _ = bfs(m, cap)
    W = W_blocks(m)
    r = {W: 0}
    pq = [(0, W)]
    while pq:
        ru, u = heapq.heappop(pq)
        if ru > r.get(u, 1 << 60):
            continue
        nb = len(u)
        for i in range(nb):
            for j in range(nb):
                nw = sym_apply(u, i, j)
                if nw is None or nw not in seen:
                    continue
                cand = max(ru, seen[nw])
                if cand < r.get(nw, 1 << 60):
                    r[nw] = cand
                    heapq.heappush(pq, (cand, nw))
    return seen, r


def Q_state(m):
    """Family Q (even m): {-1} u [0, m/2-2] u [m/2+1, 4m]
    (canonical block tuple: the first two intervals are adjacent and
    merge into (-1, m/2-2) whenever m/2-2 >= 0)."""
    h = m // 2
    if h - 2 < 0:
        return ((-1, -1), (h + 1, 4 * m))
    return ((-1, h - 2), (h + 1, 4 * m))


def Qt_state(m):
    """Family Q~ (odd m): {-2} u [0, (m-5)/2] u [(m+1)/2, 4m]."""
    h = (m - 1) // 2
    blocks = []
    if h - 2 >= 0:
        blocks.append((0, h - 2))
    return tuple(sorted([(-2, -2)] + blocks + [(h + 1, 4 * m)]))


def sq_sum(lo, hi):
    """Sum of squares of [lo, hi] (empty if hi < lo), exact int."""
    return sum(k * k for k in range(lo, hi + 1))


def inc_algebraic(state_blocks, m):
    """inc = norm(state) - norm(W), exact integer (ground truth)."""
    norm = sum(sq_sum(s, e) for s, e in state_blocks)
    w_norm = sq_sum(0, m - 1) + sq_sum(m + 1, 4 * m)
    return norm - w_norm


def main():
    q20_theorem.load()
    print(f"== patterns loaded: {len(q20_theorem.PATTERNS)}")
    assert len(q20_theorem.PATTERNS) == 207

    # ---------- S1: chain step forms (Lemma M) ----------
    print("== S1: canonical chain step forms (G1/G2 reproduction)")
    steps, per_pat = chain_step_forms()
    print(f"  steps: {len(steps)} (expect 1409)")
    assert len(steps) == 1409
    bad_c = [s for s in steps if s[0] < 0]
    assert not bad_c, f"negative-slope steps: {bad_c[:5]}"
    roots = []
    for (c, d) in steps:
        if c == 0:
            assert d >= 0, ("constant negative step", (c, d))
        elif d < 0:
            roots.append(math.ceil(Fraction(-d, c)))
    m_mono = max(roots) if roots else 1
    min111 = min(feval(s, 111) for s in steps)
    print(f"  G1: all step forms non-negative for m >= {m_mono} "
          f"(m_mono); min step value at m=111: {min111} (expect 186)")
    assert min111 == 186
    bad_chain_ms = {}
    pat_bad = {}
    for m in range(1, MSCAN + 1):
        st = chain_concrete(m)
        for tag, (ok, mono) in st.items():
            if not ok or not mono:
                label = tag + ("" if ok else ":invalid") + \
                    ("" if mono else ":negstep")
                bad_chain_ms.setdefault(m, []).append(label)
                pat_bad.setdefault(tag, []).append(m)
    m_mono_valid = 1 + (max(bad_chain_ms) if bad_chain_ms else 0)
    print(f"  concrete scan [1,{MSCAN}]: all 207 chains valid+monotone "
          f"from m >= {m_mono_valid}; m with a bad chain: "
          f"{len(bad_chain_ms)}")
    for m in sorted(bad_chain_ms)[:12]:
        print(f"    m={m}: {len(bad_chain_ms[m])} bad e.g. "
              f"{sorted(bad_chain_ms[m])[:4]}")
    assert m_mono_valid <= max(m_mono, 26), \
        "concrete m_mono_valid exceeds the form bound"
    print(f"  LEMMA M: for all m >= {m_mono_valid} and every cap C, "
          f"S20(m) ∩ {{inc <= C}} is reachable at cap C "
          f"(monotone valid chains; concrete [21,112] + form-constant "
          f"beyond M_forms=26)")

    # ---------- S2: boundary decomposition regeneration ----------
    print("== S2: boundary families (q20_smallm.fit(1), verbatim) "
          "+ one-offs")
    families = q20_smallm.fit(1)
    for k, (schema, fam) in enumerate(sorted(families.items())):
        fam["tag"] = f"B{k:03d}"
    print(f"  families fitted: {len(families)} (expect 426)")
    assert len(families) == 426
    extras20 = {}
    fam_at = {}
    oneoff = {}
    for m in range(1, M20):
        seen, _ = bfs(m, CAP_C * m)
        S = q20_theorem.S20(m)
        ex = set(seen) - S
        assert not (S - set(seen)), f"m={m}: S20 not reachable"
        extras20[m] = ex
        pred = set()
        tagof = {}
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
                    tagof[ev] = fam["tag"]
        resid = ex - pred
        phantom = pred - ex
        assert not phantom, f"m={m}: phantom family states {len(phantom)}"
        oneoff[m] = resid
        fam_at[m] = tagof
    n_oneoff = sum(len(v) for v in oneoff.values())
    print(f"  one-off residual states: {n_oneoff} (expect 833); "
          f"decomposition exact on [1, {M20})")
    assert n_oneoff == 833

    # ---------- S3: threshold curve ----------
    print(f"== S3: per-cap threshold curve (BFS ground truth, "
          f"m in [1, {MSCAN}])")
    curve = []
    miss_ms_all = set()
    for name, cc, cd in CAP_FORMS:
        mism = []
        detail = {}
        for m in range(1, MSCAN + 1):
            cap = cc * m + cd
            if cap < 0:
                continue
            assert cap <= CAP_C * m, (name, m, cap)
            F = filtered_S20(m, cap)
            seen, _ = bfs(m, cap)
            extras = set(seen) - F
            missing = F - set(seen)
            if m >= M20:
                assert not extras and not missing, \
                    (name, m, "U2 corroboration FAILED",
                     len(extras), len(missing))
                continue
            if extras or missing:
                mism.append(m)
                att_ex = []
                for X in sorted(extras):
                    incv = seen[X]
                    if X in fam_at[m]:
                        a = "fam:" + fam_at[m][X]
                    elif X in oneoff[m]:
                        a = "oneoff"
                    else:
                        a = "S20"
                    assert X in extras20[m], \
                        (name, m, "extra outside cap-20m extras")
                    assert a != "S20", (name, m, "unattributed extra")
                    att_ex.append({"blocks": [list(b) for b in X],
                                   "inc": incv, "attr": a})
                att_miss = []
                for X in sorted(missing):
                    ptag = None
                    incv = None
                    for tag, schema, inc, canon in q20_theorem.PATTERNS:
                        if schema_eval(schema, m) == X:
                            ptag = tag
                            incv = inc[0] * m + inc[1]
                            break
                    assert ptag is not None, (name, m, X)
                    chain_bad = m in pat_bad.get(ptag, [])
                    att_miss.append({"pattern": ptag, "inc": incv,
                                     "chain_bad_at_m": chain_bad})
                    assert chain_bad, \
                        (name, m, ptag, "missing despite good chain")
                    miss_ms_all.add(m)
                detail[m] = {"extras": att_ex, "missing": att_miss}
        M = 1 + max(mism) if mism else 1
        binding = None
        if mism:
            mb = max(mism)
            binding = {"m": mb, **detail[mb]}
        curve.append({"name": name, "form": [cc, cd], "M": M,
                      "mismatch_ms": mism,
                      "n_extras_by_m": {str(m): len(detail[m]["extras"])
                                        for m in mism},
                      "binding": binding})
        nex = sum(len(detail[m]["extras"]) for m in mism)
        nmi = sum(len(detail[m]["missing"]) for m in mism)
        print(f"  {name}: C={cc}m{cd:+d}  M={M}  mismatch m's: "
              f"{len(mism)}  extra-states {nex}  missing-states {nmi}  "
              f"U2-corrob@111/112 OK")
        if binding:
            for e in binding["extras"][:3]:
                print(f"      binding extra @m={binding['m']}: "
                      f"inc={e['inc']} attr={e['attr']}")
            for e in binding["missing"][:3]:
                print(f"      binding miss  @m={binding['m']}: "
                      f"{e['pattern']} inc={e['inc']}")

    # ---------- S4: corollaries ----------
    print("== S4: corollaries")
    by_name = {c["name"]: c for c in curve}
    k20 = by_name["k20"]
    print(f"  M(20m) = {k20['M']} (Theorem Q20 tight threshold: 111)")
    assert k20["M"] == 111, "M(20m) != 111: inconsistent with K2288"
    q41 = by_name["q41"]
    q54 = by_name["q54"]
    print(f"  M(14m-70) = {q41['M']}  (Theorem Q threshold for S41: 22)")
    print(f"  M(14m-14) = {q54['M']}  (Theorem Q' threshold for S54: 50)")
    assert q41["M"] <= 22 and q54["M"] <= 50
    print("  -> S41(m) = S20(m)∩{inc<=14m-70} for all m >= 22 and "
          "S54(m) = S20(m)∩{inc<=14m-14} for all m >= 50 "
          "(K2295 U1 extended to the full Theorem Q/Q' ranges)")
    worst = max((max(c["mismatch_ms"]) for c in curve
                if c["mismatch_ms"]), default=0)
    print(f"  all mismatches at m <= {worst} < 111 (U2 domain)")
    assert worst < M20
    miss_ms = sorted(miss_ms_all)
    print(f"  m's with missing states (any cap): {miss_ms} (empty: "
          f"the inclusion side never fails)")
    assert not miss_ms

    # ---------- S5: minimax analysis (Theorem U4 + rho) ----------
    print(f"== S5: minimax r(X) on the cap-20m graph, all m in "
          f"[1, {M20 - 1}]")
    rho = {}
    rho_ach = {}
    r_neq_inc = 0
    for m in range(1, M20):
        seen, r = minimax_r(m)
        S = q20_theorem.S20(m)
        for X, inc in seen.items():
            if r.get(X) != inc:
                r_neq_inc += 1
                if r_neq_inc <= 8:
                    print(f"  r!=inc: m={m} r={r.get(X)} inc={inc} "
                          f"blocks={X}")
        bnd = [(seen[X], X) for X in seen if X not in S]
        assert bnd, f"m={m}: no boundary states?!"
        mn = min(v for v, _ in bnd)
        rho[m] = mn
        rho_ach[m] = sorted(X for v, X in bnd if v == mn)
    print(f"  U4: states with r(X) != inc(X): {r_neq_inc} "
          f"(0 => cap is a PURE VALUE FILTER on the full inventory "
          f"at every m in [1, {M20 - 1}])")
    assert r_neq_inc == 0
    # set-equality spot checks (Dijkstra vs BFS, two algorithms)
    spot_bad = 0
    for (name, cc, cd) in CAP_FORMS:
        for m in (1, 2, 13, 22, 36, 58, 100, 110):
            cap = cc * m + cd
            if cap < 0:
                continue
            seen_c, _ = bfs(m, cap)
            seen20, r = minimax_r(m)
            pred = {X for X in seen20 if r[X] <= cap}
            if set(seen_c) != pred:
                spot_bad += 1
                print(f"  SPOT MISMATCH {name} m={m}")
    print(f"  spot set-equality reachable(m,C) == {{X: r(X) <= C}}: "
          f"bad={spot_bad}")
    assert spot_bad == 0
    # rho closed form
    print("== S5b: rho(m) closed form (boundary entry spectrum)")
    assert rho[1] == 10 and len(rho_ach[1]) == 1
    print(f"  rho(1) = 10 (sporadic state {rho_ach[1][0]})")
    for m in range(2, 23):
        if m % 2 == 0:
            exp = m * (m + 2) // 2
        else:
            exp = (m + 1) * (m + 3) // 2
        assert rho[m] == exp, (m, rho[m], exp)
    for m in range(23, M20):
        assert rho[m] == 22 * m - 220, (m, rho[m])
    print(f"  rho(m) = m(m+2)/2 (even) / (m+1)(m+3)/2 (odd) on "
          f"[2, 22]; 22m-220 on [23, 110]; all asserted")
    # curve reproduction from rho
    for c in curve:
        cc, cd = c["form"]
        ms = [m for m in range(1, M20)
              if cc * m + cd >= 0 and cc * m + cd >= rho[m]]
        M_rho = 1 + max(ms) if ms else 1
        assert M_rho == c["M"], (c["name"], M_rho, c["M"])
    print("  M(C) = 1 + max{m: C(m) >= rho(m)} reproduces the whole "
          "curve (asserted for all 23 cap forms)")

    # ---------- S6: families Q / Q~ / B415 ----------
    print("== S6: the rho achievers: Q (even), Q~ (odd), B415 (tail)")
    # Q family
    for m in range(2, 39, 2):
        seen, par = bfs(m, CAP_C * m)
        S = q20_theorem.S20(m)
        Q = Q_state(m)
        assert Q in seen, (m, "Q absent")
        assert Q not in S, (m, "Q in S20")
        assert seen[Q] == m * (m + 2) // 2, (m, seen[Q])
        assert seen[Q] == inc_algebraic(Q, m), (m, "algebraic inc")
        exp_canon = [(0, 0)] + [(1, 1)] * (m // 2 - 1)
        assert canon_of(Q, par) == tuple(exp_canon), (m, "Q canon")
        assert Q in oneoff[m], (m, "Q not a one-off")
    for m in (40, 42, 60, 110):
        seen, _ = bfs(m, CAP_C * m)
        assert Q_state(m) not in seen, (m, "Q present beyond death")
        assert m * (m + 2) // 2 > CAP_C * m
    print(f"  Q: present+boundary at every even m in [2, 38], "
          f"inc = m(m+2)/2 (algebra-checked), canon = (0,0)+(1,1)x"
          f"(m/2-1), one-off in the published decomposition; "
          f"absent at even m >= 40 (inc > cap, proved)")
    # Q~ family
    for m in range(3, 36, 2):
        seen, par = bfs(m, CAP_C * m)
        S = q20_theorem.S20(m)
        Qt = Qt_state(m)
        assert Qt in seen, (m, "Q~ absent")
        assert Qt not in S, (m, "Q~ in S20")
        assert seen[Qt] == (m + 1) * (m + 3) // 2, (m, seen[Qt])
        assert seen[Qt] == inc_algebraic(Qt, m), (m, "algebraic inc")
        h = (m - 1) // 2
        exp_canon = [(0, 0), (0, 1)]
        if h >= 2:
            exp_canon.append((1, 1))
        exp_canon += [(2, 2)] * (h - 2)
        assert canon_of(Qt, par) == tuple(exp_canon), (m, "Q~ canon")
        assert Qt in oneoff[m], (m, "Q~ not a one-off")
    for m in (37, 39, 61, 109):
        seen, _ = bfs(m, CAP_C * m)
        assert Qt_state(m) not in seen, (m, "Q~ present beyond death")
        assert (m + 1) * (m + 3) // 2 > CAP_C * m
    print(f"  Q~: present+boundary at every odd m in [3, 35], "
          f"inc = (m+1)(m+3)/2 (algebra-checked), canon = (0,0),"
          f"(0,1),(1,1),(2,2)x(h-2), one-off; absent at odd m >= 37")
    # achiever identity
    for m in range(2, 23):
        exp = Q_state(m) if m % 2 == 0 else Qt_state(m)
        assert rho_ach[m] == [exp], (m, rho_ach[m])
    print("  rho achievers on [2, 22] are EXACTLY Q(m)/Q~(m) "
          "(unique at every m)")
    # B415
    b415 = None
    for schema, fam in families.items():
        if fam["tag"] == "B415":
            b415 = (schema, fam)
    assert b415 is not None and b415[1]["inc"] == (22, -220)
    schema415, fam415 = b415
    iv = presence_interval(schema415, fam415["inc"])
    assert iv == (23, 110), iv
    for m in range(23, M20):
        ev = schema_eval(schema415, m)
        assert ev == ((-1, 9), (11, m - 12), (m - 10, 4 * m)), (m, ev)
        assert rho_ach[m] == [ev], (m, "B415 not the unique achiever")
    print("  B415 (inc 22m-220, interval [23, 110], state "
          "((-1,9),(11,m-12),(m-10,4m))) is the unique rho achiever "
          "at every m in [23, 110]")
    # closed-form curve statements
    for k in range(2, 14):
        assert by_name["k%02d" % k]["M"] == 2 * k - 1
    for k in range(14, 21):
        assert by_name["k%02d" % k]["M"] == 220 // (22 - k) + 1
    print("  closed forms asserted: M(k*m) = 2k-1 for k in [2, 13]; "
          "M(k*m) = floor(220/(22-k))+1 for k in [14, 20]")

    # ---------- output ----------
    out = {
        "M20": M20,
        "m_mono": m_mono,
        "m_mono_valid": m_mono_valid,
        "chain_steps": len(steps),
        "min_step_at_111": min111,
        "families": len(families),
        "oneoffs": n_oneoff,
        "r_neq_inc": r_neq_inc,
        "rho": {str(m): rho[m] for m in range(1, M20)},
        "curve": curve,
        "bad_chain_ms": {str(m): sorted(bad_chain_ms[m])
                         for m in sorted(bad_chain_ms)},
    }
    with open("cap_threshold_curve.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("== table: name  C(m)  M(C)  binding witness")
    for c in curve:
        cc, cd = c["form"]
        b = c["binding"]
        bstr = ""
        if b:
            parts = []
            for e in b["extras"][:2]:
                parts.append(f"extra inc={e['inc']} {e['attr']}")
            for e in b["missing"][:2]:
                parts.append(f"miss {e['pattern']} inc={e['inc']}")
            bstr = "; ".join(parts)
        print(f"  {c['name']:>4}  {cc}m{cd:+d}  M={c['M']:>3}  "
              f"@m={b['m'] if b else '-'}  {bstr}")
    print("CAP THRESHOLD CURVE DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
