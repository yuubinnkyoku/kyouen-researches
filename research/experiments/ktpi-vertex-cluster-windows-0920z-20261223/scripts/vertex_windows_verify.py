#!/usr/bin/env python3
"""vertex_windows_verify.py -- verify the vertex-cluster window theory (0920z).

THEORY (proved in notes/vertex-cluster-windows-proof.md, clean domain):
For even-k rays with s* = frac(s) in (1/4, 1), band n in [0, 6]:

  (L) Lattice lemma: every axis-family dictionary rung r has fold position
      p(r) = dist(r, rho*Z) = |r - m*rho|, m in {0,1,2}, and since
      rho = half - n - s* (half, n integers), p(r) = integer + m*s*, i.e.
      all positions lie on the 5-coset lattice L = Z + {0, +-s*, +-2s*}.
  (M) Master formula: a one-side 5-point window with position span sigma and
      center c has W = 2 N^k sin(sigma*phi) * max(|cos 2c*phi|, |sin 2c*phi|)
      exactly (sum-to-product; no monotonicity needed).
  (P) Pinning: among realized translates of a window type the winner is the
      largest w (center closest to the diagonal from below); realization
      ranges cap w, pinning each family window at scale 2n.
  (F) Families: E/F/G/J/H/H'/I (+Em fallback) with exact rung sets and
      closed-form W (see families()).
  (N) NOFAIL: in each s* regime a family window with W < minTT always exists
      (E on (1/4,1/2), H on (1/2,2/3), H' on (2/3,3/4), I on (3/4,1) with
      Em fallback at n=6), so verdict = NOFAIL throughout s* in (1/4,1).
  (W) Winner map (first order in phi): diag|F|E|diag|G|J|diag|H|H'|diag|I
      with competitive crossovers 1-sqrt(2)/2, 1/3, sqrt(2)/4,
      (4-sqrt(2))/6, (2+sqrt(2))/6, 1-sqrt(2)/4, sqrt(2)/2, 1-sqrt(2)/8.

This script verifies, per record:
  P0  closed-form cross-check (position-based W5 vs product formulas),
  P1  published corpus records with s_frac in [1/4, 1): float reconstruction,
      family identity, closed-form ratio, winner, verdict; band -1 records
      via the mirror map r -> k-r, s*' = 1 - s_frac, band 0,
  P2  new tscan rays (A: s* in (1/4,1/2), bands 0-2): family identity,
      closed form, winner, NOFAIL,
  P3  crossover bracket rays (B): same + empirical crossover brackets,
  P4  high-s* rays (C: s* in (1/2,1), band 0): same + winner distribution,
  P5  determinism: tscan-b3-ediag records bit-identical to tscan-b3.

Usage: vertex_windows_verify.py DATA_DIR TSCAN_DIR OUT
  DATA_DIR: published slim jsonl (0421z + 0520z kit outputs)
  TSCAN_DIR: this kit's slim tscan outputs
"""
import json, math, os, sys, glob

C, CD = 20, 3
SQ2 = math.sqrt(2.0)


def load(files):
    recs = []
    for fn in files:
        with open(fn) as f:
            for line in f:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
    return recs


def band_of(rec):
    if "band_n" in rec:
        return rec["band_n"]
    return math.floor(rec["s"])


def reconstruct(k, t, s):
    """Float replica of the sweep's tp best-window logic."""
    phi = math.atan(1.0 / t)
    half = k // 2
    rungs = set()
    def add(rlo, rhi):
        for r in range(max(1, rlo), min(k, rhi) + 1):
            rungs.add(r)
    add(1, min(C, k)); add(half - C, half + C); add(k - 2 * C, k)
    for m in range(4):
        c = (2 * m + 1) * k / 8.0 - (2 * m + 1) * s / 4.0
        r0 = int(round(c))
        add(r0 - CD, r0 + CD)
    tp = []
    for r in sorted(rungs):
        off = abs(math.sin(2.0 * r * phi))
        if off < 0.999:
            a = math.asin(off)
            ha = abs(math.cos(2.0 * r * phi))
            tp.append((math.pi / 2 - a, off, ha, r))
            tp.append((math.pi / 2 + a, -off, ha, r))
    tp.append((math.pi / 2, 0.0, 1.0, 0))
    tp.sort()
    xs = sorted((abs(math.sin(2.0 * r * phi)), r) for r in rungs)
    minTT = 2.0 * xs[1][0]
    best = None
    for i in range(len(tp) - 4):
        q = tp[i:i + 5]
        xsp = max(p[1] for p in q) - min(p[1] for p in q)
        ysp = max(p[2] for p in q) - min(p[2] for p in q)
        W = xsp if xsp > ysp else ysp
        if best is None or W < best[0]:
            best = (W, sorted(set(p[3] for p in q)), xsp, ysp)
    return best[0], best[1], minTT, tp


