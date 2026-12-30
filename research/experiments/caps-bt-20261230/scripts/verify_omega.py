#!/usr/bin/env python3
# verify_omega.py — independent stdlib-only verifier for the order-12
# derivation: omega, the d^-10 coefficient of T(d) (K8118 addendum).
#
# 18 gates, fail-closed, Decimal arithmetic only (no sympy/mpmath), prec 160.
# Independent re-encodings:
#   - e by its defining series, pi by Machin's formula
#   - loggamma by Stirling's series with hardcoded Bernoulli fractions
#   - the model coefficients al..om as integer polynomial coefficient lists
#     in e (transcribed from the published closed forms; denominators use the
#     (e-1)^(2k+1) binomial structure, checked against the derived expansion)
#   - the 30/34-piece EM piece table re-encoded from the README piece table
# Reads output/T_grid80.json (sha256-gated). Writes output/omega_verification.json.
#
# Gates:
#   V0a  Stirling loggamma self-checks: lg(z+1)-lg(z)-ln(z) at z=3456789.1234
#        (<1e-100) and z=12345.678 (<1e-85); lg(20) vs ln(19!) (<1e-20)
#   V0b  e series vs 70-digit literal (<1e-65); al..nu closed-form values vs
#        published decimal literals (transcription gates); T_grid80 sha256
#   V1   omega = num/(K*(e-1)^21) evaluated at 160 digits vs published
#        59-digit value (<=1e-55)
#   V2a  K = 2^29*3^6*5^2*7*11 exact; derived den expansion (embedded) ==
#        K*C(21,j)*(-1)^(21-j) element-wise (exact integers)
#   V2b  num: 23 coeffs, degree 22, constant term 0, content (gcd) 1
#   V3   independent Richardson omega_obs = 2*R11(2e6) - R11(1e6) from
#        T_grid80 (|omega_obs - omega| <= 1e-9), cross-check vs published
#        omega_obs literal
#   V4   psi channel vv(d) = (R11 - omega)*d in (0.60, 0.68) at d=1e5/1e6/2e6;
#        Richardson psi_obs in (0.60, 0.68)
#   V5   12-term residual: |R12| <= 3 + 2ulp, all 13 points (ulp = storage
#        quantum of the 80-digit grid)
#   V6   |R11 - omega| <= 3/d + 2ulp, all 13 points
#   V7a1 D11 = (L(m11) - Ls(d,10))*d^11 -> Lc[11] (gate 0.5, d=1e3..2e4)
#   V7a2 D12 = (L(m12) - Ls11)*d^12 bounded (315, 330), spread < 1
#   V7a3 D10 = (L(m10) - Ls10)*d^10 -> Lc[10] baseline (gate 0.5)
#   V7b1 D11p = (L(m11) - P30(m11))*d^11 -> -(1/12 - dN4) (|D11p + 1/12| < 0.01)
#   V7b2 D12p = (L(m12) - P34(m12))*d^12 bounded (|D12p| <= 0.3)
#   V7c  X = (P30(m11) - Ls10)*d^11 -> Lc[11] + 1/12 - dN4 (|X - target| <=
#        400/d; piece/series x^11 consistency, tail const ~323.6/d ~ Lcp30[12])
#   V8a  sensitivity linear structure: omega_no_m3 = omega - 2e*Lc11_m3 and
#        omega_m3_flip = omega - 4e*Lc11_m3 (<=1e-30; the exact 2E slope)
#   V8b  exclusion ratios |channel - omega| / |omega_obs - omega| >= 100
import json, math, os, sys, time, hashlib
from decimal import Decimal, getcontext

T0 = time.time()
PREC = 160
getcontext().prec = PREC
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RESULTS = []
FAILED = []
def gate(name, ok, detail=""):
    RESULTS.append({"gate": name, "pass": bool(ok), "detail": detail})
    if not ok:
        FAILED.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)

# ---------------- constants (published / derived) ----------------
K = 753404372582400
NUM = [-4887127005124608, 102629667107616768, -999824399104220672,
       5967093758867256832, -24179821873856211456, 69137847130546962944,
       -137560676937884465088, 166161529417195688640, -11817260278680421656,
       -468890329419147449096, 1249367140919833385466,
       -2040200181787699908674, 2442781856235280239345,
       -2257965249686605810101, 1639584069263771955688,
       -937144096675442223792, 418047736077495567630,
       -142783172734828021998, 36104586168901991030,
       -6374908160684857446, 702297473157840385,
       -36370997236634941, 0]
