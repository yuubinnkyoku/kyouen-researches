#!/usr/bin/env python3
"""n11 112th-host kit 4: retrospective out-of-sample validation of the
exchangeability method that kit 3 relies on for the 12643 completion
pre-registration (rows 529-544).

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

The validation design. Kit 3 pre-registered a distributional band for
the 529-544 model-expected total by treating the 15 unknown thirds as
exchangeable draws from the 37-row 12643 class history (492-528).
That assumption is falsifiable by the future measurement - but it can
also be tested TODAY on published data, because the class history
itself was measured in two waves: the 95th host measured rows 492-519
(28 rows) first, and the 97th host then measured rows 520-528 (9 rows)
as fresh, never-measured rows. Replaying kit 3's method with history =
492-519 and "fresh" = 520-528 gives a genuine retrospective
out-of-sample test: the band is computed from 95th-wave data only, and
the 97th-wave actuals play the role the 529-544 actuals will play
later. The 97th host's measurement was of course not influenced by
this analysis (it predates it), so the test is a legitimate
out-of-sample validation of the METHOD.

Usage: exchangeability-retrovalidation-one-hundred-twelfth-host.py <repo_root>
"""
import csv
import hashlib
import math
import random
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
MASK64 = (1 << 64) - 1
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


def qtile(vals, q):
    s = sorted(vals)
    n = len(s)
    w = (n - 1) * q
    i = int(w)
    j = min(i + 1, n - 1)
    fr = w - i
    return s[i] * (1 - fr) + s[j] * fr


def git_blob_sha1(path):
    with open(path, "rb") as fh:
        data = fh.read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def binom_tail(n, k, p):
    acc = 0.0
    for i in range(k, n + 1):
        acc += math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
    return acc


