"""Audit 1-2: strongest LP for tau(W(3,q)); cut redundancy; excess identity.

Fresh implementation: scipy.optimize.linprog(method='highs') on geom.py geometry.
Every "cut" is checked both numerically (LP value) and structurally (the cut row is a
nonnegative combination of cover rows, so it cannot change any LP that contains cover).

Structural certificates used:
  * perp row for p  ==  sum of the q+1 cover rows of the lines through p   (exact integers)
  * spread row for L == nonneg combination of cover rows                    (LP over the cone)
  * excess identity  ==  (q+1) * cardinality row                            (exact integers)
"""
import json
import sys
import numpy as np
from pathlib import Path
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402


def spread_milp(g):
    """Exact spread: lambda in {0,1}^lines with A^T lambda = 1 (partition of the points)."""
    A, n, nL = g["A"], g["n"], g["nL"]
    r = milp(c=np.zeros(nL),
             constraints=[LinearConstraint(A.T.astype(float), lb=np.ones(n), ub=np.ones(n))],
             integrality=np.ones(nL), bounds=Bounds(0, 1), options={"time_limit": 120})
    if r.x is None:
        return None
    lam = np.rint(r.x).astype(int)
    if not np.array_equal(A.T @ lam, np.ones(n)):
        return None
    return lam


def cone_certificate(g, li):
    """Find lam >= 0 with A^T lam = 1_{p not in L}; returns (ok, sum_lam, integral)."""
    A, n = g["A"], g["n"]
    target = 1.0 - A[li]
    r = linprog(np.zeros(g["nL"]), A_eq=A.T.astype(float), b_eq=target,
                bounds=(0, None), method="highs")
    if r.status != 0:
        return False, None, False
    lam = r.x
    ok = (lam >= -1e-9).all() and np.allclose(A.T @ lam, target, atol=1e-8)
    integ = bool(np.allclose(lam, np.rint(lam), atol=1e-7))
    return bool(ok), float(lam.sum()), integ


class Model:
    def __init__(self, g):
        self.g, self.q, self.n, self.nL = g, g["q"], g["n"], g["nL"]
        self.A, self.lines, self.ones = g["A"], g["lines"], np.ones(g["n"])
        self.orth = [np.flatnonzero(g["G"][p] == 0).tolist() for p in range(g["n"])]

    def blocks(self, cover=True, spread=False, perp=False):
        rows, rhs = [], []
        if cover:
            m = np.zeros((self.nL, self.n))
            for li, L in enumerate(self.lines):
                m[li, list(L)] = -1.0
            rows.append(m); rhs.append(-np.ones(self.nL))
        if spread:
            m = np.zeros((self.nL, self.n))
            for li, L in enumerate(self.lines):
                m[li] = -1.0
                m[li, list(L)] = 0.0
            rows.append(m); rhs.append(-self.q * self.q * np.ones(self.nL))
        if perp:
            m = np.zeros((self.n, self.n))
            for p in range(self.n):
                for r in self.orth[p]:
                    if r != p:
                        m[p, r] = -1.0
                m[p, p] = -(self.q + 1)
            rows.append(m); rhs.append(-(self.q + 1) * np.ones(self.n))
        return rows, rhs

    def solve(self, cover=True, spread=False, perp=False, x0=None, card_eq=None, card_le=None,
              extra=None):
        rows, rhs = self.blocks(cover, spread, perp)
        labels = [lab for lab, on in (("cover", cover), ("spread", spread), ("perp", perp)) if on]
        if extra:
            for m, b, lab in extra:
                rows.append(m); rhs.append(b); labels.append(lab)
        A_ub = np.vstack(rows) if rows else None
        b_ub = np.concatenate(rhs) if rows else None
        eqs, beqs, elab = [], [], []
        if card_eq is not None:
            eqs.append(self.ones.reshape(1, -1)); beqs.append(float(card_eq)); elab.append("card_eq")
        if card_le is not None:
            if A_ub is not None:
                A_ub = np.vstack([A_ub, self.ones.reshape(1, -1)])
                b_ub = np.concatenate([b_ub, [float(card_le)]])
            else:
                A_ub, b_ub = self.ones.reshape(1, -1), np.array([float(card_le)])
            labels.append("card_le")
        if x0 is not None:
            r = np.zeros((1, self.n)); r[0, x0] = 1.0
            eqs.append(r); beqs.append(1.0); elab.append("x0")
        A_eq = np.vstack(eqs) if eqs else None
        b_eq = np.array(beqs) if beqs else None
        res = linprog(self.ones, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                      bounds=[(0.0, 1.0)] * self.n, method="highs")
        out = {"status": int(res.status), "obj": None}
        if res.status == 0:
            x = res.x
            loads = self.A @ x
            out.update(obj=float(res.fun), nnz=int((x > 1e-9).sum()),
                       load_min=float(loads.min()), load_max=float(loads.max()),
                       sum_x=float(x.sum()), x=x, loads=loads)
            if A_ub is not None and res.ineqlin is not None:
                out["dual_ub"] = -np.asarray(res.ineqlin.marginals)
                out["labels"] = labels
            if A_eq is not None and res.eqlin is not None:
                out["dual_eq"] = np.asarray(res.eqlin.marginals)
                out["elab"] = elab
        return out


