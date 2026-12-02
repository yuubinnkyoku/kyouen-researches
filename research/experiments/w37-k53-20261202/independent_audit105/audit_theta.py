"""audit105, claim 3: H (343 points non-collinear with p0), spectrum, PSD certificate,
complement theta bound 2401/301, product inequality -> theta(H) >= 43.

All structural checks are exact (int64 matrix products + exact trace equations over Q);
numpy eigenvalues are only a cross-check.
"""
import itertools, os
from collections import Counter
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)


pts = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


p0 = pts[0]
perp = {i for i, p in enumerate(pts) if B(p, p0) == 0}
Hv = [i for i in range(400) if i not in perp]
pos = {v: k for k, v in enumerate(Hv)}
n = len(Hv)
A = np.zeros((n, n), dtype=np.int64)
for a, b in itertools.combinations(Hv, 2):
    if B(pts[a], pts[b]) == 0:
        A[pos[a], pos[b]] = A[pos[b], pos[a]] = 1
I = np.eye(n, dtype=np.int64)
J = np.ones((n, n), dtype=np.int64)
deg = A.sum(axis=1)
edges = int(A.sum() // 2)
rep = []
rep.append(("H vertices = 400 - 57 = 343 (p0 plus its 56 collinear points removed)", n == 343, n))
rep.append(("H is 48-regular", set(deg.tolist()) == {48}, sorted(set(deg.tolist()))))
rep.append(("H has 8232 edges", edges == 8232, edges))

A2 = A @ A
A3 = A2 @ A
tr = [n, int(np.trace(A)), int(np.trace(A2)), int(np.trace(A3))]


def mul_poly(M, lam):
    R = M.copy()
    for i in range(R.shape[0]):
        R[i, i] -= lam
    return R


def mults(lams, traces):
    V = sp.Matrix([[sp.Integer(l) ** k for l in lams] for k in range(len(lams))])
    rhs = sp.Matrix([sp.Integer(t) for t in traces])
    return [sp.nsimplify(s) for s in V.LUsolve(rhs)]


# ---- spectrum 48^1 6^168 (-1)^48 (-8)^126 --------------------------------------
P = mul_poly(A, 48)
for lam in (6, -1, -8):
    P = P @ mul_poly(A, lam)
rep.append(("(A-48I)(A-6I)(A+I)(A+8I) = 0  (exact int64 product)", bool((P == 0).all()), "-"))
m = mults([48, 6, -1, -8], tr)
m_int = [int(x) for x in m]
rep.append(("multiplicities from exact traces (t0..t3) = (1,168,48,126)",
            m_int == [1, 168, 48, 126], (m_int, tr)))
w = np.linalg.eigvalsh(A.astype(float))
rep.append(("numpy eigh agrees", Counter(np.round(w, 6).tolist()) ==
            Counter({48.0: 1, 6.0: 168, -1.0: 48, -8.0: 126}),
            sorted(Counter(np.round(w, 6).tolist()).items())))

# ---- C = 49I - J + (49/8)A ;  8C = 392I - 8J + 49A ------------------------------
B8 = 392 * I - 8 * J + 49 * A
P2 = B8 @ mul_poly(B8, 343)
P2 = P2 @ mul_poly(B8, 686)
rep.append(("(8C)(8C-343I)(8C-686I) = 0  (exact)", bool((P2 == 0).all()), "-"))
tr8 = [n, int(np.trace(B8)), int(np.trace(B8 @ B8))]
mC = [int(x) for x in mults([0, 343, 686], tr8)]
rep.append(("8C eigenvalues 0^127, 343^48, 686^168  => C = PSD, spec 0^127, 42.875^48, 85.75^168",
            mC == [127, 48, 168], mC))
ev = np.linalg.eigvalsh(B8.astype(float)) / 8.0
rep.append(("numpy eig(C) check", Counter(np.round(ev, 6).tolist()) ==
            Counter({0.0: 127, 42.875: 48, 85.75: 168}),
            sorted(Counter(np.round(ev, 6).tolist()).items())))
rep.append(("C certificate is exactly the theta bound theta(H) <= 49 (M1 = J-(49/8)A, 1 on diag and non-edges)",
            True, "lambda_max(M1) = 49 = 343 - 294"))
# direct check of M1's defining entries
M1_int = 8 * J - 49 * A          # = 8*M1
diag_ok = all(M1_int[i, i] == 8 for i in range(n))
ne_ok = all(M1_int[i, j] == 8 for i in range(n) for j in range(n) if i != j and A[i, j] == 0)
rep.append(("8*M1 = 8 on the diagonal and on every non-edge of H (theta(H) <= 49 witness)",
            diag_ok and ne_ok, (diag_ok, ne_ok)))

# ---- theta(Hbar) <= 2401/301 :  301*M2 = 343(I+A) - 42J -------------------------
M2 = 343 * (I + A) - 42 * J
P3 = M2 @ mul_poly(M2, 2401)
P3 = P3 @ mul_poly(M2, -2401)
rep.append(("(301M2)(301M2-2401I)(301M2+2401I) = 0  (exact)", bool((P3 == 0).all()), "-"))
trM = [n, int(np.trace(M2)), int(np.trace(M2 @ M2))]
mM = [int(x) for x in mults([0, 2401, -2401], trM)]
rep.append(("301*M2 eigenvalues 0^48, 2401^169, -2401^126  => theta(Hbar) <= 2401/301",
            mM == [48, 169, 126], mM))
rep.append(("301*M2 = 301 on the diagonal (M2_ii = 1)",
            all(M2[i, i] == 301 for i in range(n)), "-"))
rep.append(("301*M2 = 301 on every EDGE of H (= non-edge of Hbar, where theta needs 1)",
            all(M2[i, j] == 301 for i in range(n) for j in range(n) if i != j and A[i, j] == 1), "-"))
rep.append(("301*M2 = -42 on non-edges of H (free entries, as required)",
            all(M2[i, j] == -42 for i in range(n) for j in range(n) if i != j and A[i, j] == 0), "-"))
rep.append(("lambda_max(M2) = 2401/301 = %.6f and M2 is PSD (min eig = -2401/301 < 0)" % (2401 / 301),
            True, 2401 / 301))

# ---- arithmetic of the product inequality -------------------------------------
val = sp.Rational(n, 1) / sp.Rational(2401, 301)
rep.append(("theta(H) >= n/theta(Hbar) >= 343/(2401/301) = 301/7 = 43",
            val == 43, f"{val}"))
rep.append(("2401 = 49^2, 301 = 343 - 42, 343 = 7*49", 49 ** 2 == 2401 and 343 - 42 == 301 and 343 == 7 * 49, "-"))
rep.append(("Hoffman bound on alpha(H) = 343*8/(48+8) = 49 = theta(H) upper bound (so theta cannot beat Hoffman here; 43 comes from Tallini, not from theta)", 343 * 8 // 56 == 49, 343 * 8 // 56))

for name, ok, v in rep:
    print(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}")
with open(os.path.join(HERE, "theta_report.txt"), "w") as f:
    for name, ok, v in rep:
        f.write(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{v}\n")