OMEGA_PUB = "-2.27346277876599696652632998538783162015381293226813245045497"
OMEGA_OBS_PUB = "-2.2734627786927"
# derived den expansion, K*(e-1)^21, leading (e^21) first (from dump_lc)
DEN_EXPANDED = [753404372582400, -15821491824230400, 158214918242304000,
                -1002027815534592000, 4509125169905664000,
                -15331025577679257600, 40882734873811353600,
                -87605860443881472000, 153310255776792576000,
                -221448147233144832000, 265737776679773798400,
                -265737776679773798400, 221448147233144832000,
                -153310255776792576000, 87605860443881472000,
                -40882734873811353600, 15331025577679257600,
                -4509125169905664000, 1002027815534592000,
                -158214918242304000, 15821491824230400, -753404372582400]
# L-series constants Lc[1..11] (60 significant digits, from dump_lc.py)
LC = {
    1: "0.645494176717331606096250501277252889636717325268849034066697",
    2: "1.00397406644989898414246475877747511016144690465806233426820",
    3: "1.63559491788210926154117971088838986659330603238344375292277",
    4: "2.75876862229381989600381038749025098421956429275085129593062",
    5: "4.77509711382320002037144757217467248257841965853265202953289",
    6: "8.42791358680071023857653063053281838393208368660868779336228",
    7: "15.1007478137001056694787599919598276140010296631529950935007",
    8: "27.3811454176388427066378991261410517255326634658606918350109",
    9: "50.1289445602273759241288294696801184158519317582568230758511",
    10: "92.5056248951313815217279537831508400728419644518254282747484",
    11: "171.838083797862218147346763651233325480480705493655163062294",
}
Lc11_M3 = "5.152476832789433196133790679420822158203e-5"
OM_NOM3 = "-2.273742896448919521141287319327370626385"
OM_FLIP = "-2.274023014131842075756244653266909632617"
T80_SHA = "04e338cd49aa45c9cc887f406f2e14ebe860395f3700438acadbd2e062e62eaa"
E_LIT = "2.7182818284590452353602874713526624977572470936999595749669676277240766303535476"
# published decimal literals for the closed forms (transcription gates)
PUB_CF = {
    "ta": ("-3.36385713194247249388836141150348", "1e-30"),
    "ga": ("-0.42776470816754817491668445448506", "1e-20"),
    "de": ("-0.52262215146613866343562", "1e-20"),
    "ep": ("-0.66352855145958506649914", "1e-20"),
    "ze": ("-0.86908514319250384158778038910289", "1e-28"),
    "th": ("-1.15993522550678400118770427248355765948063308", "1e-40"),
    "ka": ("-1.55239498006175997904047502554459166996820838", "1e-40"),
    "lm": ("-2.04026052554314301914941057459719404328022764", "1e-40"),
    "mu": ("-2.55004063345470054648221813844504344104031291", "1e-40"),
    "nu": ("-2.83896328494047554108565827924749380455494408", "1e-40"),
}
# closed forms: num = integer coeffs in e (leading first), den = dc*(e-1)^dp
CF = {
    "al": ([2, -2], 1, 0),
    "ta": ([-6, 15, -8], 2, 1),
    "ga": ([-4, 12, -19, 5, 0], 48, 3),
    "de": ([-24, 120, -278, 334, -167, 27, 0], 192, 5),
    "ep": ([-8848, 61936, -196408, 360200, -389773, 230747, -66615, 6961, 0],
            46080, 7),
    "ze": ([-55584, 500256, -2035936, 4914400, -7630290, 7648098, -4741637,
            1676925, -284261, 13069, 0], 184320, 9),
    "th": ([-44899136, 493890496, -2465087504, 7367675568, -14564858268,
            19692333108, -18072925859, 10758364321, -3722150894, 507017074,
            72490141, -23754167, 0], 92897280, 11),
    "ka": ([-293170560, 3811217280, -22587478048, 80630541728, -192404777368,
            320424930744, -374459275014, 296484514830, -140438800327,
            18462571979, 21628788644, -14906699596, 4095002465, -441379237,
            0], 371589120, 13),
    "lm": ([-233512806656, 3502692099840, -24069114534400, 100094786250240,
            -279718579851744, 549045787470880, -761255921351280, 712666463103120,
            -365473064677873, -55864891424993, 280161692211627,
            -256906710755685, 133351694107565, -42434978210787, 7760302317097,
            -628979079751, 0], 178362777600, 15),
    "mu": ([-1572728166912, 26736378837504, -209174733579008, 994698427126528,
            -3190302865822400, 7200976563035840, -11436056320532992,
            11904717786102272, -5311731225159962, -6430590831701318,
            16343844530767231, -18637877401842735, 13925976023627511,
            -7273598226525831, 2652265061124173, -647224608135709,
            95352810093143, -6430855471335, 0], 713451110400, 17),
    "nu": ([-708186493502464, 13455543376546816, -118150778397382400,
            633154540866327808, -2296104029507550848, 5866466575723916160,
            -10480258751539116000, 11795876521224055200, -3371817026535928980,
            -17091280031219582980, 42161357786961070693, -58143513367056532127,
            56480542977640061456, -40858257509753512008, 22284917516684987330,
            -9082469624725686174, 2690139210768049276, -548174435577053116,
            68843890873198145, -4022569991700187, 0], 188351093145600, 19),
    "om": (NUM, K, 21),
}
# EM piece table (independent re-encoding of the README piece table).
# ("D", s, cn, cd, p, j): s*cn/cd*(d-1)^p*(1/A0^j - 1/Bp^j)
# ("M", s, cn, cd, p, j): s*cn/cd*(d-1)^p*(1/Bm^j - 1/(A0-1)^j)
PIECES = [
    ("M", 1, 1, 2, 1, 1), ("M", -1, 1, 12, 1, 2), ("D", -1, 1, 2, 2, 1),
    ("D", -1, 1, 4, 2, 2), ("D", 1, 1, 6, 3, 2), ("D", 1, 1, 6, 3, 3),
    ("D", -1, 1, 12, 4, 3), ("D", 1, 1, 20, 5, 4), ("D", -1, 1, 12, 2, 3),
    ("D", -1, 1, 8, 4, 4), ("D", -1, 1, 30, 6, 5), ("D", 1, 1, 12, 3, 4),
    ("D", 1, 1, 10, 5, 5), ("D", 1, 1, 42, 7, 6), ("D", -1, 1, 12, 4, 5),
    ("D", -1, 1, 12, 6, 6), ("D", -1, 1, 56, 8, 7), ("D", 1, 1, 12, 5, 6),
    ("D", 1, 1, 14, 7, 7), ("D", 1, 1, 72, 9, 8), ("M", 1, 1, 120, 1, 4),
    ("D", -1, 1, 12, 6, 7), ("D", -1, 1, 16, 8, 8), ("D", -1, 1, 90, 10, 9),
    ("D", 1, 1, 60, 2, 5), ("D", 1, 1, 12, 7, 8), ("D", 1, 1, 18, 9, 9),
    ("D", 1, 1, 110, 11, 10), ("D", -1, 1, 36, 3, 6),
    # NEW4 (x^11 order): S8 B2, S10 boundary, S12 integral, j=3 m=3
    ("D", -1, 1, 12, 8, 9), ("D", -1, 1, 20, 10, 10), ("D", -1, 1, 132, 12, 11),
    ("D", 1, 1, 24, 4, 7),
]
assert len(PIECES) == 33  # + the u-series piece = 34
BERN = [(2, 1, 6), (4, -1, 30), (6, 1, 42), (8, -1, 30), (10, 5, 66),
        (12, -691, 2730), (14, 7, 6), (16, -3617, 510), (18, 43867, 798),
        (20, -174611, 330), (22, 854513, 138), (24, -236364091, 2730)]

