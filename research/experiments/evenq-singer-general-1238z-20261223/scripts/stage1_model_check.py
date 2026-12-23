"""Stage 1: verify the norm-model identities for q = 2,4,8,16,32,64,128,256.

Checks (all must hold for every q):
  (a) n_direct == n_formula  (element-level label census vs kappa formula)
  (b) n[0][j] == 1 for all lines j (P_0 meets every line once = ovoid)
  (c) n[i][0] == 1 for all i (L_inf = spread line, all labels once)
  (d) n[i][j] in {0,2} for i != 0, j != 0
  (e) n[i][j] + n[-i][j] == 2 for all i != 0, j != 0 (pair sums)
  (f) kappa(c,b) + kappa(c^{-1},b) == Tr_{K/GF(q)}(b)  [key identity]
  (g) Tr_2(Tr_{K/GF(q)}(beta_zeta)) == 1 for all zeta
  (h) beta_zeta not in GF(q) for all zeta
  (i) F-coset action: involution, no fixed coset, n[i][F(j)] == n[-i][j]
  (j) alpha-independence: a second/third alpha gives the same multiset of
      rows of n up to line relabeling (checked: sorted row multisets equal)
"""
import json
import sys

from normmodel import NormModel

QS = [2, 4, 8, 16, 32, 64, 128, 256]


def check_q(m):
    F = None
    res = {"m": m, "q": 1 << m, "checks": {}}
    M = NormModel(m)
    F = M.F
    q, qp1 = M.q, M.qp1
    nd = M.n_direct()
    nf = M.n_formula()
    ok = {}

    ok["n_direct==n_formula"] = nd == nf
    ok["n[0][j]==1 (ovoid)"] = all(nd[0][j] == 1 for j in range(qp1))
    ok["n[i][0]==1 (spread)"] = all(nd[i][0] == 1 for i in range(qp1))
    ok["n in {0,2} off-diagonal"] = all(
        nd[i][j] in (0, 2) for i in range(1, qp1) for j in range(1, qp1)
    )
    ok["pair sums == 2"] = all(
        nd[i][j] + nd[qp1 - i][j] == 2 for i in range(1, qp1) for j in range(1, qp1)
    )
    # (f) key kappa identity, for all norm-coset reps and all beta_zeta
    ident_ok = True
    for i in range(1, qp1):
        c = M.c(i)
        ci = F.inv(c)
        for j in range(1, qp1):
            b = M.beta(M.reps[j - 1])
            if M.kappa(c, b) ^ M.kappa(ci, b) != M.trq(b):
                ident_ok = False
    ok["kappa identity"] = ident_ok
    ok["Tr2(Tr beta)==1"] = all(
        M.trq2(M.trq(M.beta(z))) == 1 for z in M.reps
    )
    ok["beta not in GF(q)"] = all(not M.in_sub[M.beta(z)] for z in M.reps)
    # (i) F-coset action
    fc = [None] + [M.f_coset(j) for j in range(1, qp1)]
    ok["F involution on cosets"] = all(fc[fc[j]] == j for j in range(1, qp1))
    ok["F no fixed coset"] = all(fc[j] != j for j in range(1, qp1))
    ok["F incidence symmetry"] = all(
        nd[i][fc[j]] == nd[qp1 - i][j]
        for i in range(1, qp1)
        for j in range(1, qp1)
    )
    # (j) alpha independence: compare with other alphas (as many as exist)
    alts = []
    x = M.alpha
    while len(alts) < 2:
        try:
            x = next(y for y in range(x + 1, F.size) if F.tr2[y] == 1)
        except StopIteration:
            break
        alts.append(x)
    rows_nd = sorted(tuple(nd[i][j] for j in range(qp1)) for i in range(qp1))
    alpha_ok = len(alts) >= 1
    for a2 in alts:
        M2 = NormModel(m, alpha=a2)
        nd2 = M2.n_direct()
        if sorted(tuple(nd2[i][j] for j in range(qp1)) for i in range(qp1)) != rows_nd:
            alpha_ok = False
    ok["alpha-independence (%d alphas)" % len(alts)] = alpha_ok
    # record a compact fingerprint: the multiset of rows of n
    res["checks"] = ok
    res["alpha"] = M.alpha
    res["A"] = M.A
    res["poly"] = hex(F.poly)
    res["n_first_rows"] = [nd[i][: min(qp1, 8)] for i in range(min(qp1, 6))]
    res["all_pass"] = all(ok.values())
    return res


def main():
    out = []
    for q_ in QS:
        m = q_.bit_length() - 1
        r = check_q(m)
        out.append(r)
        status = "PASS" if r["all_pass"] else "FAIL"
        print("q=%4d  %s  %s" % (r["q"], status,
                                "" if r["all_pass"] else
                                str([k for k, v in r["checks"].items() if not v])))
        for k, v in r["checks"].items():
            if not v:
                print("   FAILED:", k)
    with open("outputs/stage1-model-check.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote outputs/stage1-model-check.json")
    if not all(r["all_pass"] for r in out):
        sys.exit(1)


if __name__ == "__main__":
    main()
