"""Verify the Sp(4,3)-level stabiliser claim of K1469 L95-97: the stabiliser of a
hemisystem in Sp(4,3) has order 120, contains -I, is perfect and has centre of
order 2 (hence is SL(2,5)), and its image in PSp(4,3) is A5.

Each PSp-stabiliser permutation is lifted to an explicit 4x4 matrix over F_3 and
checked to be symplectic.  Writes verify_sl25_output.json.
"""

import itertools
import json
import os

import verify_w33 as V
from verify_group import closure, transvection

HERE = os.path.dirname(os.path.abspath(__file__))
P = 3
J = [[0, 1, 0, 0], [-1 % P, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1 % P, 0]]


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) % P for j in range(4))
                 for i in range(4))


def matvec(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % P for i in range(4))


def det_mod(A):
    # 4x4 determinant over F_3 by expansion
    def det(M):
        n = len(M)
        if n == 1:
            return M[0][0] % P
        total = 0
        for j in range(n):
            minor = [row[:j] + row[j + 1:] for row in M[1:]]
            total += ((-1) ** j) * M[0][j] * det(minor)
        return total % P
    return det(A)


def inverse(A):
    # Gauss-Jordan over F_3
    M = [list(row) + [1 if i == j else 0 for j in range(4)] for i, row in enumerate(A)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if M[r][c] % P)
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], -1, P)
        M[c] = [(x * inv) % P for x in M[c]]
        for r in range(4):
            if r != c and M[r][c] % P:
                f = M[r][c]
                M[r] = [(M[r][j] - f * M[c][j]) % P for j in range(8)]
    return tuple(tuple(row[4:]) for row in M)


def symplectic(A):
    AT = tuple(tuple(A[j][i] for j in range(4)) for i in range(4))
    S = matmul(matmul(AT, tuple(tuple(x % P for x in row) for row in J)), A)
    return S == tuple(tuple(x % P for x in row) for row in J)


def induced_perm(A, pts, index):
    perm = []
    for x in pts:
        y = V.norm(matvec(A, x), P)
        perm.append(index[y])
    return tuple(perm)


def mat_order(A):
    I = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
    M = A
    k = 1
    while M != I:
        M = matmul(M, A)
        k += 1
        if k > 60:
            raise AssertionError("order too large")
    return k


def main():
    pts, lines, orth = V.build_board(3)
    n = len(pts)
    index = {x: i for i, x in enumerate(pts)}
    gens = [transvection(v, pts, index) for v in pts]
    G = closure(gens, n)
    assert len(G) == 25920

    hemis, _ = V.enum_exact_t(lines, n, 2)
    S = min((frozenset(H) for H in hemis), key=lambda H: tuple(sorted(H)))
    Sc = frozenset(range(n)) - S
    stab = [e for e in G if frozenset(e[p] for p in S) == S]
    pair = [e for e in G if frozenset(e[p] for p in S) in (S, Sc)]
    out = {"psp_stabiliser_order": len(stab), "psp_pair_stabiliser_order": len(pair)}

    # basis of four point vectors
    basis_idx = []
    for i in range(n):
        trial = [pts[j] for j in basis_idx] + [pts[i]]
        M = [list(v) for v in trial]
        if det_mod(M) != 0:
            basis_idx.append(i)
        if len(basis_idx) == 4:
            break
    out["basis_point_indices"] = basis_idx
    Vb = tuple(pts[i] for i in basis_idx)

    lifts = {}
    # column matrices: V[:, k] = v_k
    Vcol = tuple(tuple(Vb[k][i] for k in range(4)) for i in range(4))
    Vinv = inverse(Vcol)
    for perm in stab:
        Wb = tuple(pts[perm[i]] for i in basis_idx)
        Wcol = tuple(tuple(Wb[k][i] for k in range(4)) for i in range(4))
        found = None
        for cs in itertools.product((1, 2), repeat=4):
            WD = tuple(tuple((Wcol[i][k] * cs[k]) % P for k in range(4)) for i in range(4))
            M = matmul(WD, Vinv)
            if det_mod(M) == 0 or not symplectic(M):
                continue
            if induced_perm(M, pts, index) == perm:
                found = M
                break
        assert found is not None, "no lift found"
        lifts[perm] = found
    out["num_lifts"] = len(lifts)
    out["all_lifts_symplectic"] = all(symplectic(M) for M in lifts.values())

    # preimage group {+-M}
    neg = tuple(tuple((-x) % P for x in row) for row in
                tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4)))
    H = set()
    for M in lifts.values():
        H.add(M)
        H.add(matmul(neg, M))
    out["sp_stabiliser_order"] = len(H)
    out["contains_minus_identity"] = any(
        all(M[i][j] == neg[i][j] for i in range(4) for j in range(4)) for M in H)
    # closure
    Hl = list(H)
    closed = all(matmul(A, B) in H for A in Hl for B in Hl)
    out["closed_under_multiplication"] = closed
    # element orders
    prof = {}
    for M in Hl:
        o = mat_order(M)
        prof[o] = prof.get(o, 0) + 1
    out["element_order_profile"] = {str(k): v for k, v in sorted(prof.items())}

    # centre
    I4 = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))

    def comm(A, B):
        return matmul(matmul(A, B), matmul(inverse(A), inverse(B)))

    centre = [A for A in Hl if all(matmul(A, B) == matmul(B, A) for B in Hl)]
    out["centre_order"] = len(centre)
    out["centre_elements_are_plus_minus_I"] = all(
        A == I4 or A == neg for A in centre)

    # perfectness: subgroup generated by all commutators
    comms = {comm(A, B) for A in Hl for B in Hl}
    sub = {I4}
    frontier = [I4]
    while frontier:
        nxt = []
        for e in frontier:
            for c in comms:
                p = matmul(e, c)
                if p not in sub:
                    sub.add(p)
                    nxt.append(p)
        frontier = nxt
        if len(sub) > len(Hl):
            break
    out["order_of_commutator_subgroup"] = len(sub)
    out["perfect"] = len(sub) == len(Hl)

    # cross-checks against the claims
    out["claimed"] = {"order": 120, "isomorphic_to_SL2_5": True,
                      "contains_minus_I": True, "perfect": True, "centre_order": 2,
                      "image_is_A5_of_order": 60, "image_profile": {"1": 1, "2": 15, "3": 20, "5": 24}}
    out["verdict"] = {
        "order_120": len(H) == 120,
        "contains_minus_I": out["contains_minus_identity"],
        "perfect": out["perfect"],
        "centre_order_2": len(centre) == 2,
        "profile_matches_SL2_5": {str(k): v for k, v in sorted(prof.items())} ==
                                  {"1": 1, "2": 1, "3": 20, "4": 30, "5": 24, "6": 20, "10": 24},
    }
    with open(os.path.join(HERE, "verify_sl25_output.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
