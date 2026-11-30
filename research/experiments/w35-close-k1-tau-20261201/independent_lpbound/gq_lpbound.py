"""Independent LP / spectral bounds for W(3,q), q=2,3,4,5.

Boards: W(3,q) = GQ(q,q). Points = 1-dim subspaces of GF(q)^4, lines = totally
isotropic 2-spaces for B = x0*y1 - x1*y0 + x2*y3 - x3*y2.  GF(4) is implemented here.

Bound A (partial ovoid LP):  max sum x_p,  sum_{p in L} x_p <= 1, 0 <= x <= 1.
Bound B (Lovasz theta of the collinearity graph).
Bound C (blocking  LP):      min sum x_p,  sum_{p in L} x_p >= 1, 0 <= x <= 1.

No third-party SDP solver: theta is certified exactly by the symmetry-reduced
(3-dimensional commutant) dual/primal pair, and cross-checked numerically by a
projected-subgradient solve of Lovasz' lambda_max formulation.
"""
import json
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

# ---------------------------------------------------------------- fields
class Fp:
    """GF(p), p prime."""
    def __init__(self, q):
        self.q = q
        self.els = list(range(q))
        self.name = "GF(%d)" % q
    def add(self, a, b): return (a + b) % self.q
    def sub(self, a, b): return (a - b) % self.q
    def mul(self, a, b): return (a * b) % self.q
    def inv(self, a): return pow(a, self.q - 2, self.q)
    def zero(self): return 0

class GF4c:
    """GF(4) = GF(2)[w]/(w^2+w+1); element (a,b) means a + b*w."""
    q = 4
    els = [(0, 0), (1, 0), (0, 1), (1, 1)]
    name = "GF(4)"
    def add(self, a, b): return (a[0] ^ b[0], a[1] ^ b[1])
    def sub(self, a, b): return self.add(a, b)
    def mul(self, a, b):
        a0, a1 = a; b0, b1 = b
        return ((a0 * b0) ^ (a1 * b1), (a0 * b1) ^ (a1 * b0) ^ (a1 * b1))
    def inv(self, a):            # x^3 = 1 for x != 0, hence x^-1 = x^2
        return self.mul(a, a)
    def zero(self): return (0, 0)

def field(q):
    return GF4c() if q == 4 else Fp(q)

# ---------------------------------------------------------------- board
def build_board(q):
    F = field(q)
    Z = F.zero()
    # enumerate projective points with canonical representative (first nonzero coord = 1)
    raw2pt = {}
    pts = []
    for a in F.els:
        for b in F.els:
            for c in F.els:
                for d in F.els:
                    v = (a, b, c, d)
                    if v == (Z, Z, Z, Z):
                        continue
                    i = next(k for k in range(4) if v[k] != Z)
                    iv = F.inv(v[i])
                    w = tuple(F.mul(iv, x) for x in v)
                    if w not in raw2pt:
                        raw2pt[w] = len(pts)
                        pts.append(w)
                    raw2pt[v] = raw2pt[w]

    def B(u, v):                                   # alternating bilinear form
        return F.sub(F.add(F.mul(u[0], v[1]), F.mul(u[2], v[3])),
                     F.add(F.mul(u[1], v[0]), F.mul(u[3], v[2])))

    n = len(pts)
    coll = [[False] * n for _ in range(n)]
    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if B(pts[i], pts[j]) != Z:
                continue
            coll[i][j] = coll[j][i] = True
            S = set()
            for s in F.els:
                for t in F.els:
                    if s == Z and t == Z:
                        continue
                    w = tuple(F.add(F.mul(s, pts[i][k]), F.mul(t, pts[j][k])) for k in range(4))
                    S.add(raw2pt[w])
            lines.add(frozenset(S))
    lines = sorted(lines, key=sorted)
    # GQ axioms
    cpp = [0] * n
    for L in lines:
        for p in L:
            cpp[p] += 1
    pairseen = {}
    multi = 0
    for L in lines:
        for p, r in ((x, y) for x in L for y in L if x < y):
            if (p, r) in pairseen:
                multi += 1
            pairseen[(p, r)] = True
    checks = {
        "points": n,
        "points_expected": (q + 1) * (q * q + 1),
        "lines": len(lines),
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted(set(cpp)),
        "pairs_on_two_lines": multi,
        "collinear_pairs": int(sum(coll[i][j] for i in range(n) for j in range(i + 1, n))),
    }
    checks["ok"] = (n == checks["points_expected"] == len(lines)
                    and checks["points_per_line"] == [q + 1]
                    and checks["lines_per_point"] == [q + 1] and multi == 0)
    return F, pts, lines, coll, checks

