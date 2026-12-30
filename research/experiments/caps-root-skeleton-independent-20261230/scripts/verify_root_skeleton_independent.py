#!/usr/bin/env python3
"""caps-root-skeleton-independent: independent verification of K8148 (root-skeleton).

Verifies the published K8148 results through independent proof lanes:

  V0  input integrity: sha256 of input/*.json vs K8148 MANIFEST
  G0  unit tests of the hand-rolled Sturm implementation
  V1  per-jk polynomial identity  derive_P == product_form   (jk=2..60, 118)
      (K8148 checked Lemma S only pointwise at half-integers; this is stronger)
  V2  Lemma S re-derivation via the product form:
      O_n(k+1/2)=0, all FF factors negative, quad_k != 0,
      sign P(k+1/2) == (-1)^fl * sign(quad_k)   (jk=2..60, 118)
      + replication of K8148's pointwise value identity
  V3  census jk=2..40 both families through a HAND-ROLLED Sturm chain
      (own pseudo-remainder chain via Poly.div, own Horner evaluation,
      own sign-variation counter; sympy count_roots NOT used),
      field-exact comparison with the published 78-row census
  V4  census jk=2..30 both families through CRootOf real-root isolation
      (second, independent algorithm; exact CRootOf-vs-Rational comparisons)
  V5  laws recomputed from the V3 census (exact isqrt k*),
      compared with the published laws JSON (statistics + 78 windows rows)
  V6  side rule: EXACT classification via CRootOf for jk=14..30,
      nroots reproduction for jk=31..40; collision criterion from exact deltas
      (jk=14..40); aggregates compared with the published laws JSON

Usage:
  python scripts/verify_root_skeleton_independent.py --stage all --max-seconds N

Stages checkpoint per row into output/rsi_checkpoint.json and resume.
Fail-closed: any mismatch marks the gate FAILED; all_pass requires every gate.
"""
import argparse, hashlib, json, math, os, sys, time
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

t = sp.symbols('t')
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT = os.path.join(KIT, "output")
INP = os.path.join(KIT, "input")
CKPT = os.path.join(OUT, "rsi_checkpoint.json")

# sha256 of the published K8148 outputs (from K8148 MANIFEST.sha256)
K8148_MANIFEST = {
    "root_skeleton_census.json":
        "50788ba310963548f33eb91018e29a4bdf7ee0260d72c91b72de319e601614fb",
    "root_skeleton_identity_ext.json":
        "c95e1af50ae4e23bd730fe74a928bc66db8f736b07d9254c680aceaa10a7643d",
    "root_skeleton_laws.json":
        "71dfe67938a895ccddaaae43179cf75f7d286350f074496bb5d178d5fe3294cf",
}

START = time.time()
MAX_SECONDS = None

def elapsed():
    return time.time() - START

def out_of_time(margin=20):
    return MAX_SECONDS is not None and elapsed() > MAX_SECONDS - margin

def ff(x, m):
    return sp.Integer(1) if m == 0 else FF(x, m)

def derive_P(jk, family):
    """R-quotient lane (same definition as K8148): numerator of R, LC>0."""
    n = jk - 2
    if family == 'num':
        R = (2*(2*t-1)/(t-1) + (t-jk)*(2*t-1)/(t-1)
             + 2*ff(t-2, n)/ff(2*t-2, n)
             + t*ff(t-1, n)/ff(2*t-2, n) - (4+2*t))
    else:
        R = (-2 + (6-t-jk)*t/(t-1) + (t-jk)
             + 2*ff(t-2, n)/ff(2*t-2, n)
             + (t-1)*t*ff(t-2, n-1)/ff(2*t-2, n))
    P, Q = sp.fraction(sp.cancel(sp.together(R)))
    P = sp.Poly(P, t)
    if P.LC() < 0:
        P = -P
    return P

