#!/usr/bin/env python3
"""n11 112th-host kit: second-host verification of the 111th kit +
RNG-ALGORITHM robustness (new layer).

Host context: 112th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

Session verifications recorded in output/audit-logs.txt (performed
before this analysis): second-host unchanged re-run of the 111th kit
(output md5 8aadadbd... byte-identical, twice, deterministic) against
a freshly fetched, git-blob-sha1-verified input tree (all 29 entries of
the 111th's published fetch-back list reproduced at current HEAD,
26 unique blobs as published).

This script is a STRUCTURALLY DIFFERENT reimplementation of the 111th
analysis (5th structural variant in the chain: csv-module parsing
instead of manual line splitting; statistics.linear_regression
instead of centered-sum/Pearson/normal-equations/covariance OLS;
hand-indexed sorted medians instead of statistics.median; an i/j/w
quantile interpolator instead of floor/ceil; math.fsum pool
summation). It adds one independent layer on the same blob-verified
inputs:

  1. EXACT REVERIFICATION of every number printed in the 111th's
     published estimator-rng-robustness.txt (parsed from that file,
     not hardcoded): k18 closure facts, 36-clean-pair OLS and LOO
     envelope, the 606-cell ledger anchor and the ledger-third-column
     cross-check, Theil-Sen, leave-two-out envelope, the seed-110
     pairs-bootstrap CIs, the five seed/method RNG-sweep lines,
     decision stability, the 13758 battery and 16513 total,
     pool-LOO/fit-LOO sensitivity, the legal-conditioned model, and
     the negative controls.
  2. RNG-ALGORITHM robustness (new). The 110th used one Mersenne
     Twister stream and the 111th varied seeds and the resampling
     primitive but stayed inside random.Random. Here the same pairs
     bootstrap runs under two hand-rolled non-MT generators (a 64-bit
     LCG and SplitMix64), and every decision-relevant conclusion is
     checked unchanged; a 5000-trial LCG run checks Monte-Carlo
     sensitivity to the trial count.
  3. NEGATIVE CONTROLS on this host's own verifiers, including two
     new controls: E (a tampered pool-LOO bound inside the published
     output text must be caught by the regex reverifier) and F (a
     tampered RNG-sweep q05 value in the published text must be
     caught too).

Usage: rng-algorithm-robustness-one-hundred-twelfth-host.py <repo_root>
"""
import csv
import hashlib
import math
import random
import re
import statistics
import sys

E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
PUB_ADDENDUM = E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv"
K111S = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py"
K111OUT = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt"
K111LOG = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt"

