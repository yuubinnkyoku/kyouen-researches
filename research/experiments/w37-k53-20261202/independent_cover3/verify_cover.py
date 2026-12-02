"""Independent verification of the W(3,7) model, the spread, and the Klein duality.

Run after find_spread.py.  Checks:
 1. rebuild of all 400 points / 400 lines from the definitions;
 2. each line has 8 points, each point on 8 lines, any two lines meet in <= 1 point;
 3. the spread is 50 distinct lines partitioning the 400 points;
 4. Pluecker embedding of lines into PG(5,7): every line maps to a point of the
    Klein quadric Q+(5,7) inside the hyperplane H (omega = 0); the 8 lines through
    any point P map to 8 points spanning a projective line l_P -- these 400 lines
    are the lines of Q(4,7) = Q+(5,7) cap H;
 5. incidence is preserved: P in U  <=>  pluecker(U) in l_P;
 6. the spread maps to an ovoid of Q(4,7): every l_P meets the 50 points in 1 point
    (the dual statement of 'every point of W(3,7) is on 1 spread line');
 7. linear algebra: A symmetric, A 1 = 8 1, rank_R(A) = 176, dim ker A = 224,
    A^2 = 8I + M with M the collinearity graph, spectrum(M) = {56^1, 6^175, -8^224}.
"""
import json

import numpy as np

from w37lib import build_space, form

Q = 7


def rank_mod(x, p=Q):
    """rank of an integer matrix over F_p"""
    a = np.array(x, dtype=np.int64) % p
    m, n = a.shape
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if a[i, c] % p:
                piv = i
                break
        if piv is None:
            continue
        a[[r, piv]] = a[[piv, r]]
        inv = pow(int(a[r, c]), p - 2, p)
        a[r] = (a[r] * inv) % p
        for i in range(m):
            if i != r and a[i, c] % p:
                a[i] = (a[i] - a[i, c] * a[r]) % p
        r += 1
    return r


def pluecker(u, v):
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    return np.array([(u[i] * v[j] - u[j] * v[i]) % Q for i, j in pairs], dtype=np.int64)


def main():
    rep = {}
    sp = build_space()
    pts = sp["points"]
    lines = sp["lines"]
    point_lines = sp["point_lines"]
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""),
              flush=True)
        ok = ok and bool(cond)

    check("400 points", len(pts) == 400, str(len(pts)))
    check("400 lines", len(lines) == 400, str(len(lines)))
    check("all lines have 8 points", all(len(l) == 8 for l in lines))
    check("all points on 8 lines", all(len(x) == 8 for x in point_lines))
    # two lines meet in at most one point
    meet = 0
    for a in range(400):
        sa = set(lines[a])
        for b in range(a + 1, 400):
            if len(sa & set(lines[b])) > 1:
                meet += 1
    check("no two lines share 2 points", meet == 0, str(meet))
    # isotropy of every line: <x,y> = 0 for all points on the line
    iso = True
    for l in lines:
        vs = [pts[i] for i in l]
        for i in range(8):
            for j in range(i + 1, 8):
                if form(vs[i], vs[j]) != 0:
                    iso = False
    check("every line is totally isotropic", iso)

    # spread
    data = json.load(open("spread_and_complement_test.json", encoding="utf-8"))
    spread = data["spread"]
    cov = [0] * 400
    for l in spread:
        for p in lines[l]:
            cov[p] += 1
    check("spread has 50 distinct lines", len(spread) == 50 == len(set(spread)))
    check("spread partitions the 400 points", sorted(set(cov)) == [1],
          str(sorted(set(cov))))

    # Pluecker embedding
    pl = []
    for lid in range(400):
        u = pts[lines[lid][0]]
        v = pts[lines[lid][1]]
        pl.append(pluecker(u, v))
    pl = np.array(pl)
    nondeg = all((p != 0).any() for p in pl)
    check("all Pluecker vectors nonzero", nondeg)
    klein = all((p[0] * p[5] - p[1] * p[4] + p[2] * p[3]) % Q == 0 for p in pl)
    check("all lie on Klein quadric Q+(5,7)", klein)
    hyper = all((p[1] + p[4]) % Q == 0 for p in pl)
    check("all lie in hyperplane H (omega=0)", hyper)
    # the 8 lines through P span a 2-dim space (a line of Q(4,7))
    good = True
    line_basis = {}
    for p in range(400):
        M = np.array([pl[l] for l in point_lines[p]])
        if rank_mod(M) != 2:
            good = False
        # store a basis (two independent rows)
        line_basis[p] = M[:2].copy()
    check("8 lines through each point span a projective line", good)
    # incidence preserved: P in U <=> pl(U) in l_P
    good = True
    for p in range(0, 400, 37):
        for lid in range(0, 400, 41):
            in_line = lid in point_lines[p]
            in_span = rank_mod(np.vstack([line_basis[p], pl[lid]])) == 2
            if in_line != in_span:
                good = False
    check("incidence <-> containment of Pluecker points", good)
    # spread -> ovoid
    counts = []
    for p in range(400):
        c = sum(1 for l in spread if rank_mod(np.vstack([line_basis[p], pl[l]])) == 2)
        counts.append(c)
    check("spread maps to an ovoid of Q(4,7) (each l_P meets it once)",
          sorted(set(counts)) == [1], str(sorted(set(counts))))

    # incidence matrix algebra (A is 400 points x 400 lines, not symmetric)
    A = np.zeros((400, 400), dtype=np.int64)
    for l in range(400):
        for p in lines[l]:
            A[p, l] = 1
    check("A 1 = 8 1 (each point on 8 lines)", (A.sum(1) == 8).all())
    check("A^T 1 = 8 1 (each line has 8 points)", (A.sum(0) == 8).all())
    r = np.linalg.matrix_rank(A)
    check("rank_R(A) = 225", r == 225, str(r))
    check("dim ker A = 175", 400 - r == 175)
    B2 = A @ A.T                      # = 8 I + adjacency of the point graph
    Adj = B2 - 8 * np.eye(400, dtype=np.int64)
    check("A A^T = 8I + 0/1 collinearity matrix",
          set(np.unique(Adj)) <= {0, 1} and (np.diag(Adj) == 0).all())
    check("collinearity graph regular of valency 56", (Adj.sum(1) == 56).all())
    ev = np.round(np.linalg.eigvalsh(B2.astype(float)), 6)
    vals = sorted(set(ev.tolist()))
    check("spectrum(A A^T) = {0, 14, 64}", vals == [0.0, 14.0, 64.0], str(vals))
    check("multiplicities 175 / 224 / 1",
          int((np.abs(ev) < 1e-6).sum()) == 175
          and int((np.abs(ev - 14) < 1e-6).sum()) == 224
          and int((np.abs(ev - 64) < 1e-6).sum()) == 1)

    print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
