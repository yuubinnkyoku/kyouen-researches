"""Does any congruence argument exclude an m-ovoid of W(3,q)?

The m-ovoid condition is A x = m*1 with x in {0,1}^n (A = incidence, n lines x n
points).  Dropping x in {0,1} and working over GF(p) gives a relaxation: if that
relaxation is feasible for every m, then no argument that only sees the GF(p)
span of the line equations can exclude any m.

Two facts:

 C1. Each point lies on q+1 lines, so A*1 = (q+1)*1.  If p does not divide q+1
     then x = m*(q+1)^{-1}*1 is a solution over GF(p), for EVERY m.  Proof, not
     computation.

 C2. { m in GF(p) : m*1 in colspan(A) } is either {0} or all of GF(p), because
     colspan(A) is a subspace and m -> m*1 is linear.  Hence testing m=1
     decides the whole prime p at once.

So only the finitely many primes dividing q+1 can possibly obstruct anything.
For q odd, 2 always divides q+1, so p=2 is always in that set.
"""
import json
import sys

from geom import make


def primes_upto(n):
    out = []
    for k in range(2, n + 1):
        if all(k % d for d in range(2, int(k ** 0.5) + 1)):
            out.append(k)
    return out


def incidence(q):
    pts, idx, lines, _ = make(q)
    n = len(pts)
    assert len(lines) == n, (len(lines), n)
    rows = []
    for L in lines:
        r = [0] * n
        for p in L:
            r[idx[p]] = 1
        rows.append(r)
    return rows, n


def consistent_mod_p(rows, rhs, p, n):
    """Is A x = rhs solvable over GF(p)?  Returns (ok, rank, rank_aug)."""
    mat = [row[:] + [rhs] for row in rows]
    m = len(mat)
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if mat[r][col] % p:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv = pow(mat[rank][col], -1, p)
        mat[rank] = [(v * inv) % p for v in mat[rank]]
        for r in range(m):
            if r != rank and mat[r][col] % p:
                f = mat[r][col]
                mat[r] = [(a - f * b) % p for a, b in zip(mat[r], mat[rank])]
        rank += 1
        if rank == m:
            break
    # inconsistent iff some row is all-zero in A but nonzero in the augmented column
    for r in range(m):
        if all(v % p == 0 for v in mat[r][:n]) and mat[r][n] % p:
            return False, rank, rank
    return True, rank, rank


def run(q, plist):
    rows, n = incidence(q)
    q1 = q + 1
    res = []
    for p in plist:
        ok, rank, rank_aug = consistent_mod_p(rows, 1, p, n)
        divides = (q1 % p == 0)
        # certificate C1 when applicable
        cert = None
        if not divides:
            inv = pow(q1, -1, p)
            xs = [(inv) % p] * n            # x = 1*(q+1)^{-1}*1, for m=1
            cert = all(sum(x * row[i] for i, x in enumerate(xs)) % p == 1 for row in rows)
        res.append({
            "q": q, "p": p, "p_divides_q_plus_1": divides,
            "n": n, "rank": rank, "rank_augmented": rank_aug,
            "m_eq_1_solvable": ok,
            "constant_vector_certificate": cert,
            "all_m_unobstructed": ok,
        })
    return res


if __name__ == "__main__":
    plist = primes_upto(13)
    out = []
    for q in (3, 5, 7):
        out += run(q, plist)
    for r in out:
        print(f"q={r['q']:2d} p={r['p']:2d} p|q+1={str(r['p_divides_q_plus_1']):5s} "
              f"rank={r['rank']:4d} rankAug={r['rank_augmented']:4d} "
              f"m=1_solvable={r['m_eq_1_solvable']} constCert={r['constant_vector_certificate']}")
    with open("output/modular.json", "w") as f:
        json.dump(out, f, indent=1)
    print("written output/modular.json")
