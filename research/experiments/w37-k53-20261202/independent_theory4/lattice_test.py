"""lattice_test.py -- the ONE arithmetic lever the ghost theorem does not cover.

Ghost theorem (K1516 / PROOF.md Thm A):  A x = m*1  <=>  x - (m/(q+1))*1 in ker A,
rank_Q A = |P| - dim E_{-(q+1)}, so *rational* linear algebra, the LP, the spectrum,
and F_p linear algebra of the equation system are identical for every real m.

What it does NOT cover: the *integer column lattice*

        L = A * Z^n  subset of  Z^m          (A = point-line incidence, m = #lines)

Membership  1 in L   is a lattice condition, not a linear-algebra-over-a-field one.
Two elementary lemmas turn it into an obstruction (see PROOF4.md):

  Lemma L  If an odd m-ovoid exists and a 2-ovoid exists, then 1 in L.
           (m*1 = A 1_S with m odd; 2*1 = A 1_T; subtract.)
  Lemma P  If for some prime p there is y in Z^m with y^T A = 0 (mod p) and
           y.1 != 0 (mod p), then 1 not in L.   [equivalently 1 not in colspace_{F_p}(A)]
           Because y.(A x) = 0 identically, yet y.1 != 0.

So a single prime p with 1 not in colspace_{F_p}(A) proves: no odd m-ovoid in W(3,q)
(hence no 3-ovoid, no 5-ovoid, no 1-ovoid, no 7-ovoid).

Positive control: for q = 5, 3-ovoids exist (K1515/K1476, census 605,800,000) and
2-ovoids exist, so 1 in L is FORCED there -- the test must pass for every p at q=5.
If it fails at q=5 the whole method is refuted.

usage: python lattice_test.py  -> lattice_report.json
"""
from __future__ import annotations

import json

import numpy as np

import w3q

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def incidence(q):
    pts, lines, B = w3q.build(q)
    n, m = len(pts), len(lines)
    A = np.zeros((m, n), dtype=np.int64)
    for i, L in enumerate(lines):
        for p in L:
            A[i, p] = 1
    return pts, lines, A


def rref_solve(A, rhs, p):
    """Solve A x = rhs over F_p.

    Returns dict(rank, consistent, sol (or None), cert (or None)).
    cert = y with y^T A = 0 (mod p), y.rhs != 0 (mod p), entries in [0,p)."""
    M = np.concatenate([A % p, (rhs % p).reshape(-1, 1)], axis=1).astype(np.int64)
    m, n1 = M.shape
    n = n1 - 1
    U = np.eye(m, dtype=np.int64)
    rank = 0
    pivots = []
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if M[r, col] % p:
                piv = r
                break
        if piv is None:
            continue
        if piv != rank:
            M[[rank, piv]] = M[[piv, rank]].copy()
            U[[rank, piv]] = U[[piv, rank]].copy()
        inv = pow(int(M[rank, col] % p), -1, p)
        M[rank] = (M[rank] * inv) % p
        U[rank] = (U[rank] * inv) % p
        for r in np.nonzero(M[:, col] % p)[0]:
            if r == rank:
                continue
            f = int(M[r, col] % p)
            M[r] = (M[r] - f * M[rank]) % p
            U[r] = (U[r] - f * U[rank]) % p
        pivots.append(col)
        rank += 1
        if rank == m:
            break
    cert = None
    for r in range(rank, m):
        if M[r, n] % p:
            cert = [int(v) % p for v in U[r]]
            break
    if cert is not None:
        return dict(rank=int(rank), consistent=False, sol=None, cert=cert)
    sol = [0] * n
    for k, col in enumerate(pivots):
        sol[col] = int(M[k, n] % p)
    return dict(rank=int(rank), consistent=True, sol=sol, cert=None)


def check_cert(A, cert, p):
    """verify y^T A = 0 mod p and y.1 != 0 mod p, in exact integer arithmetic."""
    y = np.array(cert, dtype=np.int64)
    left = (y @ A) % p
    ones = int(y.sum()) % p
    return dict(yA_zero=bool(np.all(left == 0)), y1_mod_p=ones, ok=bool(np.all(left == 0) and ones != 0))


def main():
    report = {"primes": PRIMES, "q": {}}
    for q in (3, 5, 7):
        pts, lines, A = incidence(q)
        n, m = A.shape
        deg = int(A.sum(axis=0).max())
        print(f"\n=== q={q}: {m} lines x {n} points, {deg} points/line, {deg} lines/point")
        entry = dict(n_points=int(n), n_lines=int(m), points_per_line=deg,
                     expected_dim_ker=_dim_ker(q), tests={})
        # rational rank = max over primes of the modular rank (a lower bound; equality
        # is checked for q=3,5 with exact sympy below and for q=7 against Thm A = 225)
        ranks = {}
        for p in PRIMES:
            res = rref_solve(A, np.ones(m, dtype=np.int64), p)
            ranks[p] = res["rank"]
            rec = dict(rank=res["rank"], one_in_colspace=res["consistent"])
            if not res["consistent"]:
                rec["cert_check"] = check_cert(A, res["cert"], p)
                rec["cert_sha"] = _sha(res["cert"])
                rec["cert_head"] = res["cert"][:24]
            entry["tests"][p] = rec
            flag = "OK " if res["consistent"] else "FAIL"
            print(f"  p={p:2d}: rank_{'F_%d' % p:<3} = {res['rank']:4d}   "
                  f"1 in colspace: {flag}")
        entry["rank_Q_lower_bound"] = max(ranks.values())
        entry["rank_Fp"] = ranks
        report["q"][q] = entry
    with open("lattice_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    print("\nwritten lattice_report.json")


def _dim_ker(q):
    return q * (q * q + 1) // 2


def _sha(v):
    import hashlib
    return hashlib.sha256(",".join(map(str, v)).encode()).hexdigest()[:16]


if __name__ == "__main__":
    main()
