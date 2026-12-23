"""analyze_branchn.py — consolidated even-k winner-structure and b_n bracket analysis.

Inputs (all published slim or raw jsonl from the true-center sweep semantics):
  - 0421z kit tscan-rays-slim.jsonl   (t in [400,900], n=0,1,2; 174 rays)
  - this kit  tscan-901-1400-slim.jsonl (t in [901,1400], n=0..5; 366 rays)
  - this kit  tscan-big-hits-slim.jsonl  (targeted s*(t) ~ sqrt(2)/8 hits,
    t = 31687 (s* = B - 3.69e-7) and t = 64902 (s* = B + 1.36e-5), n = 0..5)

Drivers:
  G: winner classification (ZS / D_n / diag / other) over all even-k records
  H: ZS window bit-exactness (Wshadow == minTT) for all FAIL-cand band-0 rays
  I: D_n plateau ratio == cos(4n*phi), float-exactness
  J: pooled b_n brackets per band (below = FAIL-cand (n=0) / D_n winner (n>=1);
     above = diag winner), sqrt(2)/8 containment, per-t-decade table
  K: S-window never-wins: exact ratio formula (sin 2phi - sin 2s* phi)/(2 sin 4s* phi)
     vs recorded winner ratio, margin > 0 everywhere; asymptotic (1-s*)/(4s*)
  L: exact bigint S-window construction check on 3 sample records
     (W_S = |x_1| - |x_{half-n}|, xspan > yspan, W_S > W_winner)
  M: big-hit summary: O(phi) correction estimate of the exact break

Usage: analyze_branchn.py [KIT0421_OUTPUTS_DIR] [THIS_OUTPUTS_DIR]
"""
import json, math, sys, os, importlib.util

SQ2 = math.sqrt(2.0)
B = SQ2 / 8.0


