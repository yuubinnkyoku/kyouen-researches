"""Audit 3-5: Theorem 1 (Newton / H_{q+1}), Theorem 2 (two-valued H_2 ghosts),
Theorem 3 (two-valued H_3 rigidity).  Symbolic (sympy) + exact/numeric checks.
"""
import json
import sys
import numpy as np
import sympy as sp
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402


def load_ovoid(q, m):
    p = HERE / f"ovoid_q{q}_m{m}.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    return np.array(d["points"], dtype=int), d


# ------------------------------------------------------------------ Theorem 1
def theorem1_symbolic(q):
    n = q + 1
    xs = sp.symbols(f"x0:{n}")
    t = sp.Symbol("t")
    out = {"q": q, "vars": n}
    p = [sp.expand(sum(x ** j for x in xs)) for j in range(1, n + 1)]
    # Newton recursion for e_k, first with symbolic p_j, then with p_j = 3
    e_sym = [sp.Integer(1)]
    for k in range(1, n + 1):
        s = sum((-1) ** (j - 1) * e_sym[k - j] * p[j - 1] for j in range(1, k + 1))
        e_sym.append(sp.expand(s / k))
    # e_k must equal the elementary symmetric polynomial
    ematch = {}
    for k in range(1, min(4, n) + 1):
        elem = sp.expand(sum(sp.prod(c) for c in __import__("itertools").combinations(xs, k)))
        ematch[k] = sp.simplify(e_sym[k] - elem) == 0
    out["newton_equals_elementary_k1..4"] = ematch
    # now p_j := 3
    e3 = [sp.Integer(1)]
    for k in range(1, n + 1):
        s = sum((-1) ** (j - 1) * e3[k - j] * 3 for j in range(1, k + 1))
        e3.append(sp.expand(s / k))
    out["e_values_with_pj=3"] = [str(e3[k]) for k in range(1, n + 1)]
    out["e1_e2_e3"] = [str(e3[1]), str(e3[2]), str(e3[3])]
    out["e_k_zero_for_k>=4"] = all(sp.simplify(e3[k]) == 0 for k in range(4, n + 1))
    # f(t) = prod (t - x_i) = sum_k (-1)^k e_k t^{n-k}
    f = sum((-1) ** k * e3[k] * t ** (n - k) for k in range(0, n + 1))
    target = sp.expand(t ** (q - 2) * (t - 1) ** 3)
    out["prod_equals_t^(q-2)(t-1)^3"] = sp.simplify(sp.expand(f) - target) == 0
    out["f_claimed"] = str(sp.factor(target))
    # independent numerical spot check of the Newton recursion at random rationals
    rng = np.random.default_rng(q)
    xs_num = [sp.Rational(int(v), 7) for v in rng.integers(1, 6, n)]
    pn = [sp.expand(sum(x ** j for x in xs_num)) for j in range(1, n + 1)]
    en = [sp.Integer(1)]
    for k in range(1, n + 1):
        en.append(sp.expand(sum((-1) ** (j - 1) * en[k - j] * pn[j - 1] for j in range(1, k + 1)) / k))
    prod = sp.expand(sp.prod([t - x for x in xs_num]))
    recon = sp.expand(sum((-1) ** k * en[k] * t ** (n - k) for k in range(n + 1)))
    out["newton_spotcheck_random_rationals"] = sp.simplify(prod - recon) == 0
    return out


def theorem1_numeric(q, m=3):
    pts, meta = load_ovoid(q, m)
    g = build(q)
    x = np.zeros(g["n"])
    x[pts] = 1.0
    A = g["A"]
    res = {}
    for j in range(1, q + 2):
        r = np.abs(A @ (x ** j) - 3.0).max()
        res[f"j={j}"] = float(r)
    xi = np.zeros(g["n"], dtype=int); xi[pts] = 1
    exact = bool(np.array_equal(A @ xi, 3 * np.ones(g["nL"], dtype=int)))
    return {"q": q, "m": m, "size": len(pts), "expected": m * (q * q + 1),
            "A_x_equals_3_exact_integer": exact, "max_residual_by_j": res,
            "all_j_le_q+1_zero": all(v == 0.0 for v in res.values())}


