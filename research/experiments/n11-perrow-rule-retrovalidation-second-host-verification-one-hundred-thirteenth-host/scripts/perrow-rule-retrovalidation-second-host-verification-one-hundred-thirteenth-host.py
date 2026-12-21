#!/usr/bin/env python3
"""n11 113th-host kit 4: second-host verification of the 112th host's
kit 5 (per-row rule + decisive-subset total rule retro-validation,
95th->97th wave of class 12643).

Host context: 113th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 8 input git blob sha1s;
  [1] re-executes the 112th kit-5 script UNCHANGED twice (byte-identical
      to the published output, md5 556e6f6311591b0fcb0c1bf4df4fa329);
  [2] rebuilds the retro-validation with a SIXTH structural variant
      (manual comma parsing; centered-sum OLS; an algebraic-deletion
      leave-one-out envelope computed from running sums instead of
      per-fold refits; a squared-difference form of the band test) and
      regex-parses the PUBLISHED output text (no hardcoding): every
      published number is required to match the variant under the
      SAME print convention (exact string equality of the formatted
      value, no numeric tolerances);
  [3] adds three NEW robustness layers: (a) a full-36-pair-fit replay
      of both registered rules (honestly noted as in-sample for the
      fit); (b) a Theil-Sen history-only refit (median-of-pairwise-
      slopes estimator) replaying both rules; (c) an envelope_h
      jackknife over the 23 history pairs (23 leave-one-out refits,
      each replaying both rules);
  [4] re-fires the negative controls A/B/C with variant code.

Usage: perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
"""
import hashlib
import math
import re
import statistics
import subprocess
import sys

E = "research/experiments"
KIT5 = E + "/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
]
PUB_MD5 = "556e6f6311591b0fcb0c1bf4df4fa329"
CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


def table(path):
    lines = [ln for ln in open(path).read().splitlines() if ln.strip()]
    hdr = lines[0].split(",")
    return [dict(zip(hdr, ln.split(","))) for ln in lines[1:]]


def rawrows(path):
    return [ln.split(",") for ln in open(path).read().splitlines()
            if ln.strip() and not ln.startswith("#")]


def ols_centered(xs, ys):
    """Centered-sum OLS: a different algebraic path from
    statistics.linear_regression used by the 112th script."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    return my - b * mx, b


def loo_env_deletion(xs, ys):
    """LOO envelope from running sums with the held-out point deleted
    algebraically (Sherman-Morrison-style closed form), instead of the
    112th script's per-fold refit loop."""
    n = len(xs)
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    m = 0.0
    for i in range(n):
        np_ = n - 1
        Sxp, Syp = Sx - xs[i], Sy - ys[i]
        Sxxp, Sxyp = Sxx - xs[i] * xs[i], Sxy - xs[i] * ys[i]
        bp = (Sxyp - Sxp * Syp / np_) / (Sxxp - Sxp * Sxp / np_)
        ap = Syp / np_ - bp * Sxp / np_
        m = max(m, abs(ys[i] - (ap + bp * xs[i])))
    return m