def minTT_formula(sf, phi):
    """K3042 sigma-regime minTT (units R = N^k)."""
    sig = min(sf, 1.0 - sf)
    if sig < 0.25:
        return 2.0 * math.sin(4 * sig * phi)
    if sig < 1.0 / 3.0:
        return 2.0 * math.sin(2 * (1 - 2 * sig) * phi)
    return 2.0 * math.sin(2 * sig * phi)


def W5(positions, phi):
    """Master formula from 5 folded positions (units R)."""
    a = [2.0 * p * phi for p in positions]
    xsp = max(math.sin(ai) for ai in a) - min(math.sin(ai) for ai in a)
    ysp = max(math.cos(ai) for ai in a) - min(math.cos(ai) for ai in a)
    return xsp if xsp > ysp else ysp


def families(k, t, sf, n):
    """Theory family windows: name -> (rung set, closed-form W in units R).

    Also cross-checks the position-based master formula against the product
    form; stores the max deviation in XCHECK (global).
    """
    phi = math.atan(1.0 / t)
    half = k // 2
    mTT = minTT_formula(sf, phi)
    out = {}
    def put(name, rungs, w_positions, w_product):
        if w_positions is not None:
            d = abs(w_positions - w_product) / max(w_product, 1e-300)
            XCHECK.append((name, d))
        out[name] = (set(rungs), w_product)
    if 0.25 < sf < 1.0 / 3.0:
        if n <= 6:
            put("F_n", {half + n, k - 4 * n - 1, k, half - 3 * n - 1, 2 * n + 1},
                W5([2 * n + sf, 2 * n + 1 - 2 * sf, 2 * n + 2 * sf, 2 * n + 1 - sf, 2 * n + 1], phi),
                2.0 * math.sin((1 - sf) * phi) * math.cos((4 * n + 1 + sf) * phi))
            put("E_n", {2 * n + 1, half - 3 * n - 1, half + n + 1, k - 4 * n - 2, k},
                None, mTT * math.cos((4 * n + 2) * phi))
    elif 1.0 / 3.0 < sf < 0.5:
        if n <= 6:
            put("E_n", {2 * n + 1, half - 3 * n - 1, half + n + 1, k - 4 * n - 2, k},
                None, mTT * math.cos((4 * n + 2) * phi))
            put("G_n", {k, 2 * n + 1, k - 4 * n - 2, half + n + 1, half - 3 * n - 2},
                W5([2 * n + 2 * sf, 2 * n + 1, 2 * n + 2 - 2 * sf, 2 * n + 1 + sf, 2 * n + 2 - sf], phi),
                2.0 * math.sin((2 - 3 * sf) * phi) * math.cos((4 * n + 2 + sf) * phi))
    elif 0.5 < sf < 2.0 / 3.0:
        if n <= 6:
            put("J_n", {k - 4 * n - 2, 2 * n + 1, k, half - 3 * n - 2, half + n + 1},
                W5([2 * n + 2 - 2 * sf, 2 * n + 1, 2 * n + 2 * sf, 2 * n + 2 - sf, 2 * n + 1 + sf], phi),
                2.0 * math.sin((3 * sf - 1) * phi) * math.cos((4 * n + 3 - sf) * phi))
            put("H_n", {k, half - 3 * n - 2, half + n + 1, k - 4 * n - 3, 2 * n + 2},
                None, mTT * math.cos((4 * n + 2 + 2 * sf) * phi))
    elif 2.0 / 3.0 < sf < 0.75:
        if n <= 6:
            put("Hp_n", {half - 3 * n - 2, k, k - 4 * n - 3, half + n + 1, 2 * n + 2},
                W5([2 * n + 2 - sf, 2 * n + 2 * sf, 2 * n + 3 - 2 * sf, 2 * n + 1 + sf, 2 * n + 2], phi),
                2.0 * math.sin(sf * phi) * math.cos((4 * n + 4 - sf) * phi))
            put("Em_n", {k - 4 * n - 2, half + n, 2 * n + 1, half - 3 * n - 2, k},
                W5([2 * n + 2 - 2 * sf, 2 * n + sf, 2 * n + 1, 2 * n + 2 - sf, 2 * n + 2 * sf], phi),
                mTT * math.cos((4 * n + 2) * phi))
    elif 0.75 < sf < 1.0:
        if n <= 5:
            put("I_n", {k, half + n + 1, 2 * n + 2, half - 3 * n - 3, k - 4 * n - 4},
                None, mTT * math.cos((4 * n + 4) * phi))
        if n <= 6:
            # Em fallback (n = 6): I-type window at translate w = 2n
            # (coset-1-s* cap m <= 20-n forbids w = 2n+1 when n = 6)
            put("Em_n", {k - 1, half + n, 2 * n + 1, half - 3 * n - 2, k - 4 * n - 3},
                W5([2 * n + 2 * sf - 1, 2 * n + sf, 2 * n + 1, 2 * n + 2 - sf, 2 * n + 3 - 2 * sf], phi),
                mTT * math.cos((4 * n + 2) * phi))
    return out