# ------------------------------------------------------------------ Theorem 2
def theorem2_symbolic():
    q, k, s = sp.symbols("q k s", positive=True)
    mu = sp.Rational(3, 1) / (q + 1)
    a = mu + s
    b = mu - k * s / (q + 1 - k)
    s2 = 3 * (q - 2) * (q + 1 - k) / ((q + 1) ** 2 * k)
    p1 = sp.expand(k * a + (q + 1 - k) * b)
    p2 = sp.expand(k * a ** 2 + (q + 1 - k) * b ** 2)
    p1_sub = sp.simplify(p1)
    p2_sub = sp.simplify(p2.subs(s ** 2, s2))
    return {"p1": str(p1_sub), "p1_equals_3": sp.simplify(p1_sub - 3) == 0,
            "p2_with_s2": str(p2_sub), "p2_equals_3": sp.simplify(p2_sub - 3) == 0,
            "s2_formula": str(s2),
            "solved_s2": str(sp.solve(sp.Eq(k * a ** 2 + (q + 1 - k) * b ** 2, 3), s))}


def ghost(q, k, pts):
    g = build(q)
    y = np.zeros(g["n"])
    y[pts] = 1.0
    A = g["A"]
    xi = np.zeros(g["n"], dtype=int)
    xi[pts] = 1
    assert np.array_equal(A @ xi, k * np.ones(g["nL"], dtype=int)), "not a k-ovoid"
    mu = 3.0 / (q + 1)
    s2 = 3.0 * (q - 2) * (q + 1 - k) / ((q + 1) ** 2 * k)
    s = np.sqrt(s2)
    a = mu + s
    b = mu - k * s / (q + 1 - k)
    x = np.where(y > 0.5, a, b)
    out = {"q": q, "k": k, "size": len(pts), "mu": mu, "s^2": s2, "a": a, "b": b,
           "sum_x": float(x.sum()), "expected_sum_x": float(3 * (q * q + 1))}
    for j in (1, 2, 3):
        resid = A @ (x ** j) - 3.0
        out[f"resid_j{j}_max"] = float(np.abs(resid).max())
        out[f"resid_j{j}_l2"] = float(np.linalg.norm(resid))
    # exact rational version of the same computation (no floating point)
    sq = sp.sqrt(sp.Rational(int(round(s2 * 1000000)), 1000000)) if False else None
    muv = sp.Rational(3, q + 1)
    s2v = sp.Rational(3 * (q - 2) * (q + 1 - k), (q + 1) ** 2 * k)
    sv = sp.sqrt(s2v)
    av = muv + sv
    bv = muv - k * sv / (q + 1 - k)
    for j in (1, 2):
        tot = sp.simplify(sp.expand(k * av ** j + (q + 1 - k) * bv ** j))
        out[f"exact_p{j}"] = str(tot)
        out[f"exact_p{j}_is_3"] = bool(sp.simplify(tot - 3) == 0)
    return out


# ------------------------------------------------------------------ Theorem 3
def theorem3_symbolic(qvals=(3, 5, 7)):
    s1, s2 = sp.symbols("sigma1 sigma2")
    res = {}
    for q in qvals:
        eq1 = sp.Eq(3 * s1 - (q + 1) * s2, 3)
        eq2 = sp.Eq(3 * (s1 ** 2 - s2) - (q + 1) * s1 * s2, 3)
        sol = sp.solve([eq1, eq2], [s1, s2], dict=True)
        res[q] = {"solutions": [{str(k): str(v) for k, v in d.items()} for d in sol],
                  "unique_(1,0)": any(sp.simplify(d[s1] - 1) == 0 and sp.simplify(d[s2]) == 0
                                      for d in sol),
                  "n_solutions": len(sol)}
    # symbolic in q: eliminate sigma2
    qq = sp.Symbol("q")
    solq = sp.solve([sp.Eq(3 * s1 - (qq + 1) * s2, 3),
                     sp.Eq(3 * (s1 ** 2 - s2) - (qq + 1) * s1 * s2, 3)], [s1, s2], dict=True)
    res["generic"] = [{"sigma1": str(sp.factor(d[s1])), "sigma2": str(sp.factor(d[s2]))}
                      for d in solq]
    return res


