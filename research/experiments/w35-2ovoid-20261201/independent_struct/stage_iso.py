"""Decisive test: is one point set transported to another by an element of Sp(4,5)?

Method (complete, no randomness).  Let a be the first point of S1 and P the 6
points of S1 collinear with a (one on each of the 6 lines through a).  Any
symplectic g with g(S1) = S2 maps a to some q in S2 and P bijectively onto the
6 points Q of S2 collinear with q; a second anchor b (B(a,b) != 0, B(x,b) != 0
for all x in P) maps to some q2 in S2 with B(q,q2) != 0.  Writing
g(v_x) = lam_x * w_{g(x)} for the canonical representative vectors, the
symplectic condition reads lam_i lam_j B(w_i,w_j) = B(v_i,v_j), which determines
all lam's from (lam_a = +-1, lam_b).  Only +-1 is possible for lam_a because
B(lam_a w, lam_a w') = lam_a^2 B(w,w').  We enumerate all 52*51*(+/-) choices of
(q,q2) and all bijections P -> Q with incremental pruning, build the unique
linear map on a basis of {a,b} u P and verify it.  Exhaustive => "no" is a
proof of non-isomorphism, "yes" is an explicit witness matrix.

Usage: python stage_iso.py
"""
import itertools
import json
import random
import time

from struct_core import REPS, load_ovoid, survey, write_json

IDX = {r: i for i, r in enumerate(REPS)}


def bf(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 5


def partners(S, a):
    """points of S collinear with a (= orthogonal, for distinct points of W(3,5))"""
    va = REPS[a]
    return sorted(x for x in S if x != a and bf(REPS[x], va) == 0)


def independent(points):
    """rank over F_5 of the given point representatives"""
    rows = [list(REPS[p]) for p in points]
    rank = 0
    for c in range(4):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][c] % 5:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c], -1, 5)
        rows[rank] = [(x * inv) % 5 for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][c] % 5:
                f = rows[r][c]
                rows[r] = [(rows[r][k] - f * rows[rank][k]) % 5 for k in range(4)]
        rank += 1
        if rank == 4:
            break
    return rank


def solve_coeffs(basis_vectors, target):
    """coefficients c with sum c_i basis_vectors[i] = target over F_5, or None"""
    n = len(basis_vectors)
    rows = [[basis_vectors[i][k] for i in range(n)] + [target[k] % 5] for k in range(4)]
    r = 0
    pivots = []
    for c in range(n):
        piv = None
        for i in range(r, 4):
            if rows[i][c] % 5:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, 5)
        rows[r] = [(x * inv) % 5 for x in rows[r]]
        for i in range(4):
            if i != r and rows[i][c] % 5:
                f = rows[i][c]
                rows[i] = [(rows[i][k] - f * rows[r][k]) % 5 for k in range(n + 1)]
        pivots.append(c)
        r += 1
        if r == 4:
            break
    for i in range(r, 4):
        if all(rows[i][k] % 5 == 0 for k in range(n)) and rows[i][n] % 5:
            return None
    c = [0] * n
    for idx, pc in enumerate(pivots):
        c[pc] = rows[idx][n] % 5
    for k in range(4):
        if sum(c[i] * basis_vectors[i][k] for i in range(n)) % 5 != target[k] % 5:
            return None
    return c


def matrix_from_images(basis_vectors, images):
    """linear map g with g(basis_vectors[i]) = images[i]; returned as M with
    M[k] = g(e_k) (row action x -> x M)"""
    M = [[0] * 4 for _ in range(4)]
    for k in range(4):
        e = [1 if i == k else 0 for i in range(4)]
        c = solve_coeffs(basis_vectors, e)
        if c is None:
            return None
        M[k] = [sum(c[i] * images[i][t] for i in range(len(images))) % 5
                for t in range(4)]
    return M


J5 = [[0, 1, 0, 0], [4, 0, 0, 0], [0, 0, 0, 1], [0, 0, 4, 0]]


def is_symplectic(M):
    def mm(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(4)) % 5 for j in range(4)]
                for i in range(4)]

    def mT(A):
        return [[A[j][i] for j in range(4)] for i in range(4)]
    return mm(mm(M, J5), mT(M)) == J5


def apply(M, p):
    v = REPS[p]
    w = [sum(v[k] * M[k][j] for k in range(4)) % 5 for j in range(4)]
    for i in range(4):
        if w[i] % 5:
            inv = pow(w[i], -1, 5)
            return IDX[tuple((x * inv) % 5 for x in w)]
    raise ValueError("zero vector")


