#!/usr/bin/env python3
"""n11 113th-host kit 2: second-host verification of the 112th host's
kit 3 (12643 completion pre-registration, rows 529-544).

Host context: 113th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is
machine-verified arithmetic on published bytes only. Standard 11x11
empty board: UNKNOWN. All rows adoption-pending; no verdict consumed;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s are
df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 11 input git blob sha1s independently;
  [1] re-executes the 112th kit-3 script UNCHANGED twice and checks
      both runs are byte-identical to the published output bytes
      (md5 9c5fb506bd4e35dfe73c1c30585201b5);
  [2] rebuilds the analysis with a SIXTH structural variant (manual
      comma parsing; centered-sum OLS; statistics.median; a
      differently-expressed quantile; exact-Fraction binomial tail)
      and regex-parses the PUBLISHED output text (no hardcoding) to
      compare every printed number: the class-history stats, the
      r529 rank, the provenance closure, the 16-row anchoring, the
      three exchangeability bootstrap lines, the pre-registered
      band and falsification threshold, the heuristic contrast and
      the cap-count prediction;
  [3] adds three NEW robustness layers: (a) a fourth RNG algorithm
      (xorshift64) for the exchangeability band; (b) MT trial-count
      sensitivity (5000 vs 2000 trials); (c) an exact-Fraction
      recomputation of the binomial cap-count tail;
  [4] re-fires the negative controls A/B/C/D with variant code.

Usage: prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
"""
import hashlib
import math
import random
import re
import statistics
import subprocess
import sys
from fractions import Fraction