def report(q, kvals=()):
    g = build(q)
    M = Model(g)
    qq = q
    res = {"q": q, "n": g["n"], "nL": g["nL"], "v_over_qp1": g["n"] // (q + 1),
           "trivial_cover_bound": g["nL"] / (q + 1), "variants": {}}

    def rec(name, **kw):
        o = M.solve(**kw)
        d = {k: v for k, v in o.items() if k not in ("x", "loads", "dual_ub", "dual_eq", "labels")}
        if "dual_ub" in o:
            d["dual_mass"] = {}
            off = 0
            sizes = {"cover": g["nL"], "spread": g["nL"], "perp": g["n"]}
            sizes["excess"] = sizes["spreadclass"] = 1
            for lab in o["labels"]:
                sz = sizes.get(lab, 1)
                seg = o["dual_ub"][off:off + sz]
                d["dual_mass"][lab] = {"sum": float(seg.sum()), "max": float(seg.max())}
                off += sz
        if "dual_eq" in o:
            d["dual_eq"] = {lab: float(v) for lab, v in zip(o["elab"], o["dual_eq"])}
        res["variants"][name] = d
        print(f"  [{name:34s}] st={o['status']} obj={d['obj']} nnz={d.get('nnz')} "
              f"load=[{d.get('load_min')},{d.get('load_max')}]")
        return o

    rec("cover only", cover=True)
    rec("cover+spread", cover=True, spread=True)
    rec("cover+perp", cover=True, perp=True)
    rec("cover+spread+perp", cover=True, spread=True, perp=True)
    o_all = rec("cover+spread+perp+x0=1", cover=True, spread=True, perp=True, x0=0)
    rec(f"cover+card={res['v_over_qp1']}", cover=True, card_eq=res["v_over_qp1"])
    rec(f"cover+spread+perp+card={res['v_over_qp1']}+x0", cover=True, spread=True, perp=True,
        card_eq=res["v_over_qp1"], x0=0)

    # ---- dual certificate: y_L = 1/(q+1) on every cover row, 0 on every other row
    y = np.full(g["nL"], 1.0 / (q + 1))
    rowsum = np.zeros(g["n"])
    for li, L in enumerate(g["lines"]):
        rowsum[list(L)] += y[li]
    res["certificate"] = {
        "y_L": f"1/{q + 1} on all {g['nL']} cover rows",
        "max_p sum_{L ni p} y_L": float(rowsum.max()),
        "dual_feasible": bool(rowsum.max() <= 1 + 1e-12),
        "dual_objective": float(y.sum()),
        "cover_bound": float(g["nL"] / (q + 1)),
        "is_optimal_value": bool(abs(y.sum() - g["nL"] / (q + 1)) < 1e-12),
        "zero_duals_on": ["spread", "perp", "x0=1", "cardinality"]}
    print(f"  certificate y=1/(q+1): feasible={res['certificate']['dual_feasible']} "
          f"obj={y.sum():.6f} = bound {g['nL'] / (q + 1):.6f}")

    # ---- exact row identities
    Cmat = np.zeros((g["n"], g["nL"]), dtype=np.int64)
    for li, L in enumerate(g["lines"]):
        Cmat[list(L), li] = 1
    perp_coef = np.zeros((g["n"], g["n"]), dtype=np.int64)
    for p in range(g["n"]):
        for r in M.orth[p]:
            perp_coef[p, r] = 1 if r != p else (q + 1)
    ident_perp = bool(np.array_equal(perp_coef, Cmat @ g["A"]))
    # excess identity row: sum_L (load_L - 1) = (q+1)k - (q+1)(q^2+1)
    excess_row = np.zeros(g["n"])
    for L in g["lines"]:
        excess_row[list(L)] += 1.0
    res["row_identities"] = {
        "perp_row_equals_sum_of_cover_rows": ident_perp,
        "excess_row_equals_(q+1)*ones": bool(np.allclose(excess_row, (q + 1) * np.ones(g["n"]))),
        "excess_row_scalar": float(excess_row[0]),
        "excess_rhs_constant": float((q + 1) * (q * q + 1)),
        "excess_identity": f"sum_L(|C cap L|-1) = {q + 1}*|C| - {g['nL']}"}
    print(f"  perp row == sum cover rows: {ident_perp}; excess row == {excess_row[0]:.0f}*card")
    # spread rows: cone certificate for every line
    okc, integ, sums = 0, 0, []
    for li in range(g["nL"]):
        ok, s, ig = cone_certificate(g, li)
        if ok:
            okc += 1
            sums.append(s)
            integ += int(ig)
    res["spread_row_cone"] = {
        "lines_with_cone_certificate": f"{okc}/{g['nL']}",
        "all_sum_lambda_equal_q^2": bool(sums and np.allclose(sums, q * q, atol=1e-6)),
        "sum_lambda_values": sorted(set(round(s, 6) for s in sums))[:5],
        "integral_solutions": integ}
    print(f"  spread rows in cone(cover): {okc}/{g['nL']}, sum lambda = {sorted(set(round(s,6) for s in sums))[:3]}")

    # ---- a genuine spread (for the "1 point per spread class + m extras" family)
    sp = spread_milp(g)
    res["spread_found"] = sp is not None
    if sp is not None:
        cls = [int(v) for v in np.flatnonzero(sp)]
        res["spread_classes"] = len(cls)
        res["spread_class_sizes"] = sorted({int(g["A"][li].sum()) for li in cls})
        res["spread_covers_all_points"] = bool(np.array_equal(g["A"][cls].sum(0), np.ones(g["n"])))
        # "1 point per spread class" rows are literally cover rows already present
        res["spreadclass_rows_already_in_cover"] = all(
            tuple(g["lines"][li]) in set(map(tuple, g["lines"])) for li in cls)
        print(f"  spread: {len(cls)} classes (q^2+1={q*q+1}), covers all points: "
              f"{res['spread_covers_all_points']}")

    # ---- cardinality readings
    for k in kvals:
        o_le = rec(f"cover+spread+perp+x0+card<={k}", cover=True, spread=True, perp=True,
                   x0=0, card_le=k)
        res["variants"][f"cover+spread+perp+x0+card<={k}"]["k_reading"] = "sum x <= k (article code)"
        o_eq = rec(f"cover+spread+perp+x0+card={k}", cover=True, spread=True, perp=True,
                   x0=0, card_eq=k)
        res["variants"][f"cover+spread+perp+x0+card={k}"]["k_reading"] = "sum x = k (exact)"
        res["variants"][f"cover+spread+perp+x0+card={k}"]["load_avg_forced"] = 8.0 * k / g["nL"]
        res["variants"][f"cover+spread+perp+x0+card={k}"]["all_loads_equal_1_possible"] = (
            abs(8.0 * k / g["nL"] - 1.0) < 1e-12)
        rec(f"cover+spread+perp+card={k}", cover=True, spread=True, perp=True, card_eq=k)
    # max load of a single line under cover+card=k (with and without the spread cut)
    if kvals:
        k = kvals[0]
        for with_spread in (False, True):
            rows, rhs = M.blocks(cover=True, spread=with_spread, perp=False)
            A_ub = np.vstack(rows); b_ub = np.concatenate(rhs)
            c = -g["A"][0].astype(float)  # maximise load of line 0
            r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=M.ones.reshape(1, -1),
                        b_eq=np.array([float(k)]), bounds=[(0, 1)] * g["n"], method="highs")
            res[f"max_load_line0_card={k}_spread{with_spread}"] = (
                None if r.status != 0 else float(-r.fun))
        print(f"  k={k}: max load of one line = {res[f'max_load_line0_card={k}_spreadFalse']} "
              f"(cover only) vs {res[f'max_load_line0_card={k}_spreadTrue']} (with spread cut); "
              f"cap k-q^2 = {k - q * q}")
    return res


if __name__ == "__main__":
    out = {}
    for q in (3, 5, 7):
        print(f"=== q={q} ===")
        ks = (53, 54, 55) if q == 7 else ((28, 29) if q == 5 else (10, 11))
        out[str(q)] = report(q, kvals=ks)
    Path(HERE / "lp_audit.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print("wrote lp_audit.json")
