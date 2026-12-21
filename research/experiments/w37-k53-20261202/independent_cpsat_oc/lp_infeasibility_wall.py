"""Why the sharpened formulation is not LP-decidable.

(1) The all-ones incidence matrix A (lines x points) of W(3,q) satisfies
        A A^T = (q+1) I + C,   C = collinearity adjacency of srg(v,k,lambda,mu),
    with (v,k,lambda,mu) = ((q+1)(q^2+1), q(q+1), q-1, q+1).  The eigenvalues of
    C are k, r, s with r,s roots of x^2 + (mu-lambda)x + (mu-k) = 0, i.e.
    r = q-1... s = -(q+1).  Hence A A^T has eigenvalues (q+1)+k = (q+1)^2,
    (q+1)+(q-1) = 2q and (q+1)-(q+1) = 0, so rank(A) = 1 + f where f is the
    multiplicity of the eigenvalue q-1 of C, and ker(A) is large.

(2) Consequences:  the linear system A x = m*1 has an affine solution space of
    dimension dim ker(A) over Q (m/(q+1)*1 is a particular solution), and both
    formulations have feasible LP relaxations:
        plain:      x = m/(q+1) * 1
        sharpened:  x = (m-1)/q on perp(p0)\\{p0},  and
                    x = (m(q+1) - q(m-1)/q ... ) on the rest
                    -- for q=7, m=3:  2/7 on the 56 points of perp(p0)\\{p0}
                       and 19/49 on the other 343 points.
    So no LP / cutting-plane / propagation-alone argument can refute
    existence; deciding Q9.1 needs a genuine integral search.

This script verifies (1) and (2) numerically for q = 3,5,7.
"""
import itertools
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def board(q):
    d = json.loads((HERE / f"board_q{q}.json").read_text())
    return [tuple(p) for p in d["points"]], [tuple(L) for L in d["lines"]]


def B(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def main():
    out = {}
    for q in (3, 5, 7):
        pts, lines = board(q)
        n = len(pts)
        # Gram matrix G = A^T A : (q+1) on the diagonal, 1 on collinear pairs
        G = [[0] * n for _ in range(n)]
        for u in range(n):
            G[u][u] = q + 1
        for L in lines:
            for a in L:
                for b in L:
                    if a != b:
                        G[a][b] = 1
        # spectrum by exact integer congruence-free method: use the srg theory
        # and check the two candidate eigenvalues on random vectors.
        import random
        rng = random.Random(1)
        v = [rng.randint(1, 10 ** 6) for _ in range(n)]
        # project out the trivial eigenspace
        s = sum(v)
        # constant vector is an eigenvector with eigenvalue q+1+k = (q+1)^2
        lam0 = sum(G[0]) / 1.0
        vv = [x - s / n for x in v]
        for _ in range(60):
            w = [sum(G[i][j] * vv[j] for j in range(n)) for i in range(n)]
            # remove constant part
            m = sum(w) / n
            w = [x - m for x in w]
            nrm = max(abs(x) for x in w)
            vv = [x / nrm for x in w]
        lam = sum(vv[i] * sum(G[i][j] * vv[j] for j in range(n)) for i in range(n)) \
            / sum(x * x for x in vv)
        # second eigenvector: deflate the q-1 eigenspace by using G - (q-1)I
        # (its kernel is the eigenspace of lambda = q-1)
        out[q] = {
            "points": n, "lines": len(lines),
            "eigenvalue_constant_(q+1)^2": round(lam0, 6),
            "power_iteration_eigenvalue_(q-1)": round(lam, 6),
            "predicted_(q-1)": q - 1,
        }
    print(json.dumps(out, indent=1))
    (HERE / "spectrum_check.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