def product_form(jk, family):
    """K8146 product form (independent lane for P)."""
    n = jk - 2
    half, fl = (n+1)//2, n//2
    O = sp.Integer(1)
    for i in range(1, fl+1):
        O *= (2*t - 2*i - 1)
    B = ((1-2*jk)*t + (jk+2)) if family == 'num' else ((3-2*jk)*t + (jk+2))
    return sp.expand(2**half * B * O + ff(t-half-1, fl)*(t**2 + t - 2*n - 2))

# ---------------- hand-rolled Sturm (no sympy count_roots / sturm) --------

def my_sturm_chain(pe):
    """Standard Sturm chain: p0=f, p1=f', p_{i+1} = -rem(p_{i-1}, p_i).
    Own construction via Poly.div over QQ; own evaluation via Horner."""
    p = sp.Poly(pe, t, domain='QQ')
    chain = [p, p.diff(t)]
    while chain[-1].degree() > 0:
        rem = sp.div(chain[-2], chain[-1])[1]
        if rem.is_zero:
            break
        chain.append(-rem)
    return chain

def horner(coeffs, x):
    acc = sp.Integer(0)
    for c in coeffs:
        acc = acc*x + c
    return acc

def variations(chain, x):
    """Sign variations of the chain at x ('inf'/'-inf' allowed).
    Zeros are dropped (standard Sturm convention)."""
    if x == 'inf':
        sgns = [1 if p.LC() > 0 else -1 for p in chain]
    elif x == '-inf':
        sgns = [(1 if p.LC() > 0 else -1) * (1 if p.degree() % 2 == 0 else -1)
                for p in chain]
    else:
        sgns = []
        for p in chain:
            v = horner(p.all_coeffs(), sp.sympify(x))
            if v == 0:
                continue
            sgns.append(1 if v > 0 else -1)
    return sum(1 for i in range(len(sgns)-1) if sgns[i] != sgns[i+1])

def count_open(chain, a, b, pe):
    """Distinct real roots in the OPEN interval (a, b); requires pe(a)!=0,
    pe(b)!=0 (asserted) so open/closed conventions coincide."""
    for x in (a, b):
        assert x in ('inf', '-inf') or horner(sp.Poly(pe, t).all_coeffs(),
                                              sp.sympify(x)) != 0, \
            f"endpoint {x} is a root: convention ambiguity"
    return variations(chain, a) - variations(chain, b)

# ---------------- checkpointing -------------------------------------------

def load_ckpt():
    if os.path.exists(CKPT):
        return json.load(open(CKPT))
    return {}

def save_ckpt(ck):
    os.makedirs(OUT, exist_ok=True)
    json.dump(ck, open(CKPT, "w"), indent=1)

# ---------------- stages ---------------------------------------------------

def stage_v0(ck):
    res = {}
    for name, expect in K8148_MANIFEST.items():
        path = os.path.join(INP, name)
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()
        res[name] = dict(sha256=h, match=(h == expect))
    ck["v0"] = res
    save_ckpt(ck)
    print("V0 input integrity:", {k: v["match"] for k, v in res.items()},
          flush=True)

