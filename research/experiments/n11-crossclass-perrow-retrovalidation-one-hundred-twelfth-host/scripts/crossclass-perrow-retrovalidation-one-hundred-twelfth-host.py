#!/usr/bin/env python3
"""n11 112th-host kit 6: cross-class, out-of-wave test of the per-row
conditional rule on the four published 13758-class gate measurements.

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The question. Kits 2-3 will score the 13758 gate battery (50 rows)
with a ratio model fitted mostly on 12643-class pairs. Kit 5
validated the per-row rule out-of-sample within the 12643 class
(95th-wave fit, 97th-wave actuals, 9/9 inside). The published
record also contains FOUR 13758-class rows whose gates were
measured apart from the model pool:

  r580  measured by the 95th host in the gate segment
        (492-519-plus-580), contemporaneous with the history wave
        but a different class;
  r574, r582, r585  the 97th-host winrows gate kit: measured in a
        LATER wave, never in the model pool. r574's third is
        18,493,080 > 15M (a 30M-budget row), so it is the one
        published test point of the per-row rule on a
        above-cap-third row - the configuration the battery
        scoring will face on rows like r597 (t = 15,109,428).

This kit scores all four against the SAME history-only instrument
as kit 5 (OLS on the 95th-wave 12643 clean pairs only, 23 pairs,
envelope_h), i.e. the strictest available out-of-sample,
cross-class configuration. It validates transfer credibility,
not the registered battery numbers (those use the full 36-pair
fit and are unchanged).

Usage: crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py <repo_root>
"""
import csv
import hashlib
import math
import statistics
import sys

E = "research/experiments"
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

CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def rows_of(path, header=True):
    with open(path, newline="") as fh:
        if header:
            return [dict(r) for r in csv.DictReader(fh)]
        return [row for row in csv.reader(fh) if row and not row[0].startswith("#")]


def ols(xs, ys):
    slope, intercept = statistics.linear_regression(xs, ys)
    return intercept, slope


def fit_env(pairs):
    """pairs: list of (third, gate). OLS + max LOO relative residual."""
    xs = [math.log(t) for t, _ in pairs]
    ys = [g / t for t, g in pairs]
    a, b = ols(xs, ys)
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return a, b, max(loo)


