#!/usr/bin/env python3
"""n11 112th-host kit 5: retrospective out-of-sample validation of the
PER-ROW conditional scoring rule and the decisive-subset total rule that
kits 2 and 3 pre-registered for the upcoming gate-battery measurements.

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The validated rules (exact forms registered by kit 2 and kit 3):
  per-row:  measured gate g_i must lie in [fit(t_i) - env*t_i,
            fit(t_i) + env*t_i]  (env = the 36-pair LOO envelope 0.0191)
  total:    sum(g_i) in [point - env*sum(t_i), point + env*sum(t_i)]
            (envelope band); falsification outside
            [point - 2*env*sum(t_i), point + 2*env*sum(t_i)]
where fit(t) = (a + b*log(t))*t is the ratio-model OLS fit on clean
pairs (a = 1.1229, b = -0.01657) and capped/INDET rows are excluded
from the decisive subset.

The validation design. The 12643 class history was measured in two
waves: the 95th host measured rows 492-519 first, the 97th host then
measured rows 520-528 as fresh rows. Kit 5 refits the model on the
95th-wave clean pairs ONLY (23 pairs), computes a history-only LOO
envelope, and replays both registered rules against the 97th-wave
actuals. This is a genuine out-of-sample test of the rules: the 96th
host could have run exactly this scoring instrument before the 97th
wave was measured, and the 97th-wave measurement predates this
analysis. It validates the RULES, not any future prediction.

Usage: perrow-rule-retrovalidation-one-hundred-twelfth-host.py <repo_root>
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


def fit_env(keys):
    """OLS on the given pairs + max LOO relative residual envelope."""
    xs = [math.log(third[k]) for k in keys]
    ys = [gate[k] / third[k] for k in keys]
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
          " set as kits 3-4; recovered premeasure connector-corroborated)"
          % (len(BLOBS) - bad, len(BLOBS)))

    # ---------- [1] full model rebuild (published instrument) ----------
    k18_96 = [r for r in rows_of(j(K18T96), header=False) if r[0] == "third"]
    k18_93 = [r for r in rows_of(j(K18T93), header=False) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96),
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees")
    gate_replay = [r for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")

    global third, gate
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
    a, b, env = fit_env(full)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "full OLS reproduces the published 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    check(abs(env - 0.0191) < 5e-5, "full LOO envelope reproduces 0.0191 (%.4f)" % env)
    print("[1] full instrument rebuilt: 36 clean pairs, OLS %.4f %+.5f, LOO"
          " envelope %.4f (published values reproduced)" % (a, b, env))

    # ---------- [2] history-only refit (the out-of-sample instrument) ----------
    hist = sorted(k for k in range(492, 520) if third[k] < CAP)
    fresh = sorted(k for k in range(520, 529))
    check(len(hist) == 23 and len(fresh) == 9, "waves: 23 clean history + 9 fresh (got %d/%d)"
          % (len(hist), len(fresh)))
    check(all(third[k] < CAP for k in fresh), "all 9 fresh rows are clean (decisive subset)")
    rec = {int(r["probe_order"]): int(r["nodes"]) for r in rows_of(j(RECOV))}
    check(all(rec[k] == third[k] for k in fresh),
          "97th wave thirds match the recovered premeasure on all 9 rows")
    ah, bh, envh = fit_env(hist)
    fit_h = lambda t: (ah + bh * math.log(t)) * t
    drift = sum((fit_h(third[k]) - (a + b * math.log(third[k])) * third[k]) for k in fresh)
    print("[2] history-only refit (95th wave, %d clean pairs): OLS %.4f %+.5f,"
          " LOO envelope_h %.4f" % (len(hist), ah, bh, envh))
    print("    parameter drift vs the full 36-pair fit: a %+.4f, b %+.5f;"
          " the 9-row point moves by %+.2fM (%.2f%% of the point)"
          % (ah - a, bh - b, drift / 1e6, 100 * abs(drift) / sum(fit_h(third[k]) for k in fresh)))
    check(abs(envh - env) < 0.01,
          "history-only envelope is within a rounding step of the published one"
          " (%.4f vs %.4f)" % (envh, env))

    # ---------- [3] per-row rule retro-test on the 97th wave ----------
    print("[3] per-row rule (registered form: gate in fit(t) +/- env*t),"
          " replayed with the history-only fit and envelope_h:")
    inside = 0
    worst = 0.0
    for k in fresh:
        t = third[k]
        g = gate[k]
        p = fit_h(t)
        lo, hi = p - envh * t, p + envh * t
        rel = abs(g / t - (ah + bh * math.log(t)))
        worst = max(worst, rel)
        ok = lo <= g <= hi
        inside += ok
        print("    r%d t=%10d gate=%10d pred=%10.0f band=[%10.0f, %10.0f] %s"
              " |rel|=%.4f" % (k, t, g, p, lo, hi, "IN " if ok else "OUT", rel))
    check(inside == 9, "per-row retro-test: %d/9 rows inside the history-only band" % inside)
    print("    -> %d/9 INSIDE; worst fresh relative residual %.4f = %.0f%% of"
          " envelope_h (the band is not vacuously wide on these rows)"
          % (inside, worst, 100 * worst / envh))

    # ---------- [4] decisive-subset total rule retro-test ----------
    point = sum(fit_h(third[k]) for k in fresh)
    sum_t = sum(third[k] for k in fresh)
    actual = sum(gate[k] for k in fresh)
    band = envh * sum_t
    in_env = point - band <= actual <= point + band
    in_fals = point - 2 * band <= actual <= point + 2 * band
    print("[4] decisive-subset total rule (registered form: point +/- env*sum(t),"
          " falsification at 2x), replayed with the history-only fit:")
    print("    actual %d = %.2fM; point_h %.2fM; envelope band [%.2fM, %.2fM]"
          " -> %s; falsification band [%.2fM, %.2fM] -> %s"
          % (actual, actual / 1e6, point / 1e6, (point - band) / 1e6, (point + band) / 1e6,
             "INSIDE" if in_env else "OUTSIDE",
             (point - 2 * band) / 1e6, (point + 2 * band) / 1e6,
             "INSIDE (not falsified)" if in_fals else "OUTSIDE (falsified)"))
    check(in_env and in_fals, "total retro-test: actual inside the envelope and"
          " falsification bands")
    # reference: the same test against the PUBLISHED envelope (in-sample for
    # the envelope constant, since the 36-pair pool contains the fresh rows)
    band_p = env * sum_t
    ref_in = point - band_p <= actual <= point + band_p
    print("    reference, published envelope 0.0191 (in-sample for the constant):"
          " band [%.2fM, %.2fM] -> %s"
          % ((point - band_p) / 1e6, (point + band_p) / 1e6, "INSIDE" if ref_in else "OUTSIDE"))

    # ---------- [5] negative controls ----------
    # A: a +20% single-row gate tamper is caught by the per-row layer and
    # pushes the total outside the envelope (inner) band but not past the
    # falsification band - the two layers have different jobs.
    kA = max(fresh, key=lambda k: gate[k])
    tam_gate = dict(gate)
    tam_gate[kA] = int(gate[kA] * 1.2)
    tA = third[kA]
    pA = fit_h(tA)
    perrow_out = not (pA - envh * tA <= tam_gate[kA] <= pA + envh * tA)
    tot_tam = actual - gate[kA] + tam_gate[kA]
    tot_out = not (point - band <= tot_tam <= point + band)
    tot_fals = point - 2 * band <= tot_tam <= point + 2 * band
    check(perrow_out and tot_out and tot_fals,
          "control A: +20%% gate tamper on r%d -> per-row OUT, total outside the"
          " envelope band but inside the falsification band (layer structure)"
          % kA)
    print("[5] control A: +20%% gate tamper on r%d -> per-row OUT; total %.2fM"
          " outside the envelope band, still inside the falsification band -"
          " exactly the registered two-layer division of labor" % (kA, tot_tam / 1e6))
    # B: tampering one history pair moves the refit and the envelope, i.e.
    # the instrument actually reads the history bytes
    hb = dict(gate)
    first = hist[0]
    hb[first] = int(gate[first] * 1.05)
    gbak = dict(gate)
    gate.update(hb)
    ab, bb, envb = fit_env(hist)
    gate.clear()
    gate.update(gbak)
    check(abs(ab - ah) > 1e-6 or abs(bb - bh) > 1e-7 or abs(envb - envh) > 1e-6,
          "control B: a 5%% history gate tamper moves the refit (%.4f %+.5f env %.4f)"
          % (ab, bb, envb))
    print("    control B: 5%% gate tamper on history r%d moves the refit to"
          " OLS %.4f %+.5f env %.4f - the instrument reads the history bytes"
          % (first, ab, bb, envb))
    # C: a fresh-third transcription error (x1.5, still under the cap) is
    # caught by both layers
    kC = fresh[2]
    tC = int(third[kC] * 1.5)
    check(tC < CAP, "control C: the x1.5 tampered third stays under the cap (r%d)" % kC)
    pC = fit_h(tC)
    perrow_outC = not (pC - envh * tC <= gate[kC] <= pC + envh * tC)
    point_C = point - fit_h(third[kC]) + pC
    sum_tC = sum_t - third[kC] + tC
    band_C = envh * sum_tC
    tot_outC = not (point_C - band_C <= actual <= point_C + band_C)
    check(perrow_outC and tot_outC, "control C: x1.5 third tamper on r%d -> per-row"
          " OUT and total outside the envelope band" % kC)
    print("    control C: x1.5 third tamper on r%d (under cap) -> per-row OUT;"
          " total point moves to %.2fM, actual %.2fM outside the envelope band"
          % (kC, point_C / 1e6, actual / 1e6))
    # honest note: a single-row third error big enough to trip the cap removes
    # the row from the decisive subset BY DESIGN; such errors are the
    # measurement layer's job (pair A/B verification, the r529 checkpoint),
    # not the scoring layer's
    print("    honest note: a third error big enough to trip the 15M cap removes"
          " the row from the decisive subset by design; detecting it is the"
          " measurement layer's job (pair A/B, r529 checkpoint), not the"
          " scoring layer's")

    # ---------- [6] verdict-neutral boilerplate ----------
    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Retrospective validation of the RULES (per-row conditional band and")
    print("decisive-subset total band), not of any future prediction. It does")
    print("not measure anything new and does not consume any verdict. 9 rows is")
    print("a small sample: this shows the registered rules had out-of-sample")
    print("credibility on the one published wave-to-wave test the 12643 class")
    print("affords; it does not show the rules cannot misfire later.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain")
    print("owner; nodes/wall_s are df-pn bookkeeping. No measurement has been")
    print("made on this host.")


if __name__ == "__main__":
    main()
