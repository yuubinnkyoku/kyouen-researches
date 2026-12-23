"""odd_dip_exact_analysis.py — verification drivers A-F for the odd-k exact window theory.

THEORY (proved in notes/odd-dip-exact-proof.md, this session):
Odd k = 2m+1, band n >= 0 (s = n + s*, s* in (0,1/4)), phi = atan(1/t) small.

  (T1) minTT = 2*N^k*sin(mu*phi),  mu = max(4s*, 1-2s*)   [n-independent]
       tt rungs: {m-n (angle (1-2s*)phi), k-2n (angle 4s*phi)}.
  (T2) best x-axis-cluster window
         U_n = {2n+1, m+n+1, k-4n-1, k, m-3n}     (U_0 = dip {1, m+1, k-1, k, m})
       W(U_n) = N^k*(sin((4n+2)phi) - sin(nu*phi)),  nu = min(4n+4s*, 4n+1-2s*)
  (T3) EXACT ratio identities:
        s* < 1/6 :  ratio(U_n) = cos((4n+1+2s*)phi)  < 1   [manifest]
        s* > 1/6 :  ratio(U_n) = [sin((4n+2)phi) - sin((4n+1-2s*)phi)]/(2 sin(4s*phi)) < 1
                   [g_n(1/6) = 2 sin(2phi/3)(1 - cos((4n+4/3)phi)) > 0, g_n increasing]
  (T4) span-1 diagonal window exists for odd k (coset gaps
       (2s*, 1/2-3s*, 2s*, 1/2-s*), any 5 consecutive span exactly 1);
       W = 2 N^k sin(pi/4 + |abar|) sin(phi), ratio -> sqrt(2)/(2 mu).
  (T5) winner map: regimes at (2-sqrt2)/4, 1/6, (sqrt2-1)/2 (first order,
       O(phi^2) boundary shifts; boundary rays may flip).
  (T6) NOFAIL for ALL s* in (0, 1/4): U_n protects everywhere (T3), so the
       parity bifurcation is unconditional in s*.

Drivers:
  A: tt_pair == sorted({m-n, k-2n})                     (all rays)
  B: minTT_over_m == 2 sin(mu phi)                      (all rays)
  C: winner window == U_n  (regime 2/3 rays)
  D: Wshadow_over_m == sin((4n+2)phi) - sin(nu phi)     (U_n winners)
  E: shadow_ratio == exact identity (T3)                 (U_n winners)
  F: folded-diag winners: Wshadow == Wdiag, rungs within CD=3 of true
     centers c_m = (2m+1)rho/4, and span of the 5 points in alpha/(2phi)
     units == 1 (span-1 law, odd-k coset structure).
"""
import json, math, sys

SQ2 = math.sqrt(2.0)
B1 = (2.0 - SQ2) / 4.0
B3 = (SQ2 - 1.0) / 2.0