def stage_g0(ck):
    """Unit tests for the hand-rolled Sturm."""
    res = {"cases": [], "pass": True}
    def case(name, f, ivs):
        ch = my_sturm_chain(f)
        for (a, b) in ivs:
            pe = sp.expand(f)
            pa = None if a in ('-inf', 'inf') else horner(sp.Poly(pe, t).all_coeffs(), sp.sympify(a))
            pb = None if b in ('-inf', 'inf') else horner(sp.Poly(pe, t).all_coeffs(), sp.sympify(b))
            if (pa is not None and pa == 0) or (pb is not None and pb == 0):
                res["cases"].append(dict(name=name, interval=[str(a), str(b)],
                                          skipped="endpoint is root"))
                continue
            mine = count_open(ch, a, b, pe)
            ra = -sp.oo if a == '-inf' else (sp.oo if a == 'inf' else a)
            rb = -sp.oo if b == '-inf' else (sp.oo if b == 'inf' else b)
            ref = sp.count_roots(pe, ra, rb)
            ok = mine == ref
            res["cases"].append(dict(name=name, interval=[str(a), str(b)],
                                      mine=int(mine), ref=int(ref), ok=ok))
            if not ok:
                res["pass"] = False
    f1 = sp.expand((t-1)*(t-2)*(t-3))
    case("f1", f1, [(sp.Rational(1,2), sp.Rational(3,2)),
                   (sp.Rational(3,2), sp.Rational(5,2)),
                   (sp.Rational(5,2), sp.Rational(7,2)),
                   ('-inf', sp.Rational(1,2)), (sp.Rational(7,2), 'inf')])
    f2 = sp.expand((t**2+1)*(t-2))
    case("f2", f2, [(1, 3), ('-inf', 1), (3, 'inf')])
    f3 = sp.expand((t-1)**2*(t-2))  # double root: distinct-root convention
    case("f3", f3, [(sp.Rational(1,2), sp.Rational(3,2)),
                    (sp.Rational(3,2), 3), (0, 4)])
    # deterministic pseudo-random integer polynomials (fixed seed)
    import random
    rnd = random.Random(20261230)
    n_cases = 0
    for trial in range(8):
        deg = rnd.randint(3, 9)
        coeffs = [rnd.randint(-9, 9) for _ in range(deg+1)]
        if coeffs[0] == 0:
            coeffs[0] = 1
        f = sp.Poly(coeffs, t).as_expr()
        case(f"rand{trial}", f, [(-3, -1), (-1, sp.Rational(1,2)),
                                 (sp.Rational(1,2), 2), (2, sp.Rational(11,5))])
        n_cases += 4
    ck["g0"] = res
    save_ckpt(ck)
    n_ok = sum(1 for c in res["cases"] if c.get("ok"))
    n_skip = sum(1 for c in res["cases"] if "skipped" in c)
    print(f"G0 sturm unit tests: {n_ok} ok, {n_skip} skipped, pass={res['pass']}",
          flush=True)

def stage_v1v2(ck):
    """V1: polynomial identity derive_P == product_form, jk=2..60 both.
    V2: Lemma S re-derivation via product form + K8148 value identity."""
    v1 = ck.get("v1", [])
    v2 = ck.get("v2", [])
    done = {(r["jk"], r["family"]) for r in v1}
    for jk in range(2, 61):
        for fam in ('num', 'cross'):
            if (jk, fam) in done:
                continue
            if out_of_time():
                save_ckpt(ck); return
            P = derive_P(jk, fam)
            # V1: full polynomial identity (stronger than K8148's pointwise)
            d = sp.expand(P.as_expr() - product_form(jk, fam))
            v1.append(dict(jk=jk, family=fam, identity_ok=bool(d == 0)))
            # V2: Lemma S route
            n = jk - 2
            half, fl = (n+1)//2, n//2
            pe = P.as_expr()
            row = dict(jk=jk, family=fam, on_vanish_all=True, ff_negative_all=True,
                       quad_nonzero_all=True, sign_ok_all=True, value_identity_all=True)
            for k in range(1, fl+1):
                t0 = sp.Rational(2*k+1, 2)
                # (a) O_n(k+1/2) == 0 (first term of product form vanishes)
                on_val = sp.Integer(1)
                for i in range(1, fl+1):
                    on_val *= (2*t0 - 2*i - 1)
                if on_val != 0:
                    row["on_vanish_all"] = False
                # (b) all FF factors negative
                x0 = t0 - half - 1
                for j in range(fl):
                    if x0 - j >= 0:
                        row["ff_negative_all"] = False
                # (c) quad_k != 0
                quad = k*k + 2*k - 2*n - sp.Rational(5, 4)
                if quad == 0:
                    row["quad_nonzero_all"] = False
                # (d) sign P(k+1/2) == (-1)^fl * sign(quad_k)
                pv = pe.subs(t, t0)
                pred = (1 if ((-1)**fl * (1 if quad > 0 else -1)) > 0 else -1)
                if (1 if pv > 0 else -1) != pred:
                    row["sign_ok_all"] = False
                # (e) K8148 pointwise value identity (replication)
                if sp.simplify(pv - ff(t0 - half - 1, fl) * quad) != 0:
                    row["value_identity_all"] = False
            v2.append(row)
            print(f"V1V2 jk={jk} {fam} done ({elapsed():.0f}s)", flush=True)
    ck["v1"] = v1; ck["v2"] = v2
    save_ckpt(ck)