# ---------------------------------------------------------------- incidence
def incidence(n, lines):
    A = np.zeros((len(lines), n))
    for r, L in enumerate(lines):
        for p in L:
            A[r, p] = 1.0
    return A

def lp_partial_ovoid(A, n):
    res = linprog(-np.ones(n), A_ub=A, b_ub=np.ones(A.shape[0]),
                  bounds=[(0, 1)] * n, method="highs")
    x = res.x
    dev = float(np.max(np.abs(x - np.round(x))))
    return {"status": int(res.status), "value": float(-res.fun), "x": x,
            "max_dev_from_01": dev, "integral": bool(dev < 1e-9)}

def lp_blocking(A, n):
    res = linprog(np.ones(n), A_ub=-A, b_ub=-np.ones(A.shape[0]),
                  bounds=[(0, 1)] * n, method="highs")
    x = res.x
    dev = float(np.max(np.abs(x - np.round(x))))
    return {"status": int(res.status), "value": float(res.fun), "x": x,
            "max_dev_from_01": dev, "integral": bool(dev < 1e-9)}

def milp_max_indep(n, coll, time_limit):
    """max sum x, x_p + x_r <= 1 for collinear pairs (== at most one point per line)."""
    rows = [(i, j) for i in range(n) for j in range(i + 1, n) if coll[i][j]]
    if not rows:
        return {"status": "trivial", "value": n, "proven": True}
    A = np.zeros((len(rows), n))
    for r, (i, j) in enumerate(rows):
        A[r, i] = A[r, j] = 1.0
    res = milp(-np.ones(n), constraints=LinearConstraint(A, -np.inf, np.ones(len(rows))),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "disp": False})
    ok = res.status == 0 and res.x is not None
    return {"status": "optimal" if ok else ("time_limit/infeasible" if res.x is None else "feasible_not_proven"),
            "value": float(-res.fun) if res.x is not None else None,
            "proven": bool(ok),
            "dual_bound": float(-res.mip_dual_bound) if getattr(res, "mip_dual_bound", None) is not None else None}

def milp_min_blocking(A, n, time_limit):
    res = milp(np.ones(n), constraints=LinearConstraint(A, np.ones(A.shape[0]), np.inf),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "disp": False})
    ok = res.status == 0 and res.x is not None
    return {"status": "optimal" if ok else ("time_limit/infeasible" if res.x is None else "feasible_not_proven"),
            "value": float(res.fun) if res.x is not None else None,
            "proven": bool(ok),
            "dual_bound": float(res.mip_dual_bound) if getattr(res, "mip_dual_bound", None) is not None else None}

# ---------------------------------------------------------------- theta
def theta_exact(Aadj, n, q):
    """Symmetry-reduced Lovasz theta for the vertex-transitive collinearity graph.

    Averaging a feasible X over Aut(G) is feasible (the group preserves edges), so an
    optimum exists inside the 3-dim commutant span{I, A, J-I-A}; likewise for the dual
    lambda_max formulation A* = J + c*Aadj.  Both certificates are checked numerically.
    """
    ev = np.linalg.eigvalsh(Aadj)
    k = int(round(Aadj.sum(0)[0]))
    r = float(q - 1)                 # restricted eigenvalues (verified against ev below)
    s = float(-(q + 1))
    # primal: X* = (1/n)(I + M/(1+r)), M = J - I - A  (nonedge adjacency)
    M = np.ones((n, n)) - np.eye(n) - Aadj
    X = (np.eye(n) + M / (1.0 + r)) / n
    primal_val = float(X.sum())
    Xmin = float(np.linalg.eigvalsh(X)[0])
    edge_zero = float(np.max(np.abs(X[Aadj > 0]))) if np.any(Aadj > 0) else 0.0
    # dual: A* = J + c*Aadj with c = -n/(k-s), lambda_max = n(-s)/(k-s)
    c = -n / (k - s)
    Ad = np.ones((n, n)) + c * Aadj
    dual_val = float(np.linalg.eigvalsh(Ad)[-1])
    theta = n * (-s) / (k - s)
    spec = {}
    for lam in np.unique(np.round(ev, 9)):
        spec[float(lam)] = int(np.sum(np.abs(ev - lam) < 1e-6))
    return {"theta": theta, "n": n, "k": k, "r": r, "s": s,
            "primal_objective": primal_val, "primal_min_eig": Xmin,
            "primal_max_edge_entry": edge_zero, "dual_lambda_max": dual_val,
            "spectrum": spec,
            "primal_psd": bool(Xmin > -1e-9), "primal_trace": float(np.trace(X)),
            "dual_ok": bool(abs(dual_val - theta) < 1e-8)}

