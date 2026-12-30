#!/usr/bin/env python3
"""caps-root-skeleton: real-root skeleton of the cap-series numerator P.

Stages:
  census : Sturm-exact per-interval root counts jk=2..40 both families
           + exact identity check of Lemma S (product form) jk=2..60
  laws   : parity/flip/last-interval laws, side rule, collision criterion

Usage: python root_skeleton.py census|laws|all
Outputs: output/root_skeleton_census.json, output/root_skeleton_laws.json
"""
import json, math, sys, os
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

t = sp.symbols('t')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")

def ff(x, m):
    return sp.Integer(1) if m == 0 else FF(x, m)

def derive_P(jk, family):
    """Numerator of R (cap-series expected-value difference), normalized LC>0."""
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
    """K8146 product form: P = 2^half*B*O_n + FF(t-half-1, fl)*(t^2+t-2n-2)."""
    n = jk - 2
    half, fl = (n+1)//2, n//2
    O = sp.Integer(1)
    for i in range(1, fl+1):
        O *= (2*t - 2*i - 1)
    B = ((1-2*jk)*t + (jk+2)) if family == 'num' else ((3-2*jk)*t + (jk+2))
    return sp.expand(2**half * B * O + ff(t-half-1, fl)*(t**2 + t - 2*n - 2))

def stage_census():
    rows = []
    for jk in range(2, 41):
        for family in ('num', 'cross'):
            P = derive_P(jk, family)
            pe = P.as_expr()
            n, fl = jk-2, (jk-2)//2
            skel = [sp.Rational(2*k+1, 2) for k in range(0, fl+1)]
            signs = [1 if pe.subs(t, x) > 0 else -1 for x in skel]
            pts = sorted(set(skel + [jk]))
            counts = [int(sp.count_roots(pe, a, b)) for a, b in zip(pts[:-1], pts[1:])]
            below = int(sp.count_roots(pe, -sp.oo, pts[0]))
            above = int(sp.count_roots(pe, jk, sp.oo))
            sign_jk = 1 if pe.subs(t, jk) > 0 else -1
            # Lemma S exact identity: P(k+1/2) == FF(k-half-1/2, fl)*(k^2+2k-2n-5/4)
            half = (n+1)//2
            ident_ok = all(
                sp.simplify(pe.subs(t, sp.Rational(2*k+1, 2))
                            - ff(sp.Rational(2*k+1, 2) - half - 1, fl)
                            * (k*k + 2*k - 2*n - sp.Rational(5, 4))) == 0
                for k in range(1, fl+1))
            rows.append(dict(jk=jk, family=family, deg=int(P.degree()), n=n, fl=fl,
                             skeleton_signs=signs, interval_counts=counts,
                             below_all=below, above_jk=above, sign_at_jk=sign_jk,
                             lemmaS_identity_ok=bool(ident_ok),
                             total_real=below+sum(counts)+above))
            print(f"census jk={jk} {family}: real={rows[-1]['total_real']} "
                  f"above_jk={above} ident={ident_ok}", flush=True)
    os.makedirs(OUT, exist_ok=True)
    json.dump(rows, open(os.path.join(OUT, "root_skeleton_census.json"), "w"), indent=1)
    # Lemma S identity extended range jk=41..60 (identity only, no Sturm)
    ext = []
    for jk in range(41, 61):
        for family in ('num', 'cross'):
            P = derive_P(jk, family)
            pe = P.as_expr()
            n, fl = jk-2, (jk-2)//2
            half = (n+1)//2
            ident_ok = all(
                sp.simplify(pe.subs(t, sp.Rational(2*k+1, 2))
                            - ff(sp.Rational(2*k+1, 2) - half - 1, fl)
                            * (k*k + 2*k - 2*n - sp.Rational(5, 4))) == 0
                for k in range(1, fl+1))
            ext.append(dict(jk=jk, family=family, lemmaS_identity_ok=bool(ident_ok)))
            if not ident_ok:
                print("IDENTITY FAIL", jk, family)
    json.dump(ext, open(os.path.join(OUT, "root_skeleton_identity_ext.json"), "w"), indent=1)
    print("census done")

