"""Audit 6: classical closures.
(a) Redei: partial parallel classes of W(3,q) relative to a plane H = p^perp
(b) Jamison / Brouwer-Schrijver bound arithmetic
(c) CNS / Chevalley-Warning / Ax-Katz degree count and rank_{F_2} A
"""
import json
import sys
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402


# ------------------------------------------------------------------ GF(p) rank
def rank_mod(A, p):
    M = (A % p).astype(np.int64).copy()
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % p:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), -1, p)
        M[r] = (M[r] * inv) % p
        # eliminate below (and above) with vectorised row ops
        col = M[:, c] % p
        idx = np.flatnonzero(col)
        idx = idx[idx != r]
        if len(idx):
            M[idx] = (M[idx] - np.outer(col[idx], M[r])) % p
        r += 1
        if r == rows:
            break
    return r


def solve_consistent_mod(A, b, p):
    """rank([A|b]) == rank(A) ?  returns (rankA, rankAug, consistent)"""
    ra = rank_mod(A, p)
    aug = np.concatenate([A, np.asarray(b).reshape(-1, 1)], axis=1)
    rb = rank_mod(aug, p)
    return ra, rb, ra == rb


# ------------------------------------------------------------------ (a) Redei
def redei(q, m, pts, pole=0):
    g = build(q)
    A = g["A"]
    G = g["G"]
    n = g["n"]
    H = set(np.flatnonzero(G[pole] == 0).tolist())
    aff = [p for p in range(n) if p not in H]
    S = set(int(p) for p in pts)
    lines = g["lines"]
    lop = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            lop[p].append(li)
    dirs = sorted(H - {pole})
    rows = []
    for d in dirs:
        inside = [li for li in lop[d] if set(lines[li]) <= H]
        outside = [li for li in lop[d] if not set(lines[li]) <= H]
        cov = []
        for li in outside:
            cov.append(set(lines[li]) & set(aff))
        disj = len(set().union(*cov)) == sum(len(c) for c in cov)
        cover = len(set().union(*cov))
        n_i = [len(set(lines[li]) & S & set(aff)) for li in outside]
        sigma = 1 if d in S else 0
        rows.append({"d": d, "n_inside_H": len(inside), "n_outside": len(outside),
                     "sizes": sorted({len(c) for c in cov}), "disjoint": bool(disj),
                     "covered_affine": cover, "n_i": sorted(n_i), "sum_n_i": int(sum(n_i)),
                     "q*(m-sigma_d)": int(q * (m - sigma)), "sigma_d": sigma})
    out = {"q": q, "m": m, "pole": pole, "H_size": len(H), "affine_points": len(aff),
           "n_directions": len(dirs), "q^2+q": q * q + q,
           "all_disjoint": all(r["disjoint"] for r in rows),
           "all_cover_q2": all(r["covered_affine"] == q * q for r in rows),
           "all_outside_q": all(r["n_outside"] == q for r in rows),
           "all_one_line_inside_H": all(r["n_inside_H"] == 1 for r in rows),
           "sum_n_i_law_ok": all(r["sum_n_i"] == r["q*(m-sigma_d)"] for r in rows),
           "distinct_profiles": len({tuple(r["n_i"]) for r in rows}),
           "sample": rows[:3],
           "total_affine_incidences_check": (len(dirs) * q * q, len(aff) * (q + 1))}
    return out


# ------------------------------------------------------------------ (c) counting
def counting(q):
    g = build(q)
    A = g["A"]
    n, nL = g["n"], g["nL"]
    out = {"q": q, "n_vars": n, "n_equations": nL,
           "degrees": {"quadratic x^2=x": 2 * n, "linear Ax=3*1": nL},
           "sum_degrees": 2 * n + nL, "n": n,
           "chevalley_warning_requires": "sum deg < n",
           "cw_applies": (2 * n + nL) < n,
           "ax_katz_exponent": int(np.ceil((n - (2 * n + nL)) / 2))}
    ranks = {}
    for p in (2, 3, 5, 7, 11, 13):
        ranks[str(p)] = rank_mod(A, p)
    out["rank_mod_p"] = ranks
    out["rank_Q_numpy"] = int(np.linalg.matrix_rank(A.astype(float)))
    # F_2: consistency of A x = 1 and solution count
    ra, rb, cons = solve_consistent_mod(A, np.ones(nL), 2)
    out["F2"] = {"rank_A": ra, "rank_augmented": rb, "system_Ax=1_consistent": bool(cons),
                 "n_solutions_if_consistent": (2 ** (n - ra)) if cons else 0,
                 "2^175": 2 ** 175, "matches_2^175": bool(cons and 2 ** (n - ra) == 2 ** 175)}
    return out


if __name__ == "__main__":
    out = {}
    print("=== (a) Redei partial parallel classes ===")
    out["redei"] = {}
    for (q, m) in [(5, 3), (7, 4)]:
        pts = json.loads((HERE / f"ovoid_q{q}_m{m}.json").read_text(encoding="utf-8"))["points"]
        r = redei(q, m, pts)
        out["redei"][f"q{q}_m{m}"] = r
        print(f"  q={q} m-ovoid m={m}: |H|={r['H_size']} affine={r['affine_points']} "
              f"directions={r['n_directions']} (q^2+q={r['q^2+q']}) "
              f"outside_per_dir={r['all_outside_q']} disjoint={r['all_disjoint']} "
              f"cover=q^2:{r['all_cover_q2']} sum_n_i law:{r['sum_n_i_law_ok']} "
              f"distinct profiles={r['distinct_profiles']}")
    print("=== (b) Jamison / Brouwer-Schrijver ===")
    q = 7
    jbs = q + np.sqrt(q) + 1
    out["jbs"] = {"q": q, "bound": float(jbs), "affine_pts_126": 126, "set_150": 150,
                  "bound_below_126": bool(jbs < 126),
                  "note": "lower bound: cannot exclude any set larger than it; "
                          "JBS is a theorem about AG(2,q) while the relevant point set "
                          "lives in AG(3,q)"}
    print(f"  q+sqrt(q)+1 = {jbs:.4f} < 126 (cannot exclude); bound is a LOWER bound")
    print("=== (c) CNS / Chevalley-Warning / Ax-Katz, rank ===")
    out["counting"] = {}
    for q in (3, 5, 7):
        c = counting(q)
        out["counting"][str(q)] = c
        print(f"  q={q}: n={c['n_vars']} eqs={c['n_equations']} sum deg={c['sum_degrees']} "
              f"CW applies={c['cw_applies']} AxKatz exponent={c['ax_katz_exponent']} "
              f"rank_F2={c['F2']['rank_A']} consistent={c['F2']['system_Ax=1_consistent']} "
              f"#sol={c['F2']['n_solutions_if_consistent']} "
              f"ranks={c['rank_mod_p']} rank_Q~{c['rank_Q_numpy']}")
    Path(HERE / "classical_audit.json").write_text(json.dumps(out, indent=1, default=str),
                                                   encoding="utf-8")
    print("wrote classical_audit.json")
