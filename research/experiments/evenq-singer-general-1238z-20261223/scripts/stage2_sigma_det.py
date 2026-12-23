"""Stage 2: the epsilon matrix Sigma_q, Gram structure, determinant, and
the w/z collision lemmas that power the general proof.

For q = 2^m, rows = the q/2 point pairs {i,-i} (rep i = 1..q/2), columns =
the q/2 line F-pairs {zeta, F(zeta)} of zeta-cosets.  Entry:

    Sigma[p][lam] = eps_{i_p}(zeta_lam) = (-1)^{t_{i_p}(zeta_lam)},
    t_i(zeta) = Tr_{GF(q)/GF(2)}(kappa(c_i, beta_zeta)).

Theory (proved in notes.md, verified here):
  (T1) t_i(zeta) = Tr_{K/GF(2)}(w_i zeta) + tau_i with
       w_i = z_i^{1/2} + z_i,  z_i = c_i^{-1} / Tr_{K/GF(q)}(c_i^{-1}),
       tau_i = Tr_{K/GF(2)}(z_i alpha);  in particular t_i is affine on
       the GF(2)^m of zeta-cosets (character factorisation).
  (T2) w_i = w_j  iff  i = +-j (mod q+1).  Crux:
       z_c = z_d  iff  d/c in GF(q)*;
       z_c + z_d = 1  iff  cd in GF(q)*.
  (T3) Gram: Sigma Sigma^T = (q/2) I, hence |det Sigma| = (q/2)^(q/4)
       = 2^((m-1)2^(m-2)).

Checks per q in {2,...,256}:
  - sign well-definedness (row rep flip / column rep flip)
  - Gram == (q/2) I (exact integers)
  - det by Bareiss (exact), cross-checked mod 3 primes, and
    |det| == (q/2)^(q/4)
  - character factorisation reproduces Sigma
  - w_i == w_{-i} for all i, w pairwise distinct over pairs
  - z-collision lemmas: exhaustive for q <= 32, 2000 random pairs for
    larger q.
"""
import json
import random

from normmodel import NormModel

QS = [2, 4, 8, 16, 32, 64, 128, 256]


def bareiss_det(mat):
    n = len(mat)
    M = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def det_modp(mat, p):
    n = len(mat)
    M = [[x % p for x in row] for row in mat]
    det = 1
    for k in range(n):
        piv = None
        for r in range(k, n):
            if M[r][k] % p:
                piv = r
                break
        if piv is None:
            return 0
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            det = -det
        det = det * M[k][k] % p
        inv = pow(M[k][k], p - 2, p)
        for r in range(k + 1, n):
            f = M[r][k] * inv % p
            if f:
                for c in range(k, n):
                    M[r][c] = (M[r][c] - f * M[k][c]) % p
    return det % p


def zval(M, c):
    """z_c = c^{-1} / Tr_{K/GF(q)}(c^{-1})."""
    F = M.F
    ci = F.inv(c)
    return F.div(ci, ci ^ M.frob[ci])


def wval(M, c):
    F = M.F
    z = zval(M, c)
    n2 = 2 * M.m
    return F.pow2[n2 - 1][z] ^ z  # z^{1/2} + z