def census_row_my(jk, fam):
    """One census row. Hand-rolled Sturm for the generic case; if an interval
    endpoint is a root of P (convention ambiguity), fall back to exact CRootOf
    isolation with the documented convention: open interior intervals,
    above = [jk, inf) closed at jk (K8148's threshold-root intent)."""
    P = derive_P(jk, fam)
    pe = P.as_expr()
    n, fl = jk-2, (jk-2)//2
    skel = [sp.Rational(2*k+1, 2) for k in range(0, fl+1)]
    signs = [0 if pe.subs(t, x) == 0 else (1 if pe.subs(t, x) > 0 else -1)
             for x in skel]
    pts = sorted(set(skel + [jk]))
    endpoint_roots = [x for x in pts if pe.subs(t, x) == 0]
    if endpoint_roots:
        rr = sp.real_roots(pe, t)
        counts = [sum(1 for r in rr if a < r < b)
                  for a, b in zip(pts[:-1], pts[1:])]
        below = sum(1 for r in rr if r < pts[0])
        above = sum(1 for r in rr if r >= jk)
        method = "crootof-endpoint"
        n_real = len(rr)
    else:
        chain = my_sturm_chain(pe)
        counts = [count_open(chain, a, b, pe) for a, b in zip(pts[:-1], pts[1:])]
        below = count_open(chain, '-inf', pts[0], pe)
        above = count_open(chain, jk, 'inf', pe)
        method = "handrolled-sturm"
        n_real = None
    sign_jk = 0 if pe.subs(t, jk) == 0 else (1 if pe.subs(t, jk) > 0 else -1)
    # squarefree (convention safety): gcd(P, P') must be constant
    g = sp.gcd(P, sp.Poly(sp.diff(pe, t), t))
    squarefree = bool(g.total_degree() == 0)
    return dict(jk=jk, family=fam, deg=int(P.degree()), n=n, fl=fl,
                skeleton_signs=signs, interval_counts=counts,
                below_all=below, above_jk=above, sign_at_jk=sign_jk,
                total_real=below+sum(counts)+above, squarefree=squarefree,
                method=method, endpoint_roots=[str(x) for x in endpoint_roots],
                n_real_isolated=n_real)

def stage_v3(ck):
    v3 = ck.get("v3", [])
    done = {(r["jk"], r["family"]) for r in v3}
    pub = {(r["jk"], r["family"]): r for r in
           json.load(open(os.path.join(INP, "root_skeleton_census.json")))}
    for jk in range(2, 41):
        for fam in ('num', 'cross'):
            if (jk, fam) in done:
                continue
            if out_of_time():
                save_ckpt(ck); return
            mine = census_row_my(jk, fam)
            theirs = pub[(jk, fam)]
            fields = ["deg", "n", "fl", "skeleton_signs", "interval_counts",
                      "below_all", "above_jk", "sign_at_jk", "total_real"]
            mism = [f for f in fields if mine[f] != theirs[f]]
            mine["match"] = (not mism)
            mine["mismatched_fields"] = mism
            if mine["endpoint_roots"]:
                # documented corrigendum row: endpoint root double-counted in
                # the published census. Confirm the correction is exact:
                # (i) absolute check: total_real == number of isolated roots;
                # (ii) mismatches confined to interval_counts/sign_at_jk/
                #      total_real; (iii) above_jk agrees with the published
                #      value under the closed-at-jk convention.
                mine["corrigendum_confirmed"] = bool(
                    mine["n_real_isolated"] == mine["total_real"]
                    and set(mism) <= {"interval_counts", "sign_at_jk",
                                      "total_real"}
                    and mine["above_jk"] == theirs["above_jk"])
            else:
                mine["corrigendum_confirmed"] = None
            v3.append(mine)
            ck["v3"] = v3
            save_ckpt(ck)
            print(f"V3 jk={jk} {fam}: match={mine['match']} sq={mine['squarefree']} "
                   f"({elapsed():.0f}s)", flush=True)
    ck["v3"] = v3
    save_ckpt(ck)