# ---------------- basic Decimal machinery ----------------
def e_series():
    acc = Decimal(0); term = Decimal(1); k = 0
    while True:
        acc += term
        k += 1
        term = term / k
        if term < Decimal("1e-155"):
            break
    return acc

def atan_inv(x):
    x = Decimal(x); x2 = x*x
    acc = Decimal(0); term = Decimal(1)/x; k = 0; sgn = 1
    while True:
        acc += sgn*term/(2*k+1)
        term /= x2; k += 1; sgn = -sgn
        if term/(2*k+1) < Decimal("1e-155"):
            break
    return acc

def dpoly(coeffs, x):
    acc = Decimal(0)
    for c in coeffs:
        acc = acc*x + Decimal(c)
    return acc

E = e_series()
PI = Decimal(16)*atan_inv(5) - Decimal(4)*atan_inv(239)
HALF_LN_2PI = (Decimal(2)*PI).ln()/2
EM1 = E - 1

def loggamma(z):
    acc = (z - Decimal("0.5"))*z.ln() - z + HALF_LN_2PI
    zpow = z
    for (n, pn, pd) in BERN:
        c = Decimal(pn)/(Decimal(pd)*n*(n-1))
        acc += c/zpow
        zpow *= z*z
        if abs(c/zpow) < Decimal("1e-150"):
            break
    return acc