def theorem3_numeric(q, k, pts):
    g = build(q)
    A = g["A"]
    y = np.zeros(g["n"]); y[pts] = 1.0
    mu = 3.0 / (q + 1)
    s2 = 3.0 * (q - 2) * (q + 1 - k) / ((q + 1) ** 2 * k)
    s = np.sqrt(s2)
    a, b = mu + s, mu - k * s / (q + 1 - k)
    x = np.where(y > 0.5, a, b)
    r3 = A @ (x ** 3) - 3.0
    s1v, s2v = a + b, a * b
    return {"q": q, "k": k, "a": a, "b": b, "sigma1=a+b": s1v, "sigma2=ab": s2v,
            "sigma1-1": s1v - 1.0, "sigma2-0": s2v,
            "p3_per_line = k a^3+(q+1-k)b^3": k * a ** 3 + (q + 1 - k) * b ** 3,
            "resid_j3_max": float(np.abs(r3).max()), "resid_j3_l2": float(np.linalg.norm(r3)),
            "violates_H3": bool(np.abs(r3).max() > 1e-8)}


if __name__ == "__main__":
    out = {}
    print("--- Theorem 1 symbolic ---")
    out["thm1_symbolic"] = {}
    for q in (3, 5, 7):
        r = theorem1_symbolic(q)
        out["thm1_symbolic"][str(q)] = r
        print(f"q={q}: e={r['e_values_with_pj=3']}, f={r['f_claimed']}, "
              f"zero_for_k>=4={r['e_k_zero_for_k>=4']}, prod={r['prod_equals_t^(q-2)(t-1)^3']}, "
              f"newton==elementary={r['newton_equals_elementary_k1..4']}")
    print("--- Theorem 1 numerics: genuine 3-ovoid q=5 ---")
    out["thm1_numeric_q5"] = theorem1_numeric(5, 3)
    print("   ", json.dumps(out["thm1_numeric_q5"], indent=None))
    print("--- Theorem 2 symbolic ---")
    out["thm2_symbolic"] = theorem2_symbolic()
    print("   ", json.dumps(out["thm2_symbolic"], indent=None))
    print("--- Theorem 2/3 ghosts ---")
    out["ghosts"] = {}
    for (q, k) in [(3, 2), (5, 2), (5, 4), (7, 4)]:
        try:
            pts, _ = load_ovoid(q, k)
        except FileNotFoundError:
            print(f"   q={q} k={k}: no ovoid file, skipped")
            continue
        gh = ghost(q, k, pts)
        t3 = theorem3_numeric(q, k, pts)
        out["ghosts"][f"q{q}_k{k}"] = {"ghost": gh, "thm3": t3}
        print(f"   q={q} k={k}: a={gh['a']:.9f} b={gh['b']:.9f} "
              f"|Ax-3|={gh['resid_j1_max']:.2e} |Ax2-3|={gh['resid_j2_max']:.2e} "
              f"|Ax3-3|={gh['resid_j3_max']:.6f}  p1,p2 exact={gh['exact_p1_is_3']},{gh['exact_p2_is_3']}")
    print("--- Theorem 3 symbolic ---")
    out["thm3_symbolic"] = theorem3_symbolic()
    print("   ", json.dumps(out["thm3_symbolic"], indent=None))
    Path(HERE / "thm_audit.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print("wrote thm_audit.json")