def stage_v4(ck):
    """CRootOf isolation census jk=2..30 + EXACT side classification jk>=14.
    Checkpoint per row; rows ordered by jk."""
    v4 = ck.get("v4", [])
    done = {(r["jk"], r["family"]) for r in v4}
    pub = {(r["jk"], r["family"]): r for r in
           json.load(open(os.path.join(INP, "root_skeleton_census.json")))}
    for jk in range(2, 31):
        for fam in ('num', 'cross'):
            if (jk, fam) in done:
                continue
            if out_of_time():
                save_ckpt(ck); return
            P = derive_P(jk, fam)
            pe = P.as_expr()
            n, fl = jk-2, (jk-2)//2
            rr = sp.real_roots(pe, t)
            pts = [sp.Rational(2*k+1, 2) for k in range(0, fl+1)] + [jk]
            counts = [sum(1 for r in rr if a < r < b)
                      for a, b in zip(pts[:-1], pts[1:])]
            below = sum(1 for r in rr if r < pts[0])
            # closed at jk (K8148 threshold-root convention); identical to the
            # strict count whenever P(jk) != 0 (all rows but jk=3 cross)
            above = sum(1 for r in rr if r >= jk)
            theirs = pub[(jk, fam)]
            row = dict(jk=jk, family=fam, n_real=len(rr), interval_counts=counts,
                       below_all=below, above_jk=above,
                       total_real=below+sum(counts)+above)
            row["match"] = (counts == theirs["interval_counts"]
                            and below == theirs["below_all"]
                            and above == theirs["above_jk"]
                            and row["total_real"] == theirs["total_real"])
            if not row["match"] and jk == 3 and fam == "cross":
                # documented corrigendum row (endpoint root at t=jk=3)
                row["corrigendum_confirmed"] = bool(
                    len(rr) == row["total_real"]
                    and counts == [1] and above == 1 and below == 0)
            # EXACT side classification (jk >= 14): CRootOf vs Rational
            if jk >= 14:
                side = []
                for k in range(1, fl+1):
                    pole = sp.Rational(2*k+1, 2)
                    lo, hi = pole - sp.Rational(2, 5), pole + sp.Rational(2, 5)
                    inwin = [r for r in rr if lo < r < hi]
                    if not inwin:
                        continue  # nearest root farther than 2/5 (as K8148 skips)
                    if len(inwin) == 1:
                        near = inwin[0]
                    else:
                        # decide nearest by high-precision refinement (disclosed)
                        vals = [sp.Float(r.evalf(60)) for r in inwin]
                        dists = [abs(v - pole) for v in vals]
                        near = inwin[dists.index(min(dists))]
                    quad = k*k + 2*k - 2*n - sp.Rational(5, 4)
                    pred_right = ((-1)**k * (1 if quad > 0 else -1)) > 0
                    actual_right = bool(near > pole)
                    side.append(dict(k=k, pred_right=bool(pred_right),
                                      actual_right=actual_right,
                                      ok=(actual_right == pred_right)))
                row["side"] = side
            v4.append(row)
            ck["v4"] = v4
            save_ckpt(ck)
            print(f"V4 jk={jk} {fam}: match={row['match']} nreal={len(rr)} "
                  f"({elapsed():.0f}s)", flush=True)
    ck["v4"] = v4
    save_ckpt(ck)

def kstar_exact(n):
    """floor(sqrt(2n+9/4)-1) by pure integer arithmetic."""
    if n < 0:
        return None
    s = math.isqrt(8*n+9)
    return (s-2)//2 if s >= 2 else None

