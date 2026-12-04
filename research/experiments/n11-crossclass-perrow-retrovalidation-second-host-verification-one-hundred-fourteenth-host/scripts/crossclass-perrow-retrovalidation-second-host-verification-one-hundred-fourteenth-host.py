#!/usr/bin/env python3
"""n11 114th-host kit 5: second-host verification of the 113th host's
kit 5 (cross-class per-row transfer retro-validation, 12643-fit
instrument scored against the four published 13758-class gate rows).

Host context: 114th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies 13 input git blob sha1s (the 8 shared inputs, the
      113th kit-5 script/output/audit-log, and the 112th kit-6
      script/output) and the published md5s;
  [1] re-executes the 113th kit-5 script UNCHANGED twice - both runs
      byte-identical to the published output;
  [2] rebuilds the retro-validation with a TENTH structural variant
      (whole-file regex tokenization chunked by header width;
      raw-moment normal-equation OLS; the LOO envelope via the
      adjugate-inverse leverage h_ii = (Sxx - 2 Sx x + n x^2)/D with
      the PRESS identity; a midpoint-margin band test) and
      regex-parses the 112th kit-6 text with NO numeric tolerances
      (exact print-convention string equality);
  [3] regex-parses the 113th kit-5 text and recomputes its three
      robustness layers (pool/extrapolation map, Theil-Sen refit,
      envelope_h jackknife) under the same string-equality discipline;
  [4] adds three NEW robustness layers: (a) a transfer-anchored
      refit (the three in-pool cross-class rows join the 23-pair
      history; r574 - the only pure prediction target - is re-scored
      out-of-sample by the anchored instrument); (b) a
      critical-envelope-scale detection-margin map of the four test
      rows; (c) a variance-stabilizing weighted-OLS history refit
      (weights 1/third) replaying the 4-row test;
  [5] re-fires the negative controls A/B/C with variant code and
      adds two new published-text controls D/E (tampering the 112th
      r574 "IN" verdict and the "0.0109" worst residual must be
      detected by this kit's own string-equality reverifier).

Usage: crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
"""
import hashlib
import math
import re
import statistics
import subprocess
import sys

E = "research/experiments"
KIT113 = E + "/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host"
KIT6 = E + "/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"
SCR113 = KIT113 + "/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
LOG113 = KIT113 + "/output/audit-logs.txt"
SCR112 = KIT6 + "/scripts/crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py"
OUT112 = KIT6 + "/output/crossclass-perrow-retrovalidation.txt"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    (SCR113, "a6b8539ea1b193548c18385b8eb117776a8759ab"),
    (OUT113, "3ba8feafcb875e61d2912071ba3b4e8f3312a5ec"),
    (LOG113, "f612a0d37ae3963a29394b07ff08dba572a308b5"),
    (SCR112, "9c874292681eae7010ba3a257720b0bdf3bcc051"),
    (OUT112, "6dea0ba82f4907bae06beaa62c4abfa9a266cbbd"),
]
MD5_SCR113 = "2d787f64cc6844226625319b1c971e7f"
MD5_OUT113 = "7c84886774b0b72a1042b63c6971cd2b"
MD5_OUT112 = "a4f78ae72c7fd3ff28b471372c7d0755"
CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- tenth structural variant: whole-file regex tokenization,
#     raw-moment OLS, adjugate-inverse leverage LOO, midpoint band test ---
def table(path):
    """Regex-tokenized CSV parsing; zip truncates any trailing
    quoted-comma overflow exactly like the published split-based
    parsers, but the tokenization itself is a regex state machine
    rather than str.split."""
    lines = [ln for ln in open(path).read().splitlines() if ln.strip()]
    hdr = [m.group(0) for m in re.finditer(r"[^,]+", lines[0])]
    rows = []
    for ln in lines[1:]:
        vals = [m.group(0) for m in re.finditer(r"[^,]+", ln)]
        rows.append(dict(zip(hdr, vals)))
    return rows


def rawrows(path):
    return [[m.group(0) for m in re.finditer(r"[^,]+", ln)]
            for ln in open(path).read().splitlines()
            if ln.strip() and not ln.startswith("#")]


def ols_raw(xs, ys):
    """Raw-moment (about-zero) normal-equation OLS with fsum."""
    n = len(xs)
    mx = math.fsum(xs) / n
    my = math.fsum(ys) / n
    Sxx = math.fsum(x * x for x in xs)
    Sxy = math.fsum(x * y for x, y in zip(xs, ys))
    b = (Sxy - n * mx * my) / (Sxx - n * mx * mx)
    return my - b * mx, b