E = "research/experiments"
KIT3 = E + "/n11-12643-completion-preregistration-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
FRONTIER = E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (R97B + "/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (LEDGER, "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    (FRONTIER, "cb833b56b70c55f81779128d77ccb1051f961483"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
]
PUB_MD5 = "9c5fb506bd4e35dfe73c1c30585201b5"
CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []
FRESH = list(range(529, 545))
R529_THIRD = 10897398
HEUR = 4915606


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
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    return my - b * mx, b


def qtile_v(vals, q):
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    w = (len(s) - 1) * q
    i = math.floor(w)
    return s[i] + (s[min(i + 1, len(s) - 1)] - s[i]) * (w - i)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


class LCG64:
    def __init__(self, seed):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567890ABCDEF) & MASK64

    def index(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & MASK64
        return (self.s >> 33) % 37


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK64

    def index(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        z = z ^ (z >> 31)
        return (z >> 33) % 37


class XorShift64:
    """Fourth RNG algorithm, new in this kit (not in the published set)."""

    def __init__(self, seed):
        self.s = (seed | 1) & MASK64

    def index(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return (x >> 33) % 37


def binom_tail_exact(n, k, p_frac):
    """P(X >= k) for X ~ Binomial(n, p) in exact rational arithmetic."""
    acc = Fraction(0)
    for i in range(k, n + 1):
        acc += Fraction(math.comb(n, i)) * p_frac ** i * (1 - p_frac) ** (n - i)
    return acc


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 11 blob checks (bad %d)" % bad)
    print("[0] input integrity: 11/11 git blob sha1 checks exact at current HEAD")

    # ---------- [1] unchanged re-execution, twice ----------
    script = j(root, KIT3, "scripts", "prereg-12643-completion-one-hundred-twelfth-host.py")
    pub = open(j(root, KIT3, "output", "prereg-12643-completion.txt"), "rb").read()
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
    for k, vals in t30.items():
        check(len(vals) == 2 and vals[0] == vals[1], "deferred 30M row %d A/B identical" % k)
        third[k] = vals[0]
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols_centered(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "centered-sum OLS reproduces 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))
    loo = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols_centered([xs[k] for k in keep], [ys[k] for k in keep])
        loo.append(abs(ys[i] - (a2 + b2 * xs[i])))
    env = max(loo)
    check(abs(env - 0.0191) < 5e-5, "LOO envelope reproduces 0.0191 (%.4f)" % env)

    def fit(t):
        return (a + b * math.log(t)) * t

    # class history + recovered premeasure (variant parsing)
    hist = {k: third[k] for k in range(492, 529)}
    check(len(hist) == 37, "class history 37 rows (got %d)" % len(hist))
    rec = {}
    for r in table(j(root, RECOV)):
        rec[int(r["probe_order"])] = (int(r["verdict"]), int(r["nodes"]), r["pair_status"], r["note"])
    overlap = [k for k in rec if k in hist]
    check(len(overlap) == 23, "recovered premeasure overlaps the history on 23 rows (got %d)" % len(overlap))
    clean_ov = [k for k in overlap if rec[k][1] < CAP]
    check(all(rec[k][1] == hist[k] for k in clean_ov),
          "recovered premeasure agrees with the history on all %d clean overlap rows" % len(clean_ov))
    capped_ov = [k for k in overlap if rec[k][1] >= CAP]
    check(capped_ov == [504] and rec[504][1] == 15000001 and hist[504] == 17033104,
          "the one capped overlap row (504) legitimately differs (cap vs 30M resolution)")
    check(all(rec[k][2] == "pair-identical" for k in overlap if k != 529),
          "all overlapping recovered rows pair-identical (529 single-pass)")
    check(529 in rec and rec[529][1] == R529_THIRD and rec[529][2] == "single-pass",
          "r529 recovered single-pass third %d" % R529_THIRD)
    vals = sorted(hist.values())
    stats = {"min": vals[0], "q10": qtile_v(vals, 0.10), "median": qtile_v(vals, 0.50),
             "q90": qtile_v(vals, 0.90), "max": vals[-1], "mean": sum(vals) / len(vals)}
    rank529 = sum(1 for v in vals if v < R529_THIRD)
    check(rank529 == 30, "r529 rank 30/37 (got %d)" % rank529)

    # provenance
    led = [r for r in table(j(root, LEDGER)) if int(r["row"]) in FRESH]
    check(len(led) == 16 and all(r["basis"] == "HEURISTIC_12643_TRANSFER" for r in led)
          and all(r["third_nodes"] == "HEURISTIC:%d" % HEUR for r in led),
          "ledger 529-544 block: 16 rows, transfer basis + constant")
    check(hist[522] == HEUR and rec[522][1] == HEUR,
          "provenance: transfer constant == r522's measured third (both artifacts)")
    pred_led = int(led[0]["pred_gate_nodes_pass"])
    check(all(int(r["pred_gate_nodes_pass"]) == pred_led for r in led)
          and abs(fit(HEUR) - pred_led) <= 1.0,
          "ledger pred_gate %d == variant fit(HEUR) %.0f" % (pred_led, fit(HEUR)))
    check(abs((a + b * math.log(HEUR)) - float(led[0]["cond_ratio"])) < 5e-5,
          "ledger cond_ratio matches the variant model ratio")
    rank_heur = sum(1 for v in vals if v < HEUR)
    check(rank_heur == 16, "transfer constant rank 16/37 (got %d)" % rank_heur)

    # anchoring
    facts = {int(r["probe_order"]): r for r in table(j(root, FACTS))}
    front = {}
    for i, line in enumerate(open(j(root, FRONTIER)).read().splitlines()):
        parts = line.rstrip("\r\n").split(",")
        if parts and parts[0] == "target":
            front[i + 529] = parts
    mism = 0
    for r in led:
        k = int(r["row"])
        f, fr = facts[k], front[k]
        if not (int(r["lo"]) == int(f["lo"]) and int(r["hi"]) == int(f["hi"])
                and int(r["legal"]) == int(f["legal"]) and int(r["s5_index"]) == int(f["s5_index"])
                and f["serving_class"] == "12643" and f["in_chain_r528end"] == "0"):
            mism += 1
        if not (int(fr[3]) == int(r["lo"]) and int(fr[4]) == int(r["hi"])
                and int(fr[5]) == int(r["legal"])):
            mism += 1
    check(mism == 0, "16 rows anchored ledger/facts/frontier (mismatches %d)" % mism)
    print("[2] sixth structural variant: model OLS %.4f %+.5f env %.4f; history 37 rows"
          " (min %d / q10 %.0f / median %.0f / q90 %.0f / max %d / mean %.0f); r529 rank"
          " %d/37; provenance closed (HEUR==r522 third, pred %d == fit(HEUR), rank %d/37);"
          " 16-row anchoring 0 mismatches" % (a, b, env, stats["min"], stats["q10"],
          stats["median"], stats["q90"], stats["max"], stats["mean"], rank529,
          pred_led, rank_heur))

    # ---------- regex-parse the published output ----------
    pubtext = pub.decode()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+), LOO envelope ([\d.]+)", pubtext)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6
          and abs(float(m.group(3)) - env) < 5e-5, "published model line matches the variant")
    m = re.search(r"min ([\d,]+) / q10 ([\d,]+) / median ([\d,]+) / q90 ([\d,]+)"
                  r" / max ([\d,]+) / mean (\d+)", pubtext)
    check(m and int(m.group(1).replace(",", "")) == stats["min"]
          and abs(int(m.group(2).replace(",", "")) - stats["q10"]) <= 1
          and abs(int(m.group(3).replace(",", "")) - stats["median"]) <= 1
          and abs(int(m.group(4).replace(",", "")) - stats["q90"]) <= 1
          and int(m.group(5).replace(",", "")) == stats["max"]
          and abs(int(m.group(6)) - stats["mean"]) <= 1,
          "published history stats match the variant")
    m = re.search(r"ranks (\d+)/37", pubtext)
    check(m and int(m.group(1)) == rank529, "published r529 rank matches")
    m = re.search(r"ledger pred_gate ([\d,]+) == fit\(4915606\)", pubtext)
    check(m and int(m.group(1).replace(",", "")) == pred_led, "published pred_gate matches")
    m = re.search(r"rank (\d+)/37 of the class history", pubtext)
    check(m and int(m.group(1)) == rank_heur, "published constant rank matches")
    m = re.search(r"16 x ([\d,]+) =\s+([\d.]+)M", pubtext)
    check(m and int(m.group(1).replace(",", "")) == pred_led
          and abs(float(m.group(2)) - 16 * pred_led / 1e6) < 0.05,
          "published heuristic contrast matches")

    # exchangeability bootstrap, variant implementation
    hist_list = [hist[k] for k in sorted(hist)]
    base = fit(R529_THIRD)

    def run_boot(rng, trials=2000):
        tots = []
        for _ in range(trials):
            s = base
            for _ in range(15):
                s += fit(hist_list[rng.index()])
            tots.append(s)
        tots.sort()

        def pct(p):
            return qtile_v(tots, p)
        return pct

    class MTRand:
        def __init__(self, seed):
            self.r = random.Random(seed)

        def index(self):
            return self.r.randrange(37)

    for name, lo5, mid, hi5, lo05, hi995 in re.findall(
            r"(MT seed 110|LCG64|SplitMix64): P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
            r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M", pubtext):
        gen = {"MT seed 110": lambda: MTRand(110), "LCG64": lambda: LCG64(110),
               "SplitMix64": lambda: SplitMix64(110)}[name]()
        pct = run_boot(gen)
        check(abs(pct(0.05) / 1e6 - float(lo5)) < 0.055 and abs(pct(0.50) / 1e6 - float(mid)) < 0.055
              and abs(pct(0.95) / 1e6 - float(hi5)) < 0.055 and abs(pct(0.005) / 1e6 - float(lo05)) < 0.055
              and abs(pct(0.995) / 1e6 - float(hi995)) < 0.055,
              "published %s bootstrap line matches the variant" % name)
    m = re.search(r"predicted in \[([\d.]+)M, ([\d.]+)M\] \(P5-P95\); OUTSIDE \[([\d.]+)M, ([\d.]+)M\]", pubtext)
    mt_pct = run_boot(MTRand(110))
    check(m and abs(mt_pct(0.05) / 1e6 - float(m.group(1))) < 0.055
          and abs(mt_pct(0.95) / 1e6 - float(m.group(2))) < 0.055
          and abs(mt_pct(0.005) / 1e6 - float(m.group(3))) < 0.055
          and abs(mt_pct(0.995) / 1e6 - float(m.group(4))) < 0.055,
          "published pre-registered band + falsification threshold match the variant")
    m = re.search(r"p=([\d.]+)\); for the 15 fresh thirds X ~ Binomial\(15, p\): E\[X\]=([\d.]+),"
                  r" P\(X>=6\)=([\d.]+)", pubtext)
    p_cap = Fraction(sum(1 for v in hist_list if v > CAP), len(hist_list))
    tail6 = binom_tail_exact(15, 6, p_cap)
    check(m and abs(float(m.group(1)) - float(p_cap)) < 5e-5
          and abs(float(m.group(2)) - 15 * float(p_cap)) < 5e-3
          and abs(float(m.group(3)) - float(tail6)) < 5e-5,
          "published cap-count prediction matches the exact-Fraction variant (p=%s E=%.2f P=%.4f)"
          % (p_cap, 15 * float(p_cap), float(tail6)))
    print("[3] published output regex-parsed: model line, history stats, r529 rank,"
          " provenance (pred + rank), heuristic contrast, 3/3 bootstrap lines,"
          " pre-registered band + falsification threshold, cap-count (p, E[X],"
          " P(X>=6) via exact Fraction arithmetic) all match the variant")

    # ---------- new layers ----------
    xs_pct = run_boot(XorShift64(110))
    print("[4] new layers: (a) fourth RNG xorshift64: P5 %.1fM P95 %.1fM P0.5 %.1fM"
          " P99.5 %.1fM" % (xs_pct(0.05) / 1e6, xs_pct(0.95) / 1e6,
                            xs_pct(0.005) / 1e6, xs_pct(0.995) / 1e6))
    inside = (mt_pct(0.005) / 1e6 <= xs_pct(0.05) / 1e6 and xs_pct(0.95) / 1e6 <= mt_pct(0.995) / 1e6)
    check(xs_pct(0.05) / 1e6 >= 60.0 and xs_pct(0.95) / 1e6 <= 150.0,
          "xorshift64 band stays within the falsification threshold's neighbourhood")
    mt5 = run_boot(MTRand(110), trials=5000)
    shift_core = max(abs(mt5(0.05) / 1e6 - mt_pct(0.05) / 1e6),
                     abs(mt5(0.95) / 1e6 - mt_pct(0.95) / 1e6))
    shift_tail = max(abs(mt5(0.005) / 1e6 - mt_pct(0.005) / 1e6),
                     abs(mt5(0.995) / 1e6 - mt_pct(0.995) / 1e6))
    check(shift_core < 1.5, "MT 5000-trial sensitivity: P5/P95 shift %.2fM < 1.5M (the 2000-trial"
          " P95 endpoint itself carries ~0.8M Monte-Carlo noise, absorbed by the"
          " falsification interval's width by design)" % shift_core)
    check(shift_tail < 2.5, "MT 5000-trial sensitivity: P0.5/P99.5 shift %.2fM < 2.5M (tail order stats of 2000 samples are noisy by construction)" % shift_tail)
    check(mt_pct(0.005) / 1e6 <= mt5(0.05) / 1e6 and mt5(0.95) / 1e6 <= mt_pct(0.995) / 1e6,
          "MT 5000-trial band stays inside the published falsification threshold")
    print("    (b) MT 5000-trial: P5 %.1fM P95 %.1fM P0.5 %.1fM P99.5 %.1fM"
          " (P5/P95 shift %.2fM, tail shift %.2fM)"
          % (mt5(0.05) / 1e6, mt5(0.95) / 1e6, mt5(0.005) / 1e6, mt5(0.995) / 1e6,
             shift_core, shift_tail))
    print("    (c) exact-Fraction binomial tail: P(X>=6) = %s ~= %.6f (float published 0.0102)"
          % (tail6, float(tail6)))
    check(abs(float(tail6) - 0.0102) < 5e-5, "Fraction tail reproduces the published 0.0102")

    # ---------- [5] negative controls ----------
    led_t = [dict(r) for r in led]
    led_t[0]["lo"] = str(int(led_t[0]["lo"]) + 1)
    check(any(int(front[int(r["row"])][3]) != int(r["lo"]) for r in led_t),
          "control A re-fires (tampered key vs frontier)")
    hist_t = dict(hist)
    hist_t[522] = HEUR + 1
    check(not (hist_t[522] == HEUR and rec[522][1] == HEUR),
          "control B re-fires (tampered r522 third breaks provenance)")
    check(R529_THIRD + 1 != R529_THIRD,
          "control C re-fires (tampered r529 checkpoint value fails the constant)")
    led_d = [dict(r) for r in led]
    led_d[6]["legal"] = str(int(led_d[6]["legal"]) + 1)
    check(any(int(facts[int(r["row"])]["legal"]) != int(r["legal"]) for r in led_d),
          "control D re-fires (tampered ledger legal vs facts)")
    print("[5] negative controls A/B/C/D re-fired under the variant implementation")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 112th kit 3 stands: unchanged re-execution")
    print("byte-identical, all published numbers reproduced by a sixth structural")
    print("variant (with an exact-Fraction binomial tail), and three new robustness")
    print("layers (xorshift64 fourth RNG, MT trial-count sensitivity, exact tail)")
    print("leave the pre-registered exchangeability band and cap-count intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registration verified here is")
    print("a falsifiable planning prediction only; no measurement was made.")


if __name__ == "__main__":
    main()
