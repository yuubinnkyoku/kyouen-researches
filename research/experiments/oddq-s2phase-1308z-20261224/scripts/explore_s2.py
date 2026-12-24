"""K-level numeric exploration of S2-LAW.

S2-LAW claim (K3187, verified): for the model constants, on the variety
    V_M = {(Nu, Nv, n) in K^3 : n^2 - 4*Nu*Nv = M},  M = (tau*tau_K)^2,
the invariants
    A = -kdet(Nu, Nv), B = kdet(Nv, n), C = kdet(Nu, n),
    t = Tr(n*n^q - 4*Nu*Nv^q)/2,   s2 = A^2 + B*C
satisfy  s2 = alpha*t^2 + beta  with alpha, beta in GF(q).

Here we test this purely at the K level (no GF(q^4) needed): pick a frame
(Tg, eta) (minimal polynomial X^2 - Tg*X + eta of g2), constants
(M0, M1) (M = M0 + M1*g2), random (Nu, n), Nv = (n^2 - M)/(4*Nu).
"""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction


class K:
    """GF(q^2) in basis (1, g2), g2^2 = Tg*g2 - eta."""

    def __init__(self, q, Tg, eta):
        self.q = q
        self.Tg = Tg % q
        self.eta = eta % q
        # check irreducible: X^2 - Tg X + eta has no root in GF(q)
        disc = (Tg * Tg - 4 * eta) % q
        if pow(disc, (q - 1) // 2, q) == 1:
            raise ValueError("reducible frame")

    def mul(self, x, y):
        q, Tg, eta = self.q, self.Tg, self.eta
        a, b = x
        c, e = y
        return ((a * c - eta * b * e) % q, (a * e + b * c + Tg * b * e) % q)

    def conj(self, x):
        q, Tg = self.q, self.Tg
        a, b = x
        return ((a + b * Tg) % q, (-b) % q)

    def add(self, x, y):
        q = self.q
        return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)

    def sub(self, x, y):
        q = self.q
        return ((x[0] - y[0]) % q, (x[1] - y[1]) % q)

    def smul(self, c, x):
        q = self.q
        return ((c * x[0]) % q, (c * x[1]) % q)

    def norm(self, x):
        return self.mul(x, self.conj(x))[0]  # in GF(q)

    def trace(self, x):
        q, Tg = self.q, self.Tg
        y = self.add(x, self.conj(x))
        return (y[0] + y[1] * Tg) % q  # = 2*x0 + Tg*x1

    def inv(self, x):
        n = self.norm(x)
        assert n != 0
        ni = pow(n, self.q - 2, self.q)
        return self.smul(ni, self.conj(x))

    def kdet(self, x, y):
        q = self.q
        return (x[0] * y[1] - x[1] * y[0]) % q


def invariants(kk, Nu, n, M):
    """Return (A, B, C, t, s2) for the point of V_M given by (Nu, n)."""
    q = kk.q
    W = kk.sub(kk.mul(n, n), M)
    Nv = kk.smul(pow(4, q - 2, q), kk.mul(W, kk.inv(Nu)))
    A = (-kk.kdet(Nu, Nv)) % q
    B = kk.kdet(Nv, n) % q
    C = kk.kdet(Nu, n) % q
    w = kk.sub(kk.mul(n, kk.conj(n)), kk.smul(4, kk.mul(Nu, kk.conj(Nv))))
    t = kk.trace(w) * pow(2, q - 2, q) % q
    s2 = (A * A + B * C) % q
    return A, B, C, t, s2


def fit_and_check(kk, M, trials=200, seed=0):
    """Fit (alpha,beta) from 2 random points, check on the rest. Returns
    (alpha, beta, nok, nbad) or None if degenerate."""
    import random
    rnd = random.Random(seed)
    q = kk.q
    pts = []
    for _ in range(trials):
        Nu = (rnd.randrange(q), rnd.randrange(q))
        if kk.norm(Nu) == 0:
            continue
        n = (rnd.randrange(q), rnd.randrange(q))
        pts.append((Nu, n))
    vals = [invariants(kk, Nu, n, M) for Nu, n in pts]
    # find two points with distinct t^2 to fit
    sol = None
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            ti2, tj2 = vals[i][3] ** 2 % q, vals[j][3] ** 2 % q
            if ti2 != tj2:
                det = (ti2 - tj2) % q
                di = (ti2 - tj2) % q
                alpha = (vals[i][4] - vals[j][4]) * pow(di, q - 2, q) % q
                beta = (vals[i][4] - alpha * ti2) % q
                sol = (alpha, beta)
                break
        if sol:
            break
    if sol is None:
        return None
    alpha, beta = sol
    nok = nbad = 0
    for A, B, C, t, s2 in vals:
        if (alpha * t * t + beta) % q == s2:
            nok += 1
        else:
            nbad += 1
    return alpha, beta, nok, nbad


def model_constants(q):
    """Get (Tg, eta, M0, M1) from the repo model for prime q."""
    import oddq_norm_model as NM
    M = NM.build(q, verbose=False)
    F = M['F']
    fadd, fsub = M['fadd'], M['fsub']
    g2 = M['g2']
    tau = M['tau']
    h = (q + 1) // 2
    tau_K = F._pow(g2, h)
    # Tg = g2 + g2^q  (trace in K), as GF(q) element
    Tg_el = fadd(g2, F.frob1[g2])
    assert Tg_el < q, "Tg not in GF(q)?"
    Tg = Tg_el % q
    # eta = g2^{q+1}
    eta_el = F.mul(g2, F.frob1[g2])
    assert eta_el < q
    eta = eta_el % q
    # mu = tau*tau_K ; M = mu^2
    mu = F.mul(tau, tau_K)
    Msq = F.mul(mu, mu)
    assert F.frob2[Msq] == Msq, "M not in K"
    # split M in basis (1, g2): M1 = (M - M^q)/(g2 - g2^q)
    Dg = fsub(g2, F.frob1[g2])
    M1_el = F.mul(fsub(Msq, F.frob1[Msq]), F.inv(Dg))
    assert M1_el < q, "M1 not in GF(q)"
    M1 = M1_el % q
    M0 = fsub(Msq, F.mul(M1, g2))
    assert M0 < q, "M0 not in GF(q)"
    M0 = M0 % q
    return Tg, eta, M0, M1


def main():
    FITS = {5: (3, 1), 7: (3, 3), 11: (6, 10), 13: (2, 4),
            17: (3, 1), 19: (12, 13), 23: (19, 20)}
    for q in sorted(FITS):
        Tg, eta, M0, M1 = model_constants(q)
        kk = K(q, Tg, eta)
        M = (M0, M1)
        res = fit_and_check(kk, M)
        al, be, nok, nbad = res
        exp_a, exp_b = FITS[q]
        constraint = (M0 * Tg + 2 * M1 * eta) % q
        print(f"q={q}: Tg={Tg} eta={eta} M=({M0},{M1}) "
              f"fit=({al},{be}) expected=({exp_a},{exp_b}) "
              f"ok={nok} bad={nbad}  M0*Tg+2*M1*eta={constraint}")
        # genericity probe: perturb M by a non-square-multiple, see if law breaks
        for lam in [2, 3, 5]:
            if lam % q == 0:
                continue
            M2 = kk.smul(lam * lam % q, M)
            r2 = fit_and_check(kk, M2, trials=60, seed=7)
            if r2:
                print(f"   M*{lam}^2: fit=({r2[0]},{r2[1]}) ok={r2[2]} bad={r2[3]}")
            else:
                print(f"   M*{lam}^2: degenerate")


if __name__ == '__main__':
    main()