XCHECK = []  # (name, rel dev) closed-form cross-checks


def theory_winner(k, t, sf, n, diag_ratio):
    """Best family (closed form) vs diag; returns (name, rungs, fam_ratio)."""
    fams = families(k, t, sf, n)
    best = None
    for name, (rg, W) in fams.items():
        if best is None or W < best[2]:
            best = (name, rg, W)
    if best is None:
        return None
    phi = math.atan(1.0 / t)
    fam_ratio = best[2] / minTT_formula(sf, phi)
    return best[0], best[1], fam_ratio


def clean_domain(t, n):
    """Clean domain: t >= 18 and rho/4 - 3 > 2n + 2.5 (no c_m intrusion)."""
    phi = math.atan(1.0 / t)
    rho = math.pi / (2.0 * phi)
    return t >= 18 and rho / 4.0 - 3.0 > 2 * n + 2.5


def check_record(rec, log, stats, mirror=False):
    """Verify one record against the theory. mirror: band -1 record."""
    k, t, s = rec["k"], rec["t"], rec["s"]
    sf = rec["s_frac"]
    n = band_of(rec)
    if mirror:
        n = 0
        sf = 1.0 - sf  # mirrored s* (sigma of the band -1 ray)
    phi = math.atan(1.0 / t)
    mTT = minTT_formula(sf, phi)
    diag_ratio = rec["Wdiag_over_m"] / rec["minTT_over_m"]
    shadow_ratio = rec["shadow_ratio"]
    rec_rungs = set(rec["shadow_rungs"])
    if mirror:
        rec_rungs = {k - r for r in rec_rungs}  # mirror rung map
    tw = theory_winner(k, t, sf, n, diag_ratio)
    if tw is None:
        stats["nofam"] += 1
        if mirror and sf < 0.25:
            stats["out_of_range"] += 1  # mirrored sigma < 1/4: K3039 territory
            return None
        log.append("NOFAM k=%d t=%d sf=%.4f n=%d" % (k, t, sf, n))
        return None
    name, rungs, fam_ratio = tw
    # theory winner: family vs diag (diag side uses the recorded exact Wdiag)
    th_winner = "fam" if fam_ratio < diag_ratio else "diag"
    # recorded winner: shadow vs diag. By tp-subsumption (K3039 Lemma D)
    # Wshadow <= Wdiag; when the diag window is the overall winner the
    # recorded best tp window IS the diag window (shadow == diag, a tie).
    if th_winner == "fam":
        id_ok = rec_rungs == rungs
        form_dev = abs(shadow_ratio - fam_ratio)
        form_ok = form_dev < 1e-9
        win_ok = shadow_ratio < diag_ratio * (1 - 1e-12)
        stats["nfam"] += 1
    else:
        id_ok = True  # rung identity n/a (winner is the diag window)
        form_dev = float("nan")
        form_ok = True
        win_ok = abs(shadow_ratio - diag_ratio) <= 1e-12
        name = "diag"
        stats["ndiag"] += 1
    # verdict: theory says NOFAIL (family W < minTT) in the clean domain
    verdict = rec.get("verdict_pred", "?")
    cd = clean_domain(t, n)
    ver_ok = (not cd) or (verdict == "NOFAIL")
    stats["n"] += 1
    if id_ok:
        stats["id"] += 1
    if form_ok:
        stats["form"] += 1
    if win_ok:
        stats["win"] += 1
    if ver_ok:
        stats["verdict"] += 1
    stats["types"][name] = stats["types"].get(name, 0) + 1
    if not (id_ok and form_ok and win_ok and ver_ok):
        log.append("k=%4d t=%4d n=%2d sf=%.6f mirror=%d CD=%d th=%s: id=%s form_dev=%.2e win=%s verdict=%s rungs_rec=%s rungs_th=%s" %
                   (k, t, n, sf, mirror, cd, th_winner, id_ok, form_dev, win_ok,
                    verdict, sorted(rec_rungs), sorted(rungs)))
    return name


