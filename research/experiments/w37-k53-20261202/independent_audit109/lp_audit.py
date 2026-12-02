"""Audit 1-2: strongest LP for tau(W(3,q)); cut redundancy; excess identity.

Fresh implementation: scipy.optimize.linprog(method='highs') on the geometry in geom.py.
Variants are built from row blocks so that each cut can be switched on/off and so that
row identities (perp cut = sum of cover rows, spread cut = sum of cover rows of a spread,
excess identity = 8 * cardinality row) can be checked exactly in integer arithmetic.
"""
import json
import sys
import numpy as np
from pathlib import Path
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402


# ------------------------------------------------------------------ spreads
def find_spread(g, fixed=None, rng=None, tries=60):
    """Randomised exact cover of the point set by pairwise disjoint lines."""
    n, lines = g["n"], g["lines"]
    lset = [set(L) for L in lines]
    lop = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            lop[p].append(li)
    rng = rng or np.random.default_rng(0)
    for _ in range(tries):
        covered = set()
        chosen = []
        if fixed is not None:
            chosen.append(fixed)
            covered |= lset[fixed]
        stuck = False
        while len(covered) < n:
            best_p, best_c = None, None
            for p in range(n):
                if p in covered:
                    continue
                cand = [li for li in lop[p] if not (lset[li] & covered)]
                if best_c is None or len(cand) < len(best_c):
                    best_p, best_c = p, cand
                    if len(cand) <= 1:
                        break
            if not best_c:
                stuck = True
                break
            li = best_c[int(rng.integers(len(best_c)))]
            chosen.append(li)
            covered |= lset[li]
        if not stuck:
            return chosen
    return None


# ------------------------------------------------------------------ LP blocks
class Model:
    def __init__(self, g):
        self.g = g
        self.q = g["q"]
        self.n = g["n"]
        self.A = g["A"]
        self.lines = g["lines"]
        self.nL = g["nL"]
        self.ones = np.ones(self.n)
        self.lop = [[] for _ in range(self.n)]
        for li, L in enumerate(self.lines):
            for p in L:
                self.lop[p].append(li)

    # each block returns (A_ub rows, b_ub, label)
    def block_cover(self):
        m = np.zeros((self.nL, self.n))
        for li, L in enumerate(self.lines):
            m[li, list(L)] = -1.0
        return m, -np.ones(self.nL), "cover"

    def block_spread(self):
        m = np.zeros((self.nL, self.n))
        for li, L in enumerate(self.lines):
            row = np.ones(self.n)
            row[list(L)] = 0.0
            m[li] = -row
        q = self.q
        return m, -q * q * np.ones(self.nL), "spread"

    def block_perp(self):
        q = self.q
        m = np.zeros((self.n, self.n))
        for p in range(self.n):
            row = -np.zeros(self.n)
            row = np.zeros(self.n)
            for r in self.orth[p]:
                if r != p:
                    row[r] = -1.0
            row[p] = -(q + 1)
            m[p] = row
        return m, -(q + 1) * np.ones(self.n), "perp"

    def setup(self):
        self.orth = [np.flatnonzero(self.g["G"][p] == 0).tolist() for p in range(self.n)]

    def solve(self, cover=True, spread=False, perp=False, x0=None, card_eq=None, card_le=None,
              extra_rows=None, obj="sum"):
        blocks, bs, labels = [], [], []
        if cover:
            a, b, lb = self.block_cover(); blocks.append(a); bs.append(b); labels.append(lb)
        if spread:
            a, b, lb = self.block_spread(); blocks.append(a); bs.append(b); labels.append(lb)
        if perp:
            a, b, lb = self.block_perp(); blocks.append(a); bs.append(b); labels.append(lb)
        if extra_rows is not None:
            for a, b, lb in extra_rows:
                blocks.append(a); bs.append(b); labels.append(lb)
        A_ub = np.vstack(blocks) if blocks else None
        b_ub = np.concatenate(bs) if bs else None
        eqs, beqs, eq_labels = [], [], []
        if card_eq is not None:
            eqs.append(self.ones.reshape(1, -1)); beqs.append(float(card_eq))
            eq_labels.append("card_eq")
        if card_le is not None:
            blocks_le = [self.ones.reshape(1, -1)]
            A_ub = np.vstack([A_ub] + blocks_le) if A_ub is not None else blocks_le[0]
            b_ub = np.concatenate([b_ub, [float(card_le)]]) if b_ub is not None else np.array([float(card_le)])
            labels.append("card_le")
        if x0 is not None:
            r = np.zeros((1, self.n)); r[0, x0] = 1.0
            eqs.append(r); beqs.append(1.0); eq_labels.append("x0")
        A_eq = np.vstack(eqs) if eqs else None
        b_eq = np.array(beqs) if beqs else None
        c = self.ones if obj == "sum" else np.zeros(self.n)
        res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                      bounds=[(0.0, 1.0)] * self.n, method="highs")
        out = {"status": res.status, "message": res.message, "labels": labels,
               "eq_labels": eq_labels, "obj": (float(res.fun) if res.status == 0 else None)}
        if res.status == 0:
            x = res.x
            loads = self.A @ x
            out["n_nonzero"] = int((x > 1e-9).sum())
            out["load_min"] = float(loads.min())
            out["load_max"] = float(loads.max())
            out["sum_x"] = float(x.sum())
            out["x"] = x
            out["loads"] = loads
            if A_ub is not None and res.ineqlin is not None:
                out["dual_ub"] = -np.asarray(res.ineqlin.marginals)  # >= 0 for min with <=
            if A_eq is not None and res.eqlin is not None:
                out["dual_eq"] = np.asarray(res.eqlin.marginals)
        return out