def L_gamma(d, t):
    N = (d-1)*t; n = (d-1)*(t-1)
    return (loggamma(N+1) - loggamma(N-t+1)
            - loggamma(n+1) + loggamma(n-t+1))

def coeff(name):
    num, dc, dp = CF[name]
    den = Decimal(dc) * EM1**dp
    return dpoly(num, E)/den

# ---------------- V0a: loggamma self-checks ----------------
z = Decimal("3456789.1234")
d1 = loggamma(z+1) - loggamma(z) - z.ln()
z = Decimal("12345.678")
d2 = loggamma(z+1) - loggamma(z) - z.ln()
d3 = loggamma(Decimal(20)) - Decimal(math.factorial(19)).ln()
gate("V0a", abs(d1) < Decimal("1e-100") and abs(d2) < Decimal("1e-85")
     and abs(d3) < Decimal("1e-20"),
     f"lg(z+1)-lg(z)-ln z: {float(d1):.2e}/{float(d2):.2e}, "
     f"lg(20)-ln(19!): {float(d3):.2e}")

# ---------------- V0b: e literal + closed-form transcription gates --------
de_ = abs(E - Decimal(E_LIT))
cfs = {k: coeff(k) for k in CF}
bad = [k for k, (lit, tol) in PUB_CF.items()
       if abs(cfs[k] - Decimal(lit)) > Decimal(tol)]
gate("V0b", de_ < Decimal("1e-65") and not bad,
     f"|e - lit| = {float(de_):.2e}; cf transcription "
     f"{'OK (10 coeffs)' if not bad else 'FAIL ' + ','.join(bad)}")

# T_grid80 integrity
with open(os.path.join(HERE, "output", "T_grid80.json"), "rb") as fh:
    t80_raw = fh.read()
t80_sha = hashlib.sha256(t80_raw).hexdigest()
TG = json.loads(t80_raw)
gate("V0b2", t80_sha == T80_SHA, f"T_grid80 sha256 {t80_sha[:16]}...")

# ---------------- V1: omega fraction vs published ----------------
om = cfs["om"]
dv = abs(om - Decimal(OMEGA_PUB))
gate("V1", dv <= Decimal("1e-55"),
     f"|num/(K*(e-1)^21) - pub| = {float(dv):.2e}")

# ---------------- V2a: den structure ----------------
ok2a = (2**29 * 3**6 * 5**2 * 7 * 11 == K)
binom_den = [K * math.comb(21, j) * (-1)**(21-j) for j in range(21, -1, -1)]
ok2a = ok2a and (DEN_EXPANDED == binom_den) and len(DEN_EXPANDED) == 22
gate("V2a", ok2a, "K = 2^29*3^6*5^2*7*11; den == K*(e-1)^21 binomial "
     "expansion (22 ints, exact)")

# ---------------- V2b: num shape ----------------
g = 0
for c in NUM:
    g = math.gcd(g, abs(c))
ok2b = (len(NUM) == 23 and NUM[0] != 0 and NUM[-1] == 0 and g == 1)
gate("V2b", ok2b, f"num: 23 coeffs, deg 22, const 0, content {g}")

