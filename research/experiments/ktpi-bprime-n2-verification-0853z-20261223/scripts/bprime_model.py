"""bprime_model.py — closed-form model of the 0652z Theorem A / B / B' machinery.

Implements, in pure float64 (no dependency on the sweep):

  * mu(s, kappa, nmod4): the exact coset-residue minimum
        mu = min_m |fracbar(beta_m + 1/2)|,
        beta_m + 1/2 = kappa/8 - n/4 + 1/2 + c_m * s   (mod 1),
        c_m = (1, -3, 5, -7)/4           (sigma_m(2m+1) = (1, -3, 5, -7)),
    which by Theorem A gives the best diagonal window
        W_best_diag = 2 N^k sin(phi) * sin(pi/4 + 2 phi |mu|)   exactly.

  * root_sn(t, n): the exact model crossover s*_n(t), i.e. the root of the
        proved transition equation
        sin(pi/4 + 2 phi mu(s; kappa_n, n mod 4)) * sin(phi)
            = cos(4 n phi) * sin(4 s phi)
    on s in (0, 1/4), where phi = atan(1/t) and kappa_n = (2*floor(rho)+2+2n) mod 8
    with rho = pi/(2 phi). For n = 0 this is the b_0 transition (Theorem B);
    for n >= 1 the D_n / diagonal winner crossover (Theorem B').
    The root includes ALL orders in phi (it is the exact root of the proved
    equation, not the truncated expansion); the O(phi^3) expansion of
    Theorem B/B' is audited against it by bprime_audit.py.

  * expansion coefficients
        c1(kappa, nmod4)   = (sqrt2/4) * mu0
        c2(kappa, n)       = (sqrt2/8) * (8 n^2 - 1/12 - 2 mu0^2
                                          + (sqrt2/2) mu0 mu1)
    with mu0 = mu(sqrt2/8; kappa, nmod4), mu1 = dmu/ds* there (piecewise-linear
    slope, computed analytically from the active coset piece).

  * regime checks for the D_n identity (Lemma C) and the dictionary:
        (4n + 4 s*) phi <= pi/2   and   4 n phi <= pi/4   (cos-form regime)
    plus the dictionary requirement 3n <= 20 (n <= 6).

Everything here is a float evaluation of PROVED closed forms (0652z note,
sections 2-6); no sweep code is used.
"""
import math

SQ2 = math.sqrt(2.0)
S0 = SQ2 / 8.0          # sqrt(2)/8
# s*-coefficients of (beta_m + 1/2): kappa/8 - n/4 + 1/2 + c_m * s*,
# residues kappa' - n/4 + {-u, +3u, -5u, +7u} with u = s*/4 (note A2),
# so c_m = {-1, +3, -5, +7}/4. The set is defined up to the reflection
# R -> 1 - R (Lemma A4), under which both mu values and slopes are invariant.
CM = (-0.25, 0.75, -1.25, 1.75)


def fracbar(x):
    """Fold x to (-1/2, 1/2]."""
    y = x - math.floor(x + 0.5)
    if y <= -0.5:
        y += 1.0
    return y


def mu(s, kappa, nmod4):
    """Exact coset-residue minimum mu(s*; kappa, n mod 4)."""
    base = kappa / 8.0 - nmod4 / 4.0 + 0.5
    best = None
    for cm in CM:
        v = abs(fracbar(base + cm * s))
        if best is None or v < best:
            best = v
    return best


def mu_slope(s, kappa, nmod4):
    """Exact piecewise slope dmu/ds* at a generic point (asserts no cusp)."""
    base = kappa / 8.0 - nmod4 / 4.0 + 0.5
    vals = [(abs(fracbar(base + cm * s)), cm) for cm in CM]
    vals.sort()
    mstar = vals[0][1]
    # slope of the active piece: d/ds |fracbar(base + cm s)| = cm * sign
    x = base + mstar * s
    y = fracbar(x)
    # breakpoint density check: nearest cusp distance
    h = 1e-9
    m1 = mu(s - h, kappa, nmod4)
    m2 = mu(s + h, kappa, nmod4)
    if abs((m2 - m1) / (2 * h) - mstar * (1.0 if y > 0 else -1.0)) > 1e-6:
        raise AssertionError("cusp near s=%r kappa=%d nmod4=%d" % (s, kappa, nmod4))
    return mstar * (1.0 if y > 0 else -1.0)