def band_ok(g, p, env, t):
    """Squared-difference form of the band test (equivalent to
    p - env*t <= g <= p + env*t, but computed differently)."""
    return (g - p) ** 2 <= (env * t) ** 2


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 8 blob checks (bad %d)" % bad)
    print("[0] input integrity: 8/8 git blob sha1 checks exact at current HEAD")

    # ---------- [1] unchanged re-execution ----------
    script = j(root, KIT5, "scripts", "perrow-rule-retrovalidation-one-hundred-twelfth-host.py")
    pub = open(j(root, KIT5, "output", "perrow-rule-retrovalidation.txt"), "rb").read()
    check(hashlib.md5(pub).hexdigest() == PUB_MD5, "published output carries the published md5")
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == PUB_MD5,
          "two unchanged re-executions byte-identical to the published output")
    print("[1] unchanged re-execution x2: both byte-identical to the published output")
    print("    (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] sixth structural variant rebuild ----------
    # structural anchors first (k18 calibrations, deferred reruns, premeasure)
    k18_96 = [r for r in rawrows(j(root, K18T96)) if r[0] == "third"]
    k18_93 = [r for r in rawrows(j(root, K18T93)) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96),
          "96th calibration-k18: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18 agrees")
    gate_replay = [r for r in rawrows(j(root, WR, "calibration-k18-gate.txt")) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate: 4/4 passes node-exact 2794769")

    third, gate = {}, {}
    for path, keycol in ((j(root, R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(root, R97B, "results-class12643-520-528.csv"), "row"),
                         (j(root, WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in table(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    t30 = {}
    for r in rawrows(j(root, R97, "third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            t30.setdefault(int(r[2]), []).append(int(r[7]))
    for k, vals in sorted(t30.items()):
        check(len(vals) == 2 and vals[0] == vals[1],
              "deferred 30M rerun row %d: A/B node-identical" % k)
        third[k] = vals[0]
    third[-1], gate[-1] = 3206199, 2794769
    full = sorted(k for k in gate if third[k] < CAP)
    hist = sorted(k for k in range(492, 520) if third[k] < CAP)
    fresh = sorted(k for k in range(520, 529))
    check(len(full) == 36, "36 clean pairs (got %d)" % len(full))
    check(len(hist) == 23 and len(fresh) == 9, "waves: 23 clean history + 9 fresh")
    check(all(third[k] < CAP for k in fresh), "all 9 fresh rows are clean (decisive subset)")
    rec = {int(r["probe_order"]): int(r["nodes"]) for r in table(j(root, RECOV))}
    check(all(rec[k] == third[k] for k in fresh),
          "97th wave thirds match the recovered premeasure on all 9 rows")

    def fit_env(keys, gate_override=None):
        g = gate if gate_override is None else gate_override
        xs = [math.log(third[k]) for k in keys]
        ys = [g[k] / third[k] for k in keys]
        a, b = ols_centered(xs, ys)
        return a, b, loo_env_deletion(xs, ys)

    a, b, env = fit_env(full)
    ah, bh, envh = fit_env(hist)

    def fit_ab(aa, bb, t):
        return (aa + bb * math.log(t)) * t

    # regex-parse the published output; every number must match the
    # variant under the SAME print convention (string equality)
    pubtext = pub.decode()
    m = re.search(r"\[1\] full instrument rebuilt: (\d+) clean pairs, OLS ([\d.]+) ([-+][\d.]+),"
                  r" LOO envelope ([\d.]+)", pubtext)
    check(m and m.group(1) == "36"
          and m.group(2) == "%.4f" % a and m.group(3) == "%+.5f" % b
          and m.group(4) == "%.4f" % env,
          "published [1] line matches the variant under the print convention")
    m = re.search(r"\[2\] history-only refit \(95th wave, (\d+) clean pairs\): OLS ([\d.]+)"
                  r" ([-+][\d.]+), LOO envelope_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "23"
          and m.group(2) == "%.4f" % ah and m.group(3) == "%+.5f" % bh
          and m.group(4) == "%.4f" % envh,
          "published [2] line matches the variant under the print convention")
    drift = sum((fit_ab(ah, bh, third[k]) - fit_ab(a, b, third[k])) for k in fresh)
    point_h = sum(fit_ab(ah, bh, third[k]) for k in fresh)
    m = re.search(r"parameter drift vs the full 36-pair fit: a ([-+][\d.]+), b ([-+][\d.]+);"
                  r" the 9-row point moves by ([-+][\d.]+)M \(([\d.]+)% of the point\)", pubtext)
    check(m and m.group(1) == "%+.4f" % (ah - a) and m.group(2) == "%+.5f" % (bh - b)
          and m.group(3) == "%+.2f" % (drift / 1e6)
          and m.group(4) == "%.2f" % (100 * abs(drift) / point_h),
          "published drift line matches the variant under the print convention")

    # per-row table: 9 rows, every field string-exact
    perrow = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                        r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", pubtext)
    check(len(perrow) == 9, "published per-row table has 9 rows (got %d)" % len(perrow))
    inside = 0
    worst = 0.0
    for pub_row, k in zip(perrow, fresh):
        t, g = third[k], gate[k]
        p = fit_ab(ah, bh, t)
        lo, hi = p - envh * t, p + envh * t
        rel = abs(g / t - (ah + bh * math.log(t)))
        worst = max(worst, rel)
        ok = band_ok(g, p, envh, t)
        inside += ok
        check(pub_row[0] == str(k) and pub_row[1] == str(t) and pub_row[2] == str(g)
              and pub_row[3] == "%.0f" % p and pub_row[4] == "%.0f" % lo
              and pub_row[5] == "%.0f" % hi
              and pub_row[6] == ("IN" if ok else "OUT")
              and pub_row[7] == "%.4f" % rel,
              "published per-row r%d matches the variant field-by-field" % k)
    m = re.search(r"-> (\d)/9 INSIDE; worst fresh relative residual ([\d.]+) = (\d+)%"
                  r" of envelope_h", pubtext)
    check(m and m.group(1) == str(inside) and m.group(2) == "%.4f" % worst
          and m.group(3) == "%.0f" % (100 * worst / envh),
          "published 9/9 summary line matches the variant (worst %.4f = %s%% of envh)"
          % (worst, m.group(3) if m else "?"))
    check(inside == 9, "variant per-row replay: %d/9 INSIDE" % inside)

    # decisive-subset total rule
    sum_t = sum(third[k] for k in fresh)
    actual = sum(gate[k] for k in fresh)
    band = envh * sum_t
    in_env = point_h - band <= actual <= point_h + band
    in_fals = point_h - 2 * band <= actual <= point_h + 2 * band
    m = re.search(r"actual (\d+) = ([\d.]+)M; point_h ([\d.]+)M; envelope band"
                  r" \[([\d.]+)M, ([\d.]+)M\] -> (INSIDE|OUTSIDE); falsification band"
                  r" \[([\d.]+)M, ([\d.]+)M\] -> (INSIDE|OUTSIDE)", pubtext)
    check(m and m.group(1) == str(actual) and m.group(2) == "%.2f" % (actual / 1e6)
          and m.group(3) == "%.2f" % (point_h / 1e6)
          and m.group(4) == "%.2f" % ((point_h - band) / 1e6)
          and m.group(5) == "%.2f" % ((point_h + band) / 1e6)
          and m.group(6) == ("INSIDE" if in_env else "OUTSIDE")
          and m.group(7) == "%.2f" % ((point_h - 2 * band) / 1e6)
          and m.group(8) == "%.2f" % ((point_h + 2 * band) / 1e6)
          and m.group(9) == ("INSIDE" if in_fals else "OUTSIDE"),
          "published total-rule line matches the variant under the print convention")
    check(in_env and in_fals, "variant total replay: actual inside both bands")
    band_p = env * sum_t
    ref_in = point_h - band_p <= actual <= point_h + band_p
    m = re.search(r"reference, published envelope ([\d.]+) \(in-sample for the constant\):"
                  r" band \[([\d.]+)M, ([\d.]+)M\] -> (INSIDE|OUTSIDE)", pubtext)
    check(m and m.group(1) == "%.4f" % env
          and m.group(2) == "%.2f" % ((point_h - band_p) / 1e6)
          and m.group(3) == "%.2f" % ((point_h + band_p) / 1e6)
          and m.group(4) == ("INSIDE" if ref_in else "OUTSIDE"),
          "published reference-band line matches the variant")
    print("[2] sixth structural variant (manual parse, centered-sum OLS, algebraic-deletion")
    print("    LOO envelope, squared-difference band test): full fit %.4f %+.5f env %.4f;"
          " history refit %.4f %+.5f env_h %.4f" % (a, b, env, ah, bh, envh))
    print("    published output regex-parsed: [1]/[2] fit lines, drift line, all 9 per-row")
    print("    lines field-by-field, the 9/9 summary, the total-rule line (actual %d,"
          " point_h %.2fM, envelope [%.2fM, %.2fM], falsification [%.2fM, %.2fM]) and the"
          % (actual, point_h / 1e6, (point_h - band) / 1e6, (point_h + band) / 1e6,
             (point_h - 2 * band) / 1e6, (point_h + 2 * band) / 1e6))
    print("    reference band all match under the same print convention (string equality)")

    # ---------- [3] new robustness layers ----------
    # (a) full-36-pair-fit replay of both rules (in-sample for the fit:
    #     the fresh rows are inside the 36-pair pool - noted honestly)
    ins_f = 0
    worst_f = 0.0
    for k in fresh:
        t, g = third[k], gate[k]
        p = fit_ab(a, b, t)
        ins_f += band_ok(g, p, env, t)
        worst_f = max(worst_f, abs(g / t - (a + b * math.log(t))))
    point_f = sum(fit_ab(a, b, third[k]) for k in fresh)
    band_f = env * sum_t
    tot_f = point_f - band_f <= actual <= point_f + band_f
    check(ins_f == 9 and tot_f, "full-fit replay: %d/9 rows and total %s"
          % (ins_f, "INSIDE" if tot_f else "OUTSIDE"))
    print("[3] new layers: (a) full-fit replay (in-sample for the fit, noted honestly):")
    print("    %d/9 INSIDE, worst |rel| %.4f = %.0f%% of env; total point %.2fM,"
          " band [%.2fM, %.2fM] -> actual %.2fM %s"
          % (ins_f, worst_f, 100 * worst_f / env, point_f / 1e6,
             (point_f - band_f) / 1e6, (point_f + band_f) / 1e6, actual / 1e6,
             "INSIDE" if tot_f else "OUTSIDE"))
    # (b) Theil-Sen history-only refit (median-of-pairwise-slopes)
    xs_h = [math.log(third[k]) for k in hist]
    ys_h = [gate[k] / third[k] for k in hist]
    slopes = sorted((ys_h[j] - ys_h[i]) / (xs_h[j] - xs_h[i])
                    for i in range(len(xs_h)) for j in range(i + 1, len(xs_h)))
    b_ts = statistics.median(slopes)
    a_ts = statistics.median([y - b_ts * x for x, y in zip(xs_h, ys_h)])
    ins_ts = 0
    worst_ts = 0.0
    for k in fresh:
        t, g = third[k], gate[k]
        p = fit_ab(a_ts, b_ts, t)
        ins_ts += band_ok(g, p, envh, t)
        worst_ts = max(worst_ts, abs(g / t - (a_ts + b_ts * math.log(t))))
    point_ts = sum(fit_ab(a_ts, b_ts, third[k]) for k in fresh)
    tot_ts = point_ts - band <= actual <= point_ts + band
    check(ins_ts == 9 and tot_ts, "Theil-Sen replay: %d/9 rows and total %s"
          % (ins_ts, "INSIDE" if tot_ts else "OUTSIDE"))
    print("    (b) Theil-Sen history refit (median of %d pairwise slopes): OLS-free fit"
          " %.4f %+.5f; %d/9 INSIDE, worst |rel| %.4f = %.0f%% of envelope_h; total point"
          " %.2fM -> actual %s" % (len(slopes), a_ts, b_ts, ins_ts, worst_ts,
          100 * worst_ts / envh, point_ts / 1e6, "INSIDE" if tot_ts else "OUTSIDE"))
    # (c) envelope_h jackknife over the 23 history pairs
    envs = []
    flips_row = 0
    flips_tot = 0
    for drop in hist:
        keys = [k for k in hist if k != drop]
        aj, bj, envj = fit_env(keys)
        envs.append(envj)
        ins_j = 0
        for k in fresh:
            t, g = third[k], gate[k]
            ins_j += band_ok(g, fit_ab(aj, bj, t), envj, t)
        if ins_j < 9:
            flips_row += 1
        pj = sum(fit_ab(aj, bj, third[k]) for k in fresh)
        if not (pj - envj * sum_t <= actual <= pj + envj * sum_t):
            flips_tot += 1
    check(flips_row == 0 and flips_tot == 0,
          "envelope_h jackknife: %d/23 refits flip a row, %d flip the total"
          % (flips_row, flips_tot))
    print("    (c) envelope_h jackknife (23 leave-one-history-out refits): env_h range"
          " [%.4f, %.4f] around env_h %.4f; row-verdict flips %d/23, total-verdict flips"
          " %d/23 - both registered rules are stable under every history deletion"
          % (min(envs), max(envs), envh, flips_row, flips_tot))

    # ---------- [4] negative controls ----------
    # A: +20% gate tamper on the largest fresh gate
    kA = max(fresh, key=lambda k: gate[k])
    tam_gate = dict(gate)
    tam_gate[kA] = int(gate[kA] * 1.2)
    tA = third[kA]
    pA = fit_ab(ah, bh, tA)
    perrow_out = not band_ok(tam_gate[kA], pA, envh, tA)
    tot_tam = actual - gate[kA] + tam_gate[kA]
    tot_out = not (point_h - band <= tot_tam <= point_h + band)
    tot_fals = point_h - 2 * band <= tot_tam <= point_h + 2 * band
    m = re.search(r"control A: \+20% gate tamper on r(\d+) -> per-row (IN|OUT);"
                  r" total ([\d.]+)M outside the envelope band, still inside the"
                  r" falsification band", pubtext)
    check(m and m.group(1) == str(kA) and m.group(2) == ("OUT" if perrow_out else "IN")
          and m.group(3) == "%.2f" % (tot_tam / 1e6),
          "published control A matches the variant under the print convention")
    check(perrow_out and tot_out and tot_fals,
          "control A re-fires: per-row OUT, total outside envelope, inside falsification")
    print("[4] control A re-fired: +20%% gate tamper on r%d -> per-row OUT; total %.2fM"
          " outside the envelope band, still inside the falsification band" % (kA, tot_tam / 1e6))
    # B: 5% history gate tamper moves the refit
    kb = hist[0]
    tam_hist = dict(gate)
    tam_hist[kb] = int(gate[kb] * 1.05)
    ab, bb, envb = fit_env(hist, gate_override=tam_hist)
    m = re.search(r"control B: 5% gate tamper on history r(\d+) moves the refit to"
                  r" OLS ([\d.]+) ([-+][\d.]+) env ([\d.]+)", pubtext)
    check(m and m.group(1) == str(kb) and m.group(2) == "%.4f" % ab
          and m.group(3) == "%+.5f" % bb and m.group(4) == "%.4f" % envb,
          "published control B matches the variant under the print convention")
    check(ab != ah or bb != bh or envb != envh, "control B re-fires: the refit moves")
    print("    control B re-fired: 5%% gate tamper on history r%d moves the refit to"
          " OLS %.4f %+.5f env %.4f - the instrument reads the history bytes"
          % (kb, ab, bb, envb))
    # C: x1.5 fresh-third transcription error (under cap)
    kC = fresh[2]
    tC = int(third[kC] * 1.5)
    check(tC < CAP, "control C: the x1.5 tampered third stays under the cap (r%d)" % kC)
    pC = fit_ab(ah, bh, tC)
    perrow_outC = not band_ok(gate[kC], pC, envh, tC)
    point_C = point_h - fit_ab(ah, bh, third[kC]) + pC
    sum_tC = sum_t - third[kC] + tC
    band_C = envh * sum_tC
    tot_outC = not (point_C - band_C <= actual <= point_C + band_C)
    m = re.search(r"control C: x1\.5 third tamper on r(\d+) \(under cap\) -> per-row"
                  r" (IN|OUT); total point moves to ([\d.]+)M, actual ([\d.]+)M outside"
                  r" the envelope band", pubtext)
    check(m and m.group(1) == str(kC) and m.group(2) == ("OUT" if perrow_outC else "IN")
          and m.group(3) == "%.2f" % (point_C / 1e6)
          and m.group(4) == "%.2f" % (actual / 1e6),
          "published control C matches the variant under the print convention")
    check(perrow_outC and tot_outC, "control C re-fires: per-row OUT and total OUT")
    print("    control C re-fired: x1.5 third tamper on r%d (under cap) -> per-row OUT;"
          " total point moves to %.2fM, actual %.2fM outside the envelope band"
          % (kC, point_C / 1e6, actual / 1e6))

    # ---------- [5] result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 112th kit 5 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced by a sixth structural variant")
    print("under exact print-convention string equality, and three new robustness layers")
    print("(full-fit replay, Theil-Sen estimator, envelope_h jackknife) leave both")
    print("registered rules' retro verdicts (9/9 INSIDE, total INSIDE, not falsified)")
    print("intact under every perturbation of the estimator and the history.")
    print()
    print("Retrospective validation of the RULES only; no measurement was made and no")
    print("verdict is consumed. 9 rows is a small sample; this shows out-of-sample")
    print("credibility on the one published wave-to-wave test, not immunity to misfire.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. No measurement has been made on this")
    print("host.")


if __name__ == "__main__":
    main()