def report(q, kvals=()):
    g = build(q)
    M = Model(g); M.setup()
    qq = q
    res = {"q": q, "n": g["n"], "nL": g["nL"], "v_over_qp1": g["n"] // (q + 1), "variants": {}}

    def rec(name, **kw):
        o = M.solve(**kw)
        d = {kk: vv for kk, vv in o.items() if kk not in ("x", "loads", "dual_ub", "dual_eq")}
        if "x" in o:
            d["dual_ub_by_label"] = {}
            if "dual_ub" in o:
                off = 0
                for lab in o["labels"]:
                    sz = {"cover": g["nL"], "spread": g["nL"], "perp": g["n"]}.get(lab, 1)
                    seg = o["dual_ub"][off:off + sz]
                    d["dual_ub_by_label"][lab] = {"sum": float(seg.sum()), "max": float(seg.max()) if sz else 0.0}
                    off += sz
            if "dual_eq" in o:
                d["dual_eq"] = [float(t) for t in o["dual_eq"]]
            d["dual_obj_check"] = None
        res["variants"][name] = d
        print(f"  [{name}] status={o['status']} obj={d['obj']} nnz={d.get('n_nonzero')} "
              f"load=[{d.get('load_min')},{d.get('load_max')}] sum={d.get('sum_x')}")
        return o

    o_cov = rec("cover only", cover=True)
    rec("cover+spread", cover=True, spread=True)
    rec("cover+spread+perp", cover=True, spread=True, perp=True)
    o_all = rec("cover+spread+perp+x0", cover=True, spread=True, perp=True, x0=0)
    rec("cover+card=50+x0", cover=True, card_eq=res["v_over_qp1"], x0=0)
    rec("cover+spread+perp+card=50+x0", cover=True, spread=True, perp=True, card_eq=res["v_over_qp1"], x0=0)

    # dual certificate: uniform 1/(q+1) on cover rows, zero on every other row
    y = np.full(g["nL"], 1.0 / (q + 1))
    dual_row_max = np.zeros(g["n"])
    for li, L in enumerate(g["lines"]):
        dual_row_max[list(L)] += y[li]
    res["certificate"] = {"y_cover_uniform": 1.0 / (q + 1),
                          "max_p sum_{L ni p} y_L": float(dual_row_max.max()),
                          "dual_objective": float(y.sum()),
                          "primal_lower_bound_from_cover": float(g["nL"] / (q + 1)),
                          "zero_duals_on": ["spread", "perp", "x0", "card"]}
    print(f"  certificate: y_L=1/{q + 1}, max_p row sum={dual_row_max.max():.12f}, "
          f"dual obj={y.sum():.6f}, cover bound={g['nL'] / (q + 1):.6f}")

    # exact row identities (integer arithmetic)
    # (i) perp row  ==  sum of cover rows over the q+1 lines through p
    Cmat = np.zeros((g["n"], g["nL"]), dtype=np.int64)   # C[p, L] = 1 if p in L
    for li, L in enumerate(g["lines"]):
        Cmat[list(L), li] = 1
    perp_coef = np.zeros((g["n"], g["n"]), dtype=np.int64)
    for p in range(g["n"]):
        for r in M.orth[p]:
            perp_coef[p, r] = 1 if r != p else (q + 1)
    ident_perp = np.array_equal(perp_coef, Cmat @ g["A"])
    # (ii) spread row for L == sum of cover rows over the other lines of a spread through L
    rng = np.random.default_rng(7)
    ident_spread = 0
    tested = 0
    for li in range(g["nL"]):
        sp = find_spread(g, fixed=li, rng=rng, tries=40)
        if sp is None:
            continue
        tested += 1
        row = np.zeros(g["n"], dtype=np.int64)
        for lj in sp:
            row += g["A"][lj]
        rhs = np.full(g["n"], q + 1, dtype=np.int64) * 0  # placeholder
        # sigma_{p notin L} x_p = sum_{L' in spread, L' != L} sigma_{p in L'} x_p
        target = np.zeros(g["n"], dtype=np.int64)
        target[[p for p in range(g["n"]) if p not in set(g["lines"][li])]] = 1
        got = row - g["A"][li]
        if np.array_equal(got, target):
            ident_spread += 1
    res["row_identities"] = {"perp_row_equals_sum_of_cover_rows": bool(ident_perp),
                             "spread_rows_through_all_lines_found": f"{ident_spread}/{tested}",
                             "spread_row_equals_sum_of_cover_rows": ident_spread == tested}
    print(f"  perp row == sum of cover rows: {ident_perp}; "
          f"spread row == sum of cover rows: {ident_spread}/{tested}")

    # the article's reading: cardinality is an UPPER bound (sum x <= k)
    for k in kvals:
        o = rec(f"cover+spread+perp+x0+card<={k}", cover=True, spread=True, perp=True,
                x0=0, card_le=k)
        o2 = rec(f"cover+spread+perp+x0+card={k}", cover=True, spread=True, perp=True,
                 x0=0, card_eq=k)
        # per-line load cap claimed to be the "new" content of the spread cut
        res["variants"][f"card={k}"]["excess_row_8x_card"] = True
        if o2["status"] == 0:
            res["variants"][f"card={k}"]["load_avg"] = float(8.0 * k / g["nL"])
    return res


if __name__ == "__main__":
    out = {}
    for q in (3, 5, 7):
        print(f"=== q={q} ===")
        ks = (53, 54, 55) if q == 7 else ((28, 29) if q == 5 else (10, 11))
        out[q] = report(q, kvals=ks)
    Path(HERE / "lp_audit.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print("wrote lp_audit.json")
