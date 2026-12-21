"""Exact (sympy) derivation of every four-point identity for a hypothetical
3-ovoid of W(3,7), with the general-q form kept so that the (q,m) = (5,3)
computation can be checked against the real 3-ovoid witness.

Notation (all lines below are NON-isotropic; there are L = q^2(q^2+1) of them,
each point lies on q^2 of them, and  n_M + n_{M^perp} = 2m  by the polar-pair
identity):

    n_M  = |S cap M| in {0,...,2m}
    a = #{M : n_M = 0} = #{M : n_M = 6}
    b = #{M : n_M = 1} = #{M : n_M = 5}
    c = #{M : n_M = 2} = #{M : n_M = 4}
    d = #{M : n_M = 3}

Counting equations (m = 3):
  (E0)  sum_M 1                = L
  (E1)  sum_M n                = N q^2                      (automatic)
  (E2)  sum_M C(n,2)           = #non-edges = N(N-1-r)/2
  (E3)  sum_M C(n,2)(6-n)      = sum over non-edges of mu = N*(C(r,2) - (q+1)) 
        because the neighbourhood of a point is (q+1)K_2 and mu(p,q)=|S cap <p,q>^perp|.
"""

import json
import os

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

q = sp.Symbol("q")
a, b, c, d = sp.symbols("a b c d")


def C2(x):
    return sp.expand(sp.Rational(1, 2) * x * (x - 1))


def C3(x):
    return sp.expand(sp.Rational(1, 6) * x * (x - 1) * (x - 2))


def C4f(x):
    return sp.expand(sp.Rational(1, 24) * x * (x - 1) * (x - 2) * (x - 3))


def C5(x):
    return sp.expand(sp.Rational(1, 120) * x * (x - 1) * (x - 2) * (x - 3) * (x - 4))


def data(qv=None):
    Q = q if qv is None else sp.Integer(qv)
    m = 3
    N = sp.expand(m * (Q ** 2 + 1))
    r = sp.expand((Q + 1) * (m - 1))
    L = sp.expand(Q ** 2 * (Q ** 2 + 1))
    E = sp.expand(sp.Rational(1, 2) * N * r)
    NE = sp.expand(sp.Rational(1, 2) * N * (N - 1 - r))
    mu_sum = sp.expand(N * (C2(r) - (Q + 1) * C2(m - 1)))
    return dict(Q=Q, m=m, N=N, r=r, L=L, E=E, NE=NE, mu_sum=mu_sum)