def stage_laws():
    rows = json.load(open(os.path.join(OUT, "root_skeleton_census.json")))
    report = {"parity_violations": 0, "flip_mismatches": 0, "last_parity_law_viol": 0,
              "count_gt2": 0, "above_jk_not1": [], "side_ok": 0, "side_bad": 0,
              "collide_false_neg": 0, "collide_false_pos": 0, "windows": []}
    for r in rows:
        jk, n, fl = r["jk"], r["n"], r["fl"]
        signs, ints = r["skeleton_signs"], r["interval_counts"]
        # (a) parity: sign flip <=> odd count, interior intervals
        for i in range(len(signs)-1):
            if (signs[i] != signs[i+1]) != (ints[i] % 2 == 1):
                report["parity_violations"] += 1
        # (b) flip position = floor(sqrt(2n+9/4)-1) when inside skeleton
        kstar = math.floor(math.sqrt(2*n + sp.Rational(9, 4)) - 1) if fl > 0 else None
        if kstar is not None and kstar < fl:
            flips = [i for i in range(len(signs)-1) if signs[i] != signs[i+1]]
            if flips != [kstar]:
                report["flip_mismatches"] += 1
        # (c) counts in {0,1,2}; count==1 exactly at flip
        for c in ints:
            if c > 2:
                report["count_gt2"] += 1
        # (d) last interval parity law: odd iff (jk even >=8: jk%4==2) / (jk odd >=10: jk%4==3)
        if jk >= 8 and r["sign_at_jk"] == -1:
            pred_odd = (jk % 4 == 2) if jk % 2 == 0 else (jk % 4 == 3)
            if (ints[-1] % 2 == 1) != pred_odd:
                report["last_parity_law_viol"] += 1
        # (e) above_jk == 1 for jk>=3
        if jk >= 3 and r["above_jk"] != 1:
            report["above_jk_not1"].append((jk, r["family"]))
        # (f) twos windows
        report["windows"].append(dict(jk=jk, family=r["family"],
                                       twos=[j for j in range(1, fl) if ints[j] == 2],
                                       flip=kstar))
    # side rule + collision (jk>=14): recompute deltas exactly
    for r in rows:
        jk = r["jk"]
        if jk < 14:
            continue
        P = derive_P(jk, r["family"])
        pe, pd = P.as_expr(), sp.diff(P.as_expr(), t)
        fl = r["fl"]
        deltas = {}
        for k in range(1, fl+1):
            t0 = sp.Rational(2*k+1, 2)
            pv = pe.subs(t, t0)
            if pv != 0:
                deltas[k] = -pv/pd.subs(t, t0)
        for j in range(1, fl):
            if j not in deltas or j+1 not in deltas:
                continue
            dj, dj1 = deltas[j], deltas[j+1]
            actual2 = r["interval_counts"][j] == 2
            pred = (dj > 0) and (dj1 < 0) and (dj - dj1 < 1)
            if actual2 and not pred:
                report["collide_false_neg"] += 1
            if pred and not actual2:
                report["collide_false_pos"] += 1
        # side rule via nroots
        roots = sorted(sp.re(x) for x in sp.Poly(pe, t).nroots(n=30)
                       if abs(sp.im(x)) < 1e-20)
        for k in range(1, fl+1):
            pole = k + sp.Rational(1, 2)
            near = min(roots, key=lambda x: abs(x - pole))
            if abs(near - pole) > sp.Rational(2, 5):
                continue
            quad = k*k + 2*k - 2*r["n"] - sp.Rational(5, 4)
            pred_right = ((-1)**k * (1 if quad > 0 else -1)) > 0
            if (near > pole) == pred_right:
                report["side_ok"] += 1
            else:
                report["side_bad"] += 1
        print(f"laws jk={jk} {r['family']} done", flush=True)
    json.dump(report, open(os.path.join(OUT, "root_skeleton_laws.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "windows"}, indent=1))

if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage in ("census", "all"):
        stage_census()
    if stage in ("laws", "all"):
        stage_laws()