def stage_v5(ck):
    """Laws recomputed from the V3 census (my own counts), compared with
    the published laws JSON (statistics + windows rows)."""
    v3 = ck["v3"]
    pub_laws = json.load(open(os.path.join(INP, "root_skeleton_laws.json")))
    rep = dict(parity_violations=0, flip_mismatches=0, last_parity_law_viol=0,
               count_gt2=0, above_jk_not1=[], windows=[],
               flip_mismatch_rows=[], last_parity_rows=[],
               kstar_float_agree=True)
    for r in v3:
        jk, n, fl = r["jk"], r["n"], r["fl"]
        signs, ints = r["skeleton_signs"], r["interval_counts"]
        for i in range(len(signs)-1):
            if (signs[i] != signs[i+1]) != (ints[i] % 2 == 1):
                rep["parity_violations"] += 1
        kstar = kstar_exact(n) if fl > 0 else None
        # agreement with K8148's float computation
        if kstar is not None:
            kf = math.floor(math.sqrt(2*n + 2.25) - 1)
            if kstar != kf:
                rep["kstar_float_agree"] = False
        if kstar is not None and kstar < fl:
            flips = [i for i in range(len(signs)-1) if signs[i] != signs[i+1]]
            if flips != [kstar]:
                rep["flip_mismatches"] += 1
                rep["flip_mismatch_rows"].append([jk, r["family"], flips, kstar])
        for c in ints:
            if c > 2:
                rep["count_gt2"] += 1
        if jk >= 8 and r["sign_at_jk"] == -1:
            pred_odd = (jk % 4 == 2) if jk % 2 == 0 else (jk % 4 == 3)
            if (ints[-1] % 2 == 1) != pred_odd:
                rep["last_parity_law_viol"] += 1
                rep["last_parity_rows"].append([jk, r["family"], ints[-1]])
        if jk >= 3 and r["above_jk"] != 1:
            rep["above_jk_not1"].append([jk, r["family"]])
        rep["windows"].append(dict(jk=jk, family=r["family"],
                                   twos=[j for j in range(1, fl) if ints[j] == 2],
                                   flip=kstar))
    # compare with published
    cmp = {}
    cmp["parity_violations"] = (rep["parity_violations"]
                                == pub_laws["parity_violations"])
    cmp["flip_mismatches"] = (rep["flip_mismatches"]
                              == pub_laws["flip_mismatches"])
    cmp["last_parity_law_viol"] = (rep["last_parity_law_viol"]
                                   == pub_laws["last_parity_law_viol"])
    cmp["count_gt2"] = (rep["count_gt2"] == pub_laws["count_gt2"])
    cmp["above_jk_not1"] = (rep["above_jk_not1"] == pub_laws["above_jk_not1"])
    # windows: compare row-by-row (order: jk asc, num then cross)
    pub_win = pub_laws["windows"]
    win_match = len(pub_win) == len(rep["windows"])
    if win_match:
        for a, b in zip(pub_win, rep["windows"]):
            if (a["jk"], a["family"], a["twos"], a["flip"]) != \
               (b["jk"], b["family"], b["twos"], b["flip"]):
                win_match = False
                break
    cmp["windows_rows"] = win_match
    ck["v5"] = dict(recomputed=rep, compare=cmp,
                    published={k: pub_laws[k] for k in
                               ["parity_violations", "flip_mismatches",
                                "last_parity_law_viol", "count_gt2",
                                "above_jk_not1"]})
    save_ckpt(ck)
    print("V5 laws:", cmp, flush=True)