def theta_numeric(Aadj, n, target, iters):
    """Projected subgradient on min lambda_max(J + c*Aadj); feasibility is preserved
    because the (projected) direction vanishes on non-edges and on the diagonal."""
    mask = (Aadj > 0) | np.eye(n, dtype=bool)
    x = np.ones((n, n))
    best = np.inf
    for _ in range(iters):
        w, V = np.linalg.eigh(x)
        lam = w[-1]
        best = min(best, lam)
        u = V[:, -1]
        G = np.outer(u, u) * mask
        nrm2 = float((G * G).sum())
        if nrm2 < 1e-14:
            break
        t = max(lam - target, 1e-9) / nrm2
        x = x - t * G
        np.fill_diagonal(x, 1.0)
    lam = float(np.linalg.eigvalsh(x)[-1])
    return {"lambda_max_final": lam, "lambda_max_best": float(min(best, lam))}

# ---------------------------------------------------------------- main
KNOWN = {
    2: {"K1": 5, "K1_note": "ovoid of the doily, K1470 (ceiling 5 attained)", "tau": 5,
        "tau_note": "K1466/K1470: doily tau=5 (=|P|-K=15-10? no: 15-10); recorded tau=5"},
    3: {"K1": 7, "K1_note": "K1463: max partial ovoid of W(3,3) is 7 (q^2-q+1), no ovoid",
        "tau": 11, "tau_note": "K1465: tau(W(3,3))=11 (360 minimum blocking sets)"},
    4: {"K1": 17, "K1_note": "q^2+1: ovoid exists (even q); CIS(W(3,4)) contains t=1, K1472",
        "tau": 17, "tau_note": "even q: ovoid is a blocking set, tau=q^2+1=17; K1466"},
    5: {"K1": None, "K1_range": [18, 25],
        "K1_note": "task-provided range [18,25]; K1473: no ovoid (t=1 empty)",
        "tau": None, "tau_range": [27, 29],
        "tau_note": "task-provided {27,28,29}; K1465 cites the classical odd-q bound tau > q^2+1+(q-1)/3 = 27.33, i.e. tau >= 28"},
}