def main():
    data_dir, tscan_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    L = []
    def P(s=""):
        L.append(s)
        print(s, flush=True)

    # ---------- P0: closed-form cross-check over a grid ----------
    P("== P0: closed-form cross-check (W5 positions vs product formulas) ==")
    dev_max = max((d for _, d in XCHECK), default=0.0)
    P("families() built with cross-checks on every record below; grid check:")
    XCHECK.clear()
    n_grid = 0
    for t in (30, 100, 400, 2500):
        for n in range(0, 7):
            if not clean_domain(t, n):
                continue  # product-formula cos branch needs the clean domain
            for sf1000 in range(251, 999, 37):
                families(2 * (int(math.pi / (2 * math.atan(1.0 / t))) + 1 + n), t, sf1000 / 1000.0, n)
                n_grid += 1
    dev_max = max((d for _, d in XCHECK), default=0.0)
    P("grid: %d cross-checks (clean-domain only), max rel dev %.3e" % (n_grid, dev_max))
    XCHECK.clear()

    # ---------- P1: published corpus ----------
    P("")
    P("== P1: published corpus records with s_frac in [1/4, 1) ==")
    files = sorted(glob.glob(os.path.join(data_dir, "*.jsonl")))
    recs = load(files)
    P("loaded %d published records from %d files" % (len(recs), len(files)))
    stats = {"n": 0, "id": 0, "form": 0, "win": 0, "verdict": 0, "nofam": 0, "nfam": 0, "ndiag": 0, "out_of_range": 0, "types": {}}
    log1 = []
    n_recon = 0
    for rec in recs:
        sf = rec["s_frac"]
        if not (0.25 <= sf < 1.0):
            continue
        # float reconstruction check (independent path)
        Wb, rungs_b, mTT_f, _ = reconstruct(rec["k"], rec["t"], rec["s"])
        if abs(Wb / mTT_f - rec["shadow_ratio"]) < 1e-9:
            n_recon += 1
        else:
            log1.append("RECON dev k=%d t=%d %.3e" % (rec["k"], rec["t"], abs(Wb / mTT_f - rec["shadow_ratio"])))
        check_record(rec, log1, stats, mirror=(math.floor(rec["s"]) == -1))
    P("checked=%d recon_ok=%d family_id=%d closed_form=%d winner=%d verdict_ok=%d nofam=%d" %
      (stats["n"], n_recon, stats["id"], stats["form"], stats["win"], stats["verdict"], stats["nofam"]))
    for line in log1:
        P("  " + line)

    # ---------- P2/P3/P4: new tscan rays ----------
    def tscan_part(title, fnames, brackets=False):
        P("")
        P(title)
        recs = []
        for fn in fnames:
            p = os.path.join(tscan_dir, fn)
            recs.extend(load([p]))
        stats = {"n": 0, "id": 0, "form": 0, "win": 0, "verdict": 0, "nofam": 0, "nfam": 0, "ndiag": 0, "out_of_range": 0, "types": {}}
        logx = []
        rows = []
        for rec in recs:
            name = check_record(rec, logx, stats)
            diag_ratio = rec["Wdiag_over_m"] / rec["minTT_over_m"]
            wintype = "diag" if rec["shadow_ratio"] >= diag_ratio * (1 - 1e-12) else (name or "?")
            rows.append((rec["s_frac"], wintype, rec["t"], rec["k"], rec["band_n"]))
        P("checked=%d fam_winners=%d (rung_id=%d closed_form=%d) diag_winners=%d (subsumption_tie=%d) verdict_ok=%d" %
          (stats["n"], stats["nfam"], stats["id"], stats["form"], stats["ndiag"], stats["win"], stats["verdict"]))
        for line in logx:
            P("  " + line)
        dist = {}
        for _, wt, _, _, _ in rows:
            dist[wt] = dist.get(wt, 0) + 1
        P("winner-type distribution: " + ", ".join("%s=%d" % kv for kv in sorted(dist.items())))
        if brackets:
            rows.sort()
            P("crossover brackets (adjacent rays with different winner types):")
            seen = set()
            for i in range(len(rows) - 1):
                a, b = rows[i], rows[i + 1]
                if a[1] != b[1]:
                    key = (a[1], b[1])
                    if key not in seen:
                        seen.add(key)
                        P("  %s|%s in (%.5f, %.5f)  [t=%d k=%d n=%d | t=%d k=%d n=%d]" %
                          (a[1], b[1], a[0], b[0], a[2], a[3], a[4], b[2], b[3], b[4]))
        return stats

    tscan_part("== P2: tscan A (s* in (1/4,1/2), bands 0-2, t in [30,400]) ==",
               ["tscan-a-broad-slim.jsonl"])
    tscan_part("== P3: tscan B (crossover brackets, band 0, t in [401,2500]) ==",
               ["tscan-b1-slim.jsonl", "tscan-b2-slim.jsonl", "tscan-b3-slim.jsonl",
                "tscan-b4-slim.jsonl"], brackets=True)
    tscan_part("== P4: tscan C (s* in (1/2,1), band 0, t in [30,250]) ==",
               ["tscan-c-high-slim.jsonl"])

    # ---------- P5: determinism ----------
    P("")
    P("== P5: determinism (tscan-b3-ediag vs tscan-b3, bit-identical) ==")
    b3 = {}
    for fn in ("tscan-b3-slim.jsonl", "tscan-b3-raw.jsonl"):
        p = os.path.join(tscan_dir, fn)
        if os.path.exists(p):
            for r in load([p]):
                b3[(r["t"], r.get("band_n"))] = r
    ediag = os.path.join(tscan_dir, "tscan-b3-ediag-slim.jsonl")
    if not os.path.exists(ediag):
        ediag = os.path.join(tscan_dir, "tscan-b3-ediag.jsonl")
    ok = tot = 0
    if os.path.exists(ediag):
        for r in load([ediag]):
            key = (r["t"], r.get("band_n"))
            tot += 1
            d = b3.get(key)
            if d is not None and d.get("minTT") == r.get("minTT") and \
               d.get("Wshadow") == r.get("Wshadow") and d.get("shadow_rungs") == r.get("shadow_rungs"):
                ok += 1
            else:
                P("  MISMATCH t=%d n=%s" % (r["t"], r.get("band_n")))
    P("bit-identical %d/%d" % (ok, tot))

    with open(out, "w") as f:
        f.write("\n".join(L) + "\n")
    print("written -> %s" % out)


if __name__ == "__main__":
    main()