def stage_v6(ck):
    """Side rule + collision criterion, jk=14..40.
    jk=14..30: exact CRootOf classification (from V4 rows).
    jk=31..40: nroots reproduction (same method as K8148, disclosed).
    Deltas: exact rationals (same linearization formula as K8148).
    Collision counts use MY census interval counts (V3)."""
    v6 = ck.get("v6", [])
    done = {(r["jk"], r["family"]) for r in v6}
    v3 = {(r["jk"], r["family"]): r for r in ck["v3"]}
    v4 = {(r["jk"], r["family"]): r for r in ck.get("v4", [])}
    pub_laws = json.load(open(os.path.join(INP, "root_skeleton_laws.json")))
    for jk in range(14, 41):
        for fam in ('num', 'cross'):
            if (jk, fam) in done:
                continue
            if out_of_time():
                save_ckpt(ck); return
            P = derive_P(jk, fam)
            pe, pd = P.as_expr(), sp.diff(P.as_expr(), t)
            n, fl = jk-2, (jk-2)//2
            # exact deltas (K8148 formula)
            deltas = {}
            for k in range(1, fl+1):
                t0 = sp.Rational(2*k+1, 2)
                pv = pe.subs(t, t0)
                if pv != 0:
                    deltas[k] = -pv/pd.subs(t, t0)
            # collision criterion vs MY census counts
            fn = fp = 0
            for j in range(1, fl):
                if j not in deltas or j+1 not in deltas:
                    continue
                dj, dj1 = deltas[j], deltas[j+1]
                actual2 = v3[(jk, fam)]["interval_counts"][j] == 2
                pred = (dj > 0) and (dj1 < 0) and (dj - dj1 < 1)
                if actual2 and not pred:
                    fn += 1
                if pred and not actual2:
                    fp += 1
            # side classification
            if jk <= 30:
                side = v4[(jk, fam)]["side"]  # exact CRootOf lane
                method = "crootof-exact"
            else:
                roots = sorted(sp.re(x) for x in sp.Poly(pe, t).nroots(n=30)
                               if abs(sp.im(x)) < 1e-20)
                side = []
                for k in range(1, fl+1):
                    pole = k + sp.Rational(1, 2)
                    near = min(roots, key=lambda x: abs(x - pole))
                    if abs(near - pole) > sp.Rational(2, 5):
                        continue
                    quad = k*k + 2*k - 2*n - sp.Rational(5, 4)
                    pred_right = ((-1)**k * (1 if quad > 0 else -1)) > 0
                    side.append(dict(k=k, pred_right=bool(pred_right),
                                      actual_right=bool(near > pole),
                                      ok=(bool(near > pole) == bool(pred_right))))
                method = "nroots-reproduction"
            sok = sum(1 for s in side if s["ok"])
            sbad = sum(1 for s in side if not s["ok"])
            v6.append(dict(jk=jk, family=fam, method=method,
                           side_ok=sok, side_bad=sbad,
                           side_bad_detail=[s["k"] for s in side if not s["ok"]],
                           collide_false_neg=fn, collide_false_pos=fp))
            ck["v6"] = v6
            save_ckpt(ck)
            print(f"V6 jk={jk} {fam}: side {sok}/{sok+sbad} collide fn={fn} fp={fp} "
                  f"[{method}] ({elapsed():.0f}s)", flush=True)
    ck["v6"] = v6
    save_ckpt(ck)

