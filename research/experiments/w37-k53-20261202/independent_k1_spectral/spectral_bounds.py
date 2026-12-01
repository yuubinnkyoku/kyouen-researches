"""Fast spectral/theta certificates for alpha(H), H = 343-vertex chart of W(3,7).

No iterative SDP (343x343 eigh costs 6.5 s on this box); instead:
  * exact spectrum of H and of G1 = {t != 0} (294 vertices), ratio bounds;
  * explicit Lovasz-theta dual certificates C = tI - J + Y >= 0 (verified from the
    spectral decomposition; Y supported on E, zero diagonal);
  * polynomial-family dual optimisation (a restricted theta dual) by a small LP;
  * alpha lower-bound witness (32) checked against the board file;
  * calibration q=3,5.
"""
import itertools, json, time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOARD = ROOT / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"
T0 = time.time()


def log(*a):
    print(*a, flush=True)


def spec_of(A):
    ev = np.linalg.eigvalsh(A)
    r = np.round(ev, 7)
    d = {}
    for v in r:
        d[float(v)] = d.get(float(v), 0) + 1
    return ev, {k: d[k] for k in sorted(d, reverse=True)}


def load_board(path):
    with open(path) as f:
        np_, nl = map(int, f.readline().split())
        lines = [list(map(int, f.readline().split())) for _ in range(nl)]
    assert len(lines) == nl == 400 and np_ == 400
    return lines


def graph_from_lines(lines, pts, n):
    idx = {p: i for i, p in enumerate(pts)}
    A = np.zeros((n, n))
    for line in lines:
        sub = [p for p in line if p in idx]
        for a in range(len(sub)):
            for b in range(a + 1, len(sub)):
                i, j = idx[sub[a]], idx[sub[b]]
                A[i, j] = A[j, i] = 1.0
    return A


LINES = load_board(BOARD)
perp0 = set()
for line in LINES:
    if 0 in line:
        perp0 |= set(line)
