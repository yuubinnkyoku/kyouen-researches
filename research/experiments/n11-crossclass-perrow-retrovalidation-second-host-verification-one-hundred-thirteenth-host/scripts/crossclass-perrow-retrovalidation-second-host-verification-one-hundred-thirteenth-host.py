#!/usr/bin/env python3
"""n11 113th-host kit 5: second-host verification of the 112th host's
kit 6 (cross-class per-row transfer retro-validation, 12643-fit
instrument scored against the four published 13758-class gate rows).

Host context: 113th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 8 input git blob sha1s;
  [1] re-executes the 112th kit-6 script UNCHANGED twice (byte-identical
      to the published output, md5 a4f78ae72c7fd3ff28b471372c7d0755);
  [2] rebuilds the retro-validation with a SIXTH structural variant
      (manual comma parsing; centered-sum OLS; an algebraic-deletion
      leave-one-out envelope computed from running sums instead of
      per-fold refits; a squared-difference form of the band test) and
      regex-parses the PUBLISHED output text with NO numeric
      tolerances: every published number must match the variant under
      the SAME print convention (exact string equality of the
      formatted value) - both fit lines, all four cross-class per-row
      lines field-by-field, the 4/4 summary, the r574 above-cap note,
      the four full-fit reference bands, the r580 checkpoint line and
      the control-B refit numbers;
  [3] adds three NEW robustness layers: (a) a pool-membership and
      extrapolation map of the four test rows (which rows are inside
      the 36-pair model pool; each row's log(t) position within the
      clean-history log-range; r574 sits 13.9% beyond the history max
      in log-range units); (b) a Theil-Sen history refit (median of
      pairwise slopes, no OLS anywhere) replaying the 4-row test;
      (c) an envelope_h jackknife over the 23 history pairs, each
      leave-one-out refit replaying the 4-row test;
  [4] re-fires the negative controls A/B/C with variant code.

Usage: crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
"""
import hashlib
import math
import re
import statistics
import subprocess
import sys

