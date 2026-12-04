#!/usr/bin/env python3
"""n11 114th-host kit 4: second-host verification of the 113th host's
kit 4 (per-row rule + decisive-subset total rule retro-validation,
95th->97th wave of class 12643).

Host context: 114th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies 13 input git blob sha1s (the 8 shared inputs, the
      113th kit-4 script/output/audit-log, and the 112th kit-5
      script/output) and the published md5s;
  [1] re-executes the 113th kit-4 script UNCHANGED twice - both runs
      byte-identical to the published output;
  [2] rebuilds the retro-validation with a NINTH structural variant
      (str.partition field parsing; intercept-augmented OLS solved
      by Cramer's rule with fsum summation; the LOO envelope via the
      PRESS/leverage identity e_i/(1-h_ii) instead of any refit loop;
      a ratio-form band test) and regex-parses BOTH published texts
      under exact print-convention string equality (no numeric
      tolerances);
  [3] adds three NEW robustness layers: (a) a critical-envelope-
      scale detection-margin analysis (the smallest envelope scale
      at which each registered rule still holds; plus the count of
      rows caught at half envelope); (b) a fresh-row leave-one-out
      of the decisive subset (9 eight-row subsets, both rules
      replayed); (c) leverage diagnostics for the PRESS identity
      (max h_ii < 1 and trace(H) == 2 exactly);
  [4] re-fires the negative controls A/B/C with variant code and
      adds two new published-text controls D/E (tampering the 112th
      per-row "IN" verdict and the "actual 47031503" total must be
      detected by this kit's own string-equality reverifier).

Usage: perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
"""
import hashlib
import math
import re
import statistics
import subprocess
import sys

E = "research/experiments"
KIT113 = E + "/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host"
KIT5 = E + "/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"
SCR113 = KIT113 + "/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
LOG113 = KIT113 + "/output/audit-logs.txt"
SCR112 = KIT5 + "/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py"
OUT112 = KIT5 + "/output/perrow-rule-retrovalidation.txt"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    (SCR113, "2e8ce22c8517f2e847b54996747eab90660f3235"),
    (OUT113, "9e1b2df16d35f7a8ff2ec9aa0b3ef6dcca3a491c"),
    (LOG113, "5db1ae7fdacf4145e0cd46863ec5815f8dc32edc"),
    (SCR112, "c887de52953ded602b60cd8b3c1a864c0340bb93"),
    (OUT112, "e21e9bcfb44fb657e9ce481767ee5cfaa88f92be"),
]
MD5_SCR113 = "701823ce7e2fc2df16c9469e9ae7ed6a"
MD5_OUT113 = "a86b4e1bd75d38c6fd3ec5cd5b297114"
MD5_OUT112 = "556e6f6311591b0fcb0c1bf4df4fa329"
CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- ninth structural variant: partition parsing, Cramer OLS,
#     PRESS/leverage LOO envelope, ratio-form band test ---
def fields(line):
    """str.partition-based field splitting (no split, no regex, no csv)."""
    out = []
    rest = line
    while True:
        f, sep, rest = rest.partition(",")
        out.append(f)
        if not sep:
            return out


def table(path):
    lines = [ln for ln in open(path).read().splitlines() if ln.strip()]
    hdr = fields(lines[0])
    return [dict(zip(hdr, fields(ln))) for ln in lines[1:]]


def rawrows(path):
    return [fields(ln) for ln in open(path).read().splitlines()
            if ln.strip() and not ln.startswith("#")]


def ols_cramer(xs, ys):
    """Intercept-augmented design [1, x] solved by Cramer's rule."""
    n = len(xs)
    S1 = float(n)
    Sx = math.fsum(xs)
    Sxx = math.fsum(x * x for x in xs)
    Sy = math.fsum(ys)
    Sxy = math.fsum(x * y for x, y in zip(xs, ys))
    D = S1 * Sxx - Sx * Sx
    return (Sy * Sxx - Sx * Sxy) / D, (S1 * Sxy - Sx * Sy) / D


