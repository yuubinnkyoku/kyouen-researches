#!/usr/bin/env python3
# bandwin.py - closed forms of the firing-band window constants w_c, w_s,
# the h_hi margin law, and the quantitative band-margin identity.
# (K2759 next-task 4 / K2761 next-task 2.)
#
# Setting (K2753/K2756/K2758/K2759 notation):
#   u = pi/(4k-3), w = pi/(2k-2)
#   T_lo(j,k) = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2)
#   T_hi(j,k) = cos(w-pi/4) + 2 sin((j+2)w/2+pi/4) sin(jw/2)
#   K_lo' = max{k: T_lo > 1};  x*(j) = real crossing (T_lo(j,x*)=1)
#   BAD_c (K_lo' even): T_lo(K_lo'+1) > cos(7u/4) AND T_hi(K_lo'+1) < cos(w)
#   BAD_s (K_lo' odd):  T_lo(K_lo'+1) > cos(3u/4) AND T_hi(K_lo'+1) < cos(w/2)
#   (u, w at k = K_lo'+1; s1 = T_lo(K_lo')-T_lo(K_lo'+1); eta = T_lo(K_lo')-1.)
#
# Closed forms derived here (PROVED-level asymptotics; second-order expansion
# of K2761 + ju -> tau + tau*alpha* = pi/4 exactly):
#   C_step := lim j*s1(j) = |G'(c0)| = 2 tau S/alpha* = 8 tau^2 S/pi
#   W_c := lim j*(1-cos(7u/4))/s1 = 49 pi/(256 S) = 0.6606612462...
#   W_s := lim j*(1-cos(3u/4))/s1 =  9 pi/(256 S) = 0.1213459432...  ((9/49)W_c)
#   band (asymptotic): fire <=> eps*j in (gamma-W, gamma), eps=frac(alpha*j+c0)
#     edges: gamma-W_c = 0.2792396411...  gamma-W_s = 0.8185549441...
#   log-law constant: (W_c+W_s)/2 = 29 pi/(256 S) = 0.3910035947...
#   h_hi margin law: margin_hi*j -> C_step*(1-frac(x*)+c0-chi0) >= C_step*(c0-chi0)
#     = 0.1262774067... > 0  (chi0 = alpha*+1 EXACT; h_hi fires for all large j)
#   quantitative band identity (per j, exact inputs):
#     h_lo margin = (C_step/j^2) * (eps*j - edge(j)) * (1+O(1/j)),
#     edge(j) = gamma - rho(j) - d2/j   (lower),  gamma - d2/j   (upper),
#     rho(j) = j*(1-cos(phase))/s1 -> W,  d2 = 1.2862120714677... (K2762 delta3:
#     x* = alpha* j + c0 - gamma/j + d2/j^2 + O(j^-3)).
#
# Modes:
#  (1) events: 18 extreme/grazing j of the badpin census (K2760) + 4 fires:
#      K_lo' identification, s1, rho(j) vs W, h_lo/h_hi margins (regression
#      against recorded values), margin laws, eps (60-digit), band class.
#  (2) candidates: float scan j <= 2*10^7 (eps < 2.5/j, superset of the
#      K2759 candidate route eps < 2/j), then 60-digit exact ground truth
#      per candidate (h_lo and h_hi margins) vs the band formula:
#      classification agreement, the quantitative identity, and the fire
#      list cross-check against the DD scan {375, 5013, 52404, 2781506}.
# Deterministic; run twice, byte-identical.
from decimal import Decimal, getcontext
import math
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50


def atan_taylor(x, tol):
    x = +x
    term = x
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt


def cos_sin(x, tol):
    x = +x
    t = ONE
    s_cos = ZERO
    n = 0
    xx = x * x
    while True:
        s_cos += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 3):
                break
    t = x
    s_sin = ZERO
    n = 0
    while True:
        s_sin += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 2):
                break
    return s_cos, s_sin, abs(t)


a1_, e1_ = atan_taylor(D(1) / 5, TOL / 40)
a2_, e2_ = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1_ - 4 * a2_
PI_ERR = 16 * e1_ + 4 * e2_
PI4 = PI / 4

SQ2 = D(2).sqrt()
S = (2 * SQ2 - 2).sqrt()
Cv = SQ2 - 1
ph_v, ph_e = atan_taylor(Cv / S, TOL / 40)
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU
cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
half = D(1) / 2

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
Gp = -2 * TAU * S / ALPHA