# ---------------- model + T_grid80 fits (V3..V6) ----------------
al, ta, ga, de = cfs["al"], cfs["ta"], cfs["ga"], cfs["de"]
ep, ze, th, ka, lm = cfs["ep"], cfs["ze"], cfs["th"], cfs["ka"], cfs["lm"]
mu, nu = cfs["mu"], cfs["nu"]
LCd = {k: Decimal(v) for k, v in LC.items()}

def model(d, terms):
    x = Decimal(1)/d
    m = al*d + ta + ga*x + de*x*x + ep*x**3 + ze*x**4 + th*x**5 + ka*x**6 \
        + lm*x**7 + mu*x**8
    if terms >= 11:
        m += nu*x**9
    if terms >= 12:
        m += om*x**10
    return m

R11s, R12s, vv, rr = {}, {}, {}, {}
ok5, ok6, worst12, worst11 = True, True, Decimal(0), Decimal(0)
for ks, s in TG.items():
    d = Decimal(ks); T = Decimal(s)
    nfrac = len(s.split(".")[1])
    ulp = Decimal(10)**(-nfrac)
    m11 = model(d, 11); m12 = model(d, 12)
    R12 = (T - m12)*d**11
    R11 = (T - m11)*d**10
    R11s[ks] = R11; R12s[ks] = R12
    ok5 = ok5 and abs(R12) <= 3 + 2*ulp*d**11
    ok6 = ok6 and abs(R11 - om) <= 3/d + 2*ulp*d**10
    worst12 = max(worst12, abs(R12) - 2*ulp*d**11)
    worst11 = max(worst11, abs(R11 - om) - 2*ulp*d**10)
    if ks in ("100000", "1000000", "2000000"):
        vv[ks] = (R11 - om)*d
        rr[ks] = R11
gate("V5", ok5, "12-term residual |R12| <= 3 + 2ulp all 13 pts "
     f"(worst tight part {float(worst12):.4f})")
gate("V6", ok6, "11-term |R11 - om| <= 3/d + 2ulp all 13 pts "
     f"(worst tight part {float(worst11):.4f})")

# V3: independent Richardson
om_obs = 2*rr["2000000"] - rr["1000000"]
dvo = abs(om_obs - om)
gate("V3", dvo <= Decimal("1e-9")
     and abs(om_obs - Decimal(OMEGA_OBS_PUB)) <= Decimal("1e-9"),
     f"omega_obs = {float(om_obs):.13f}, |omega_obs - om| = {float(dvo):.2e}")

# V4: psi channel
psis = [vv[k] for k in ("100000", "1000000", "2000000")]
psi_obs = 2*vv["2000000"] - vv["1000000"]
gate("V4", all(Decimal("0.60") < p < Decimal("0.68") for p in psis)
     and Decimal("0.60") < psi_obs < Decimal("0.68"),
     "psi = " + "/".join(f"{float(p):.5f}" for p in psis)
     + f", psi_obs = {float(psi_obs):.5f}")

# ---------------- V7: exact-L checks (Stirling) ----------------
def Ls(d, kmax):
    x = Decimal(1)/d
    acc = Decimal(1)
    for k in range(1, kmax+1):
        acc += LCd[k]*x**k
    return acc

def pieces_eval(d, t, npieces, uterms):
    dm1 = d - 1
    A0 = (d-2)*(t-1); A0m1 = A0 - 1
    Bm = dm1*(t-1); Bp = Bm + 1
    u = t/A0m1
    acc = Decimal(0)
    sgn = 1
    uk = u
    for k in range(1, uterms+1):        # u-series piece
        acc += dm1*sgn*uk/k
        uk *= u; sgn = -sgn
    for (typ, s, cn, cd, p, j) in PIECES[:npieces]:
        if typ == "D":
            diff = A0**(-j) - Bp**(-j)
        else:
            diff = Bm**(-j) - A0m1**(-j)
        acc += Decimal(s*cn)/cd * dm1**p * diff
    return acc