# The 29 fetch-back entries of the 111th's published audit log
# (transcribed there as short paths; full repo paths here), with the
# git blob sha1s that log publishes. r628.input.csv lives under the
# 14103 battery input dir (the 111th log's "(= r628.input.csv)"
# annotation is a blob-sharing note, not a path).
FETCHBACK = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97 + "/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"),
    (R97 + "/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (R97B + "/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (WR + "/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"),
    (WR + "/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    (WR + "/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"),
    (E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"),
    (LEDGER, "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    (E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"),
    (E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"),
    (E + "/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (E + "/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"),
    (PUB_ADDENDUM, "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"),
    (E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"),
    (E + "/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"),
]

CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def rows_of(path, header=True):
    """csv-module parser (structural difference vs the 111th's manual
    line splitting). header=True returns dicts keyed by the header row
    (the CSV inputs all carry headers and no comment lines); header=False
    returns lists of fields with '#' comment lines skipped (the
    calibration/replay raws and the 30M-rerun rows have no header)."""
    with open(path, newline="") as fh:
        if header:
            return [dict(r) for r in csv.DictReader(fh)]
        return [row for row in csv.reader(fh)
                if row and not row[0].startswith("#")]


def ols(xs, ys):
    """statistics.linear_regression (5th structural variant in the
    chain: 106th centered-sum, 109th Pearson form, 110th normal
    equations, 111th covariance, this host: the stdlib's own
    least-squares solver). Returns (intercept, slope)."""
    slope, intercept = statistics.linear_regression(xs, ys)
    return intercept, slope


def qtile(vals, q):
    """i/j/w linear-interpolation quantile (different code path from
    both the 110th's and the 111th's interpolators)."""
    s = sorted(vals)
    n = len(s)
    if n == 1:
        return s[0]
    w = (n - 1) * q
    i = int(w)
    j = min(i + 1, n - 1)
    frac = w - i
    return s[i] * (1 - frac) + s[j] * frac


def med(vals):
    """Hand-indexed sorted median (vs the 111th's statistics.median).
    Even length averages the middle pair; odd takes the middle."""
    s = sorted(vals)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def git_blob_sha1(path):
    with open(path, "rb") as fh:
        data = fh.read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


class LCG64:
    """Hand-rolled 64-bit LCG (non-Mersenne-Twister RNG for the new
    robustness layer). Index = high 31 bits mod 36 (tiny modulo bias,
    irrelevant for threshold conclusions; recorded honestly)."""

    def __init__(self, seed):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567890ABCDEF) & MASK64

    def next(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & MASK64
        return self.s

    def index(self):
        return (self.next() >> 33) % 36


class SplitMix64:
    """Hand-rolled SplitMix64 (second non-MT generator)."""

    def __init__(self, seed):
        self.s = seed & MASK64

    def next(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return z ^ (z >> 31)

    def index(self):
        return (self.next() >> 33) % 36


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    pub = open(j(K111OUT)).read()

    def pub_num(pat, group=1, text=None):
        m = re.search(pat, text if text is not None else pub)
        assert m is not None, "published pattern not found: " + pat
        return float(m.group(group))

    # ---------- [0] kit identity + input-tree integrity ----------
    log111 = open(j(K111LOG)).read()
    claim_s = re.search(r"Script: estimator-rng-robustness-one-hundred-eleventh-host\.py\s*\(md5 ([0-9a-f]{32})\)", log111)
    claim_o = re.search(r"output/estimator-rng-robustness\.txt md5 ([0-9a-f]{32})", log111)
    assert claim_s and claim_o, "111th audit log does not state its kit md5s"
    s_md5, o_md5 = md5(j(K111S)), md5(j(K111OUT))
    check(s_md5 == claim_s.group(1),
          "111th script md5 matches its own audit-log claim (got %s)" % s_md5)
    check(o_md5 == claim_o.group(1),
          "111th output md5 matches its own audit-log claim (got %s)" % o_md5)
    print("[0] kit identity: 111th script md5 %s, output md5 %s (audit-log claims match)"
          % (s_md5[:8], o_md5[:8]))

    bad = 0
    for path, want in FETCHBACK:
        if git_blob_sha1(j(path)) != want:
            bad += 1
    uniq = len(set(w for _, w in FETCHBACK))
    check(bad == 0, "input tree: all 29 fetch-back entries blob-exact (bad %d)" % bad)
    check(uniq == 26, "26 unique blobs as published (got %d)" % uniq)
    print("[0b] input tree: 29/29 fetch-back entries git-blob-sha1 exact at current HEAD;"
          " %d unique blobs as the 111th log publishes (pp1=pp3=pp4, r580=r628)" % uniq)

    # ---------- [1] k18 source closure, independently re-derived ----------
    k18_96 = [r for r in rows_of(j(K18T96), header=False) if r[0] == "third"]
    k18_93 = [r for r in rows_of(j(K18T93), header=False) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96) and k18_96[0][9] == k18_96[1][9]
          and k18_96[0][10] == k18_96[1][10] and k18_96[0][6] == k18_96[1][6],
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees (independent second source)")
    gate_replay = [r for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")
    for i in (1, 2, 3, 4):
        rr = [r for r in rows_of(j(WR, "k18cal.pp%d.out" % i), header=False) if r[0] == "replay"]
        check(len(rr) == 1 and int(rr[0][7]) == 2794769,
              "k18cal.pp%d.out raw agrees on 2794769" % i)
    print("[1] k18 closure re-derived: third 3206199 pair clean (96th, 93rd agrees);"
          " gate 2794769 4/4 node-exact (4 raws agree)")

    # ---------- [2] dataset assembly (csv module) ----------
    third, gate = {}, {}
    for path, keycol in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(R97B, "results-class12643-520-528.csv"), "row"),
                         (j(WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in rows_of(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    for r in rows_of(j(R97, "third-30m-reruns-deferred-rows.txt"), header=False):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
    third[-1], gate[-1] = 3206199, 2794769  # source-verified above and by the 110th/111th
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]

    pm13758 = {int(r["row"]): r for r in rows_of(j(PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in rows_of(j(R97, "premeasure-14103-598-649-ninetysixth-host.csv"))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(len(bat) == 50 and len(win) == 11,
          "battery 50 / WIN 11 row sets (got %d/%d)" % (len(bat), len(win)))
    led = {int(r["row"]): r for r in rows_of(j(LEDGER))}
    mt = sorted(k for k in led if led[k]["basis"] == "MEASURED_THIRD")
    check(len(mt) == 101, "ledger MEASURED_THIRD = 101 (got %d)" % len(mt))
    D = {}
    for k in range(492, 529):
        D[k] = third[k]
    for r, e in pm13758.items():
        D[r] = int(e["third_expansions"])
    for r, e in pm14103.items():
        D[r] = int(e["nodes"])
    check(len(D) == 141, "141-row primary dataset (got %d)" % len(D))

    tb = 0
    for k in mt:
        if led[k]["third_nodes"] and int(led[k]["third_nodes"]) != D[k]:
            tb += 1
    check(tb == 0, "ledger third column == primary dataset on all MEASURED_THIRD rows (bad %d)" % tb)

    a, b = ols(xs, ys)
    pub_a = pub_num(r"covariance OLS ([\d.]+)")
    pub_b = pub_num(r"covariance OLS [\d.]+ ([-+][\d.]+)")
    check(abs(a - pub_a) < 5e-5 and abs(b - pub_b) < 5e-6,
          "linear_regression OLS reproduces the published a/b (%.4f %+.5f vs %.4f %+.5f)"
          % (a, b, pub_a, pub_b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    mx_r = max(loo)
    pub_env = pub_num(r"LOO env ([\d.]+)")
    check(abs(mx_r - pub_env) < 5e-5,
          "LOO envelope reproduces %.4f (got %.4f)" % (pub_env, mx_r))
    fit = lambda t: a + b * math.log(t)
    vals = sorted(ys)

    cell_bad = 0
    for k in mt:
        t = D[k]
        c = fit(t) * t
        e = led[k]
        mine = (int(round(c)), int(round(vals[0] * t)), int(round(vals[-1] * t)),
                int(round(c - mx_r * t)), int(round(c + mx_r * t)), int(round(4 * c)))
        pubc = (int(e["pred_gate_nodes_pass"]), int(e["pred_gate_lo_obs"]),
                int(e["pred_gate_hi_obs"]), int(e["pred_gate_lo_loo"]),
                int(e["pred_gate_hi_loo"]), int(e["pred_4pass_nodes"]))
        if mine != pubc:
            cell_bad += 1
    check(cell_bad == 0, "ledger anchor: 101 x 6 cells exact (bad %d)" % cell_bad)
    print("[2] rebuild: 36 clean pairs, linear_regression OLS %.4f %+.5f, LOO env %.4f;"
          % (a, b, mx_r))
    print("    ledger anchor 606 cells exact; ledger third column == primary dataset"
          " on all 101 MEASURED_THIRD rows")

    # ---------- [3] Theil-Sen + leave-two-out, hand-indexed medians ----------
    slopes = []
    for i in range(len(xs)):
        for k in range(i + 1, len(xs)):
            slopes.append((ys[k] - ys[i]) / (xs[k] - xs[i]))
    b_ts = med(slopes)
    a_ts = med([y - b_ts * x for x, y in zip(xs, ys)])
    pub_ta = pub_num(r"Theil-Sen ([\d.]+)")
    pub_tb = pub_num(r"Theil-Sen [\d.]+ ([-+][\d.]+)")
    check(abs(a_ts - pub_ta) < 5e-5 and abs(b_ts - pub_tb) < 5e-6,
          "Theil-Sen reproduces the published a/b (%.4f %+.5f vs %.4f %+.5f)"
          % (a_ts, b_ts, pub_ta, pub_tb))
    fit_ts = lambda t: a_ts + b_ts * math.log(t)
    lto = 0.0
    for i in range(len(xs)):
        for k in range(i + 1, len(xs)):
            keep = [q for q in range(len(xs)) if q != i and q != k]
            a3, b3 = ols([xs[q] for q in keep], [ys[q] for q in keep])
            lto = max(lto, abs(ys[i] - (a3 + b3 * xs[i])), abs(ys[k] - (a3 + b3 * xs[k])))
    pub_lto = pub_num(r"leave-two-out envelope ([\d.]+)")
    check(abs(lto - pub_lto) < 5e-5,
          "leave-two-out envelope reproduces %.4f (got %.4f)" % (pub_lto, lto))
    print("[3] Theil-Sen %.4f %+.5f (hand-indexed median); leave-two-out envelope %.4f"
          % (a_ts, b_ts, lto))

    # ---------- [4] bootstrap machinery ----------
    def run_samples(samples):
        A, B = [], []
        pred = {k: [] for k in (608, 611, 616, 617, 644)}
        batmax, tot = [], []
        pool = sorted(D.values())
        for idx in samples:
            ab, bb = ols([xs[i] for i in idx], [ys[i] for i in idx])
            A.append(ab)
            B.append(bb)
            for k in pred:
                t = D[k]
                pred[k].append((ab + bb * math.log(t)) * t)
            batmax.append(max((ab + bb * math.log(int(pm13758[r]["third_expansions"])))
                              * int(pm13758[r]["third_expansions"]) for r in bat))
            tot.append(53 * math.fsum((ab + bb * math.log(t)) * t for t in pool) / len(pool))
        return A, B, pred, batmax, tot

    def mt_samples(seed, method, trials=2000):
        rng = random.Random(seed)
        if method == "per-trial":
            return [[rng.randrange(36) for _ in range(36)] for _ in range(trials)]
        return [rng.choices(range(36), k=36) for _ in range(trials)]

    A, B, pred, batmax, tot = run_samples(mt_samples(110, "per-trial"))
    a_lo, a_hi = qtile(A, 0.05), qtile(A, 0.95)
    b_lo, b_hi = qtile(B, 0.05), qtile(B, 0.95)
    pub_alo = pub_num(r"a in \[([\d.]+),")
    pub_ahi = pub_num(r"a in \[[\d.]+, ([\d.]+)\]")
    pub_blo = pub_num(r"b in \[([+-][\d.]+),")
    pub_bhi = pub_num(r"b in \[[+-][\d.]+, ([+-][\d.]+)\]")
    check(abs(a_lo - pub_alo) < 5e-5 and abs(a_hi - pub_ahi) < 5e-5
          and abs(b_lo - pub_blo) < 5e-6 and abs(b_hi - pub_bhi) < 5e-6,
          "seed-110 bootstrap CI reproduces [%.4f, %.4f] x [%.5f, %.5f]"
          % (a_lo, a_hi, b_lo, b_hi))
    check(a_lo <= a_ts <= a_hi and b_lo <= b_ts <= b_hi,
          "Theil-Sen inside the reproduced CI")
    print("[4] seed-110 pairs bootstrap reproduced exactly: a in [%.4f, %.4f],"
          " b in [%.5f, %.5f]" % (a_lo, a_hi, b_lo, b_hi))

    # ---------- [4b] reverification of the 111th's 5-line RNG sweep ----------
    print("[4b] the 111th's seed/method sweep re-derived (same streams, this host's"
          " OLS/quantile/median):")
    sweep_re = re.compile(
        r"seed (\d+)/([\w-]+): TS-in-CI (True|False), q05\(608/611/617\) "
        r"([\d.]+)/([\d.]+)/([\d.]+)M, q95\(616/644\) ([\d.]+)/([\d.]+)M, "
        r"battery q95 ([\d.]+)M, total CI \[([\d.]+)M, ([\d.]+)M\] -> (\w+)")
    sweeps = sweep_re.findall(pub)
    check(len(sweeps) == 5, "5 RNG-sweep lines found in the published output (got %d)" % len(sweeps))
    for seed_s, method, ts_in, q05a, q05b, q05c, q95a, q95b, bq, tlo, thi, verdict in sweeps:
        seed = int(seed_s)
        A2, B2, P2, BM2, T2 = run_samples(mt_samples(seed, method))
        lo2, hi2 = qtile(A2, 0.05), qtile(A2, 0.95)
        blo2, bhi2 = qtile(B2, 0.05), qtile(B2, 0.95)
        inside = lo2 <= a_ts <= hi2 and blo2 <= b_ts <= bhi2
        q05s = {k: qtile(P2[k], 0.05) for k in (608, 611, 617)}
        q95s = {k: qtile(P2[k], 0.95) for k in (616, 644)}
        tlo2, thi2 = qtile(T2, 0.05), qtile(T2, 0.95)
        ok = (str(inside) == ts_in
              and abs(q05s[608] / 1e6 - float(q05a)) < 0.005
              and abs(q05s[611] / 1e6 - float(q05b)) < 0.005
              and abs(q05s[617] / 1e6 - float(q05c)) < 0.005
              and abs(q95s[616] / 1e6 - float(q95a)) < 0.005
              and abs(q95s[644] / 1e6 - float(q95b)) < 0.005
              and abs(qtile(BM2, 0.95) / 1e6 - float(bq)) < 0.005
              and abs(tlo2 / 1e6 - float(tlo)) < 0.1 and abs(thi2 / 1e6 - float(thi)) < 0.1
              and verdict == "OK")
        check(ok, "RNG sweep line seed %d/%s reproduces (incl. verdict)" % (seed, method))
        check(inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and qtile(BM2, 0.95) < CAP
              and 264e6 <= tlo2 and thi2 <= 414e6,
              "RNG sweep seed %d/%s: every decision-relevant conclusion holds" % (seed, method))
        print("    seed %d/%s: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
              " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced %s"
              % (seed, method, inside,
                 q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
                 q95s[616] / 1e6, q95s[644] / 1e6, qtile(BM2, 0.95) / 1e6,
                 tlo2 / 1e6, thi2 / 1e6, "OK" if ok else "CHANGED"))

    # ---------- [4c] RNG-ALGORITHM robustness (new) ----------
    print("[4c] RNG-algorithm robustness (new): non-Mersenne-Twister generators,"
          " conclusions unchanged")
    for name, gen in (("LCG64", LCG64(112)), ("SplitMix64", SplitMix64(112))):
        samples = [[gen.index() for _ in range(36)] for _ in range(2000)]
        A3, B3, P3, BM3, T3 = run_samples(samples)
        lo3, hi3 = qtile(A3, 0.05), qtile(A3, 0.95)
        blo3, bhi3 = qtile(B3, 0.05), qtile(B3, 0.95)
        inside = lo3 <= a_ts <= hi3 and blo3 <= b_ts <= bhi3
        q05s = {k: qtile(P3[k], 0.05) for k in (608, 611, 617)}
        q95s = {k: qtile(P3[k], 0.95) for k in (616, 644)}
        tlo3, thi3 = qtile(T3, 0.05), qtile(T3, 0.95)
        ok = (inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and qtile(BM3, 0.95) < CAP
              and 264e6 <= tlo3 and thi3 <= 414e6)
        check(ok, "RNG-algorithm robustness: conclusions unchanged under %s" % name)
        print("    %s: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
              " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> %s"
              % (name, inside,
                 q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
                 q95s[616] / 1e6, q95s[644] / 1e6, qtile(BM3, 0.95) / 1e6,
                 tlo3 / 1e6, thi3 / 1e6, "OK" if ok else "CHANGED"))
    gen = LCG64(112)
    samples = [[gen.index() for _ in range(36)] for _ in range(5000)]
    A4, B4, P4, BM4, T4 = run_samples(samples)
    q05s = {k: qtile(P4[k], 0.05) for k in (608, 611, 617)}
    q95s = {k: qtile(P4[k], 0.95) for k in (616, 644)}
    tlo4, thi4 = qtile(T4, 0.05), qtile(T4, 0.95)
    ok = (all(v > CAP for v in q05s.values()) and all(v < CAP for v in q95s.values())
          and qtile(BM4, 0.95) < CAP and 264e6 <= tlo4 and thi4 <= 414e6)
    check(ok, "trial-count sensitivity: LCG at 5000 trials, conclusions unchanged")
    print("    LCG64@5000 trials: q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery q95 %.3fM,"
          " total CI [%.1fM, %.1fM] -> %s (Monte-Carlo trial-count stable)"
          % (q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
             q95s[616] / 1e6, q95s[644] / 1e6, qtile(BM4, 0.95) / 1e6,
             tlo4 / 1e6, thi4 / 1e6, "OK" if ok else "CHANGED"))

    # ---------- [5] decision stability, recomputed ----------
    print("[5] decision stability recomputed:")
    for k in (608, 611, 617):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q05 = qtile(pred[k], 0.05)
        stable = p_ts > CAP and (p_ts - mx_r * t) > CAP and q05 > CAP
        pubk = pub_num(r"r%d: OLS ([\d.]+)M" % k)
        check(abs(p_ols / 1e6 - pubk) < 0.005,
              "r%d OLS point reproduces %.2fM" % (k, pubk))
        check(stable, "r%d robust 30M STABLE under TS/LOO/bootstrap" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-lo %.2fM boot q05 %.2fM -> robust 30M %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts - mx_r * t) / 1e6, q05 / 1e6,
                 "STABLE" if stable else "UNSTABLE"))
    for k in (616, 644):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q95 = qtile(pred[k], 0.95)
        same = (p_ols < CAP) == (p_ts < CAP)
        borderline = same and (p_ts + mx_r * t) > CAP
        pubk = pub_num(r"r%d: OLS ([\d.]+)M" % k)
        pubq = pub_num(r"r%d: OLS [\d.]+M TS [\d.]+M TS-LOO-hi [\d.]+M boot-fit q95 ([\d.]+)M" % k)
        check(abs(p_ols / 1e6 - pubk) < 0.005 and abs(q95 / 1e6 - pubq) < 0.005,
              "r%d point/q95 reproduce %.2fM/%.2fM" % (k, pubk, pubq))
        check(same and borderline and q95 < CAP,
              "r%d borderline RETAINED, boot-fit q95 < 15M" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-hi %.2fM boot-fit q95 %.2fM -> borderline %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts + mx_r * t) / 1e6, q95 / 1e6,
                 "RETAINED (point<15M, LOO-hi>15M)" if borderline else "CHANGED"))
    bat_max_ols = max(fit(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_max_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_hi_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"])
                    + mx_r * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_q95 = qtile(batmax, 0.95)
    pub_bm = pub_num(r"13758 battery: OLS max ([\d.]+)M")
    pub_bq = pub_num(r"13758 battery: OLS max [\d.]+M, TS max [\d.]+M, TS LOO-hi [\d.]+M, boot q95 ([\d.]+)M")
    check(abs(bat_max_ols / 1e6 - pub_bm) < 0.005,
          "13758 battery OLS max reproduces %.2fM" % pub_bm)
    check(abs(bat_q95 / 1e6 - pub_bq) < 0.005,
          "13758 battery boot q95 reproduces %.2fM" % pub_bq)
    check(bat_max_ts < CAP and bat_hi_ts < CAP and bat_q95 < CAP,
          "13758 battery: no row reaches 15M under any band")
    print("    13758 battery: OLS max %.2fM, TS max %.2fM, TS LOO-hi %.2fM, boot q95 %.2fM"
          % (bat_max_ols / 1e6, bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    pool = sorted(D.values())
    tot_ols = 53 * math.fsum(fit(t) * t for t in pool) / len(pool)
    tot_ts = 53 * math.fsum(fit_ts(t) * t for t in pool) / len(pool)
    tot_lo, tot_hi = qtile(tot, 0.05), qtile(tot, 0.95)
    pub_to = pub_num(r"16513 battery total: OLS ([\d.]+)M")
    pub_tl = pub_num(r"bootstrap fit-CI \[([0-9.]+)M")
    pub_th = pub_num(r"bootstrap fit-CI \[[0-9.]+M, ([0-9.]+)M\]")
    check(abs(tot_ols / 1e6 - pub_to) < 0.5 and abs(tot_ts / 1e6 - pub_to) < 0.5,
          "16513 total reproduces %.0fM under both estimators" % pub_to)
    check(abs(tot_lo / 1e6 - pub_tl) < 1.0 and abs(tot_hi / 1e6 - pub_th) < 1.0,
          "16513 bootstrap fit-CI reproduces [%.0fM, %.0fM]" % (pub_tl, pub_th))
    check(264e6 <= tot_ts <= 414e6 and 264e6 <= tot_lo and tot_hi <= 414e6,
          "16513 total inside the pre-registered [264M, 414M]")
    print("    16513 battery total: OLS %.1fM, TS %.1fM, bootstrap fit-CI [%.1fM, %.1fM]"
          " vs pre-registered [264M, 414M]" % (tot_ols / 1e6, tot_ts / 1e6, tot_lo / 1e6, tot_hi / 1e6))

    # ---------- [5c] pool-LOO + fit-LOO sensitivity, re-derived ----------
    S = math.fsum(fit(t) * t for t in pool)
    loo_tot = [53.0 * (S - fit(t) * t) / (len(pool) - 1) for t in pool]
    lo, hi = min(loo_tot), max(loo_tot)
    worst = max(abs(v - tot_ols) for v in loo_tot)
    fitloo_tot = []
    for i in range(len(xs)):
        keep = [q for q in range(len(xs)) if q != i]
        a2, b2 = ols([xs[q] for q in keep], [ys[q] for q in keep])
        fitloo_tot.append(53 * math.fsum((a2 + b2 * math.log(t)) * t for t in pool) / len(pool))
    flo, fhi = min(fitloo_tot), max(fitloo_tot)
    pub_worst = pub_num(r"at most ([\d.]+)M")
    pub_pct = pub_num(r"at most [\d.]+M \(([\d.]+)%\)")
    pub_plo = pub_num(r"range \[([0-9.]+)M, [0-9.]+M\] vs point")
    pub_phi = pub_num(r"range \[[0-9.]+M, ([0-9.]+)M\] vs point")
    pub_flo = pub_num(r"fit-LOO \(36 refits\) total range \[([0-9.]+)M")
    pub_fhi = pub_num(r"fit-LOO \(36 refits\) total range \[[0-9.]+M, ([0-9.]+)M\]")
    check(abs(worst / 1e6 - pub_worst) < 0.005 and abs(100 * worst / tot_ols - pub_pct) < 0.001,
          "pool-LOO worst move reproduces %.2fM (%.3f%%)" % (pub_worst, pub_pct))
    check(abs(lo / 1e6 - pub_plo) < 0.05 and abs(hi / 1e6 - pub_phi) < 0.05,
          "pool-LOO range reproduces [%.1fM, %.1fM]" % (pub_plo, pub_phi))
    check(abs(flo / 1e6 - pub_flo) < 0.05 and abs(fhi / 1e6 - pub_fhi) < 0.05,
          "fit-LOO range reproduces [%.1fM, %.1fM]" % (pub_flo, pub_fhi))
    check(264e6 <= lo and hi <= 414e6 and 264e6 <= flo and fhi <= 414e6,
          "pool-LOO and fit-LOO ranges inside the pre-registered band")
    print("[5c] pool-LOO sensitivity re-derived: worst single-row move %.2fM (%.3f%%),"
          " range [%.1fM, %.1fM]; fit-LOO (36 refits) [%.1fM, %.1fM]; all layers"
          " inside [264M, 414M]" % (worst / 1e6, 100 * worst / tot_ols,
                                    lo / 1e6, hi / 1e6, flo / 1e6, fhi / 1e6))

    # ---------- [5b] legal-conditioned model ----------
    facts = {int(r["probe_order"]): r for r in rows_of(j(FACTS))}
    add = {int(r["row"]): r for r in rows_of(j(PUB_ADDENDUM))}
    ks12643 = sorted(k for k in third if 492 <= k <= 528)
    check(len(ks12643) == 37, "12643 class history = 37 rows (got %d)" % len(ks12643))
    lg = [int(facts[k]["legal"]) for k in ks12643]
    lt = [math.log(third[k]) for k in ks12643]
    aa, bb = ols(lg, lt)
    lres = []
    for i in range(len(lg)):
        keep = [q for q in range(len(lg)) if q != i]
        a2, b2 = ols([lg[q] for q in keep], [lt[q] for q in keep])
        lres.append(abs(lt[i] - (a2 + b2 * lg[i])))
    lres_idx = sorted(lres)
    lc80 = lres_idx[int(0.8 * len(lres_idx))]
    lc80_int = qtile(lres, 0.80)
    pub_lca = pub_num(r"legal-conditioned model: OLS ([\d.]+)")
    pub_lcb = pub_num(r"legal-conditioned model: OLS [\d.]+ ([\d.]+)")
    pub_lc80 = pub_num(r"lc80 ([\d.]+)")
    pub_lc80i = pub_num(r"index convention; interpolated ([\d.]+)")
    check(abs(aa - pub_lca) < 5e-5 and abs(bb - pub_lcb) < 5e-6
          and abs(lc80 - pub_lc80) < 5e-4 and abs(lc80_int - pub_lc80i) < 5e-4,
          "lc model reproduces a=%.4f b=%.5f lc80=%.3f (interp %.3f)"
          % (pub_lca, pub_lcb, pub_lc80, pub_lc80i))
    lc_bad = 0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        if int(add[k]["pred_third_point_lc"]) != int(round(math.exp(aa + bb * L))):
            lc_bad += 1
    check(lc_bad == 0, "addendum lc anchor: 16 rows exact (bad %d)" % lc_bad)
    sl2 = []
    for i in range(len(lg)):
        for k in range(i + 1, len(lg)):
            if lg[k] != lg[i]:
                sl2.append((lt[k] - lt[i]) / (lg[k] - lg[i]))
    check(len(sl2) == 638, "638 usable legal pairs (28 same-legal skipped)")
    b_tl = med(sl2)
    ints2 = sorted(y - b_tl * x for x, y in zip(lg, lt))
    a_tl = (ints2[len(ints2) // 2 - 1] + ints2[len(ints2) // 2]) / 2.0
    a_tl_std = med(ints2)
    pub_tla = pub_num(r"TS ([\d.]+) ([\d.]+) \(published even-style")
    pub_tlb = pub_num(r"TS [\d.]+ ([\d.]+) \(published even-style")
    pub_tlstd = pub_num(r"standard median ([\d.]+)\)")
    check(abs(a_tl - pub_tla) < 5e-5 and abs(b_tl - pub_tlb) < 5e-6
          and abs(a_tl_std - pub_tlstd) < 5e-5,
          "lc Theil-Sen reproduces %.4f/%.5f (std median %.4f)"
          % (pub_tla, pub_tlb, pub_tlstd))
    shifts = lambda at: max(abs((at + b_tl * int(facts[k]["legal"]))
                                - (aa + bb * int(facts[k]["legal"])))
                            for k in range(529, 545))
    mx_shift = shifts(a_tl)
    mx_shift_std = shifts(a_tl_std)
    pub_shift = pub_num(r"max lc shift ([\d.]+)")
    pub_shift_std = pub_num(r"max lc shift [\d.]+ / ([\d.]+)")
    check(abs(mx_shift - pub_shift) < 5e-4 and abs(mx_shift_std - pub_shift_std) < 5e-4,
          "lc TS shifts reproduce %.3f/%.3f" % (pub_shift, pub_shift_std))
    check(mx_shift <= 0.25 * lc80 and mx_shift_std <= 0.25 * lc80,
          "lc TS shift <= 25%% of lc80 under BOTH intercept conventions"
          " (published %.3f, standard-median %.3f vs band %.3f)"
          % (mx_shift, mx_shift_std, lc80))
    print("[5b] legal-conditioned model: OLS %.4f %.5f lc80 %.3f (index; interp %.3f);"
          " TS %.4f %.5f (std median %.4f); max lc shift %.3f / %.3f -> both conventions"
          " keep the scoring conclusion" % (aa, bb, lc80, lc80_int, a_tl, b_tl, a_tl_std,
                                           mx_shift, mx_shift_std))

    # ---------- [6] negative controls on this host's own verifiers ----------
    g_tam = [list(r) for r in rows_of(j(WR, "calibration-k18-gate.txt"), header=False) if r[0] == "replay"]
    g_tam[0][7] = "2994769"
    check(any(int(r[7]) != 2794769 for r in g_tam)
          and not all(int(r[7]) == 2794769 for r in g_tam),
          "control A: tampered k18 gate pass caught by the 4/4 node-exact verifier")
    t_tam = dict(D)
    t_tam[608] += 7
    c_tam = fit(t_tam[608]) * t_tam[608]
    check(int(round(c_tam)) != int(led[608]["pred_gate_nodes_pass"]),
          "control B: tampered r608 third caught by the ledger anchor")
    pool_tam = sorted(D.values())
    medv = qtile(pool_tam, 0.5)
    check(medv in pool_tam, "control C setup: pool median is an exact element")
    pool_tam[pool_tam.index(medv)] *= 3
    tot_tam = 53 * math.fsum(fit(t) * t for t in pool_tam) / len(pool_tam)
    check(not (tot_lo <= tot_tam <= tot_hi),
          "control C: tampered pool median moves the total outside the bootstrap CI")
    add_tam = {k: dict(v) for k, v in add.items()}
    add_tam[529]["pred_third_point_lc"] = str(int(add_tam[529]["pred_third_point_lc"]) + 1)
    L529 = int(facts[529]["legal"])
    fired = int(add_tam[529]["pred_third_point_lc"]) != int(round(math.exp(aa + bb * L529)))
    check(fired, "control D: tampered addendum lc point caught by the lc anchor")
    # NEW control E: tamper the published output text itself (pool-LOO bound);
    # the reverifier must notice because it re-derives the bound and compares
    # against the PARSED text, not against its own memory.
    tam_e = pub.replace("at most 6.68M", "at most 6.69M")
    check(tam_e != pub, "control E setup: pool-LOO bound text was tampered")
    parsed_e = pub_num(r"at most ([\d.]+)M", text=tam_e)
    check(abs(worst / 1e6 - parsed_e) >= 0.005,
          "control E (new): tampered pool-LOO bound in the published text caught"
          " by the regex reverifier")
    # NEW control F: tamper a seed-202 RNG-sweep q05 value in the text.
    tam_f = pub.replace("seed 202/per-trial: TS-in-CI True, q05(608/611/617) 23.56/16.89/15.64M",
                        "seed 202/per-trial: TS-in-CI True, q05(608/611/617) 23.56/16.89/16.64M")
    check(tam_f != pub, "control F setup: seed-202 q05(617) text was tampered")
    m_f = sweep_re.search(tam_f)
    check(m_f is not None, "control F setup: tampered sweep line still parses")
    # re-derive the seed-202 sweep values and compare against the tampered text
    A5, B5, P5, BM5, T5 = run_samples(mt_samples(202, "per-trial"))
    q05_617 = qtile(P5[617], 0.05)
    check(abs(q05_617 / 1e6 - float(m_f.group(5))) >= 0.005,
          "control F (new): tampered RNG-sweep q05 value in the published text caught"
          " by the sweep reverifier")
    print("[6] negative controls A/B/C/D re-fired on this host's verifiers;"
          " E (tampered pool-LOO bound in the published text, new) and"
          " F (tampered RNG-sweep q05 in the published text, new) fire too")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The robustness results above qualify")
    print("the published planning predictions only; they are not evidence about any")
    print("verdict.")


if __name__ == "__main__":
    main()