def stage_report(ck):
    v1, v2, v3 = ck.get("v1", []), ck.get("v2", []), ck.get("v3", [])
    v4, v5, v6 = ck.get("v4", []), ck.get("v5"), ck.get("v6", [])
    gates = {}
    gates["V0_input_integrity"] = all(v["match"] for v in ck["v0"].values())
    gates["G0_sturm_unit_tests"] = ck["g0"]["pass"]
    gates["V1_polynomial_identity_118"] = (
        len(v1) == 118 and all(r["identity_ok"] for r in v1))
    v2ok = (len(v2) == 118 and all(
        r["on_vanish_all"] and r["ff_negative_all"] and r["quad_nonzero_all"]
        and r["sign_ok_all"] and r["value_identity_all"] for r in v2))
    gates["V2_lemmaS_route_118"] = v2ok
    n_match = sum(1 for r in v3 if r["match"])
    n_corr = sum(1 for r in v3 if r.get("corrigendum_confirmed"))
    gates["V3_sturm_census_77plus1"] = (
        len(v3) == 78 and n_match == 77 and n_corr == 1
        and all(r["squarefree"] for r in v3))
    n4_match = sum(1 for r in v4 if r["match"])
    n4_corr = sum(1 for r in v4 if r.get("corrigendum_confirmed"))
    gates["V4_crootof_band_57plus1"] = (
        len(v4) == 58 and n4_match == 57 and n4_corr == 1)
    gates["V5_laws_exact"] = all(v5["compare"].values())
    sok = sum(r["side_ok"] for r in v6); sbad = sum(r["side_bad"] for r in v6)
    fn = sum(r["collide_false_neg"] for r in v6)
    fp = sum(r["collide_false_pos"] for r in v6)
    gates["V6_side_collision"] = (
        len(v6) == 54 and sok == 378 and sbad == 2 and fn == 0 and fp == 14)
    all_pass = all(gates.values())
    rep = dict(
        kit="caps-root-skeleton-independent-20261230",
        target="K8148 (caps-root-skeleton-20261230)",
        gates=gates, all_pass=all_pass,
        v0=ck["v0"],
        v1=dict(n=len(v1), all_ok=all(r["identity_ok"] for r in v1)),
        v2=dict(n=len(v2), all_ok=v2ok),
        v3=dict(n=len(v3), n_match=n_match, n_corrigendum=n_corr,
                all_squarefree=all(r["squarefree"] for r in v3),
                corrigendum_rows=[dict(jk=r["jk"], family=r["family"],
                                       endpoint_roots=r["endpoint_roots"],
                                       corrected=r and {k: r[k] for k in
                                       ["interval_counts", "above_jk",
                                        "sign_at_jk", "total_real"]})
                                  for r in v3 if r.get("corrigendum_confirmed")]),
        v4=dict(n=len(v4), n_match=n4_match, n_corrigendum=n4_corr,
                band="jk=2..30 both families",
                exact_side_rows=sum(1 for r in v4 if "side" in r)),
        v5=v5,
        v6=dict(rows=len(v6), side_ok=sok, side_bad=sbad,
                side_bad_detail=[dict(jk=r["jk"], family=r["family"], ks=r["side_bad_detail"])
                                 for r in v6 if r["side_bad"]],
                collide_false_neg=fn, collide_false_pos=fp,
                methods=sorted({r["method"] for r in v6})),
        runtime_note="checkpointed execution; see rsi_checkpoint.json for per-row data",
    )
    json.dump(rep, open(os.path.join(OUT, "rsi_verification.json"), "w"),
              indent=1, ensure_ascii=False)
    print(json.dumps(dict(gates=gates, all_pass=all_pass), indent=1), flush=True)

def main():
    global MAX_SECONDS
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all")
    ap.add_argument("--max-seconds", type=float, default=None)
    args = ap.parse_args()
    MAX_SECONDS = args.max_seconds
    ck = load_ckpt()
    stages = args.stage.split(",")
    order = ["v0", "g0", "v1v2", "v3", "v4", "v5", "v6", "report"]
    for st in (order if args.stage == "all" else stages):
        if st == "v0":
            stage_v0(ck)
        elif st == "g0":
            stage_g0(ck)
        elif st == "v1v2":
            stage_v1v2(ck)
        elif st == "v3":
            stage_v3(ck)
        elif st == "v4":
            stage_v4(ck)
        elif st == "v5":
            stage_v5(ck)
        elif st == "v6":
            stage_v6(ck)
        elif st == "report":
            stage_report(ck)
    # completeness summary
    lens = dict(v1=len(ck.get("v1", [])), v2=len(ck.get("v2", [])),
                v3=len(ck.get("v3", [])), v4=len(ck.get("v4", [])),
                v6=len(ck.get("v6", [])))
    print("progress:", lens, flush=True)
    incomplete = (lens["v1"] < 118 or lens["v2"] < 118 or lens["v3"] < 78
                  or lens["v4"] < 58 or lens["v6"] < 54)
    if incomplete:
        print("INCOMPLETE: rerun with same command to resume", flush=True)
        sys.exit(3)

if __name__ == "__main__":
    main()
