"""Independent audit (fresh code) of K1524 (Thm O,Q,R,S) and the K1518 4-ovoid orbit section.

Inputs (read-only):
  research/experiments/w37-k53-20261202/independent_ladder37/w37_board.txt   (400 lines x 8 points)
  research/experiments/w37-k53-20261202/independent_ladder37/witnesses.json  (m2_run_csp = 2-ovoid)
  research/experiments/w37-k53-20261202/independent_m4_construct/four_ovoids.json (6 4-ovoids)

Everything below is recomputed from the raw line system; nothing is imported from the
audited code. Run:  python audit107.py
"""
import json, itertools, sys
from fractions import Fraction
from math import comb

OUT = {}


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- board / geometry
def load_board(path):
    with open(path) as f:
        first = f.readline().split()
        n, m = int(first[0]), int(first[1])
        lines = [tuple(sorted(int(x) for x in f.readline().split())) for _ in range(m)]
    return n, lines


def axioms(n, lines):
    res = {}
    res["npoints"] = n
    res["nlines"] = len(lines)
    res["line_widths"] = sorted({len(L) for L in lines})
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    res["point_degrees"] = sorted(set(deg))
    res["distinct_lines"] = len(set(lines))
    pair_on = {}
    bad_pair = 0
    for L in lines:
        for a, b in itertools.combinations(L, 2):
            pair_on[(a, b)] = pair_on.get((a, b), 0) + 1
    res["pairs_on_more_than_one_line"] = sum(1 for v in pair_on.values() if v > 1)
    meet = 0
    for A, B in itertools.combinations(lines, 2):
        if len(set(A) & set(B)) > 1:
            meet += 1
    res["line_pairs_meeting_in_2plus"] = meet
    return res


def build_adj(n, lines):
    adj = [set() for _ in range(n)]
    for L in lines:
        for a, b in itertools.combinations(L, 2):
            adj[a].add(b)
            adj[b].add(a)
    return [sorted(s) for s in adj]


def anisotropic_lines(n, adj):
    """non-isotropic lines of W(3,q) = common-neighbour set of a non-adjacent pair."""
    out = set()
    for x in range(n):
        nx = set(adj[x])
        for y in range(x + 1, n):
            if y in nx:
                continue
            M = nx & set(adj[y])
            out.add(tuple(sorted(M)))
    return sorted(out)


def spectrum_ok(n, adj, q):
    import numpy as np
    A = np.zeros((n, n))
    for x in range(n):
        for y in adj[x]:
            A[x, y] = 1
    ev = np.linalg.eigvalsh(A)
    ev = [round(float(v), 6) for v in ev]
    from collections import Counter
    c = Counter(ev)
    return dict(c), dict(deg=len(adj[0]), q=q)


# ---------------------------------------------------------------- helpers
def nj_of(S, aniso):
    Sset = set(S)
    nj = [0] * 64
    for M in aniso:
        j = len(Sset & set(M))
        nj[j] += 1
    while nj and nj[-1] == 0:
        nj.pop()
    return nj


def Kt(nj, t):
    return sum(comb(j, t) * nj[j] for j in range(len(nj)) if j >= t)


def wcounts(S, adj, kmax=5):
    n = len(adj)
    v = [1 if i in set(S) else 0 for i in range(n)]
    ws = []
    cur = v[:]
    for k in range(1, kmax + 1):
        cur = [sum(cur[y] for y in adj[x]) for x in range(n)]
        ws.append(sum(cur[x] for x in range(n) if v[x]))
    return ws


def fourcycle_data(S, adj):
    """direct: c_xy = |N_S(x) cap N_S(y)| over pairs of S."""
    Ss = sorted(S)
    Sset = set(Ss)
    nb = {x: [y for y in adj[x] if y in Sset] for x in Ss}
    pairs = 0
    c4nonadj = 0          # sum over NON-adjacent pairs of C(c,2)  (= audited "c4")
    c4all = 0
    chord_violation = 0   # non-adj pair x,y and z~z' both common neighbours (= K4-e)
    for a, b in itertools.combinations(Ss, 2):
        common = sorted(set(nb[a]) & set(nb[b]))
        c = len(common)
        pairs += 1
        if c >= 2:
            c4all += comb(c, 2)
            if b not in set(nb[a]):
                c4nonadj += comb(c, 2)
                for z, z2 in itertools.combinations(common, 2):
                    if z2 in set(nb[z]):
                        chord_violation += 1
    return c4nonadj, c4all, pairs, chord_violation


def trA4_subgraph(S, adj):
    """tr(A_S^4) = sum c_ij^2 over the induced subgraph, exact integer."""
    Ss = sorted(S)
    nb = {x: sorted(set(adj[x]) & set(Ss)) for x in Ss}
    tot = 0
    for a in Ss:
        tot += len(nb[a]) ** 2
        for b in Ss:
            if a < b:
                tot += 2 * len(set(nb[a]) & set(nb[b])) ** 2
    return tot