HP = [p for p in range(400) if p not in perp0]
N = len(HP)
A = graph_from_lines(LINES, HP, N)
deg = A.sum(1)
log("H: |V|=%d degree=%s edges=%d chart==0..342: %s" % (N, sorted(set(deg.tolist())), int(A.sum() // 2), HP == list(range(343))))
ev, spec = spec_of(A)
log("spectrum(H) =", spec, " trace=%.6f" % ev.sum(), " sum lam = %.3f" % ev.sum())

res = {"H": {"n": N, "degree": int(deg[0]), "spectrum": {str(k): spec[k] for k in spec}}}

# ---------------- witness alpha(H) >= 32, K(1) >= 33 on the board
seed = sorted(int(x) for x in (HERE.parent / "independent_k1_lb" / "seed32.txt").read_text().split())
ok = all(A[a, b] == 0 for i, a in enumerate(seed) for b in seed[i + 1:])
bids = [HP[v] for v in seed]
S32 = set(bids)
nline2 = sum(1 for L in LINES if sum(p in S32 for p in L) >= 2)
K1 = set(bids) | {0}
nline2_33 = sum(1 for L in LINES if sum(p in K1 for p in L) >= 2)
log("witness: |S|=%d independent in H: %s ; board lines with 2 pts: %d" % (len(seed), ok, nline2))
log("K(1) witness {0} u S : 33 points, lines with 2 pts = %d" % nline2_33)
log("board ids:", bids)
res["witness"] = {"H_indices": seed, "board_ids": bids, "independent": bool(ok),
                  "lines_two_points": nline2, "K1_size": 33, "K1_lines_two_points": nline2_33}

# ---------------- theta dual certificates (closed form from the spectrum)
J = np.ones((N, N))
lam = {k: spec[k] for k in spec}
lam_min = min(k for k in spec if k < 0)
d = int(deg[0])
n = N


def dual_cert(t, poly_coeffs, name):
    """C = t I - J + q(A) - kappa I with q(0)=0 ; kappa = diag(q(A)) = (1/n) sum m_lam q(lam).
    Returns eigenvalues of C on each eigenspace of A (closed form) and PSD flag."""
    def q(x):
        return sum(c * x ** k for k, c in enumerate(poly_coeffs, start=1))
    kappa = sum(m * q(l) for l, m in spec.items()) / n
    vals = {}
    vals[t - kappa - n + q(d)] = 1                      # trivial eigenspace (J acts as n)
    for l, m in spec.items():
        if l != d:
            vals[t - kappa + q(l)] = vals.get(t - kappa + q(l), 0) + m
    mn = min(vals)
    log("  [%s] t=%.6f  eig_min(C)=%.3e  certificate PSD: %s" % (name, t, mn, mn > -1e-9))
    log("      C spectrum:", {round(k, 6): vals[k] for k in sorted(vals)})
    return {"t": t, "coeffs": poly_coeffs, "kappa": kappa, "min_eig": mn, "psd": bool(mn > -1e-9),
            "spectrum": {str(round(k, 6)): vals[k] for k in sorted(vals)}}


log("\n--- theta(H) <= 49 : explicit Hoffman-type dual certificate")
certH = dual_cert(49.0, [49.0 / 8.0], "C=49I-J+(49/8)A")

log("\n--- theta(complement H) <= 2401/301 : Hoffman certificate on the complement")
Ac_spec = {294.0: 1, -7.0: 168, 0.0: 48, 7.0: 126}
tc, cc = 2401.0 / 301.0, (2401.0 / 301.0) / 7.0
# check the closed form directly on the complement's spectrum
vals = {tc - 343.0 + 294.0 * cc: 1}
for l, m in Ac_spec.items():
    if l != 294.0:
        vals[tc + cc * l] = vals.get(tc + cc * l, 0) + m
log("  complement spectrum:", {k: Ac_spec[k] for k in sorted(Ac_spec, reverse=True)})
log("  [theta(compl H)<=%.6f] eig_min=%.3e PSD=%s  spectrum=%s" %
    (tc, min(vals), min(vals) > -1e-12, {round(k, 6): vals[k] for k in sorted(vals)}))
res["cert_theta_H_le_49"] = certH
res["cert_theta_compH_le"] = {"t": tc, "c": cc, "min_eig": min(vals), "psd": min(vals) > -1e-12,
                              "complement_spectrum": {str(k): Ac_spec[k] for k in sorted(Ac_spec, reverse=True)}}
res["theta_product_inequality"] = {"theta_H_ge": n / tc, "note": "theta(G)theta(comp G)>=n, theta(comp H)<=2401/301"}
log("  => theta(H) >= 343/(2401/301) = %.6f" % (n / tc))

# ---------------- polynomial-family dual LP: best theta upper bound in {q(A)} family
log("\n--- restricted theta dual, Y = q(A) (deg<=3), LP over (t, c1..c3)")


def lp_theta(mults, d, n, deg=3, tmin=0.0):
    # variables: t, c1..cdeg.  q(x)=sum c_k x^k
    # constraints: t - kappa + q(lam) >= 0 (lam != d),  t - kappa - n + q(d) >= 0
    # kappa = (1/n) sum_lam m_lam q(lam)
    from scipy.optimize import linprog
    lams = list(mults)
    c = np.zeros(deg + 1)
    c[0] = 1.0
    Aub, bub = [], []
    for l in lams:
        if l == d:
            continue
        # t + sum_k c_k (l^k - mean_k) >= 0,  mean_k = (1/n) sum m l^k
        row = np.zeros(deg + 1)
        row[0] = -1.0
        for k in range(1, deg + 1):
            mean_k = sum(m * ll ** k for ll, m in mults.items()) / n
            row[k] = -(l ** k - mean_k)
        Aub.append(row); bub.append(0.0)
    row = np.zeros(deg + 1)
    row[0] = -1.0
    for k in range(1, deg + 1):
        mean_k = sum(m * ll ** k for ll, m in mults.items()) / n
        row[k] = -(d ** k - mean_k)
    # t - kappa + q(d) >= n
    r = np.zeros(deg + 1); r[0] = 1.0
    for k in range(1, deg + 1):
        mean_k = sum(m * ll ** k for ll, m in mults.items()) / n
        r[k] = d ** k - mean_k
    Aub.append(-r); bub.append(-float(n))
    rl = linprog(c, A_ub=np.array(Aub), b_ub=np.array(bub), bounds=[(0, None)] + [(None, None)] * deg,
                 method="highs")
    return rl


for deg in (1,):
    rl = lp_theta(lam, d, n, deg=deg)
    if rl.status == 0:
        log("  deg=%d : best t = %.6f   coeffs=%s" % (deg, rl.fun, np.round(rl.x[1:], 6)))
        res.setdefault("lp_poly_theta", {})[str(deg)] = {"t": float(rl.fun), "coeffs": rl.x[1:].tolist()}

# ---------------- G1 = {t != 0}: 294 vertices
def canon(v, q=7):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError


P7 = sorted({canon(v) for v in itertools.product(range(7), repeat=4) if any(v)})
assert len(P7) == 400
coords = np.array([P7[p] for p in HP], dtype=int)
assert all(c[2] != 0 for c in coords)  # H = {x3 != 0}
inv3 = np.array([pow(int(c[2]), -1, 7) for c in coords])
tvals = (coords[:, 0] * inv3) % 7  # affine coordinate t = x1/x3
log("\ncoordinate check: #(t=0 in H) = %d, #(t!=0) = %d" % (int((tvals == 0).sum()), int((tvals != 0).sum())))
sel = np.where(tvals != 0)[0]
A1 = A[np.ix_(sel, sel)]
d1 = A1.sum(1)
ev1, sp1 = spec_of(A1)
lm = ev1[0]
hoff1 = len(sel) * (-lm) / (d1.max() - lm)
inj = len(sel) * (-lm) / (d1.max() - lm)
log("G1: |V|=%d degrees=%s spectrum=%s" % (len(sel), sorted(set(d1.tolist())), sp1))
log("G1 ratio bound = %d*%.6f/(%.3f+%.3f) = %.6f" % (len(sel), -lm, d1.max(), -lm, hoff1))
res["G1"] = {"size": int(len(sel)), "degrees": sorted(set(d1.tolist())),
             "spectrum": {str(k): sp1[k] for k in sp1}, "lam_min": float(lm), "hoffman_ratio": float(hoff1)}


def greedy_alpha(Adj, restarts=60, seed=7):
    n = Adj.shape[0]
    nb = [np.where(Adj[i] > 0.5)[0] for i in range(n)]
    rng = np.random.default_rng(seed)
    best = []
    for _ in range(restarts):
        blocked = np.zeros(n, bool)
        S = []
        for v in rng.permutation(n):
            v = int(v)
            if not blocked[v]:
                S.append(v)
                blocked[v] = True
                blocked[nb[v]] = True
        if len(S) > len(best):
            best = S
    return best


g1 = greedy_alpha(A1)
log("G1 greedy alpha >= %d (independent: %s)" % (len(g1), all(A1[a, b] == 0 for i, a in enumerate(g1) for b in g1[i + 1:])))
res["G1"]["greedy_alpha"] = len(g1)

# ---------------- calibration
def build_wq(q):
    def can(v):
        for x in v:
            if x % q:
                inv = pow(int(x), -1, q)
                return tuple((inv * y) % q for y in v)
        raise ValueError
    pts = sorted({can(v) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    P = len(pts)
    for i in range(P):
        pi = pts[i]
        for j in range(i + 1, P):
            pj = pts[j]
            if (pi[0] * pj[1] - pi[1] * pj[0] + pi[2] * pj[3] - pi[3] * pj[2]) % q:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    span.add(idx[can(tuple((a * pi[k] + b * pj[k]) % q for k in range(4)))])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    return pts, sorted(lines)


cal = {}
for q in (3, 5):
    pts, lines = build_wq(q)
    perp = set()
    for line in lines:
        if 0 in line:
            perp |= set(line)
    Hp = [p for p in range(len(pts)) if p not in perp]
    Ah = graph_from_lines(lines, Hp, len(Hp))
    dh = Ah.sum(1)
    evq, sq = spec_of(Ah)
    g = greedy_alpha(Ah, restarts=80)
    lmq = evq[0]
    hq = len(Hp) * (-lmq) / (dh.max() - lmq) if lmq < 0 else float("inf")
    log("\ncalib q=%d: chart |V|=%d deg=%s spectrum=%s" % (q, len(Hp), sorted(set(dh.tolist())), sq))
    log("   greedy alpha >= %d ; ratio bound = %.4f ; theta(comp) via ratio on full point graph?" % (len(g), hq))
    # full point graph (q+1)(q^2+1) for comparison
    Af = graph_from_lines(lines, list(range(len(pts))), len(pts))
    evf, sf = spec_of(Af)
    gf = greedy_alpha(Af, restarts=40)
    log("   full point graph |V|=%d deg=%s spectrum=%s greedy alpha>=%d ratio=%.4f" %
        (len(pts), int(Af.sum(1)[0]), sf, len(gf), len(pts) * (-evf[0]) / (Af.sum(1)[0] - evf[0])))
    cal[q] = {"chart_n": len(Hp), "chart_degree": sorted(set(dh.tolist())), "chart_spectrum": sq,
              "chart_greedy_alpha": len(g), "chart_ratio": float(hq),
              "full_n": len(pts), "full_spectrum": sf, "full_greedy_alpha": len(gf)}
res["calibration"] = {str(k): cal[k] for k in cal}
res["elapsed_s"] = round(time.time() - T0, 1)
(HERE / "results.json").write_text(json.dumps(res, indent=1))
log("\nwrote results.json  elapsed %.1fs" % (time.time() - T0))