E = "research/experiments"
KIT6 = E + "/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host"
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
PUB_MD5 = "a4f78ae72c7fd3ff28b471372c7d0755"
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
    algebraically, instead of the 112th script's per-fold refits."""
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
    """Squared-difference form of the band test."""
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
    script = j(root, KIT6, "scripts", "crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py")
    pub = open(j(root, KIT6, "output", "crossclass-perrow-retrovalidation.txt"), "rb").read()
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
    k18_96 = [r for r in rawrows(j(root, K18T96)) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96),
          "96th calibration-k18: third pair 3206199/3206199 node-identical clean")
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
    tests = [580, 574, 582, 585]
    check(len(full) == 36, "36 clean pairs (got %d)" % len(full))
    check(len(hist) == 23, "23 clean 95th-wave history pairs (got %d)" % len(hist))
    check(all(k in third and k in gate for k in tests),
          "all four 13758-class test rows present in the published bytes")

    def fit_env(keys, gate_override=None):
        g = gate if gate_override is None else gate_override
        xs = [math.log(third[k]) for k in keys]
        ys = [g[k] / third[k] for k in keys]
        a, b = ols_centered(xs, ys)
        return a, b, loo_env_deletion(xs, ys)

    def fit_ab(aa, bb, t):
        return (aa + bb * math.log(t)) * t

    a, b, env = fit_env(full)
    ah, bh, envh = fit_env(hist)

    # regex-parse the published output; print-convention string equality
    pubtext = pub.decode()
    m = re.search(r"\[1\] full instrument rebuilt: (\d+) clean pairs, OLS ([\d.]+) ([-+][\d.]+),"
                  r" LOO envelope ([\d.]+)", pubtext)
    check(m and m.group(1) == "36"
          and m.group(2) == "%.4f" % a and m.group(3) == "%+.5f" % b
          and m.group(4) == "%.4f" % env,
          "published [1] line matches the variant under the print convention")
    m = re.search(r"\[2\] history-only refit \(95th-wave 12643 clean pairs, (\d+)\):"
                  r" OLS ([\d.]+) ([-+][\d.]+), envelope_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "23"
          and m.group(2) == "%.4f" % ah and m.group(3) == "%+.5f" % bh
          and m.group(4) == "%.4f" % envh,
          "published [2] line matches the variant under the print convention")

    # [3] cross-class per-row table: 4 rows, every field string-exact
    perrow = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                        r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", pubtext)
    check(len(perrow) == 4, "published cross-class table has 4 rows (got %d)" % len(perrow))
    inside = 0
    worst = 0.0
    for pub_row, k in zip(perrow, tests):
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
              "published cross-class row r%d matches the variant field-by-field" % k)
    m = re.search(r"-> (\d)/4 INSIDE; worst relative residual ([\d.]+) = (\d+)%"
                  r" of envelope_h", pubtext)
    check(m and m.group(1) == str(inside) and m.group(2) == "%.4f" % worst
          and m.group(3) == "%.0f" % (100 * worst / envh),
          "published 4/4 summary matches the variant under the print convention")
    check(inside == 4, "variant cross-class replay: %d/4 INSIDE" % inside)
    m = re.search(r"r574 note: third (\d+) > 15M, so r574 is outside the model pool", pubtext)
    check(m and m.group(1) == str(third[574]) and third[574] > CAP,
          "published r574 above-cap note matches the variant (third %d)" % third[574])

    # [4] full-fit reference bands
    refrows = re.findall(r"r(\d+) pred=\s*(\d+) band=\[\s*(\d+),\s*(\d+)\] (IN|OUT)", pubtext)
    check(len(refrows) == 4, "published full-fit reference has 4 rows (got %d)" % len(refrows))
    for pub_row, k in zip(refrows, tests):
        t, g = third[k], gate[k]
        p = fit_ab(a, b, t)
        lo, hi = p - env * t, p + env * t
        ok = band_ok(g, p, env, t)
        check(pub_row[0] == str(k) and pub_row[1] == "%.0f" % p
              and pub_row[2] == "%.0f" % lo and pub_row[3] == "%.0f" % hi
              and pub_row[4] == ("IN" if ok else "OUT"),
              "published full-fit reference row r%d matches the variant" % k)
        check(ok, "variant full-fit band holds for r%d" % k)

    # [5] r580 checkpoint cross-reference
    p580 = fit_ab(ah, bh, third[580])
    diff = p580 - gate[580]
    m = re.search(r"\[5\] r580 checkpoint cross-reference: the history-only fit"
                  r" predicts (\d+) vs the measured (\d+) \(([+-]\d+) = ([+-][\d.]+)%\);"
                  r" the registered full-fit prediction was 2,206,495 \(\+0\.069%\);"
                  r" both are inside the registered checkpoint band \[(\d+), (\d+)\]", pubtext)
    check(m and m.group(1) == "%.0f" % p580 and m.group(2) == str(gate[580])
          and m.group(3) == "%+d" % diff and m.group(4) == "%+.3f" % (100 * diff / gate[580])
          and int(m.group(5)) <= gate[580] <= int(m.group(6)),
          "published r580 checkpoint line matches the variant under the print convention")

    print("[2] sixth structural variant (manual parse, centered-sum OLS, algebraic-deletion")
    print("    LOO envelope, squared-difference band test): full fit %.4f %+.5f env %.4f;"
          " history refit %.4f %+.5f env_h %.4f" % (a, b, env, ah, bh, envh))
    print("    published output regex-parsed: [1]/[2] fit lines, all 4 cross-class rows")
    print("    field-by-field, the 4/4 summary (worst %.4f = %s%% of envelope_h), the r574"
          % (worst, "%.0f" % (100 * worst / envh)))
    print("    above-cap note, the 4 full-fit reference bands and the r580 checkpoint line")
    print("    all match under the same print convention (string equality)")

    # ---------- [3] new robustness layers ----------
    # (a) pool membership + extrapolation map
    lmin = min(math.log(third[k]) for k in hist)
    lmax = max(math.log(third[k]) for k in hist)
    print("[3] new layers: (a) pool-membership and extrapolation map of the four test rows:")
    for k in tests:
        in_pool = k in full
        pos = (math.log(third[k]) - lmin) / (lmax - lmin)
        if k == 574:
            check(not in_pool and pos > 1.0,
                  "r574 is outside the 36-pair pool and extrapolates beyond the history"
                  " log-range (position %.3f)" % pos)
        else:
            check(in_pool and pos < 1.0,
                  "r%d is inside the 36-pair pool (in-sample for the full fit) and inside"
                  " the history log-range (position %.3f)" % (k, pos))
        print("    r%d: in the 36-pair model pool: %s; log(t) position within the clean"
              " history log-range: %.3f%s" % (k, "yes" if in_pool else "no ", pos,
              " (beyond the history max - extrapolation)" if pos > 1.0 else ""))
    # (b) Theil-Sen history refit
    xs_h = [math.log(third[k]) for k in hist]
    ys_h = [gate[k] / third[k] for k in hist]
    slopes = sorted((ys_h[j] - ys_h[i]) / (xs_h[j] - xs_h[i])
                    for i in range(len(xs_h)) for j in range(i + 1, len(xs_h)))
    b_ts = statistics.median(slopes)
    a_ts = statistics.median([y - b_ts * x for x, y in zip(xs_h, ys_h)])
    ins_ts = 0
    worst_ts = 0.0
    for k in tests:
        t, g = third[k], gate[k]
        p = fit_ab(a_ts, b_ts, t)
        ins_ts += band_ok(g, p, envh, t)
        worst_ts = max(worst_ts, abs(g / t - (a_ts + b_ts * math.log(t))))
    check(ins_ts == 4, "Theil-Sen cross-class replay: %d/4 INSIDE" % ins_ts)
    print("    (b) Theil-Sen history refit (median of %d pairwise slopes, OLS-free):"
          " %.4f %+.5f; %d/4 INSIDE, worst |rel| %.4f = %.0f%% of envelope_h - the"
          " cross-class verdicts do not depend on the least-squares estimator"
          % (len(slopes), a_ts, b_ts, ins_ts, worst_ts, 100 * worst_ts / envh))
    # (c) envelope_h jackknife
    envs = []
    flips = 0
    for drop in hist:
        keys = [k for k in hist if k != drop]
        aj, bj, envj = fit_env(keys)
        envs.append(envj)
        bad_rows = 0
        for k in tests:
            t, g = third[k], gate[k]
            if not band_ok(g, fit_ab(aj, bj, t), envj, t):
                bad_rows += 1
        if bad_rows:
            flips += 1
    check(flips == 0, "envelope_h jackknife: %d/23 refits flip a cross-class verdict" % flips)
    print("    (c) envelope_h jackknife (23 leave-one-history-out refits): env_h range"
          " [%.4f, %.4f] around env_h %.4f; cross-class verdict flips %d/23 - the 4/4"
          " transfer verdict is stable under every single history deletion"
          % (min(envs), max(envs), envh, flips))

    # ---------- [4] negative controls ----------
    # A: +20% gate tamper on r574 -> OUT
    gA = int(gate[574] * 1.2)
    pA = fit_ab(ah, bh, third[574])
    check(not band_ok(gA, pA, envh, third[574]),
          "control A re-fires: +20% r574 gate tamper leaves the history-only band")
    # B: 5% history gate tamper moves the refit
    kb = hist[0]
    tam_hist = dict(gate)
    tam_hist[kb] = int(gate[kb] * 1.05)
    ab, bb, envb = fit_env(hist, gate_override=tam_hist)
    m = re.search(r"\[6\] negative controls: A \(\+20% r574 gate tamper -> OUT\),"
                  r" B \(5% history tamper -> refit moves to ([\d.]+) ([-+][\d.]+)"
                  r" env ([\d.]+)\), C \(halved r574 third -> measured gate far outside"
                  r" the band\) all fire", pubtext)
    check(m and m.group(1) == "%.4f" % ab and m.group(2) == "%+.5f" % bb
          and m.group(3) == "%.4f" % envb,
          "published control-B refit numbers match the variant under the print convention")
    check(ab != ah or bb != bh or envb != envh, "control B re-fires: the refit moves")
    # C: r574 third halved (transcription error landing under the cap)
    tC = third[574] // 2
    check(tC < CAP, "control C: the halved r574 third lands under the cap")
    pC = fit_ab(ah, bh, tC)
    check(not band_ok(gate[574], pC, envh, tC),
          "control C re-fires: halved-third transcription error on r574 is caught")
    print("[4] negative controls re-fired: A (+20%% r574 gate tamper -> OUT), B (5%% history"
          " tamper on r%d -> refit %.4f %+.5f env %.4f), C (halved r574 third -> measured"
          " gate far outside the band)" % (kb, ab, bb, envb))

    # ---------- [5] result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 112th kit 6 stands: unchanged re-execution")
    print("byte-identical, every published number reproduced by a sixth structural variant")
    print("under exact print-convention string equality, and three new robustness layers")
    print("(pool/extrapolation map, Theil-Sen estimator, envelope_h jackknife) leave the")
    print("cross-class 4/4 transfer verdict intact. The map makes the sample structure")
    print("explicit: r574 is the only pure out-of-pool prediction target and extrapolates")
    print("13.9% beyond the history log-range; r580/r582/r585 are in-sample for the full")
    print("fit only.")
    print()
    print("Cross-class TRANSFER validation of the per-row rule on published bytes only;")
    print("no measurement was made and no verdict is consumed. Four rows is a small")
    print("sample; r574 is a single above-cap-third test point; the rules' misfire")
    print("probability on the battery is not bounded by this kit.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. No measurement has been made on this")
    print("host.")


if __name__ == "__main__":
    main()