def git_blob_sha1(path):
    with open(path, "rb") as fh:
        data = fh.read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [0] input integrity ----------
    bad = 0
    for path, want in BLOBS:
        if git_blob_sha1(j(path)) != want:
            bad += 1
    check(bad == 0, "input tree: %d blob checks (bad %d)" % (len(BLOBS), bad))
    print("[0] input integrity: %d/%d git blob sha1 checks exact (same input"
          " set as kits 3-5)" % (len(BLOBS) - bad, len(BLOBS)))

    # ---------- [1] load + full instrument rebuild ----------
    k18_96 = [r for r in rows_of(j(K18T96), header=False) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96),
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    gate_replay = [r for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")

    third, gate = {}, {}
    for path, keycol in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(R97B, "results-class12643-520-528.csv"), "row"),
                         (j(WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in rows_of(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    t30 = {}
    for r in rows_of(j(R97, "third-30m-reruns-deferred-rows.txt"), header=False):
        if r[0] == "third":
            t30.setdefault(int(r[2]), []).append(int(r[7]))
    for k, vals in t30.items():
        check(len(vals) == 2 and vals[0] == vals[1],
              "deferred 30M rerun row %d: A/B node-identical" % k)
        third[k] = vals[0]
    third[-1], gate[-1] = 3206199, 2794769
    full = sorted(k for k in gate if third[k] < CAP)
    check(len(full) == 36, "36 clean pairs (got %d)" % len(full))
    a, b, env = fit_env([(third[k], gate[k]) for k in full])
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "full OLS reproduces the published 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    check(abs(env - 0.0191) < 5e-5, "full LOO envelope reproduces 0.0191 (%.4f)" % env)
    print("[1] full instrument rebuilt: 36 clean pairs, OLS %.4f %+.5f, LOO"
          " envelope %.4f (published values reproduced)" % (a, b, env))

    # ---------- [2] history-only refit (same instrument as kit 5) ----------
    hist = sorted(k for k in range(492, 520) if third[k] < CAP)
    check(len(hist) == 23, "23 clean 95th-wave history pairs (got %d)" % len(hist))
    ah, bh, envh = fit_env([(third[k], gate[k]) for k in hist])
    check(abs(ah - 1.1385) < 5e-5 and abs(bh - (-0.01759)) < 5e-5,
          "history-only refit matches kit 5 (%.4f %+.5f)" % (ah, bh))
    check(abs(envh - 0.0192) < 5e-5, "history-only envelope matches kit 5 (%.4f)" % envh)
    fit_h = lambda t: (ah + bh * math.log(t)) * t
    print("[2] history-only refit (95th-wave 12643 clean pairs, %d): OLS %.4f"
          " %+.5f, envelope_h %.4f (identical to kit 5)" % (len(hist), ah, bh, envh))

    # ---------- [3] the four 13758-class test rows ----------
    tests = [(580, "95th-wave gate segment (contemporaneous, cross-class)"),
             (574, "97th-wave winrows (third > 15M, 30M budget row)"),
             (582, "97th-wave winrows"),
             (585, "97th-wave winrows")]
    print("[3] cross-class per-row test (history-only fit and envelope_h):")
    inside = 0
    worst = 0.0
    for k, desc in tests:
        check(k in third and k in gate, "test row r%d present in the published bytes" % k)
        t, g = third[k], gate[k]
        p = fit_h(t)
        lo, hi = p - envh * t, p + envh * t
        rel = abs(g / t - (ah + bh * math.log(t)))
        worst = max(worst, rel)
        ok = lo <= g <= hi
        inside += ok
        print("    r%d t=%10d gate=%10d pred=%10.0f band=[%10.0f, %10.0f]"
              " %s |rel|=%.4f  (%s)" % (k, t, g, p, lo, hi, "IN " if ok else "OUT",
                                        rel, desc))
    check(inside == 4, "cross-class per-row test: %d/4 rows inside the"
          " history-only band" % inside)
    print("    -> %d/4 INSIDE; worst relative residual %.4f = %.0f%% of"
          " envelope_h" % (inside, worst, 100 * worst / envh))
    check(third[574] > CAP, "r574 is genuinely an above-cap-third test point"
          " (t = %d > 15M; it is NOT in the 36-pair model pool)" % third[574])
    print("    r574 note: third %d > 15M, so r574 is outside the model pool"
          " and is a pure prediction target - the first published test of"
          " the per-row rule on an above-cap-third row (the battery contains"
          " the same configuration, e.g. r597 t=15,109,428)" % third[574])

    # ---------- [4] full-fit reference (the registered instrument) ----------
    print("[4] reference, the registered full-fit bands for the same rows:")
    for k, _ in tests:
        t, g = third[k], gate[k]
        p = (a + b * math.log(t)) * t
        lo, hi = p - env * t, p + env * t
        ok = lo <= g <= hi
        print("    r%d pred=%10.0f band=[%10.0f, %10.0f] %s"
              % (k, p, lo, hi, "IN " if ok else "OUT"))
        check(ok, "full-fit per-row band holds for r%d" % k)

    # ---------- [5] r580 checkpoint cross-reference ----------
    p580 = fit_h(third[580])
    diff = p580 - gate[580]
    check(2158498 <= gate[580] <= 2254493,
          "r580 measured gate is inside the registered checkpoint band"
          " [2158498, 2254493]")
    print("[5] r580 checkpoint cross-reference: the history-only fit predicts"
          " %.0f vs the measured %d (%+d = %+.3f%%); the registered full-fit"
          " prediction was 2,206,495 (+0.069%%); both are inside the registered"
          " checkpoint band [2158498, 2254493]" % (p580, gate[580], diff,
                                                   100 * diff / gate[580]))

    # ---------- [6] negative controls ----------
    # A: +20% gate tamper on the above-cap row r574 -> OUT
    gA = int(gate[574] * 1.2)
    pA = fit_h(third[574])
    check(not (pA - envh * third[574] <= gA <= pA + envh * third[574]),
          "control A: +20%% gate tamper on r574 leaves the history-only band")
    # B: 5% history gate tamper moves the refit (instrument reads the bytes)
    hb = dict(gate)
    first = hist[0]
    hb[first] = int(gate[first] * 1.05)
    ab, bb, envb = fit_env([(third[k], hb[k]) for k in hist])
    check(abs(ab - ah) > 1e-6 or abs(bb - bh) > 1e-7 or abs(envb - envh) > 1e-6,
          "control B: a 5%% history gate tamper moves the refit")
    # C: r574 third halved (a transcription error that lands under the cap)
    # -> the prediction collapses, the measured gate falls far outside
    tC = third[574] // 2
    check(tC < CAP, "control C: the halved r574 third lands under the cap")
    pC = fit_h(tC)
    check(not (pC - envh * tC <= gate[574] <= pC + envh * tC),
          "control C: a halved-third transcription error on r574 is caught")
    print("[6] negative controls: A (+20%% r574 gate tamper -> OUT), B (5%%"
          " history tamper -> refit moves to %.4f %+.5f env %.4f), C (halved"
          " r574 third -> measured gate far outside the band) all fire"
          % (ab, bb, envb))

    # ---------- [7] verdict-neutral boilerplate ----------
    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Cross-class, out-of-wave validation of the per-row rule's TRANSFER")
    print("credibility, on the four published 13758-class gate measurements.")
    print("It does not measure anything new, does not consume any verdict, and")
    print("does not change any registered battery number (those use the full")
    print("36-pair fit). Four rows is a small sample; r574 is a single")
    print("above-cap-third test point. The rules' misfire probability on the")
    print("battery is not bounded by this kit.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain")
    print("owner; nodes/wall_s are df-pn bookkeeping. No measurement has been")
    print("made on this host.")


if __name__ == "__main__":
    main()
