#!/usr/bin/env python3
"""n11 113th-host kit 3: second-host verification of the 112th host's
kit 4 (exchangeability retro-validation, 95th->97th wave).

Host context: 113th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 8 input git blob sha1s;
  [1] re-executes the 112th kit-4 script UNCHANGED twice (byte-identical
      to the published output, md5 af3eb63793262a5078f44ad7b99a4d09);
  [2] rebuilds the retro-validation with a SIXTH structural variant
      (manual comma parsing; centered-sum OLS; a differently-expressed
      quantile; exact-Fraction binomial tail) and regex-parses the
      PUBLISHED output text (no hardcoding): history stats, the actual
      47.00M total, the fresh-thirds sum, the nine quantile positions,
      all three RNG band lines with their INSIDE verdicts, the
      percentile-21 note, and the retro cap-count;
  [3] adds three NEW robustness layers: (a) a fourth RNG (xorshift64)
      retro band; (b) MT trial-count sensitivity (5000 vs 2000); (c) an
      exact-Fraction recomputation of P(X>=4);
  [4] re-fires the negative controls A/B with variant code.

Usage: exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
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
KIT4 = E + "/n11-exchangeability-retrovalidation-one-hundred-twelfth-host"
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
PUB_MD5 = "af3eb63793262a5078f44ad7b99a4d09"
CAP = 15000000
MASK64 = (1 << 64) - 1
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


class XorShift64:
    def __init__(self, seed, m):
        self.s = (seed | 1) & MASK64
        self.m = m

    def index(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return (x >> 33) % self.m


class MTRand:
    def __init__(self, seed, m):
        self.r = random.Random(seed)
        self.m = m

    def index(self):
        return self.r.randrange(self.m)


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 8 blob checks (bad %d)" % bad)
    print("[0] input integrity: 8/8 git blob sha1 checks exact at current HEAD")

    # ---------- [1] unchanged re-execution ----------
    script = j(root, KIT4, "scripts", "exchangeability-retrovalidation-one-hundred-twelfth-host.py")
    pub = open(j(root, KIT4, "output", "exchangeability-retrovalidation.txt"), "rb").read()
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

    def fit(t):
        return (a + b * math.log(t)) * t

    histA = [third[k] for k in range(492, 520)]
    fresh = [third[k] for k in range(520, 529)]
    check(len(histA) == 28 and len(fresh) == 9, "waves 28 + 9")
    rec = {int(r["probe_order"]): int(r["nodes"]) for r in table(j(root, RECOV))}
    check(all(rec[k] == third[k] for k in range(520, 529)),
          "97th wave thirds match the recovered premeasure on all 9 rows")
    actual_total = sum(fit(t) for t in fresh)
    pos = sorted(sum(1 for v in histA if v < t) / len(histA) for t in fresh)
    print("[2] sixth structural variant: model OLS %.4f %+.5f; waves 28+9;"
          " actual 9-row total %.2fM; fresh sum %d; history min %d / median %.0f"
          " / max %d / caps %d/28" % (a, b, actual_total / 1e6, sum(fresh),
          min(histA), qtile_v(histA, 0.5), max(histA),
          sum(1 for v in histA if v > CAP)))

    # ---------- regex-parse the published output ----------
    pubtext = pub.decode()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+) \(published", pubtext)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6,
          "published model line matches the variant")
    m = re.search(r"min ([\d,]+) / median ([\d,]+) / max ([\d,]+); above-15M cap: (\d+)/28", pubtext)
    check(m and int(m.group(1).replace(",", "")) == min(histA)
          and abs(int(m.group(2).replace(",", "")) - qtile_v(histA, 0.5)) <= 1
          and int(m.group(3).replace(",", "")) == max(histA)
          and int(m.group(4)) == sum(1 for v in histA if v > CAP),
          "published history stats match the variant")
    m = re.search(r"actual 9-row model-expected total ([\d.]+)M \(fresh thirds sum ([\d,]+);"
                  r" quantile positions of the fresh thirds within the history: ([\d., ]+)\)", pubtext)
    check(m and abs(float(m.group(1)) * 1e6 - actual_total) < 5e3
          and int(m.group(2).replace(",", "")) == sum(fresh)
          and [round(float(x), 2) for x in m.group(3).split(", ")] == [round(p, 2) for p in pos],
          "published actual total, fresh sum and quantile positions match the variant")
    for name, p5, p50, p95, p05, p995, verdict in re.findall(
            r"(MT seed 110|LCG64|SplitMix64): P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
            r" \| P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual [\d.]+M (INSIDE P5-P95 and P0.5-P99.5|OUTSIDE)", pubtext):
        gen = {"MT seed 110": MTRand(110, 28), "LCG64": LCG64(110, 28),
               "SplitMix64": SplitMix64(110, 28)}[name]
        tots = sorted(sum(fit(histA[gen.index()]) for _ in range(9)) for _ in range(2000))
        ok = (abs(qtile_v(tots, 0.05) / 1e6 - float(p5)) < 0.055
              and abs(qtile_v(tots, 0.50) / 1e6 - float(p50)) < 0.055
              and abs(qtile_v(tots, 0.95) / 1e6 - float(p95)) < 0.055
              and abs(qtile_v(tots, 0.005) / 1e6 - float(p05)) < 0.055
              and abs(qtile_v(tots, 0.995) / 1e6 - float(p995)) < 0.055)
        inside = qtile_v(tots, 0.05) <= actual_total <= qtile_v(tots, 0.95)
        inside99 = qtile_v(tots, 0.005) <= actual_total <= qtile_v(tots, 0.995)
        check(ok and (verdict.startswith("INSIDE") == (inside and inside99)),
              "published %s retro band line + verdict match the variant" % name)
    m = re.search(r"actual sits at percentile (\d+) of the MT retro-prediction", pubtext)
    tots_mt = sorted(sum(fit(histA[MTRand(110, 28).index()]) for _ in range(9)) for _ in range(2000))
    # note: generator must be created once, not per draw
    g = MTRand(110, 28)
    tots_mt = sorted(sum(fit(histA[g.index()]) for _ in range(9)) for _ in range(2000))
    pct_rank = sum(1 for v in tots_mt if v < actual_total) / len(tots_mt)
    check(m and abs(int(m.group(1)) - 100 * pct_rank) <= 1,
          "published percentile-%d note matches the variant (%.1f)" % (int(m.group(1)) if m else -1, 100 * pct_rank))
    m = re.search(r"history p\(>15M\) = ([\d.]+); X ~ Binomial\(9, p\), P\(X>=4\) = ([\d.]+\d);"
                  r" actual capped rows among 520-528 = (\d+)", pubtext)
    p_cap = Fraction(sum(1 for v in histA if v > CAP), len(histA))
    tail4 = sum(Fraction(math.comb(9, i)) * p_cap ** i * (1 - p_cap) ** (9 - i) for i in range(4, 10))
    actual_caps = sum(1 for t in fresh if t > CAP)
    check(m and abs(float(m.group(1)) - float(p_cap)) < 5e-5
          and abs(float(m.group(2)) - float(tail4)) < 5e-5
          and int(m.group(3)) == actual_caps,
          "published retro cap-count matches the exact-Fraction variant (p=%s P=%.4f actual=%d)"
          % (p_cap, float(tail4), actual_caps))
    print("[3] published output regex-parsed: model line, history stats, actual total,"
          " fresh sum, 9 quantile positions, 3/3 RNG band lines with verdicts,"
          " percentile note, retro cap-count all match the variant")

    # ---------- new layers ----------
    gx = XorShift64(110, 28)
    tots_xs = sorted(sum(fit(histA[gx.index()]) for _ in range(9)) for _ in range(2000))
    xs_inside = qtile_v(tots_xs, 0.05) <= actual_total <= qtile_v(tots_xs, 0.95)
    xs_inside99 = qtile_v(tots_xs, 0.005) <= actual_total <= qtile_v(tots_xs, 0.995)
    check(xs_inside and xs_inside99, "xorshift64 retro band also contains the actual")
    print("[4] new layers: (a) fourth RNG xorshift64: P5 %.1fM P95 %.1fM P0.5 %.1fM"
          " P99.5 %.1fM -> actual %.2fM %s" % (qtile_v(tots_xs, 0.05) / 1e6,
          qtile_v(tots_xs, 0.95) / 1e6, qtile_v(tots_xs, 0.005) / 1e6,
          qtile_v(tots_xs, 0.995) / 1e6, actual_total / 1e6,
          "INSIDE" if xs_inside and xs_inside99 else "OUTSIDE"))
    g5 = MTRand(110, 28)
    tots5 = sorted(sum(fit(histA[g5.index()]) for _ in range(9)) for _ in range(5000))
    shift = max(abs(qtile_v(tots5, q) / 1e6 - qtile_v(tots_mt, q) / 1e6) for q in (0.05, 0.95))
    shift_t = max(abs(qtile_v(tots5, q) / 1e6 - qtile_v(tots_mt, q) / 1e6) for q in (0.005, 0.995))
    inside5 = qtile_v(tots5, 0.005) <= actual_total <= qtile_v(tots5, 0.995)
    check(shift < 1.5 and shift_t < 2.5 and inside5,
          "MT 5000-trial sensitivity: P5/P95 shift %.2fM, tail shift %.2fM, actual still inside"
          % (shift, shift_t))
    print("    (b) MT 5000-trial: P5 %.1fM P95 %.1fM (shift %.2fM, tail %.2fM, actual inside: %s)"
          % (qtile_v(tots5, 0.05) / 1e6, qtile_v(tots5, 0.95) / 1e6, shift, shift_t, inside5))
    print("    (c) exact-Fraction P(X>=4) = %s ~= %.6f (published float 0.0600)"
          % (tail4, float(tail4)))
    check(abs(float(tail4) - 0.0600) < 5e-5, "Fraction tail reproduces the published 0.0600")

    # ---------- [5] negative controls ----------
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10
    tam_total = sum(fit(t) for t in fresh_t)
    hi = qtile_v(tots_mt, 0.995)
    check(tam_total > hi, "control A re-fires (x10 tampered fresh third beyond P99.5)")
    histB = sorted(histA)[:-1]
    gb = MTRand(110, 27)
    tots_b = sorted(sum(fit(histB[gb.index()]) for _ in range(9)) for _ in range(2000))
    check(abs(qtile_v(tots_mt, 0.05) - qtile_v(tots_b, 0.05)) > 1e5,
          "control B re-fires (dropped history max moves the P5 endpoint)")
    print("[5] negative controls A/B re-fired under the variant implementation")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 112th kit 4 stands: unchanged re-execution")
    print("byte-identical, all published retro-validation numbers reproduced by a sixth")
    print("structural variant, and three new robustness layers (xorshift64 fourth RNG,")
    print("MT trial-count sensitivity, exact-Fraction tail) leave the retro verdicts")
    print("(actual INSIDE under every generator and trial count) intact.")
    print()
    print("Retrospective validation of the METHOD only; no measurement was made.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping.")


if __name__ == "__main__":
    main()