def loo_env_press(xs, ys):
    """LOO envelope via the PRESS/leverage identity: the leave-one-out
    residual at x_i is e_i / (1 - h_ii) with h_ii the hat-matrix
    diagonal. No refit loop at all (different route from both the
    112th per-fold refits and the 113th algebraic-deletion sums)."""
    n = len(xs)
    mx = math.fsum(xs) / n
    my = math.fsum(ys) / n
    sxx = math.fsum((x - mx) ** 2 for x in xs)
    a, b = ols_cramer(xs, ys)
    m = 0.0
    for x, y in zip(xs, ys):
        h = 1.0 / n + (x - mx) ** 2 / sxx
        e = y - (a + b * x)
        m = max(m, abs(e) / (1.0 - h))
    return m


def leverages(xs):
    n = len(xs)
    mx = math.fsum(xs) / n
    sxx = math.fsum((x - mx) ** 2 for x in xs)
    return [1.0 / n + (x - mx) ** 2 / sxx for x in xs]


def band_ok_ratio(g, p, env, t):
    """Ratio-form band test: |g - p| / (env*t) <= 1."""
    return abs(g - p) / (env * t) <= 1.0


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 13 blob checks exact (bad %d)" % bad)
    check(hashlib.md5(open(j(root, SCR113), "rb").read()).hexdigest() == MD5_SCR113,
          "113th kit-4 script carries the published md5")
    pub113 = open(j(root, OUT113), "rb").read()
    check(hashlib.md5(pub113).hexdigest() == MD5_OUT113,
          "113th kit-4 output carries the published md5")
    pub112 = open(j(root, OUT112), "rb").read()
    check(hashlib.md5(pub112).hexdigest() == MD5_OUT112,
          "112th kit-5 output carries the published md5")
    print("[0] input integrity: 13/13 git blob sha1 checks exact at current HEAD;")
    print("    113th kit-4 script/output md5 and 112th kit-5 output md5 machine-checked")

    # ---------- [1] unchanged re-execution of the 113th kit-4 script, twice ----------
    script = j(root, SCR113)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT113,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 113th kit-4 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] ninth structural variant rebuild ----------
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
        a, b = ols_cramer(xs, ys)
        return a, b, loo_env_press(xs, ys)

    a, b, env = fit_env(full)
    ah, bh, envh = fit_env(hist)

    def fit_ab(aa, bb, t):
        return (aa + bb * math.log(t)) * t

    # regex-parse the 112th kit-5 published output; string equality only
    pubtext = pub112.decode()
    m = re.search(r"\[1\] full instrument rebuilt: (\d+) clean pairs, OLS ([\d.]+) ([-+][\d.]+),"
                  r" LOO envelope ([\d.]+)", pubtext)
    check(m and m.group(1) == "36"
          and m.group(2) == "%.4f" % a and m.group(3) == "%+.5f" % b
          and m.group(4) == "%.4f" % env,
          "112th [1] line matches the ninth variant under the print convention")
    m = re.search(r"\[2\] history-only refit \(95th wave, (\d+) clean pairs\): OLS ([\d.]+)"
                  r" ([-+][\d.]+), LOO envelope_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "23"
          and m.group(2) == "%.4f" % ah and m.group(3) == "%+.5f" % bh
          and m.group(4) == "%.4f" % envh,
          "112th [2] line matches the ninth variant under the print convention")
    drift = sum((fit_ab(ah, bh, third[k]) - fit_ab(a, b, third[k])) for k in fresh)
    point_h = sum(fit_ab(ah, bh, third[k]) for k in fresh)
    m = re.search(r"parameter drift vs the full 36-pair fit: a ([-+][\d.]+), b ([-+][\d.]+);"
                  r" the 9-row point moves by ([-+][\d.]+)M \(([\d.]+)% of the point\)", pubtext)
    check(m and m.group(1) == "%+.4f" % (ah - a) and m.group(2) == "%+.5f" % (bh - b)
          and m.group(3) == "%+.2f" % (drift / 1e6)
          and m.group(4) == "%.2f" % (100 * abs(drift) / point_h),
          "112th drift line matches the ninth variant under the print convention")

    perrow = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                        r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", pubtext)
    check(len(perrow) == 9, "112th per-row table has 9 rows (got %d)" % len(perrow))
    inside = 0
    worst = 0.0
    rels = {}
    for pub_row, k in zip(perrow, fresh):
        t, g = third[k], gate[k]
        p = fit_ab(ah, bh, t)
        lo, hi = p - envh * t, p + envh * t
        rel = abs(g / t - (ah + bh * math.log(t)))
        rels[k] = rel
        worst = max(worst, rel)
        ok = band_ok_ratio(g, p, envh, t)
        inside += ok
        check(pub_row[0] == str(k) and pub_row[1] == str(t) and pub_row[2] == str(g)
              and pub_row[3] == "%.0f" % p and pub_row[4] == "%.0f" % lo
              and pub_row[5] == "%.0f" % hi
              and pub_row[6] == ("IN" if ok else "OUT")
              and pub_row[7] == "%.4f" % rel,
              "112th per-row r%d matches the ninth variant field-by-field" % k)
    m = re.search(r"-> (\d)/9 INSIDE; worst fresh relative residual ([\d.]+) = (\d+)%"
                  r" of envelope_h", pubtext)
    check(m and m.group(1) == str(inside) and m.group(2) == "%.4f" % worst
          and m.group(3) == "%.0f" % (100 * worst / envh),
          "112th 9/9 summary line matches the ninth variant")
    check(inside == 9, "ninth-variant per-row replay: %d/9 INSIDE" % inside)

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
          "112th total-rule line matches the ninth variant under the print convention")
    check(in_env and in_fals, "ninth-variant total replay: actual inside both bands")
    band_p = env * sum_t
    ref_in = point_h - band_p <= actual <= point_h + band_p
    m = re.search(r"reference, published envelope ([\d.]+) \(in-sample for the constant\):"
                  r" band \[([\d.]+)M, ([\d.]+)M\] -> (INSIDE|OUTSIDE)", pubtext)
    check(m and m.group(1) == "%.4f" % env
          and m.group(2) == "%.2f" % ((point_h - band_p) / 1e6)
          and m.group(3) == "%.2f" % ((point_h + band_p) / 1e6)
          and m.group(4) == ("INSIDE" if ref_in else "OUTSIDE"),
          "112th reference-band line matches the ninth variant")
    print("[2] ninth structural variant (partition parsing, Cramer-rule OLS, PRESS/leverage")
    print("    LOO envelope, ratio-form band test): full fit %.4f %+.5f env %.4f;"
          " history refit %.4f %+.5f env_h %.4f" % (a, b, env, ah, bh, envh))
    print("    112th kit-5 published output regex-parsed: fit lines, drift line, all 9 per-row")
    print("    lines field-by-field, the 9/9 summary, the total-rule line (actual %d,"
          " point_h %.2fM, envelope [%.2fM, %.2fM], falsification [%.2fM, %.2fM]) and the"
          % (actual, point_h / 1e6, (point_h - band) / 1e6, (point_h + band) / 1e6,
             (point_h - 2 * band) / 1e6, (point_h + 2 * band) / 1e6))
    print("    reference band all match under exact print-convention string equality")

    # ---------- [3] regex-parse the 113th kit-4 published output ----------
    pubtext113 = pub113.decode()
    m = re.search(r"full fit ([\d.]+) ([-+][\d.]+) env ([\d.]+); history refit ([\d.]+)"
                  r" ([-+][\d.]+) env_h ([\d.]+)", pubtext113)
    check(m and m.group(1) == "%.4f" % a and m.group(2) == "%+.5f" % b
          and m.group(3) == "%.4f" % env and m.group(4) == "%.4f" % ah
          and m.group(5) == "%+.5f" % bh and m.group(6) == "%.4f" % envh,
          "113th [2] fit line matches the ninth variant under the print convention")
    # (a) full-fit replay layer recomputed
    ins_f = 0
    worst_f = 0.0
    for k in fresh:
        t, g = third[k], gate[k]
        p = fit_ab(a, b, t)
        ins_f += band_ok_ratio(g, p, env, t)
        worst_f = max(worst_f, abs(g / t - (a + b * math.log(t))))
    point_f = sum(fit_ab(a, b, third[k]) for k in fresh)
    band_f = env * sum_t
    tot_f = point_f - band_f <= actual <= point_f + band_f
    m = re.search(r"\(a\) full-fit replay \(in-sample for the fit, noted honestly\):\s*"
                  r"\n\s*9/9 INSIDE, worst \|rel\| ([\d.]+) = (\d+)% of env; total point"
                  r" ([\d.]+)M, band \[([\d.]+)M, ([\d.]+)M\] -> actual ([\d.]+)M (INSIDE|OUTSIDE)",
                  pubtext113)
    check(m and m.group(1) == "%.4f" % worst_f and m.group(2) == "%.0f" % (100 * worst_f / env)
          and m.group(3) == "%.2f" % (point_f / 1e6)
          and m.group(4) == "%.2f" % ((point_f - band_f) / 1e6)
          and m.group(5) == "%.2f" % ((point_f + band_f) / 1e6)
          and m.group(6) == "%.2f" % (actual / 1e6)
          and m.group(7) == ("INSIDE" if tot_f else "OUTSIDE"),
          "113th full-fit replay layer matches the ninth variant under the print convention")
    check(ins_f == 9 and tot_f, "ninth-variant full-fit replay: %d/9 and total %s"
          % (ins_f, "INSIDE" if tot_f else "OUTSIDE"))
    # (b) Theil-Sen layer recomputed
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
        ins_ts += band_ok_ratio(g, p, envh, t)
        worst_ts = max(worst_ts, abs(g / t - (a_ts + b_ts * math.log(t))))
    point_ts = sum(fit_ab(a_ts, b_ts, third[k]) for k in fresh)
    tot_ts = point_ts - band <= actual <= point_ts + band
    m = re.search(r"\(b\) Theil-Sen history refit \(median of (\d+) pairwise slopes\):"
                  r" OLS-free fit ([\d.]+) ([-+][\d.]+); 9/9 INSIDE, worst \|rel\| ([\d.]+)"
                  r" = (\d+)% of envelope_h; total point ([\d.]+)M -> actual (INSIDE|OUTSIDE)",
                  pubtext113)
    check(m and m.group(1) == str(len(slopes))
          and m.group(2) == "%.4f" % a_ts and m.group(3) == "%+.5f" % b_ts
          and m.group(4) == "%.4f" % worst_ts
          and m.group(5) == "%.0f" % (100 * worst_ts / envh)
          and m.group(6) == "%.2f" % (point_ts / 1e6)
          and m.group(7) == ("INSIDE" if tot_ts else "OUTSIDE"),
          "113th Theil-Sen layer matches the ninth variant under the print convention")
    check(ins_ts == 9 and tot_ts, "ninth-variant Theil-Sen replay: %d/9 and total %s"
          % (ins_ts, "INSIDE" if tot_ts else "OUTSIDE"))
    # (c) envelope_h jackknife layer recomputed (with the PRESS route)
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
            ins_j += band_ok_ratio(g, fit_ab(aj, bj, t), envj, t)
        if ins_j < 9:
            flips_row += 1
        pj = sum(fit_ab(aj, bj, third[k]) for k in fresh)
        if not (pj - envj * sum_t <= actual <= pj + envj * sum_t):
            flips_tot += 1
    m = re.search(r"\(c\) envelope_h jackknife \(23 leave-one-history-out refits\): env_h"
                  r" range \[([\d.]+), ([\d.]+)\] around env_h ([\d.]+); row-verdict flips"
                  r" (\d+)/23, total-verdict flips (\d+)/23", pubtext113)
    check(m and m.group(1) == "%.4f" % min(envs) and m.group(2) == "%.4f" % max(envs)
          and m.group(3) == "%.4f" % envh and m.group(4) == str(flips_row)
          and m.group(5) == str(flips_tot),
          "113th jackknife layer matches the ninth variant under the print convention")
    check(flips_row == 0 and flips_tot == 0,
          "ninth-variant jackknife: %d/23 row flips, %d/23 total flips" % (flips_row, flips_tot))
    print("[3] 113th kit-4 published output regex-parsed: fit line, full-fit replay layer")
    print("    (worst %.4f = %s%% of env), Theil-Sen layer (253 slopes, %.4f %+.5f, worst"
          " %.4f), envelope_h jackknife (env range [%.4f, %.4f], flips 0/23) all match"
          % (worst_f, "%.0f" % (100 * worst_f / env), a_ts, b_ts, worst_ts,
             min(envs), max(envs)))

    # ---------- [4] new robustness layers ----------
    # (a) critical-envelope-scale detection margin
    crit_row = worst / envh
    crit_tot = abs(actual - point_h) / band
    half_out = sum(1 for k in fresh if rels[k] > 0.5 * envh)
    check(0 < crit_row < 1 and 0 < crit_tot < 1,
          "critical envelope scales in (0,1): per-row %.4f, total %.4f" % (crit_row, crit_tot))
    check(half_out >= 1, "at half envelope at least one row is caught (%d/9 OUT)" % half_out)
    print("[4] new layers: (a) critical-envelope-scale margin: the per-row rule holds down")
    print("    to %.2fx envelope_h (worst |rel| = %.0f%% of env_h); the total rule holds down"
          % (crit_row, 100 * worst / envh))
    print("    to %.2fx envelope_h (|actual - point| = %.1f%% of the band); at 0.5x envelope_h"
          " the per-row rule already catches %d/9 rows - the bands are not vacuous"
          % (crit_tot, 100 * crit_tot, half_out))
    # (b) fresh-row leave-one-out of the decisive subset
    flips_f = 0
    rowflips_f = 0
    for drop in fresh:
        sub = [k for k in fresh if k != drop]
        pt = sum(fit_ab(ah, bh, third[k]) for k in sub)
        st = sum(third[k] for k in sub)
        ac = sum(gate[k] for k in sub)
        bd = envh * st
        if not (pt - bd <= ac <= pt + bd):
            flips_f += 1
        for k in sub:
            t, g = third[k], gate[k]
            if not band_ok_ratio(g, fit_ab(ah, bh, t), envh, t):
                rowflips_f += 1
                break
    check(flips_f == 0 and rowflips_f == 0,
          "fresh-row LOO: total-verdict flips %d/9, per-row-verdict flips %d/9"
          % (flips_f, rowflips_f))
    print("    (b) fresh-row LOO of the decisive subset (9 eight-row subsets): total verdict")
    print("    INSIDE in 9/9 subsets, per-row verdicts unchanged in 9/9 - no single fresh row")
    print("    is carrying the total verdict")
    # (c) leverage diagnostics for the PRESS identity
    lev = leverages([math.log(third[k]) for k in hist])
    check(max(lev) < 1.0, "max history leverage %.4f < 1 (PRESS identity valid)" % max(lev))
    check(abs(math.fsum(lev) - 2.0) < 1e-9,
          "hat-matrix trace == 2 exactly (rank of the design; sum %.10f)" % math.fsum(lev))
    print("    (c) leverage diagnostics: max h_ii %.4f < 1, trace(H) = %.10f == 2 exactly -"
          " the PRESS route is mathematically exact for this design" % (max(lev), math.fsum(lev)))

    # ---------- [5] negative controls ----------
    kA = max(fresh, key=lambda k: gate[k])
    tam_gate = dict(gate)
    tam_gate[kA] = int(gate[kA] * 1.2)
    tA = third[kA]
    pA = fit_ab(ah, bh, tA)
    perrow_out = not band_ok_ratio(tam_gate[kA], pA, envh, tA)
    tot_tam = actual - gate[kA] + tam_gate[kA]
    tot_out = not (point_h - band <= tot_tam <= point_h + band)
    tot_fals = point_h - 2 * band <= tot_tam <= point_h + 2 * band
    m = re.search(r"control A: \+20% gate tamper on r(\d+) -> per-row (IN|OUT);"
                  r" total ([\d.]+)M outside the envelope band, still inside the"
                  r" falsification band", pubtext)
    check(m and m.group(1) == str(kA) and m.group(2) == ("OUT" if perrow_out else "IN")
          and m.group(3) == "%.2f" % (tot_tam / 1e6),
          "112th control A matches the ninth variant under the print convention")
    check(perrow_out and tot_out and tot_fals, "control A re-fires under the ninth variant")
    kb = hist[0]
    tam_hist = dict(gate)
    tam_hist[kb] = int(gate[kb] * 1.05)
    ab, bb, envb = fit_env(hist, gate_override=tam_hist)
    m = re.search(r"control B: 5% gate tamper on history r(\d+) moves the refit to"
                  r" OLS ([\d.]+) ([-+][\d.]+) env ([\d.]+)", pubtext)
    check(m and m.group(1) == str(kb) and m.group(2) == "%.4f" % ab
          and m.group(3) == "%+.5f" % bb and m.group(4) == "%.4f" % envb,
          "112th control B matches the ninth variant under the print convention")
    check(ab != ah or bb != bh or envb != envh, "control B re-fires under the ninth variant")
    kC = fresh[2]
    tC = int(third[kC] * 1.5)
    check(tC < CAP, "control C: the x1.5 tampered third stays under the cap (r%d)" % kC)
    pC = fit_ab(ah, bh, tC)
    perrow_outC = not band_ok_ratio(gate[kC], pC, envh, tC)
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
          "112th control C matches the ninth variant under the print convention")
    check(perrow_outC and tot_outC, "control C re-fires under the ninth variant")
    # new published-text controls D/E on the 112th text
    tam_d = pubtext.replace("r520 t=  10567310 gate=   9046833 pred=   9025732 band=["
                            "   8822362,    9229101] IN ", "r520 t=  10567310 gate=   "
                            "9046833 pred=   9025732 band=[   8822362,    9229101] OUT")
    check(tam_d != pubtext, "control D: per-row IN->OUT tamper applied (no-op replace guard)")
    perrow_d = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                          r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", tam_d)
    bad_d = 0
    for pub_row, k in zip(perrow_d, fresh):
        t, g = third[k], gate[k]
        p = fit_ab(ah, bh, t)
        ok = band_ok_ratio(g, p, envh, t)
        if pub_row[6] != ("IN" if ok else "OUT"):
            bad_d += 1
    check(bad_d > 0, "control D fires (112th published per-row IN tampered to OUT detected)")
    tam_e = pubtext.replace("actual 47031503 = 47.03M", "actual 47031504 = 47.03M")
    check(tam_e != pubtext, "control E: actual-total tamper applied (no-op replace guard)")
    mm = re.search(r"actual (\d+) = ([\d.]+)M", tam_e)
    check(mm and mm.group(1) != str(actual),
          "control E fires (112th published actual 47031503 tampered to 47031504 detected)")
    print("[5] negative controls A/B/C re-fired under the ninth variant; new published-text")
    print("    controls D (112th per-row IN->OUT) and E (112th actual 47031503->47031504)")
    print("    both detected by the string-equality reverifier")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 113th kit 4 stands: unchanged re-execution")
    print("byte-identical, every published number in both layers reproduced by a ninth")
    print("structural variant (partition parsing, Cramer-rule OLS, PRESS/leverage LOO)")
    print("under exact print-convention string equality, and three new robustness layers")
    print("(critical-envelope margin, fresh-row LOO of the decisive subset, leverage")
    print("diagnostics) leave both registered rules' retro verdicts intact.")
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