class LCG64:
    def __init__(self, seed, m):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567890ABCDEF) & MASK64
        self.m = m

    def index(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & MASK64
        return (self.s >> 33) % self.m


class SplitMix64:
    def __init__(self, seed, m):
        self.s = seed & MASK64
        self.m = m

    def index(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        z = z ^ (z >> 31)
        return (z >> 33) % self.m


class MTRand:
    def __init__(self, seed, m):
        self.r = random.Random(seed)
        self.m = m

    def index(self):
        return self.r.randrange(self.m)


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [0] input integrity ----------
    bad = 0
    for path, want in BLOBS:
        if git_blob_sha1(j(path)) != want:
            bad += 1
    check(bad == 0, "input tree: %d blob checks (bad %d)" % (len(BLOBS), bad))
    print("[0] input integrity: %d/%d git blob sha1 checks exact (subset of the"
          " 111th fetch-back list; recovered premeasure connector-corroborated"
          " by kit 3)" % (len(BLOBS) - bad, len(BLOBS)))

    # ---------- [1] k18 closure + model rebuild ----------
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
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "OLS reproduces the published 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))

    def fit(t):
        return (a + b * math.log(t)) * t

    print("[1] model rebuilt from raws: 36 clean pairs, OLS %.4f %+.5f"
          " (published values reproduced)" % (a, b))

    # ---------- [2] the two waves ----------
    histA = [third[k] for k in range(492, 520)]   # 95th wave (28 rows)
    fresh = [third[k] for k in range(520, 529)]   # 97th wave (9 rows)
    check(len(histA) == 28 and len(fresh) == 9, "waves: 28 history + 9 fresh")
    # the 97th wave rows are cross-anchored: results CSV == recovered premeasure
    rec = {int(r["probe_order"]): int(r["nodes"]) for r in rows_of(j(RECOV))}
    check(all(rec[k] == third[k] for k in range(520, 529)),
          "97th wave thirds match the recovered premeasure on all 9 rows")
    print("[2] waves: history = 95th-host rows 492-519 (%d thirds, capped rows"
          " at 30M); fresh = 97th-host rows 520-528 (%d thirds, all clean,"
          " pair-verified, node-identical to the recovered premeasure)"
          % (len(histA), len(fresh)))
    print("    history stats: min %s / median %s / max %s; above-15M cap: %d/28"
          % (f"{min(histA):,}", f"{qtile(histA, 0.5):,.0f}", f"{max(histA):,}",
             sum(1 for v in histA if v > CAP)))

    # ---------- [3] retro-prediction vs actual ----------
    actual_total = sum(fit(t) for t in fresh)
    pos = sorted(sum(1 for v in histA if v < t) / len(histA) for t in fresh)
    print("[3] actual 9-row model-expected total %.2fM (fresh thirds sum %s;"
          " quantile positions of the fresh thirds within the history: %s)"
          % (actual_total / 1e6, f"{sum(fresh):,}", ", ".join("%.2f" % p for p in pos)))
    verdicts = []
    for name, rng in (("MT seed 110", MTRand(110, len(histA))),
                      ("LCG64", LCG64(110, len(histA))),
                      ("SplitMix64", SplitMix64(110, len(histA)))):
        tots = []
        for _ in range(2000):
            tots.append(sum(fit(histA[rng.index()]) for _ in range(9)))
        tots.sort()

        def pct(p, tots=tots):
            w = (len(tots) - 1) * p
            i = int(w)
            fr = w - i
            return tots[i] * (1 - fr) + tots[min(i + 1, len(tots) - 1)] * fr
        inside = pct(0.05) <= actual_total <= pct(0.95)
        inside99 = pct(0.005) <= actual_total <= pct(0.995)
        verdicts.append(inside and inside99)
        print("    %s: P5 %.1fM P50 %.1fM P95 %.1fM | P0.5 %.1fM P99.5 %.1fM"
              " -> actual %.2fM %s" % (name, pct(0.05) / 1e6, pct(0.50) / 1e6,
                                       pct(0.95) / 1e6, pct(0.005) / 1e6,
                                       pct(0.995) / 1e6, actual_total / 1e6,
                                       "INSIDE P5-P95 and P0.5-P99.5" if inside and inside99
                                       else "OUTSIDE"))
    check(all(verdicts), "retro-validation: actual inside the retro-prediction"
          " band under all three RNG algorithms")
    pct_rank = None
    tots = []
    rng = MTRand(110, len(histA))
    for _ in range(2000):
        tots.append(sum(fit(histA[rng.index()]) for _ in range(9)))
    tots.sort()
    pct_rank = sum(1 for v in tots if v < actual_total) / len(tots)
    print("    actual sits at percentile %.0f of the MT retro-prediction"
          " distribution (below the median: the 97th wave was slightly easier"
          " than the history median, well within the band)" % (100 * pct_rank))

    # ---------- [4] retro cap-count ----------
    p_cap = sum(1 for v in histA if v > CAP) / len(histA)
    tail4 = binom_tail(9, 4, p_cap)
    actual_caps = sum(1 for t in fresh if t > CAP)
    print("[4] retro cap-count: history p(>15M) = %.4f; X ~ Binomial(9, p),"
          " P(X>=4) = %.4f; actual capped rows among 520-528 = %d -> the"
          " [0, 3] band holds" % (p_cap, tail4, actual_caps))
    check(actual_caps <= 3, "retro cap-count band [0, 3] holds (actual %d)" % actual_caps)

    # ---------- [5] negative controls ----------
    # A: tamper a fresh third -> the INSIDE verdict must be able to flip
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10  # a digit-error-scale tamper
    tam_total = sum(fit(t) for t in fresh_t)
    tots2 = []
    rng2 = MTRand(110, len(histA))
    for _ in range(2000):
        tots2.append(sum(fit(histA[rng2.index()]) for _ in range(9)))
    tots2.sort()
    hi = tots2[int(0.995 * (len(tots2) - 1))]
    check(tam_total > hi, "control A: a x10 tampered fresh third moves the total"
          " (%.1fM) beyond the retro P99.5 (%.1fM) - the band has detection"
          " power" % (tam_total / 1e6, hi / 1e6))
    # B: tamper the history (drop the max) -> the reported band changes,
    # i.e. the band actually reads the history bytes
    histB = sorted(histA)[:-1]
    tots3 = []
    rng3 = MTRand(110, len(histB))
    for _ in range(2000):
        tots3.append(sum(fit(histB[rng3.index()]) for _ in range(9)))
    tots3.sort()
    b5 = tots3[int(0.05 * (len(tots3) - 1))]
    tots4 = []
    rng4 = MTRand(110, len(histA))
    for _ in range(2000):
        tots4.append(sum(fit(histA[rng4.index()]) for _ in range(9)))
    tots4.sort()
    a5 = tots4[int(0.05 * (len(tots4) - 1))]
    check(abs(a5 - b5) > 1e5, "control B: dropping the history max moves the P5"
          " endpoint (%.2fM -> %.2fM) - the bootstrap reads the history bytes"
          % (a5 / 1e6, b5 / 1e6))
    print("[5] negative controls A (x10 tampered fresh third -> beyond P99.5),"
          " B (tampered history -> band endpoint moves) both fire")

    # ---------- [6] verdict-neutral boilerplate ----------
    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Retrospective validation of the METHOD only. It does not measure")
    print("anything new, does not consume any verdict, and does not make the")
    print("529-544 pre-registration more likely to hold - it shows the")
    print("exchangeability band has out-of-sample credibility on the one")
    print("published wave-to-wave test the 12643 class affords.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain")
    print("owner; nodes/wall_s are df-pn bookkeeping. No measurement has been")
    print("made on this host.")


if __name__ == "__main__":
    main()