def build_sigma(M):
    q, qp1 = M.q, M.qp1
    fc = [None] + [M.f_coset(j) for j in range(1, qp1)]
    cols = []
    seen = set()
    for j in range(1, qp1):
        if j not in seen:
            cols.append(j)
            seen.add(j)
            seen.add(fc[j])
    assert len(cols) == q // 2
    rows = list(range(1, q // 2 + 1))
    S = []
    for i in rows:
        c = M.c(i)
        row = []
        for j in cols:
            k = M.kappa(c, M.beta(M.reps[j - 1]))
            row.append(1 - 2 * M.trq2(k))
        S.append(row)
    return S, rows, cols, fc


def check_q(m):
    M = NormModel(m)
    F = M.F
    q, qp1 = M.q, M.qp1
    S, rows, cols, fc = build_sigma(M)
    res = {"m": m, "q": q, "n": q // 2}

    # sign well-definedness
    ok_sign = True
    for i in rows:
        for j in cols:
            k1 = M.kappa(M.c(i), M.beta(M.reps[j - 1]))
            k2 = M.kappa(M.c(qp1 - i), M.beta(M.reps[j - 1]))
            if (1 - 2 * M.trq2(k1)) != -(1 - 2 * M.trq2(k2)):
                ok_sign = False
            kf = M.kappa(M.c(i), M.beta(M.reps[fc[j] - 1]))
            if (1 - 2 * M.trq2(kf)) != -(1 - 2 * M.trq2(k1)):
                ok_sign = False
    res["sign_well_defined"] = ok_sign

    # Gram
    n = q // 2
    gram = [[sum(S[a][l] * S[b][l] for l in range(n)) for b in range(n)]
            for a in range(n)]
    res["gram_is_halfq_I"] = all(
        gram[a][b] == (n if a == b else 0) for a in range(n) for b in range(n)
    )

    # determinant
    d = bareiss_det(S)
    res["det_exact"] = str(d)
    res["det_nonzero"] = d != 0
    primes = [65537, 1000003, 1000033]
    mods = [det_modp(S, p) for p in primes]
    res["det_mod"] = {str(p): mods[i] for i, p in enumerate(primes)}
    res["det_mod_congruent"] = all(d % p == mods[i] for i, p in enumerate(primes))
    pred = (q // 2) ** (q // 4) if q % 4 == 0 else None
    # q = 2^m: q/4 = 2^(m-2); for m = 1, (q/2)^(q/4) = 1^(1/2) -> interpret 1
    if m == 1:
        pred = 1
    res["absdet_predicted"] = str(pred)
    res["absdet_matches_prediction"] = (pred is not None and abs(d) == pred)

    # character factorisation: t_i affine on the quotient, linear parts
    # from w_i, constant from tau_i
    basis = []
    span = {0}
    for x in M.sub:
        if x not in span:
            basis.append(x)
            span |= {s ^ x for s in span}
    assert len(basis) == m
    coordmask = {}
    for mask in range(1 << m):
        v = 0
        mm, bi = mask, 0
        while mm:
            if mm & 1:
                v ^= basis[bi]
            mm >>= 1
            bi += 1
        coordmask[v] = mask
    j0 = 1 + M.subpos[0]

    def tval(i, j):
        return M.trq2(M.kappa(M.c(i), M.beta(M.reps[j - 1])))

    ok_fac = True
    lin = []
    cst = []
    for i in rows:
        w = wval(M, M.c(i))
        tau = F.tr2[F.mul(zval(M, M.c(i)), M.alpha)]
        t0 = tval(i, j0)
        if t0 != tau + F.tr2[0]:  # Tr(w*0)=0
            pass
        # linear part from w on basis cosets; compare with t
        a = []
        for bit in range(m):
            jb = 1 + M.subpos[basis[bit]]
            a.append(tval(i, jb) ^ t0)
        lin.append(a)
        cst.append(t0)
        # verify t_i(zeta) == Tr(w zeta) + tau on ALL cosets
        for jx in range(q):
            zeta = M.reps[jx]
            if tval(i, 1 + jx) != (F.tr2[F.mul(w, zeta)] ^ tau):
                ok_fac = False
    res["character_factorisation"] = ok_fac

    # w-structure: w_i == w_{-i}; pairwise distinct over pairs
    ok_wpair = True
    wlist = []
    for i in range(1, qp1):
        w = wval(M, M.c(i))
        wlist.append(w)
        if w != wval(M, M.c(qp1 - i)):
            ok_wpair = False
    res["w_pair_invariant"] = ok_wpair
    res["w_distinct_over_pairs"] = len(set(wlist[: q // 2])) == q // 2

    # z-collision lemmas
    nonsub = [x for x in range(1, F.size) if not M.in_sub[x]]
    ok_z = True
    if q <= 32:
        zs = {c: zval(M, c) for c in nonsub}
        for c in nonsub:
            for d in nonsub:
                zc, zd = zs[c], zs[d]
                eqgfq = M.in_sub[F.div(d, c)]
                if (zc == zd) != eqgfq:
                    ok_z = False
                sum1 = (F.div(zc ^ zd, 1) == 1) if True else False
                if (zc ^ zd == 1) != M.in_sub[F.mul(c, d)]:
                    ok_z = False
        res["z_collision_mode"] = "exhaustive"
    else:
        rng = random.Random(1234 + m)
        for _ in range(4000):
            c = rng.choice(nonsub)
            d = rng.choice(nonsub)
            zc, zd = zval(M, c), zval(M, d)
            if (zc == zd) != M.in_sub[F.div(d, c)]:
                ok_z = False
            if (zc ^ zd == 1) != M.in_sub[F.mul(c, d)]:
                ok_z = False
        res["z_collision_mode"] = "random-4000"
    res["z_collision_lemmas"] = ok_z
    res["all_pass"] = all([
        res["sign_well_defined"], res["gram_is_halfq_I"], res["det_nonzero"],
        res["det_mod_congruent"], res["absdet_matches_prediction"],
        res["character_factorisation"], res["w_pair_invariant"],
        res["w_distinct_over_pairs"], res["z_collision_lemmas"],
    ])
    return res


def main():
    out = []
    for q_ in QS:
        m = q_.bit_length() - 1
        res = check_q(m)
        out.append(res)
        print("q=%4d  %s  |det|=%s  gram=(q/2)I:%s  w-struct:%s/%s  z-lemmas(%s):%s  charfac:%s"
              % (res["q"], "PASS" if res["all_pass"] else "FAIL",
                 res["det_exact"][:12] + ("..." if len(res["det_exact"]) > 12 else ""),
                 res["gram_is_halfq_I"], res["w_pair_invariant"],
                 res["w_distinct_over_pairs"], res["z_collision_mode"],
                 res["z_collision_lemmas"], res["character_factorisation"]))
        for k, v in res.items():
            if k.endswith(("defined", "I", "nonzero", "congruent",
                           "prediction", "factorisation", "invariant",
                           "pairs", "lemmas")) and not v:
                print("   FAILED:", k)
    with open("outputs/stage2-sigma-det.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote outputs/stage2-sigma-det.json")
    assert all(r["all_pass"] for r in out), "stage2 FAILED"
    print("ALL PASS")


if __name__ == "__main__":
    main()