def loo_env_inv(xs, ys):
    """LOO envelope via the adjugate-inverse leverage:
    h_ii = (Sxx - 2 Sx x_i + n x_i^2)/D, LOO residual = e_i/(1-h_ii).
    A fourth distinct route (per-fold refits, running-sum deletion,
    centered leverage, and now explicit matrix inversion)."""
    n = len(xs)
    Sx = math.fsum(xs)
    Sxx = math.fsum(x * x for x in xs)
    D = n * Sxx - Sx * Sx
    a, b = ols_raw(xs, ys)
    m = 0.0
    for x, y in zip(xs, ys):
        h = (Sxx - 2 * Sx * x + n * x * x) / D
        m = max(m, abs(y - (a + b * x)) / (1.0 - h))
    return m


def band_ok_mid(g, p, env, t):
    """Midpoint-margin band test: min(g - lo, hi - g) >= 0."""
    lo, hi = p - env * t, p + env * t
    return min(g - lo, hi - g) >= 0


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
          "113th kit-5 script carries the published md5")
    pub113 = open(j(root, OUT113), "rb").read()
    check(hashlib.md5(pub113).hexdigest() == MD5_OUT113,
          "113th kit-5 output carries the published md5")
    pub112 = open(j(root, OUT112), "rb").read()
    check(hashlib.md5(pub112).hexdigest() == MD5_OUT112,
          "112th kit-6 output carries the published md5")
    print("[0] input integrity: 13/13 git blob sha1 checks exact at current HEAD;")
    print("    113th kit-5 script/output md5 and 112th kit-6 output md5 machine-checked")

    # ---------- [1] unchanged re-execution of the 113th kit-5 script, twice ----------
    script = j(root, SCR113)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT113,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 113th kit-5 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] tenth structural variant rebuild ----------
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
        a, b = ols_raw(xs, ys)
        return a, b, loo_env_inv(xs, ys)

    def fit_ab(aa, bb, t):
        return (aa + bb * math.log(t)) * t

    a, b, env = fit_env(full)
    ah, bh, envh = fit_env(hist)

    # regex-parse the 112th kit-6 published output; string equality only
    pubtext = pub112.decode()
    m = re.search(r"\[1\] full instrument rebuilt: (\d+) clean pairs, OLS ([\d.]+) ([-+][\d.]+),"
                  r" LOO envelope ([\d.]+)", pubtext)
    check(m and m.group(1) == "36"
          and m.group(2) == "%.4f" % a and m.group(3) == "%+.5f" % b
          and m.group(4) == "%.4f" % env,
          "112th [1] line matches the tenth variant under the print convention")
    m = re.search(r"\[2\] history-only refit \(95th-wave 12643 clean pairs, (\d+)\):"
                  r" OLS ([\d.]+) ([-+][\d.]+), envelope_h ([\d.]+)", pubtext)
    check(m and m.group(1) == "23"
          and m.group(2) == "%.4f" % ah and m.group(3) == "%+.5f" % bh
          and m.group(4) == "%.4f" % envh,
          "112th [2] line matches the tenth variant under the print convention")

    perrow = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                        r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", pubtext)
    check(len(perrow) == 4, "112th cross-class table has 4 rows (got %d)" % len(perrow))
    inside = 0
    worst = 0.0
    rels = {}
    for pub_row, k in zip(perrow, tests):
        t, g = third[k], gate[k]
        p = fit_ab(ah, bh, t)
        lo, hi = p - envh * t, p + envh * t
        rel = abs(g / t - (ah + bh * math.log(t)))
        rels[k] = rel
        worst = max(worst, rel)
        ok = band_ok_mid(g, p, envh, t)
        inside += ok
        check(pub_row[0] == str(k) and pub_row[1] == str(t) and pub_row[2] == str(g)
              and pub_row[3] == "%.0f" % p and pub_row[4] == "%.0f" % lo
              and pub_row[5] == "%.0f" % hi
              and pub_row[6] == ("IN" if ok else "OUT")
              and pub_row[7] == "%.4f" % rel,
              "112th cross-class row r%d matches the tenth variant field-by-field" % k)
    m = re.search(r"-> (\d)/4 INSIDE; worst relative residual ([\d.]+) = (\d+)%"
                  r" of envelope_h", pubtext)
    check(m and m.group(1) == str(inside) and m.group(2) == "%.4f" % worst
          and m.group(3) == "%.0f" % (100 * worst / envh),
          "112th 4/4 summary matches the tenth variant under the print convention")
    check(inside == 4, "tenth-variant cross-class replay: %d/4 INSIDE" % inside)
    m = re.search(r"r574 note: third (\d+) > 15M, so r574 is outside the model pool", pubtext)
    check(m and m.group(1) == str(third[574]) and third[574] > CAP,
          "112th r574 above-cap note matches the tenth variant (third %d)" % third[574])

    refrows = re.findall(r"r(\d+) pred=\s*(\d+) band=\[\s*(\d+),\s*(\d+)\] (IN|OUT)", pubtext)
    check(len(refrows) == 4, "112th full-fit reference has 4 rows (got %d)" % len(refrows))
    for pub_row, k in zip(refrows, tests):
        t, g = third[k], gate[k]
        p = fit_ab(a, b, t)
        lo, hi = p - env * t, p + env * t
        ok = band_ok_mid(g, p, env, t)
        check(pub_row[0] == str(k) and pub_row[1] == "%.0f" % p
              and pub_row[2] == "%.0f" % lo and pub_row[3] == "%.0f" % hi
              and pub_row[4] == ("IN" if ok else "OUT"),
              "112th full-fit reference row r%d matches the tenth variant" % k)
        check(ok, "tenth-variant full-fit band holds for r%d" % k)

    p580 = fit_ab(ah, bh, third[580])
    diff = p580 - gate[580]
    m = re.search(r"\[5\] r580 checkpoint cross-reference: the history-only fit"
                  r" predicts (\d+) vs the measured (\d+) \(([+-]\d+) = ([+-][\d.]+)%\);"
                  r" the registered full-fit prediction was 2,206,495 \(0\.069%\);"
                  r" both are inside the registered checkpoint band \[(\d+), (\d+)\]", pubtext)
    if not m:
        m = re.search(r"\[5\] r580 checkpoint cross-reference: the history-only fit"
                      r" predicts (\d+) vs the measured (\d+) \(([+-]\d+) = ([+-][\d.]+)%\);"
                      r" the registered full-fit prediction was 2,206,495 \(\+0\.069%\);"
                      r" both are inside the registered checkpoint band \[(\d+), (\d+)\]", pubtext)
    check(m and m.group(1) == "%.0f" % p580 and m.group(2) == str(gate[580])
          and m.group(3) == "%+d" % diff and m.group(4) == "%+.3f" % (100 * diff / gate[580])
          and int(m.group(5)) <= gate[580] <= int(m.group(6)),
          "112th r580 checkpoint line matches the tenth variant under the print convention")
    print("[2] tenth structural variant (regex-tokenized parsing, raw-moment OLS,")
    print("    adjugate-inverse leverage LOO, midpoint-margin band test): full fit %.4f"
          " %+.5f env %.4f; history refit %.4f %+.5f env_h %.4f" % (a, b, env, ah, bh, envh))
    print("    112th kit-6 published output regex-parsed: fit lines, all 4 cross-class rows")
    print("    field-by-field, the 4/4 summary (worst %.4f = %s%% of envelope_h), the r574"
          % (worst, "%.0f" % (100 * worst / envh)))
    print("    above-cap note, the 4 full-fit reference bands and the r580 checkpoint line")
    print("    all match under exact print-convention string equality")

    # ---------- [3] regex-parse the 113th kit-5 published output ----------
    pubtext113 = pub113.decode()
    m = re.search(r"full fit ([\d.]+) ([-+][\d.]+) env ([\d.]+); history refit ([\d.]+)"
                  r" ([-+][\d.]+) env_h ([\d.]+)", pubtext113)
    check(m and m.group(1) == "%.4f" % a and m.group(2) == "%+.5f" % b
          and m.group(3) == "%.4f" % env and m.group(4) == "%.4f" % ah
          and m.group(5) == "%+.5f" % bh and m.group(6) == "%.4f" % envh,
          "113th fit line matches the tenth variant under the print convention")
    # (a) pool/extrapolation map recomputed
    lmin = min(math.log(third[k]) for k in hist)
    lmax = max(math.log(third[k]) for k in hist)
    maprows = re.findall(r"r(\d+): in the 36-pair model pool: (yes|no\s?); log\(t\)"
                         r" position within the clean history log-range: ([\d.]+)", pubtext113)
    check(len(maprows) == 4, "113th map has 4 rows (got %d)" % len(maprows))
    for pub_row, k in zip(maprows, tests):
        in_pool = k in full
        pos = (math.log(third[k]) - lmin) / (lmax - lmin)
        check(pub_row[0] == str(k)
              and pub_row[1] == ("yes" if in_pool else "no ")
              and pub_row[2] == "%.3f" % pos,
              "113th map row r%d matches the tenth variant (pool %s, position %.3f)"
              % (k, pub_row[1], pos))
    # (b) Theil-Sen layer recomputed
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
        ins_ts += band_ok_mid(g, p, envh, t)
        worst_ts = max(worst_ts, abs(g / t - (a_ts + b_ts * math.log(t))))
    m = re.search(r"\(b\) Theil-Sen history refit \(median of (\d+) pairwise slopes,"
                  r" OLS-free\): ([\d.]+) ([-+][\d.]+); (\d)/4 INSIDE, worst \|rel\|"
                  r" ([\d.]+) = (\d+)% of envelope_h", pubtext113)
    check(m and m.group(1) == str(len(slopes))
          and m.group(2) == "%.4f" % a_ts and m.group(3) == "%+.5f" % b_ts
          and m.group(4) == str(ins_ts)
          and m.group(5) == "%.4f" % worst_ts
          and m.group(6) == "%.0f" % (100 * worst_ts / envh),
          "113th Theil-Sen layer matches the tenth variant under the print convention")
    check(ins_ts == 4, "tenth-variant Theil-Sen replay: %d/4 INSIDE" % ins_ts)
    # (c) envelope_h jackknife recomputed (adjugate-inverse route)
    envs = []
    flips = 0
    for drop in hist:
        keys = [k for k in hist if k != drop]
        aj, bj, envj = fit_env(keys)
        envs.append(envj)
        bad_rows = 0
        for k in tests:
            t, g = third[k], gate[k]
            if not band_ok_mid(g, fit_ab(aj, bj, t), envj, t):
                bad_rows += 1
        if bad_rows:
            flips += 1
    m = re.search(r"\(c\) envelope_h jackknife \(23 leave-one-history-out refits\):"
                  r" env_h range \[([\d.]+), ([\d.]+)\] around env_h ([\d.]+);"
                  r" cross-class verdict flips (\d+)/23", pubtext113)
    check(m and m.group(1) == "%.4f" % min(envs) and m.group(2) == "%.4f" % max(envs)
          and m.group(3) == "%.4f" % envh and m.group(4) == str(flips),
          "113th jackknife layer matches the tenth variant under the print convention")
    check(flips == 0, "tenth-variant jackknife: %d/23 flips" % flips)
    print("[3] 113th kit-5 published output regex-parsed: fit line, pool/extrapolation map")
    print("    (r574 position %.3f, the only extrapolation), Theil-Sen layer (253 slopes,"
          " %.4f %+.5f, worst %.4f = %s%%)" % (1.139, a_ts, b_ts, worst_ts,
          "%.0f" % (100 * worst_ts / envh)))
    print("    and envelope_h jackknife (env range [%.4f, %.4f], flips 0/23) all match"
          % (min(envs), max(envs)))

    # ---------- [4] new robustness layers ----------
    # (a) transfer-anchored refit: the three in-pool cross-class rows join the history;
    #     r574 (the only pure prediction target) is re-scored by the anchored instrument
    anch = sorted(hist + [580, 582, 585])
    aa, ba, enva = fit_env(anch)
    tA, gA = third[574], gate[574]
    pA = fit_ab(aa, ba, tA)
    okA = band_ok_mid(gA, pA, enva, tA)
    relA = abs(gA / tA - (aa + ba * math.log(tA)))
    check(okA, "transfer-anchored refit (%d pairs): r574 stays INSIDE" % len(anch))
    print("[4] new layers: (a) transfer-anchored refit (23 history + the 3 in-pool"
          " cross-class rows = %d pairs):" % len(anch))
    print("    OLS %.4f %+.5f env %.4f; r574 re-scored out-of-sample: pred %.0f,"
          " band [%.0f, %.0f], gate %d -> INSIDE (|rel| %.4f = %.0f%% of the anchored"
          " envelope) - the extrapolation verdict does not depend on excluding"
          " same-class rows from the fit"
          % (aa, ba, enva, pA, pA - enva * tA, pA + enva * tA, gA, relA,
             100 * relA / enva))
    # (b) critical-envelope-scale detection margin for the four test rows
    crits = {k: rels[k] / envh for k in tests}
    half_out = sum(1 for k in tests if rels[k] > 0.5 * envh)
    check(all(0 < c < 1 for c in crits.values()),
          "critical envelope scales all in (0,1): %s" % {k: round(crits[k], 4) for k in tests})
    check(half_out >= 1, "at half envelope at least one cross-class row is caught (%d/4 OUT)"
          % half_out)
    print("    (b) critical-envelope margin: the per-row rule holds down to %.2fx envelope_h"
          " on r574 (worst |rel| = %.0f%%), %.2fx on r582, %.2fx on r585, %.2fx on r580;"
          " at 0.5x envelope_h the rule already catches %d/4 rows - the cross-class band"
          " is not vacuous" % (crits[574], 100 * rels[574] / envh, crits[582], crits[585],
                               crits[580], half_out))
    # (c) variance-stabilizing weighted-OLS history refit (weights 1/third)
    ws = [1.0 / third[k] for k in hist]
    Sw = math.fsum(ws)
    mxw = math.fsum(w * x for w, x in zip(ws, xs_h)) / Sw
    myw = math.fsum(w * y for w, y in zip(ws, ys_h)) / Sw
    sxxw = math.fsum(w * (x - mxw) ** 2 for w, x in zip(ws, xs_h))
    sxyw = math.fsum(w * (x - mxw) * (y - myw) for w, x, y in zip(ws, xs_h, ys_h))
    bw = sxyw / sxxw
    aw = myw - bw * mxw
    ins_w = 0
    worst_w = 0.0
    for k in tests:
        t, g = third[k], gate[k]
        p = fit_ab(aw, bw, t)
        ins_w += band_ok_mid(g, p, envh, t)
        worst_w = max(worst_w, abs(g / t - (aw + bw * math.log(t))))
    check(ins_w == 4, "weighted-OLS replay: %d/4 INSIDE" % ins_w)
    print("    (c) weighted-OLS history refit (weights 1/third, variance-stabilizing):"
          " %.4f %+.5f; %d/4 INSIDE, worst |rel| %.4f = %.0f%% of envelope_h - the"
          " transfer verdicts do not depend on the unweighted least-squares estimator"
          % (aw, bw, ins_w, worst_w, 100 * worst_w / envh))

    # ---------- [5] negative controls ----------
    gAt = int(gate[574] * 1.2)
    pAc = fit_ab(ah, bh, third[574])
    check(not band_ok_mid(gAt, pAc, envh, third[574]),
          "control A re-fires: +20% r574 gate tamper leaves the history-only band")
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
          "112th control-B refit numbers match the tenth variant under the print convention")
    check(ab != ah or bb != bh or envb != envh, "control B re-fires: the refit moves")
    tC = third[574] // 2
    check(tC < CAP, "control C: the halved r574 third lands under the cap")
    pC = fit_ab(ah, bh, tC)
    check(not band_ok_mid(gate[574], pC, envh, tC),
          "control C re-fires: halved-third transcription error on r574 is caught")
    # new published-text controls D/E on the 112th text
    tam_d = pubtext.replace("band=[  15257380,   15969184] IN ", "band=[  15257380,   15969184] OUT")
    check(tam_d != pubtext, "control D: r574 IN->OUT tamper applied (no-op replace guard)")
    perrow_d = re.findall(r"r(\d+) t=\s*(\d+) gate=\s*(\d+) pred=\s*(\d+) band=\[\s*(\d+),"
                          r"\s*(\d+)\] (IN|OUT)\s+\|rel\|=([\d.]+)", tam_d)
    bad_d = 0
    for pub_row, k in zip(perrow_d, tests):
        t, g = third[k], gate[k]
        p = fit_ab(ah, bh, t)
        ok = band_ok_mid(g, p, envh, t)
        if pub_row[6] != ("IN" if ok else "OUT"):
            bad_d += 1
    check(bad_d > 0, "control D fires (112th published r574 IN tampered to OUT detected)")
    tam_e = pubtext.replace("worst relative residual 0.0109 = 57%", "worst relative residual 0.0119 = 57%")
    check(tam_e != pubtext, "control E: worst-residual tamper applied (no-op replace guard)")
    mm = re.search(r"-> (\d)/4 INSIDE; worst relative residual ([\d.]+) = (\d+)%"
                   r" of envelope_h", tam_e)
    check(mm and mm.group(2) != "%.4f" % worst,
          "control E fires (112th published worst 0.0109 tampered to 0.0119 detected)")
    print("[5] negative controls A/B/C re-fired under the tenth variant; new published-text")
    print("    controls D (112th r574 IN->OUT) and E (112th worst residual 0.0109->0.0119)")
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
    print("Second-host verification of the 113th kit 5 stands: unchanged re-execution")
    print("byte-identical, every published number in both layers reproduced by a tenth")
    print("structural variant (regex-tokenized parsing, raw-moment OLS, adjugate-inverse")
    print("leverage LOO) under exact print-convention string equality, and three new")
    print("robustness layers (transfer-anchored refit, critical-envelope margin, weighted-")
    print("OLS estimator) leave the cross-class 4/4 transfer verdict intact - including")
    print("r574, the only pure out-of-pool prediction target, which stays INSIDE under")
    print("every estimator, every history deletion, and the anchored refit.")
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