# ---------------------------------------------------------------- main
def main():
    base = "../../.."
    bpath = "../independent_ladder37/w37_board.txt"
    n, lines = load_board(bpath)
    log("board:", n, "points,", len(lines), "lines")
    ax = axioms(n, lines)
    log("axioms:", ax)
    OUT["axioms"] = ax
    adj = build_adj(n, lines)
    sp, info = spectrum_ok(n, adj, 7)
    log("spectrum:", sp, info)
    OUT["spectrum"] = {str(k): v for k, v in sp.items()}

    aniso = anisotropic_lines(n, adj)
    log("non-isotropic lines found:", len(aniso), "sizes:", sorted({len(M) for M in aniso}))
    OUT["n_aniso"] = len(aniso)

    wit = json.load(open("../independent_ladder37/witnesses.json"))["witnesses"]
    m2 = wit["m2_run_csp"]["points"]
    four = json.load(open("../independent_m4_construct/four_ovoids.json"))["ovoids"]

    sets = [("m2_run_csp", 7, 2, m2)]
    for name, rec in four.items():
        sets.append((name, 7, 4, rec["points"]))

    table = []
    for name, q, m, S in sets:
        S = list(S)
        N = len(S)
        Sset = set(S)
        hist = {}
        for L in lines:
            j = len(Sset & set(L))
            hist[j] = hist.get(j, 0) + 1
        # --- Thm O: A 1_S and (A+8I) 1_S
        f = [0] * n
        for x in range(n):
            f[x] = len(set(adj[x]) & Sset)
        inS = set(f[x] for x in Sset)
        outS = set(f[x] for x in range(n) if x not in Sset)
        g = [f[x] + (q + 1) * (1 if x in Sset else 0) for x in range(n)]
        const = len(set(g)) == 1
        # (A-56I)(A+8I) 1_S = A^2 1 - 48 A 1 - 448 1
        f2 = [0] * n
        for x in range(n):
            f2[x] = sum(f[y] for y in adj[x])
        proj = [f2[x] - 48 * f[x] - 448 * (1 if x in Sset else 0) for x in range(n)]
        proj_zero = all(t == 0 for t in proj)
        # --- walk counts
        ws = wcounts(S, adj, 5)
        Nf, v = N, n
        a = Fraction(N * N, v)
        c = Fraction(N * (v - N), v)
        th1, th3 = q * (q + 1), -(q + 1)
        forms = [a * th1 ** k + c * th3 ** k for k in range(1, 6)]
        wk_ok = all(Fraction(w) == fm for w, fm in zip(ws, forms))
        # --- Thm Q: c4
        c4na, c4all, pairs, chordbad = fourcycle_data(S, adj)
        nj = nj_of(S, aniso)
        c4form = sum(nj[j] * comb(j, 2) * comb(2 * m - j, 2) if j <= 2 * m else 0
                     for j in range(len(nj)))
        tr4 = trA4_subgraph(S, adj)
        d = (q + 1) * (m - 1)
        e = N * d // 2
        # tr A^4 = sum d^2 + 2 sum c + 4 sum C(c,2)   (all pairs)
        tr4_formula = N * d * d + 2 * (N * comb(d, 2)) + 4 * c4all
        rec = dict(name=name, q=q, m=m, N=N, hist={str(k): v2 for k, v2 in sorted(hist.items())},
                   f_in_S=sorted(inS), f_out_S=sorted(outS),
                   A1S_plus_const_constant=const, const_value=(g[0] if const else None),
                   const_expected=64 * N // 1 if (64 * N) % 1 == 0 else str(Fraction(64 * N, n)),
                   proj_ANNIHILATED=proj_zero,
                   w_k_1_5=ws, w_formula=[str(x) for x in forms], w_match=wk_ok,
                   n_j=nj, sum_nj=sum(nj), c4_nonadj=c4na, c4_allpairs=c4all,
                   c4_formula=c4form, c4_formula_matches=c4form == c4na,
                   four_cycles=c4na // 2, four_cycles_half=c4na % 2 == 0, chord_violations=chordbad,
                   trA4_direct=tr4, trA4_formula=tr4_formula, trA4_match=tr4 == tr4_formula,
                   K4=Kt(nj, 4), palindromic=all(nj[j] == nj[2 * m - j] for j in range(2 * m + 1)),
                   nj_sum_C2=sum(comb(j, 2) * nj[j] for j in range(len(nj))))
        table.append(rec)
        log(name, "N=%d" % N, "hist", rec["hist"], "f_in", rec["f_in_S"], "f_out", rec["f_out_S"],
            "const", rec["const_value"], "proj0", proj_zero, "w_ok", wk_ok, "c4", c4na,
            "formula", c4form, "N4", c4na // 2, "tr4", tr4, "K4", rec["K4"])
    OUT["witnesses"] = table

    # --- complement blindness (claim 6) on the 4-ovoids
    comp = []
    for name, rec in four.items():
        S = set(rec["points"])
        Sc = set(range(n)) - S
        njS, njSc = nj_of(S, aniso), nj_of(Sc, aniso)
        prof = {}
        for x in range(n):
            k = len(set(adj[x]) & S)
            prof[k] = prof.get(k, 0) + 1
        profc = {}
        for x in range(n):
            k = len(set(adj[x]) & Sc)
            profc[k] = profc.get(k, 0) + 1
        comp.append(dict(name=name, nj_eq=njS == njSc, nj=njS,
                         prof_S={str(k): v for k, v in sorted(prof.items())},
                         prof_Sc={str(k): v for k, v in sorted(profc.items())},
                         Kt3=(Kt(njS, 3), Kt(njSc, 3)), Kt4=(Kt(njS, 4), Kt(njSc, 4)),
                         Kt5=(Kt(njS, 5), Kt(njSc, 5))))
        log("complement", name, "nj_eq", njS == njSc, "prof", comp[-1]["prof_S"], comp[-1]["prof_Sc"])
    OUT["complement"] = comp

    json.dump(OUT, open("audit107_geometry.json", "w"), indent=1)
    log("written audit107_geometry.json")


if __name__ == "__main__":
    main()