DV = [Decimal(1000), Decimal(2000), Decimal(5000), Decimal(20000)]
D10s, D11s, D12s, D11ps, D12ps, Xs = [], [], [], [], [], []
for d in DV:
    m10 = model(d, 10); m11 = model(d, 11); m12 = model(d, 12)
    D10 = (L_gamma(d, m10) - Ls(d, 9))*d**10
    D11 = (L_gamma(d, m11) - Ls(d, 10))*d**11
    D12 = (L_gamma(d, m12) - Ls(d, 11))*d**12
    P30 = pieces_eval(d, m11, 29, 11)
    P34 = pieces_eval(d, m12, 33, 12)
    D11p = (L_gamma(d, m11) - P30)*d**11
    D12p = (L_gamma(d, m12) - P34)*d**12
    X = (P30 - Ls(d, 10))*d**11
    dN4 = (pieces_eval(d, m11, 33, 11) - P30)*d**11
    D10s.append(D10); D11s.append(D11); D12s.append(D12)
    D11ps.append(D11p); D12ps.append(D12p); Xs.append((X, dN4, d))

ok = all(abs(v - LCd[10]) < Decimal("0.5") for v in D10s)
gate("V7a3", ok, "D10 -> Lc[10] = " + "/".join(f"{float(v):.3f}" for v in D10s))
ok = all(abs(v - LCd[11]) < Decimal("0.5") for v in D11s)
gate("V7a1", ok, "D11 -> Lc[11] = " + "/".join(f"{float(v):.3f}" for v in D11s))
ok = all(Decimal(315) < v < Decimal(330) for v in D12s) and \
     (max(D12s) - min(D12s)) < 1
gate("V7a2", ok, "D12 = " + "/".join(f"{float(v):.2f}" for v in D12s)
     + f" (spread {float(max(D12s)-min(D12s)):.2f})")
ok = all(abs(v + Decimal(1)/12) < Decimal("0.01") for v in D11ps)
gate("V7b1", ok, "D11p = " + "/".join(f"{float(v):.5f}" for v in D11ps)
     + " -> -(1/12 - dN4)")
ok = all(abs(v) <= Decimal("0.3") for v in D12ps)
gate("V7b2", ok, "D12p = " + "/".join(f"{float(v):.4f}" for v in D12ps))
tgt = LCd[11] + Decimal(1)/12
ok, worst = True, 0.0
for (X, dN4, d) in Xs:
    e_ = abs(X - (tgt - dN4))
    if e_ > Decimal(400)/d:
        ok = False
    worst = max(worst, float(e_*d))
gate("V7c", ok, "X -> Lc11 + 1/12 - dN4, worst |err|*d = "
     f"{worst:.1f} (tol 400)")

# ---------------- V8: sensitivity channels ----------------
m3 = Decimal(Lc11_M3)
e1 = abs(Decimal(OM_NOM3) - (om - 2*E*m3))
e2 = abs(Decimal(OM_FLIP) - (om - 4*E*m3))
gate("V8a", e1 <= Decimal("1e-30") and e2 <= Decimal("1e-30"),
     f"|om_nom3 - (om - 2e*m3)| = {float(e1):.2e}, "
     f"|om_flip - (om - 4e*m3)| = {float(e2):.2e}")
r1 = float(abs(Decimal(OM_NOM3) - om)/abs(om_obs - om))
r2 = float(abs(Decimal(OM_FLIP) - om)/abs(om_obs - om))
gate("V8b", r1 >= 100 and r2 >= 100,
     f"exclusion ratios: no_m3 {r1:.1e}, flip {r2:.1e}")

# ---------------- report ----------------
all_pass = not FAILED
rep = {
    "verifier": "verify_omega.py (stdlib only, Decimal prec %d)" % PREC,
    "all_pass": all_pass,
    "n_gates": len(RESULTS),
    "failed": FAILED,
    "gates": RESULTS,
    "omega": str(om),
    "omega_obs": str(om_obs),
    "psi_obs": str(psi_obs),
    "runtime_s": round(time.time()-T0, 2),
}
with open(os.path.join(HERE, "output", "omega_verification.json"), "w") as fh:
    json.dump(rep, fh, indent=1)
print(f"\n{'ALL PASS' if all_pass else 'FAILED: ' + ','.join(FAILED)} "
      f"({len(RESULTS)} gates, {time.time()-T0:.1f}s)")
sys.exit(0 if all_pass else 1)