def derive(qv=None):
    D = data(qv)
    Q, N, r, L, NE, mu_sum = D["Q"], D["N"], D["r"], D["L"], D["NE"], D["mu_sum"]
    res = {k: str(v) for k, v in D.items() if k != "Q"}

    eq0 = 2 * a + 2 * b + 2 * c + d - L
    eq2 = 15 * a + 10 * b + 7 * c + 3 * d - NE
    eq3 = 10 * b + 16 * c + 9 * d - mu_sum

    # solve eq0, eq2 for c,d
    sol = sp.solve([eq0, eq2], [c, d], dict=True)
    assert len(sol) == 1
    cexpr = sp.expand(sol[0][c])
    dexpr = sp.expand(sol[0][d])
    res["c(a,b)"] = str(cexpr)
    res["d(a,b)"] = str(dexpr)
    # eq3 must then be automatically satisfied (rank 2)
    res["eq3_auto"] = str(sp.simplify(eq3.subs({c: cexpr, d: dexpr}))) == "0"

    def fam(expr):
        return sp.expand(expr.subs({c: cexpr, d: dexpr}))

    res["Q_diag_double(a,b)"] = str(fam(12 * c + 9 * d))
    res["quadrangles(a,b)"] = str(fam(6 * c + sp.Rational(9, 2) * d))
    res["K4(a,b)"] = str(fam(15 * a + 5 * b + c))
    res["N5(a,b)"] = str(sp.expand(6 * a + b))
    res["T3_noniso(a,b)"] = str(fam(20 * a + 10 * b + 4 * c + d))
    res["K4_minus_N5"] = str(sp.expand(fam(15 * a + 5 * b + c) - (6 * a + b)))

    # --- independent checks via the plane decomposition ---
    t_in = sp.expand(1 + (Q + 1) * (3 - 1))
    t_out = sp.expand((Q + 1) * 3)
    nplanes = sp.expand(Q ** 3 + Q ** 2 + Q + 1)
    assert sp.simplify(N * t_in + (nplanes - N) * t_out - N * (Q ** 2 + Q + 1)) == 0
    plane3 = sp.expand(N * C3(t_in) + (nplanes - N) * C3(t_out))
    # sum_pi C(t_pi,3) = C(N,3) + (q+1-1)*(#collinear triples)
    coll3_total = sp.simplify((plane3 - sp.expand(sp.Rational(1, 6) * N * (N - 1) * (N - 2))) / Q)
    iso_lines = sp.expand((Q + 1) * (Q ** 2 + 1))
    T3_planes = sp.expand(coll3_total - iso_lines)
    res["T3_from_planes"] = str(sp.expand(T3_planes))
    res["T3_matches"] = str(sp.simplify(T3_planes - fam(20 * a + 10 * b + 4 * c + d))) == "0"

    plane4 = sp.expand(N * C4f(t_in) + (nplanes - N) * C4f(t_out))
    # sum_pi C(t_pi,4) = #coplanar4 + 7*K4 = [C(N,4) - D] + 7 K4 ; check consistency
    res["plane4_minus_(C(N,4)+7K4)"] = str(sp.simplify(
        plane4 - sp.expand(sp.Rational(1, 24) * N * (N - 1) * (N - 2) * (N - 3))
        - 7 * fam(15 * a + 5 * b + c)))
    res["plane4"] = str(plane4)

    # --- 4-subset induced types: local-geometry constants ---
    paw = sp.expand(3 * (1 + (Q + 1) * 2 - 3) * iso_lines)          # per point of a triangle: 2q
    K3K1 = sp.expand((Q + 1 - 3) * 3 * Q * iso_lines)
    K13 = sp.expand(N * C3(Q + 1) * 2 ** 3)
    res["paw"] = str(paw)
    res["K3K1"] = str(K3K1)
    res["K13"] = str(K13)
    res["paw_plus_K3K1"] = str(sp.expand(paw + K3K1))
    res["tri_times_Nminus3"] = str(sp.expand(iso_lines * (N - 3)))

    # --- determined 4-subset statistics ---
    stats = {}
    stats["s0_total"] = sp.expand(sp.Rational(1, 24) * N * (N - 1) * (N - 2) * (N - 3))
    stats["s1_e"] = sp.expand(sp.Rational(1, 2) * D["E"] * (N - 2) * (N - 3))
    adj_pairs = sp.expand(N * C2(r))
    disj_pairs = sp.expand(C2(D["E"]) - adj_pairs)
    stats["s2_Ce2"] = sp.expand(adj_pairs * (N - 3) + disj_pairs)
    # independent triples: (1/3) sum over non-edges of (N-2-2r+mu)
    ind3 = sp.expand(sp.Rational(1, 3) * (D["NE"] * (N - 2 - 2 * r) + D["mu_sum"]))
    stats["s4_ind3"] = sp.expand(ind3 * (N - 3))
    stats["s5_den"] = sp.expand(D["E"] * (D["NE"] - 2 * (N - 1 - r)))
    stats["s6_dnp"] = sp.expand(C2(D["NE"]) - N * C2(N - 1 - r))
    stats["s8_disedge"] = sp.expand(disj_pairs)
    res["determined_stats"] = {k: str(sp.expand(v)) for k, v in stats.items()}

    # consistency check of ind3 with the type decomposition (uses the witness later)
    res["ind3"] = str(ind3)

    # --- type matrix ---
    types = ["E0", "E1", "2K2", "P3", "K13", "P4", "K3K1", "C4", "paw"]
    rows = {
        "s0_total":   [1, 1, 1, 1, 1, 1, 1, 1, 1],
        "s1_e":       [0, 1, 2, 2, 3, 3, 3, 4, 4],
        "s2_Ce2":     [0, 0, 1, 1, 3, 3, 3, 6, 6],
        "s3_tri":     [0, 0, 0, 0, 0, 0, 1, 0, 1],
        "s4_ind3":    [4, 2, 0, 1, 1, 0, 0, 0, 0],
        "s5_den":     [0, 1, 0, 2, 3, 1, 3, 0, 2],
        "s6_dnp":     [3, 2, 2, 1, 0, 1, 0, 1, 0],
        "s8_disedge": [0, 0, 1, 0, 0, 1, 0, 2, 1],
    }
    Mfull = sp.Matrix([[sp.Integer(x) for x in rows[k]] for k in rows])
    res["type_matrix_rank"] = int(Mfull.rank())
    res["type_nullspace"] = [[str(sp.nsimplify(x)) for x in v] for v in Mfull.nullspace()]

    # --- subsystem with K3K1, paw known ---
    U = ["E0", "E1", "2K2", "P3", "K13", "P4", "C4"]
    idx = {k: i for i, k in enumerate(types)}
    keep = [idx[k] for k in U]
    keylist = ["s0_total", "s1_e", "s2_Ce2", "s4_ind3", "s5_den", "s6_dnp", "s8_disedge"]
    Msub = sp.Matrix([[sp.Integer(rows[k][j]) for j in keep] for k in keylist])
    rhs = []
    for k in keylist:
        rhs.append(sp.expand(stats[k] - rows[k][idx["K3K1"]] * K3K1 - rows[k][idx["paw"]] * paw))
    res["subsystem_rank"] = int(Msub.rank())
    res["subsystem_nullspace"] = [[str(sp.nsimplify(x)) for x in v] for v in Msub.nullspace()]
    res["subsystem_rhs"] = [str(sp.expand(x)) for x in rhs]
    # parametric solution
    syms = sp.symbols("x0:7")
    sols = sp.linsolve((Msub, sp.Matrix(rhs)), syms)
    res["subsystem_solution"] = [str(x) for x in list(sols)[0]]
    return res


def main():
    out = {}
    for label, qv in [("q7", 7), ("q5", 5)]:
        r = derive(qv)
        out[label] = r
        print("=====", label)
        for k in ("N", "r", "L", "E", "NE", "mu_sum", "c(a,b)", "d(a,b)", "eq3_auto",
                  "Q_diag_double(a,b)", "quadrangles(a,b)", "K4(a,b)", "N5(a,b)",
                  "T3_noniso(a,b)", "K4_minus_N5", "T3_from_planes", "T3_matches",
                  "plane4", "plane4_minus_(C(N,4)+7K4)", "paw", "K3K1", "K13",
                  "paw_plus_K3K1", "tri_times_Nminus3", "type_matrix_rank",
                  "subsystem_rank", "subsystem_rhs", "subsystem_solution",
                  "subsystem_nullspace", "determined_stats"):
            print(f"  {k}: {r[k]}")

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "derive.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("written")


if __name__ == "__main__":
    main()