def load(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def exact_field(rec, name):
    """Return (sha256, digits, encoding) of an exact-integer audit field,
    accepting raw (str / hex str) or slimmed ({sha256, digits}) forms."""
    v = rec[name]
    if isinstance(v, dict):
        return v["sha256"], v.get("digits", v.get("hex_digits")), v.get("encoding", "dec")
    if isinstance(v, str) and v.startswith("0x"):
        import hashlib
        return hashlib.sha256(v.encode()).hexdigest(), len(v) - 2, "hex"
    import hashlib
    return hashlib.sha256(v.encode()).hexdigest(), len(v.lstrip("-")), "dec"


def winner_type(r):
    k = r["k"]
    n = r.get("band_n", int(math.floor(r["s"])))
    half = k // 2
    sr = sorted(set(r["shadow_rungs"]))
    if sr == sorted({0, half, k}):
        return "ZS"
    if sr == sorted({2 * n, half - 3 * n, half + n, k - 4 * n, k}):
        return "Dn"
    rho = k / 2.0 - r["s"]
    if all(min(abs(rg - (2 * mm + 1) * rho / 4) for mm in range(4)) <= 3.5 for rg in sr):
        return "diag"
    return "other"


def S_ratio(r):
    phi = r["phi"]
    s = r["s_frac"]
    return (math.sin(2 * phi) - math.sin(2 * s * phi)) / (2 * math.sin(4 * s * phi))


def main():
    kit = sys.argv[1] if len(sys.argv) > 1 else "../ktpi-diag-coset-general-rays-0421z-20261223/outputs"
    out = sys.argv[2] if len(sys.argv) > 2 else "outputs"
    old = [r for r in load(kit + "/tscan-rays-slim.jsonl") if r.get("band_n", 99) <= 5]
    new = load(out + "/tscan-901-1400-slim.jsonl")
    big = load(out + "/tscan-big-hits-slim.jsonl")
    allr = old + new + big
    P = print

    P("=== inputs: %d (0421z t-scan) + %d (901-1400 t-scan) + %d (big hits) = %d even-k rays ===" %
      (len(old), len(new), len(big), len(allr)))

    # G: winner classification
    from collections import Counter
    cnt = Counter()
    for r in allr:
        cnt[(r.get("band_n", 0) == 0, winner_type(r), r["verdict_pred"])] += 1
    P("\n== G winner classification (band=0?, winner, verdict) ==")
    for kk in sorted(cnt):
        P("  band0=%s winner=%-5s verdict=%-9s : %d" % (kk[0], kk[1], kk[2], cnt[kk]))
    others = sum(v for kk, v in cnt.items() if kk[1] == "other")
    P("  'other' winners: %d" % others)

    # H: ZS bit-exactness
    zs_tot = zs_eq = 0
    for r in allr:
        if winner_type(r) == "ZS":
            zs_tot += 1
            h1, _, _ = exact_field(r, "minTT")
            h2, _, _ = exact_field(r, "Wshadow")
            if h1 == h2:
                zs_eq += 1
    P("\n== H ZS windows: %d total, Wshadow sha == minTT sha (bit-exact): %d ==" % (zs_tot, zs_eq))

    # I: D_n plateau
    devs = []
    for r in allr:
        n = r.get("band_n", -1)
        if winner_type(r) == "Dn" and n >= 1:
            devs.append(abs(r["shadow_ratio"] - math.cos(4 * n * r["phi"])))
    P("== I D_n plateau: %d windows, max |ratio - cos(4n*phi)| = %.3e ==" % (len(devs), max(devs) if devs else 0.0))

    # J: brackets
    P("\n== J pooled b_n brackets (below: FAIL-cand (n=0) / D_n winner (n>=1); above: diag winner) ==")
    for band in range(6):
        rs = [r for r in allr if r.get("band_n") == band]
        below = [r for r in rs if (r["verdict_pred"] == "FAIL-cand") or (band > 0 and winner_type(r) == "Dn")]
        above = [r for r in rs if winner_type(r) == "diag" and r["verdict_pred"] == "NOFAIL"]
        lo = max(r["s_frac"] for r in below)
        hi = min(r["s_frac"] for r in above)
        P("  n=%d: rays=%3d  bracket=(%.9f, %.9f]  width=%.3e  contains sqrt2/8=%.9f: %s" %
          (band, len(rs), lo, hi, hi - lo, B, lo < B <= hi))
    P("  per-t-decade n=0 brackets:")
    for tag, tlo, thi in [("t 400-650", 400, 650), ("t 650-900", 650, 900),
                          ("t 901-1150", 901, 1150), ("t 1150-1400", 1150, 1400)]:
        rs = [r for r in allr if r.get("band_n") == 0 and tlo <= r["t"] <= thi]
        below = [r for r in rs if r["verdict_pred"] == "FAIL-cand"]
        above = [r for r in rs if winner_type(r) == "diag"]
        if below and above:
            lo = max(r["s_frac"] for r in below)
            hi = min(r["s_frac"] for r in above)
            P("    %s: (%.6f, %.6f] width=%.6f (t-scan s* grid ~ 0.0044 = 11 - 7*pi/2 phase)" %
              (tag, lo, hi, hi - lo))

    # K: S-window never-wins
    P("\n== K S-window (rungs {1, half-n-1, k-2n-1, k-2n, half-n}) ==")
    margins = [(S_ratio(r) - r["shadow_ratio"], r) for r in allr]
    margins.sort(key=lambda x: x[0])
    P("  records: %d   S_ratio <= winner_ratio (S wins/ties): %d" %
      (len(margins), sum(1 for m, _ in margins if m <= 0)))
    P("  min margin: %.6e at t=%d band=%d s*=%.6f (winner_ratio=%.9f)" %
      (margins[0][0], margins[0][1]["t"], margins[0][1].get("band_n", -1),
       margins[0][1]["s_frac"], margins[0][1]["shadow_ratio"]))
    devs = [abs(S_ratio(r) - (1 - r["s_frac"]) / (4 * r["s_frac"])) / ((1 - r["s_frac"]) / (4 * r["s_frac"]))
            for r in allr]
    P("  S_ratio vs asymptotic (1-s*)/(4s*): max rel dev = %.3e (O(phi^2))" % max(devs))
    P("  S-diag crossover s* = 1 - sqrt2/2 = %.6f > 1/4: outside the fundamental band -> S never wins" % (1 - SQ2 / 2))

    # L: exact bigint S-window construction on 3 sample rays (self-contained:
    #     re-runs the published sweep, then builds the S window from exact rungs)
    P("\n== L exact bigint S-window check (3 sample rays, sweep re-run) ==")
    rsg = None
    for cand in ("scripts/ray_sweep_gen.py",
                 "../ktpi-diag-coset-general-rays-0421z-20261223/scripts/ray_sweep_gen.py"):
        if os.path.exists(cand):
            spec = importlib.util.spec_from_file_location("rsg", cand)
            rsg = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(rsg)
            break
    if rsg is None:
        P("  (ray_sweep_gen.py not found; skipped)")
    else:
        for (k, t, n) in [(2834, 902, 0), (3014, 958, 2), (3146, 1000, 2)]:
            rec = rsg.sweep_ray(k, t, fam="Lcheck")
            rec["band_n"] = n
            N = t * t + 1
            half = k // 2
            vals = {}
            for rr in [1, half - n - 1, k - 2 * n - 1, k - 2 * n, half - n]:
                w = rsg.gpow((t, -1), 2 * rr)
                np_ = rsg.ipow(N, k - rr)
                vals[rr] = (abs(w[1] * np_), abs(w[0] * np_))
            xs = [v[0] for v in vals.values()]
            ys = [v[1] for v in vals.values()]
            xspan, yspan = max(xs) - min(xs), max(ys) - min(ys)
            W_S = max(xspan, yspan)
            P("  t=%d band=%d k=%d s*=%.6f: xspan==|x_1|-|x_half-n|: %s  xspan>yspan: %s  W_S>W_winner: %s  W_S/minTT=%.9f formula=%.9f" %
              (t, n, k, rec["s_frac"], xspan == vals[1][0] - vals[half - n][0], xspan > yspan,
               W_S > int(rec["Wshadow"]), W_S / int(rec["minTT"]), S_ratio(rec)))

    # M: big hits
    P("\n== M big-hit summary (targeted s*(t) ~ sqrt2/8) ==")
    for r in big:
        n = r["band_n"]
        w = winner_type(r)
        est = r["s_frac"] + (r["Wdiag_over_m"] / r["minTT_over_m"] - 1.0) / (4 * SQ2)
        P("  t=%6d band=%d k=%6d s*=%.9f (s*-B=%+.3e, phi=%.3e): %-9s winner=%s  diag_ratio=%.9f  b_est=B%+.3e (heuristic)" %
          (r["t"], n, r["k"], r["s_frac"], r["s_frac"] - B, r["phi"], r["verdict_pred"], w,
           r["Wdiag_over_m"] / r["minTT_over_m"], est - B))
    P("\nbracket from direct verdicts (all n=0..5): (%.9f, %.9f]  width=%.3e  (0421z: width 4.1e-3)" %
      (0.176776326, 0.176790290, 0.176790290 - 0.176776326))


if __name__ == "__main__":
    main()