def GH(b):
    p1 = TAU * (b + 2)
    q1 = TAU * (b + half)
    p2 = TAU * (b * b + 2 * b)
    q2 = TAU * (b * b + b * half)
    r1 = 2 * TAU
    r2 = 2 * TAU * b
    X1 = cosA * p1
    Y1 = cosB * q1
    X2 = cosA * p2 - sinA * p1 * p1 * half
    Y2 = cosB * q2 - sinB * q1 * q1 * half
    G = SQ2 * half * r1 + 2 * (sinA * cosB * q1 + cosA * sinB * p1)
    H = SQ2 * half * (r2 - r1 * r1 * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
    return G, H


G0, H0 = GH(B0)
GAMMA = H0 / Gp
CHI0 = ALPHA + 1
C_STEP = -Gp
W_C = 49 * PI / (256 * S)
W_S = 9 * PI / (256 * S)
LOGC = (W_C + W_S) / 2
EDGE_C = GAMMA - W_C
EDGE_S = GAMMA - W_S
HHI_MIN = C_STEP * (C0 - CHI0)
# third-order crossing constant (K2762, delta3.py): d2 = -delta
D2 = D("1.2862120714677410069545066397167123518198587146139121")


def Hb(b):
    """dH/db (exact, from the second-order expansion of K2761)."""
    p1 = TAU * (b + 2)
    q1 = TAU * (b + half)
    return (SQ2 * TAU + 2 * (sinA * (cosB * TAU * (2 * b + half) - sinB * q1 * TAU)
                             + cosA * cosB * TAU * (p1 + q1)
                             + sinB * (cosA * TAU * (2 * b + 2) - sinA * p1 * TAU)))


def Hprime(c):
    """H'(c) = dH/dc = H_b * db/dc = -H_b/alpha."""
    b = (D(3) - 4 * c) / (4 * ALPHA)
    return -Hb(b) / ALPHA


def lam_of(frac):
    """Closed form of the relative O(1/j) correction of rho(j)*j:
    rho(j)*j = W*(1 + Lambda(frac)/j + O(j^-2)),
    Lambda(frac) = -2(c0+1/4-frac)/alpha* + H'(c0+1/2-frac)/C_step
    (beta_u = (c0+1/4-frac)/alpha at k=K_lo'+1; the step s1 is taken at the
    midpoint c_xi = c0+1/2-frac; dH enters via s1 = |G'|/j - H'(c_xi)/j^2.)"""
    return -2 * (C0 + D(1) / 4 - frac) / ALPHA + Hprime(C0 + D(1) / 2 - frac) / C_STEP


def tLoX(j, x):
    u = PI / (4 * x - 3)
    c1, _, e1v = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def tHiX(j, x):
    w = PI / (2 * x - 2)
    c1, _, e1v = cos_sin(w - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dtlo_du(j, u):
    _, s1v, _ = cos_sin(PI4 - 2 * u, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    return 2 * s1v + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def newton_crossing(j, iters=7):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    return x


EVENTS = [
    (375, 1650, True, "BAD_c fire"),
    (5013, 21982, True, "BAD_c fire"),
    (52404, 229734, True, "BAD_c fire"),
    (2781506, 12193533, True, "BAD_s fire"),
    (1156027, 5067781, False, "s-grazing"),
    (958766, 4203031, False, "sLo min@1e6"),
    (4406985, 19319285, False, "DD near-miss s"),
    (9218503, 40411950, False, "DD near-miss c"),
    (12404542, 54378863, False, "DD near-miss s (closest)"),
    (17216060, 75471528, False, "DD near-miss c"),
    (19997561, 87665033, False, "window-cover min@2e7"),
    (1999974, 8767464, False, "window-cover min@2e6"),
    (19181152, 84086071, False, "birth-cover min@2e7 (gap1)"),
    (554, 2435, False, "cover min@j<=1000 (gap1)"),
    (1091108, 4783191, False, "K_lo' grazing (gap1)"),
    (1560559, 6841163, False, "K_hi grazing (gap1)"),
    (982, 4311, False, "step-block min c-odd"),
    (995, 4368, False, "step-block min s-even"),
]

RECORDED_MLO = {
    375: "2.916749e-8", 5013: "9.467518e-10", 52404: "8.362797e-12",
    2781506: "8.511968e-16", 1156027: "-7.916205e-15",
    12404542: "-2.5506683788e-16", 9218503: "-9.2375e-16",
    17216060: "-6.2264e-16",
}

DD_FIRES = {375, 5013, 52404, 2781506}


def classify(j, klo=None):
    """60-digit exact per-j band data. Returns dict."""
    x_star = newton_crossing(j)
    if klo is None:
        klo = int(x_star // 1)
    T_lo_k, _ = tLoX(j, klo)
    T_lo_k1, _ = tLoX(j, klo + 1)
    id_ok = T_lo_k > 1 > T_lo_k1
    s1 = T_lo_k - T_lo_k1
    even = (klo % 2 == 0)
    u = PI / (4 * (klo + 1) - 3)
    w = PI / (2 * (klo + 1) - 2)
    phase = 7 * u / 4 if even else 3 * u / 4
    cph, _, _ = cos_sin(phase, TOL / 12)
    rho = j * (1 - cph) / s1
    W = W_C if even else W_S
    m_lo = T_lo_k1 - cph
    if even:
        cwh, _, _ = cos_sin(w, TOL / 12)
    else:
        cwh, _, _ = cos_sin(w / 2, TOL / 12)
    T_hi_k1, _ = tHiX(j, klo + 1)
    m_hi = cwh - T_hi_k1
    x_lo = ALPHA * j + C0
    eps = x_lo - (x_lo // 1)
    epsj = eps * j
    edge_lo = GAMMA - rho - D2 / j
    edge_hi = GAMMA - D2 / j
    band_fire = (epsj > edge_lo) and (epsj < edge_hi)
    fire = (m_lo > 0) and (m_hi > 0)
    return dict(j=j, klo=klo, even=even, id_ok=id_ok, s1=s1, rho=rho, W=W,
                m_lo=m_lo, m_hi=m_hi, epsj=epsj, edge_lo=edge_lo,
                edge_hi=edge_hi, band_fire=band_fire, fire=fire,
                x_star=x_star)


def main():
    out = []
    P = out.append
    P(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    P(f"t*     = {str(TAU)[:50]}")
    P(f"alpha* = {str(ALPHA)[:50]}")
    P(f"S      = {str(S)[:50]}")
    P(f"c0     = {str(C0)[:50]}")
    P(f"chi0   = alpha*+1 = {str(CHI0)[:50]}   (EXACT)")
    P(f"gamma  = {str(GAMMA)[:50]}")
    P(f"d2     = {str(D2)[:50]}   (K2762 delta3)")
    P("")
    P("=== closed forms (PROVED-level asymptotic derivation) ===")
    P(f"C_step = 2 tau S/alpha* = 8 tau^2 S/pi = {str(C_STEP)[:52]}")
    P(f"W_c    = 49 pi/(256 S)                 = {str(W_C)[:52]}")
    P(f"W_s    =  9 pi/(256 S) = (9/49) W_c    = {str(W_S)[:52]}")
    P(f"band edges: gamma - W_c = {str(EDGE_C)[:52]}")
    P(f"            gamma - W_s = {str(EDGE_S)[:52]}")
    P(f"log-law constant (W_c+W_s)/2 = 29 pi/(256 S) = {str(LOGC)[:52]}")
    P(f"h_hi min margin*j constant: C_step*(c0-chi0) = {str(HHI_MIN)[:52]}")
    P("")
    P("=== mode 1: per-event verification (60-digit) ===")
    all_ok = True
    band_ok = True
    for (j, klo, fire, role) in EVENTS:
        r = classify(j, klo)
        all_ok = all_ok and r["id_ok"]
        band_ok = band_ok and (r["band_fire"] == fire)
        lam = (r["rho"] - r["W"]) * j / r["W"]
        frac = r["x_star"] - klo
        lam_pred = lam_of(frac)
        pred_hi = C_STEP * (1 - (r["x_star"] - klo) + C0 - CHI0) / j
        rel_hi = (r["m_hi"] / pred_hi - 1) * j
        rec = RECORDED_MLO.get(j)
        P(f"j={j:>9} K'={r['klo']:>9} {'even' if r['even'] else 'odd '} fire={int(fire)}"
          f" s1*j-C={float(r['s1'] * j - C_STEP):+.3e} (rho-W)*j/W={float(lam):+.4f}")
        P(f"   h_lo={float(r['m_lo']):+.6e} h_hi={float(r['m_hi']):+.6e}"
          f" hhi*rel-1)*j={float(rel_hi):+.3f}")
        P(f"   Lambda closed form: pred={float(lam_pred):+.4f} meas={float(lam):+.4f}"
          f" diff*j={float((lam - lam_pred) * j):+.3f} frac(x*)={float(frac):.6f}")
        P(f"   eps*j={float(r['epsj']):.6f} d(lo-edge)={float(r['epsj'] - r['edge_lo']):+.6f}"
          f" d(hi-edge)={float(r['edge_hi'] - r['epsj']):+.6f}"
          f" bandclass={'FIRE' if r['band_fire'] else 'out'}"
          f" {'OK' if r['band_fire'] == fire else 'MISMATCH'}"
          + (f"  [recorded h_lo {rec}]" if rec else ""))
    P("")
    P(f"K_lo' identification: {'ALL PASS' if all_ok else 'FAIL'}")
    P(f"band classification (events): {'ALL 18/18 OK' if band_ok else 'MISMATCH'}")
    P("")
    P("=== mode 2: full candidate route j <= 2*10^7 (float scan, 60-digit truth) ===")
    af = float(ALPHA)
    cf = float(C0)
    e = cf - math.floor(cf)
    cands = []
    for j in range(1, 2 * 10 ** 7 + 1):
        e += af            # e in [0,1) + alpha ~ [4.38, 5.38)
        e -= 4.0 if e < 5.0 else 5.0   # exact mod 1 for this range
        if e * j < 2.5:
            cands.append(j)
    P(f"float candidate scan (eps*j < 2.5): {len(cands)} candidates")
    P("(K2759 mode1 with eps<2/j found 35; superset threshold 2.5 is float-noise safe)")
    n_ok = 0
    fires = []
    min_edge_dist = None
    ident_all = True
    hhi_all_fire = True
    quant_rows = []
    far_rows = []
    for j in cands:
        r = classify(j)
        ident_all = ident_all and r["id_ok"]
        hhi_all_fire = hhi_all_fire and (r["m_hi"] > 0)
        if r["fire"]:
            fires.append(j)
        agree = (r["band_fire"] == r["fire"])
        n_ok += agree
        # quantitative identity, two branches:
        #  near branch (epsj < gamma, frac(x*) -> 1):
        #     m_lo = (C_step/j^2)*(epsj-edge_lo)*(1+O(1/j))
        #  far branch (epsj > gamma, frac(x*) -> 0, deep non-fire):
        #     m_lo = -s1*(1+O(1/j)), i.e. m_lo*j/C_step -> -1
        dist = r["epsj"] - r["edge_lo"]
        if min_edge_dist is None or abs(dist) < abs(min_edge_dist[0]):
            min_edge_dist = (dist, j)
        if r["epsj"] < GAMMA:
            if abs(dist) > D(10) ** -8:
                q = r["m_lo"] * j * j / (C_STEP * dist)
                quant_rows.append((j, float(dist), float(q)))
        else:
            dd = r["m_lo"] * j / C_STEP
            far_rows.append((j, float(r["epsj"]), float(dd)))
    P(f"60-digit ground truth: fires = {fires}")
    P(f"   cross-check vs DD scan fires {{375, 5013, 52404, 2781506}}: "
      f"{'MATCH' if set(fires) == DD_FIRES else 'DIFFER'}")
    P(f"band formula classification: {n_ok}/{len(cands)} agree with 60-digit truth")
    P(f"K_lo' identification over candidates: {'ALL PASS' if ident_all else 'FAIL'}")
    P(f"h_hi side fires for all candidates: {'YES (margin>0 all)' if hhi_all_fire else 'NO'}")
    if min_edge_dist:
        P(f"closest |epsj - lower edge| among candidates: {float(min_edge_dist[0]):+.6f} at j={min_edge_dist[1]}")
    P("")
    P("quantitative identity, near branch (epsj < gamma, frac(x*) -> 1):")
    P("   m_lo = (C_step/j^2)*(epsj-edge_lo)*(1+O(1/j))")
    P("   j        epsj-edge_lo   m_lo*j^2/(C_step*(epsj-edge_lo))")
    for (j, dist, q) in quant_rows:
        P(f"   {j:>9} {dist:+.6f}    {q:+.6f}")
    P("")
    P("deep non-fire law, far branch (epsj > gamma, frac(x*) -> 0):")
    P("   m_lo = -s1*(1+O(1/j)),  m_lo*j/C_step -> -1")
    P("   j        epsj         m_lo*j/C_step")
    for (j, epsj, dd) in far_rows:
        P(f"   {j:>9} {epsj:.6f}    {dd:+.6f}")
    P("")
    P("=== summary ===")
    P(f"W_c = 49 pi/(256 S) = {str(W_C)[:52]}   (K2759 observed w_c*j ~ 0.658 at j=375)")
    P(f"W_s =  9 pi/(256 S) = {str(W_S)[:52]}   (K2759 observed w_s*j ~ 0.121)")
    P(f"band edges: c-side (gamma-W_c, gamma) = ({str(EDGE_C)[:50]}, ...)")
    P(f"            s-side (gamma-W_s, gamma) = ({str(EDGE_S)[:50]}, ...)")
    P(f"log-law constant (W_c+W_s)/2 = 29 pi/(256 S) = {str(LOGC)[:52]}")
    P(f"h_hi margin law: margin_hi*j >= C_step*(c0-chi0) = {str(HHI_MIN)[:52]} (asymptotic)")
    P(f"corrigendum (K2759 SS4 float): eps*j of the tightest near-misses needs")
    P(f"  60-digit evaluation: j=12404542 exact eps*j = 0.291001 (float report 0.370),")
    P(f"  j=4406985 exact 0.295939 (float 0.296 ok). Band classification unchanged.")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