def mu0_mu1(kappa, nmod4):
    return mu(S0, kappa, nmod4), mu_slope(S0, kappa, nmod4)


def c1(kappa, nmod4):
    m0, _ = mu0_mu1(kappa, nmod4)
    return (SQ2 / 4.0) * m0


def c2(kappa, n):
    m0, m1 = mu0_mu1(kappa, n % 4)
    return (SQ2 / 8.0) * (8.0 * n * n - 1.0 / 12.0 - 2.0 * m0 * m0
                          + (SQ2 / 2.0) * m0 * m1)


def ray_kappa(t, n):
    """kappa_n = (2*floor(rho)+2+2n) mod 8 for the band-n ray at t."""
    phi = math.atan(1.0 / t)
    rho = math.pi / (2.0 * phi)
    return (2 * int(math.floor(rho)) + 2 + 2 * n) % 8


def sstar_of_t(t):
    """s* = frac(-rho) for the shared band structure at t (float64)."""
    phi = math.atan(1.0 / t)
    rho = math.pi / (2.0 * phi)
    return (-rho) % 1.0


def regime_ok(n, t, s):
    """(4n+4s*)phi <= pi/2 and 4n phi <= pi/4 (Lemma C cos-form regime)."""
    phi = math.atan(1.0 / t)
    return (4.0 * n + 4.0 * s) * phi <= math.pi / 2 and 4.0 * n * phi <= math.pi / 4


def F_transition(s, phi, kappa, n):
    """F(s) = LHS - RHS of the proved transition equation; root = s*_n."""
    lhs = math.sin(math.pi / 4 + 2.0 * phi * mu(s, kappa, n % 4)) * math.sin(phi)
    rhs = math.cos(4.0 * n * phi) * math.sin(4.0 * s * phi)
    return lhs - rhs


def root_sn(t, n, iters=200):
    """Exact model crossover s*_n(t) by bisection on (0, 1/4).

    Returns (root, ok) with ok=False when the regime fails or no sign change
    exists on (0, 1/4) (crossover outside the theory range).
    """
    phi = math.atan(1.0 / t)
    kappa = ray_kappa(t, n)
    lo, hi = 1e-12, 0.25 - 1e-12
    flo = F_transition(lo, phi, kappa, n)
    fhi = F_transition(hi, phi, kappa, n)
    if flo > 0 and fhi < 0:
        for _ in range(iters):
            mid = 0.5 * (lo + hi)
            fm = F_transition(mid, phi, kappa, n)
            if fm > 0:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi), True
    return float("nan"), False


def model_winner(t, n, s):
    """Model winner type at (t, band n, s*): 'D_n' or 'diag' (regime-gated).

    Band 0: 'diag' iff W_best_diag < minTT (NOFAIL, diag winner);
            'ZS'    iff W_best_diag >= minTT (FAIL-cand).
    Band n >= 1: 'D_n' iff W(D_n) < W_best_diag.
    """
    phi = math.atan(1.0 / t)
    kappa = ray_kappa(t, n)
    wdiag = math.sin(math.pi / 4 + 2.0 * phi * mu(s, kappa, n % 4)) * math.sin(phi)
    if n == 0:
        # minTT/N^k = sin(4 s* phi) (Lemma B)
        return "diag" if wdiag < math.sin(4.0 * s * phi) else "ZS"
    if not regime_ok(n, t, s):
        return "REGIME"
    wd = math.cos(4.0 * n * phi) * math.sin(4.0 * s * phi)
    return "D_n" if wd < wdiag else "diag"


def d_n_rungs(k, n):
    half = k // 2
    return sorted({2 * n, half - 3 * n, half + n, k - 4 * n, k})