def find_transport(S1, S2, limit=3):
    """exhaustive search for a symplectic g with g(S1) = S2"""
    S1, S2 = sorted(S1), sorted(S2)
    if len(S1) != len(S2):
        return [], dict(n_correspondences=0, seconds=0.0)
    S1l, S2f = list(S1), frozenset(S2)
    a = S1[0]
    P = partners(S1, a)
    rest = [x for x in S1 if x != a and x not in P]
    b = None
    for cand in rest:
        if bf(REPS[a], REPS[cand]) == 0:
            continue
        if all(bf(REPS[x], REPS[cand]) % 5 for x in P):
            b = cand
            break
    if b is None:
        raise RuntimeError("no suitable second anchor point")
    va, vb = REPS[a], REPS[b]
    Gab = bf(va, vb)
    G = {(x, y): bf(REPS[x], REPS[y]) for x in P for y in P}
    Gxb = {x: bf(REPS[x], vb) for x in P}
    basis = []
    for x in [a, b] + P:
        if len(basis) == 4:
            break
        if independent(basis + [x]) == len(basis) + 1:
            basis.append(x)
    if len(basis) < 4:
        raise RuntimeError("anchors do not span")
    bvec = [REPS[x] for x in basis]
    found = []
    n_corr = [0]
    t0 = time.time()

    for q in S2:
        Q = partners(S2, q)
        wq = REPS[q]
        for q2 in S2:
            if q2 == q:
                continue
            wq2 = REPS[q2]
            H_qq2 = bf(wq, wq2)
            if H_qq2 == 0:
                continue
            pairsQ = {y: bf(REPS[y], wq2) for y in Q}
            for lam_a in (1, 2, 3, 4):
                lam_b = (Gab * pow(lam_a * H_qq2 % 5, -1, 5)) % 5
                if not lam_b:
                    continue
                stop = [False]

                def rec(i, used, lam, imgmap):
                    if stop[0]:
                        return
                    if i == 6:
                        n_corr[0] += 1
                        images = []
                        for x in basis:
                            y = q if x == a else (q2 if x == b else imgmap[x])
                            images.append([(lam[x] * c) % 5 for c in REPS[y]])
                        M = matrix_from_images(bvec, images)
                        if M is not None and is_symplectic(M):
                            if frozenset(apply(M, p) for p in S1l) == S2f:
                                found.append(dict(q=q, q2=q2, lam_a=lam_a,
                                                  matrix=M))
                                if len(found) >= limit:
                                    stop[0] = True
                        return
                    x = P[i]
                    gxb = Gxb[x]
                    for y in Q:
                        if y in used:
                            continue
                        h = pairsQ[y]
                        if h % 5 == 0:
                            continue
                        # lam_x * lam_b * B(w_y, w_q2) = B(v_x, v_b)
                        lam_x = (gxb * pow(h, -1, 5) * pow(lam_b, -1, 5)) % 5
                        ok = True
                        for j in range(i):
                            xj = P[j]
                            hij = bf(REPS[imgmap[xj]], REPS[y])
                            if (lam[xj] * lam_x * hij - G[(xj, x)]) % 5:
                                ok = False
                                break
                        if not ok:
                            continue
                        newmap = dict(imgmap)
                        newmap[x] = y
                        newlam = dict(lam)
                        newlam[x] = lam_x
                        rec(i + 1, used | {y}, newlam, newmap)

                rec(0, set(), {a: lam_a, b: lam_b}, {})
                if stop[0]:
                    break
            if len(found) >= limit:
                break
        if len(found) >= limit:
            break
    return found, dict(n_correspondences=n_corr[0],
                       seconds=round(time.time() - t0, 2), anchor=(a, b))


# --------------------------------------------------------------- validation
def _gens():
    import stage_e as se
    return [A for _, A in se.gens()]


def validate(trials=5, seed=11):
    """a known group image must always be found (completeness check)"""
    import stage_e as se
    gm = _gens()
    O = frozenset(load_ovoid())
    rng = random.Random(seed)
    out = []
    for t in range(trials):
        M = se.eye()
        for _ in range(40):
            M = se.mm(M, rng.choice(gm))
        S = frozenset(apply(M, p) for p in sorted(O))
        assert survey(S)["is_2ovoid"], "image is not a 2-ovoid"
        f, meta = find_transport(O, S, limit=1)
        out.append(dict(trial=t, found=len(f), meta=meta))
    return out


def stage_iso():
    O = frozenset(load_ovoid())
    out = {}
    out["validation_known_group_images"] = validate(trials=5)
    out["validation_all_found"] = all(v["found"] > 0
                                      for v in out["validation_known_group_images"])
    f, meta = find_transport(O, O, limit=40)
    out["self_test"] = dict(n_stabilising_matrices=len(f), meta=meta,
                            matrices=[g["matrix"] for g in f])
    out["stabiliser_order_projective"] = len(f) // 2
    sb2 = json.load(open("stage_second.json", encoding="utf-8"))
    news = [frozenset(s) for s in sb2["any_new"]]
    sb = json.load(open("stage_b.json", encoding="utf-8"))
    ov3 = [frozenset(s) for s in sb["three_ovoids"]]
    out["transport_to_new_2ovoids"] = []
    for i, S in enumerate(news):
        f, meta = find_transport(O, S, limit=40)
        out["transport_to_new_2ovoids"].append(
            dict(index=i, n_maps=len(f), meta=meta,
                 same_orbit=bool(f),
                 witness=([dict(q=g["q"], q2=g["q2"], lam_a=g["lam_a"],
                                matrix=g["matrix"]) for g in f[:2]] if f else [])))
    if ov3:
        f, meta = find_transport(O, ov3[0], limit=1)
        out["2ovoid_to_3ovoid_negative_control"] = dict(found=len(f), meta=meta)
    write_json("stage_iso.json", out)
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    stage_iso()