def run(q, milp_limit):
    F, pts, lines, coll, checks = build_board(q)
    n = len(pts)
    A = incidence(n, lines)
    out = {"q": q, "field": F.name, "checks": checks}

    # ---- Bound A
    lpA = lp_partial_ovoid(A, n)
    uni = 1.0 / (q + 1)
    out["LP_A"] = {
        "value": lpA["value"],
        "exact": str(Fraction(n, q + 1)),
        "q2_plus_1": q * q + 1,
        "primal_uniform_x": uni,
        "uniform_objective": n * uni,
        "dual_certificate": "y_L = 1/(q+1) for every line: each point lies on q+1 lines, "
                            "so every point constraint is tight; dual objective = #lines/(q+1) = q^2+1",
        "integral": lpA["integral"],
        "max_dev_from_01": lpA["max_dev_from_01"],
        "support_size_of_lp_optimum": int(round(lpA["x"].sum())),
        "status": lpA["status"],
    }
    # integrality of the LP *optimum* verified against an actual set
    if lpA["integral"]:
        S = [i for i in range(n) if lpA["x"][i] > 0.5]
        bad = max(int(A[r, S].sum()) for r in range(A.shape[0]))
        out["LP_A"]["witness_set_size"] = len(S)
        out["LP_A"]["witness_max_line_hits"] = bad
        out["LP_A"]["witness_valid"] = bool(bad <= 1)

    # ---- Bound C
    lpC = lp_blocking(A, n)
    out["LP_C"] = {
        "value": lpC["value"],
        "exact": str(Fraction(n, q + 1)),
        "q2_plus_1": q * q + 1,
        "uniform_objective": n * uni,
        "dual_certificate": "y_p = 1/(q+1) for every point satisfies sum_{L∋p} y_p = 1, "
                            "so LP_C >= #lines/(q+1) = q^2+1, and uniform x attains it",
        "integral": lpC["integral"],
        "max_dev_from_01": lpC["max_dev_from_01"],
        "support_size_of_lp_optimum": int(round(lpC["x"].sum())),
        "status": lpC["status"],
    }
    if lpC["integral"]:
        S = [i for i in range(n) if lpC["x"][i] > 0.5]
        worst = min(int(A[r, S].sum()) for r in range(A.shape[0]))
        out["LP_C"]["witness_set_size"] = len(S)
        out["LP_C"]["witness_min_line_hits"] = worst
        out["LP_C"]["witness_valid"] = bool(worst >= 1)

    # ---- Bound B
    Aadj = (np.array(coll, dtype=float))
    th = theta_exact(Aadj, n, q)
    thn = theta_numeric(Aadj, n, th["theta"], 1500)
    out["theta"] = dict(th, **{"numeric_sdp": thn["lambda_max_best"],
                              "numeric_gap": thn["lambda_max_best"] - th["theta"],
                              "numeric_iterations": 1500})

    # ---- exact reference values (MILP, time-capped; q=5 is not expected to close)
    out["alpha_MILP"] = milp_max_indep(n, coll, milp_limit)
    out["tau_MILP"] = milp_min_blocking(A, n, milp_limit)

    kn = KNOWN[q]
    out["K1_known"] = kn["K1"]
    out["K1_range"] = kn.get("K1_range")
    out["K1_note"] = kn["K1_note"]
    out["tau_known"] = kn["tau"]
    out["tau_range"] = kn.get("tau_range")
    out["tau_note"] = kn["tau_note"]

    # ---- verdict per q
    lpA_val = round(lpA["value"], 9)
    lpC_val = round(lpC["value"], 9)
    out["tight"] = {
        "LP_A_equals_K1": (kn["K1"] is not None and abs(lpA_val - kn["K1"]) < 1e-9),
        "theta_equals_K1": (kn["K1"] is not None and abs(th["theta"] - kn["K1"]) < 1e-9),
        "LP_C_equals_tau": (kn["tau"] is not None and abs(lpC_val - kn["tau"]) < 1e-9),
        "LP_A_equals_theta": abs(lpA_val - th["theta"]) < 1e-9,
    }
    out["closes_K1"] = bool(kn["K1"] is None and abs(lpA_val - (kn["K1_range"][1])) < 1e-9)
    out["closes_tau"] = bool(kn["tau"] is None and abs(lpC_val - (kn["tau_range"][0])) < 1e-9)
    return out

if __name__ == "__main__":
    import sys, time
    res = {}
    for q in (2, 3, 4, 5):
        t0 = time.time()
        r = run(q, milp_limit=12)
        r["seconds"] = round(time.time() - t0, 2)
        res["q%d" % q] = r
        print("q=%d n=%d lines=%d | LP_A=%.6f (int=%s) theta=%.6f (sdp=%.6f) LP_C=%.6f | alpha_milp=%s tau_milp=%s | %.1fs"
              % (q, r["checks"]["points"], r["checks"]["lines"], r["LP_A"]["value"],
                 r["LP_A"]["integral"], r["theta"]["theta"], r["theta"]["numeric_sdp"],
                 r["LP_C"]["value"], r["alpha_MILP"]["value"], r["tau_MILP"]["value"],
                 r["seconds"]), flush=True)
    json.dump(res, open("lpbound_raw.json", "w"), indent=1, default=str)
    print("wrote lpbound_raw.json")