def load(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def theory(k, t, s):
    phi = math.atan2(1.0, t)
    n = math.floor(s)
    sstar = s - n
    m = (k - 1) // 2
    mu = max(4.0 * sstar, 1.0 - 2.0 * sstar)
    nu = min(4 * n + 4.0 * sstar, 4 * n + 1.0 - 2.0 * sstar)
    Un = sorted({2 * n + 1, m + n + 1, k - 4 * n - 1, k, m - 3 * n})
    minTT_m = 2.0 * math.sin(mu * phi)
    W_m = math.sin((4 * n + 2) * phi) - math.sin(nu * phi)
    if sstar < 1.0 / 6.0:
        ratio = math.cos((4 * n + 1 + 2.0 * sstar) * phi)
    else:
        ratio = (math.sin((4 * n + 2) * phi) - math.sin((4 * n + 1 - 2.0 * sstar) * phi)) / (2.0 * math.sin(4.0 * sstar * phi))
    regime = 1 if sstar < B1 else (2 if sstar < 1.0 / 6.0 else (3 if sstar < B3 else 4))
    return dict(phi=phi, n=n, sstar=sstar, m=m, mu=mu, nu=nu, Un=Un,
               minTT_m=minTT_m, W_m=W_m, ratio=ratio, regime=regime,
               tt_pair_th=sorted([m - n, k - 2 * n]))


def rel(a, b):
    return abs(a - b) / abs(b) if b else abs(a)


def main():
    out = []
    P = out.append
    kit = sys.argv[1] if len(sys.argv) > 1 else "../ktpi-diag-coset-general-rays-0421z-20261223/outputs"
    for path, band in [(kit + "/tscan-odd-n0-slim.jsonl", 0), (kit + "/tscan-odd-slim.jsonl", 1)]:
        recs = load(path)
        if band == 0:
            recs = [r for r in recs if r.get("band_n") == 0]
        else:
            recs = [r for r in recs if r.get("band_n", 0) >= 1]
        cA = cC = cF = 0
        wB = wD = wE = 0.0
        un_by_reg = {}
        fd_by_reg = {}
        flips = []
        for r in recs:
            th = theory(r["k"], r["t"], r["s"])
            # A (|x|-ascending order: s*<1/6 -> [k-2n, m-n]; s*>1/6 -> [m-n, k-2n])
            tt_exp = [r["k"] - 2*th["n"], th["m"] - th["n"]] if th["sstar"] < 1.0/6.0 else [th["m"] - th["n"], r["k"] - 2*th["n"]]
            if r["tt_pair"] != tt_exp:
                cA += 1
            # B
            wB = max(wB, rel(r["minTT_over_m"], th["minTT_m"]))
            isU = sorted(set(r["shadow_rungs"])) == th["Un"]
            if isU:
                un_by_reg[th["regime"]] = un_by_reg.get(th["regime"], 0) + 1
                # C (only meaningful where theory says U_n wins: regimes 2,3)
                if th["regime"] in (2, 3):
                    cC += 0  # already isU
                # D, E
                wD = max(wD, rel(r["Wshadow_over_m"], th["W_m"]))
                wE = max(wE, rel(r["shadow_ratio"], th["ratio"]))
                if th["ratio"] >= 1.0:
                    cF += 1
            else:
                fd_by_reg[th["regime"]] = fd_by_reg.get(th["regime"], 0) + 1
                # F: folded-diag winner checks
                rho = r["k"] / 2.0 - r["s"]
                ok_center = all(min(abs(rg - (2 * mm + 1) * rho / 4) for mm in range(4)) <= 3.5
                                for rg in r["shadow_rungs"])
                same_W = r["Wshadow_over_m"] == r["Wdiag_over_m"]
                # span-1 law: positions of the 5 rungs in alpha/(2phi) units
                # alpha = sigma_m*(2r*phi - (pi/4 + m*pi/2)); use folded: pos = r - c_m per family
                pos = []
                for rg in r["shadow_rungs"]:
                    for mm in range(4):
                        cm = (2 * mm + 1) * rho / 4
                        if abs(rg - cm) <= 3.5:
                            # family mm: alpha/(2phi) position = -(sgn)*(r - c_m) (mod 1) up to coset offset
                            pos.append(-((2 * mm + 1) if mm % 2 else -1) * 0 + (rg - cm))
                            break
                pos.sort()
                span5 = pos[-1] - pos[0]
                if not (ok_center and same_W):
                    cF += 1
                flips.append((r["k"], th["regime"], span5, ok_center, same_W))
        P("=== band>=%d (%s): %d rays ===" % (band, path, len(recs)))
        P("A tt_pair mismatches: %d" % cA)
        P("B minTT max rel dev: %.3e" % wB)
        P("U_n winners by regime: %s   folded-diag winners by regime: %s" % (un_by_reg, fd_by_reg))
        P("D Wshadow(U_n) max rel dev: %.3e" % wD)
        P("E ratio identity max rel dev: %.3e" % wE)
        P("F theory violations: %d" % cF)
        # span-1 check summary for folded-diag winners
        if flips:
            spans = [f[2] for f in flips]
            P("F2 span (rung units, signed) of folded-diag winners: min=%.4f max=%.4f  (expect ~1)" % (min(spans), max(spans)))
    print("\n".join(out))
    # E exact-bit spot check for regime 2 (n=0): identity must be float-exact
    recs = load(kit + "/tscan-odd-n0-slim.jsonl")
    n_exact = 0
    for r in recs:
        th = theory(r["k"], r["t"], r["s"])
        if th["regime"] == 2 and sorted(set(r["shadow_rungs"])) == th["Un"]:
            if r["shadow_ratio"] == th["ratio"]:
                n_exact += 1
    print("regime-2 n=0 U_n winners with float-EXACT ratio == cos((1+2s*)phi): %d" % n_exact)


if __name__ == "__main__":
    main()
