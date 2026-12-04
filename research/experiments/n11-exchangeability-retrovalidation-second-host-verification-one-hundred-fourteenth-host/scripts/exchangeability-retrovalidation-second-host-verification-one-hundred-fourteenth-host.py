#!/usr/bin/env python3
"""n11 114th-host kit 3: second-host verification of the 113th host's
kit 3 (exchangeability retro-validation, 95th->97th wave).

Host context: 114th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies 13 input git blob sha1s (the 8 shared inputs, the
      113th kit-3 script/output/audit-log, and the 112th kit-4
      script/output) and the published md5s (113th script
      ffbe1e1e..., 113th output 7a587b06..., 112th output
      af3eb637...);
  [1] re-executes the 113th kit-3 script UNCHANGED twice - both runs
      byte-identical to the published output;
  [2] rebuilds the retro-validation with an EIGHTH structural variant
      (regex-tokenized field parsing; Kahan-compensated covariance-form
      OLS; an exact-Fraction interpolated quantile; a Decimal binomial
      tail) and regex-parses BOTH published texts (no hardcoding):
      the 112th kit-4 layer (model line, history stats, actual total,
      fresh sum, 9 quantile positions, all three RNG band lines with
      verdicts, percentile note, retro cap-count) and the 113th kit-3
      layer (sixth-variant [2] line, xorshift64 band, MT 5000-trial
      line, exact-Fraction tail);
  [3] adds four NEW robustness layers the 112th/113th chain did not
      have: (a) a FIFTH RNG (xoshiro256**) retro band; (b) a history
      leave-one-out retro sensitivity (28 refits; the actual 47.00M
      must stay inside every refit's P5-P95); (c) percentile-rank
      stability across trial counts 1000/2000/5000/10000; (d) a
      high-precision Decimal recomputation of the exact tail;
  [4] re-fires the negative controls A/B with variant code and adds
      two new published-text controls C/D (tampering the 112th
      "47.00M" actual total and the 113th xorshift64 "P5 36.8M" must
      be detected by this kit's own regex reverifier).

Usage: exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
"""
import hashlib
import math
import random
import re
import subprocess
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

E = "research/experiments"
KIT113 = E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host"
KIT4 = E + "/n11-exchangeability-retrovalidation-one-hundred-twelfth-host"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
RECOV = R97 + "/premeasure-12643-492-529-recovered.csv"
SCR113 = KIT113 + "/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py"
OUT113 = KIT113 + "/output/second-host-verification.txt"
LOG113 = KIT113 + "/output/audit-logs.txt"
SCR112 = KIT4 + "/scripts/exchangeability-retrovalidation-one-hundred-twelfth-host.py"
OUT112 = KIT4 + "/output/exchangeability-retrovalidation.txt"

BLOBS = [
    (R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    (R97 + "/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    (R97B + "/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    (WR + "/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    (K18T96, "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    (K18T93, "ed39266b73b8598cce75425df3d5712196784fe6"),
    (WR + "/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    (RECOV, "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    (SCR113, "0bc5ec82bba5a6e63c9c477c74cd58bc7a1d4d85"),
    (OUT113, "1b2c2c83b97b4707dcd2876bf3b0cf18c0db0307"),
    (LOG113, "73335d68013f84b142f23e89d46eadf3f955d883"),
    (SCR112, "5b7b30d81e859d78db539e8252c462cced25ed57"),
    (OUT112, "97de1c675a0df39ab1130f3bafe90d134f348f0a"),
]
MD5_SCR113 = "ffbe1e1e4cadd041fc880e50d842d28b"
MD5_OUT113 = "7a587b061213c20840f554c55f54ee90"
MD5_OUT112 = "af3eb63793262a5078f44ad7b99a4d09"
CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return "/".join([root] + list(p))


# --- eighth structural variant: regex tokenizer, Kahan covariance OLS,
#     exact-Fraction quantile, Decimal binomial ---
def table(path):
    """Regex-tokenized CSV parsing (no csv module, no split)."""
    lines = [ln for ln in open(path).read().splitlines() if ln.strip()]
    hdr = re.findall(r"[^,]+", lines[0])
    return [dict(zip(hdr, re.findall(r"[^,]+", ln))) for ln in lines[1:]]


def rawrows(path):
    return [re.split(",", ln) for ln in open(path).read().splitlines()
            if ln.strip() and not ln.startswith("#")]


def kahan(items):
    acc = 0.0
    comp = 0.0
    for x in items:
        y = x - comp
        t = acc + y
        comp = (t - acc) - y
        acc = t
    return acc


def ols_kahan(xs, ys):
    n = len(xs)
    mx = kahan(xs) / n
    my = kahan(ys) / n
    sxx = kahan((x - mx) ** 2 for x in xs)
    sxy = kahan((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    return my - b * mx, b


def qtile_exact(vals, q):
    """Exact-rational interpolation on the published i/f convention."""
    s = sorted(vals)
    n = len(s)
    t = Fraction(q) * (n - 1)
    lo = int(t)
    frac = t - lo
    hi = min(lo + 1, n - 1)
    return float(s[lo] + frac * (s[hi] - s[lo]))


def binom_tail_decimal(n, k, p_dec):
    acc = Decimal(0)
    for i in range(k, n + 1):
        acc += Decimal(math.comb(n, i)) * p_dec ** i * (1 - p_dec) ** (n - i)
    return acc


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


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


class Xoshiro256pp:
    """FIFTH generator: xoshiro256** seeded via splitmix64 (new layer)."""

    def __init__(self, seed, m):
        s = seed & MASK64
        self.st = [0] * 4
        for i in range(4):
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            self.st[i] = z ^ (z >> 31)
        self.m = m

    def index(self):
        st = self.st
        r = (rotl64((st[0] + st[3]) & MASK64, 23) + st[0]) & MASK64
        t = (st[1] << 17) & MASK64
        st[2] ^= st[0]
        st[3] ^= st[1]
        st[1] ^= st[2]
        st[0] ^= st[3]
        st[2] ^= t
        st[3] = rotl64(st[3], 45)
        return (r >> 33) % self.m


def retro_band(gen, pool, trials=2000):
    tots = sorted(sum(fit(pool[gen.index()]) for _ in range(9)) for _ in range(trials))
    return tots


def main():
    root = sys.argv[1]
    global fit

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: 13 blob checks exact (bad %d)" % bad)
    check(hashlib.md5(open(j(root, SCR113), "rb").read()).hexdigest() == MD5_SCR113,
          "113th kit-3 script carries the published md5")
    pub113 = open(j(root, OUT113), "rb").read()
    check(hashlib.md5(pub113).hexdigest() == MD5_OUT113,
          "113th kit-3 output carries the published md5")
    pub112 = open(j(root, OUT112), "rb").read()
    check(hashlib.md5(pub112).hexdigest() == MD5_OUT112,
          "112th kit-4 output carries the published md5")
    print("[0] input integrity: 13/13 git blob sha1 checks exact at current HEAD;")
    print("    113th kit-3 script/output md5 and 112th kit-4 output md5 machine-checked")

    # ---------- [1] unchanged re-execution of the 113th kit-3 script, twice ----------
    script = j(root, SCR113)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT113,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 113th kit-3 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] eighth structural variant rebuild ----------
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
    a, b = ols_kahan(xs, ys)
    check(abs(a - 1.1229) < 5e-5 and abs(b - (-0.01657)) < 5e-6,
          "Kahan covariance OLS reproduces 1.1229/-0.01657 (%.4f %+.5f)" % (a, b))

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
    print("[2] eighth structural variant: model OLS %.4f %+.5f; waves 28+9;"
          " actual 9-row total %.2fM; fresh sum %d; history min %d / median %.0f"
          " / max %d / caps %d/28" % (a, b, actual_total / 1e6, sum(fresh),
          min(histA), qtile_exact(histA, Fraction(1, 2)), max(histA),
          sum(1 for v in histA if v > CAP)))

    # ---------- regex-parse the 112th kit-4 published output ----------
    pubtext112 = pub112.decode()
    m = re.search(r"OLS ([\d.]+) ([+-][\d.]+) \(published", pubtext112)
    check(m and abs(float(m.group(1)) - a) < 5e-5 and abs(float(m.group(2)) - b) < 5e-6,
          "112th model line matches the eighth variant")
    m = re.search(r"min ([\d,]+) / median ([\d,]+) / max ([\d,]+); above-15M cap: (\d+)/28", pubtext112)
    check(m and int(m.group(1).replace(",", "")) == min(histA)
          and abs(int(m.group(2).replace(",", "")) - qtile_exact(histA, Fraction(1, 2))) <= 1
          and int(m.group(3).replace(",", "")) == max(histA)
          and int(m.group(4)) == sum(1 for v in histA if v > CAP),
          "112th history stats match the eighth variant")
    m = re.search(r"actual 9-row model-expected total ([\d.]+)M \(fresh thirds sum ([\d,]+);"
                  r" quantile positions of the fresh thirds within the history: ([\d., ]+)\)", pubtext112)
    check(m and abs(float(m.group(1)) * 1e6 - actual_total) < 5e3
          and int(m.group(2).replace(",", "")) == sum(fresh)
          and [round(float(x), 2) for x in m.group(3).split(", ")] == [round(p, 2) for p in pos],
          "112th actual total, fresh sum and quantile positions match the eighth variant")
    for name, p5, p50, p95, p05, p995, verdict in re.findall(
            r"(MT seed 110|LCG64|SplitMix64): P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
            r" \| P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual [\d.]+M"
            r" (INSIDE P5-P95 and P0.5-P99.5|OUTSIDE)", pubtext112):
        gen = {"MT seed 110": MTRand(110, 28), "LCG64": LCG64(110, 28),
               "SplitMix64": SplitMix64(110, 28)}[name]
        tots = retro_band(gen, histA)
        ok = (abs(qtile_exact(tots, Fraction(5, 100)) / 1e6 - float(p5)) < 0.055
              and abs(qtile_exact(tots, Fraction(1, 2)) / 1e6 - float(p50)) < 0.055
              and abs(qtile_exact(tots, Fraction(95, 100)) / 1e6 - float(p95)) < 0.055
              and abs(qtile_exact(tots, Fraction(5, 1000)) / 1e6 - float(p05)) < 0.055
              and abs(qtile_exact(tots, Fraction(995, 1000)) / 1e6 - float(p995)) < 0.055)
        inside = (qtile_exact(tots, Fraction(5, 100)) <= actual_total
                  <= qtile_exact(tots, Fraction(95, 100)))
        inside99 = (qtile_exact(tots, Fraction(5, 1000)) <= actual_total
                    <= qtile_exact(tots, Fraction(995, 1000)))
        check(ok and (verdict.startswith("INSIDE") == (inside and inside99)),
              "112th %s retro band line + verdict match the eighth variant" % name)
    m = re.search(r"actual sits at percentile (\d+) of the MT retro-prediction", pubtext112)
    g = MTRand(110, 28)
    tots_mt = retro_band(g, histA)
    pct_rank = sum(1 for v in tots_mt if v < actual_total) / len(tots_mt)
    check(m and abs(int(m.group(1)) - 100 * pct_rank) <= 1,
          "112th percentile note matches the eighth variant (%.1f)" % (100 * pct_rank))
    m = re.search(r"history p\(>15M\) = ([\d.]+); X ~ Binomial\(9, p\), P\(X>=4\) = ([\d.]+);"
                  r" actual capped rows among 520-528 = (\d+)", pubtext112)
    p_frac = Fraction(sum(1 for v in histA if v > CAP), len(histA))
    getcontext().prec = 60
    p_dec = Decimal(sum(1 for v in histA if v > CAP)) / Decimal(len(histA))
    tail4_dec = binom_tail_decimal(9, 4, p_dec)
    actual_caps = sum(1 for t in fresh if t > CAP)
    check(m and abs(float(m.group(1)) - float(p_frac)) < 5e-5
          and abs(float(m.group(2)) - float(tail4_dec)) < 5e-5
          and int(m.group(3)) == actual_caps,
          "112th retro cap-count matches the Decimal variant (p=%s P=%.6f actual=%d)"
          % (p_frac, float(tail4_dec), actual_caps))
    print("[3] 112th kit-4 published output regex-parsed: model line, history stats,")
    print("    actual total, fresh sum, 9 quantile positions, 3/3 RNG band lines with")
    print("    verdicts, percentile note, retro cap-count all match the eighth variant")

    # ---------- regex-parse the 113th kit-3 published output ----------
    pubtext = pub113.decode()

    def verify_113(text, xs_pct, mt5, shift, shift_t, tail4_frac):
        errs = []
        mm = re.search(r"sixth structural variant: model OLS ([\d.]+) ([+-][\d.]+); waves 28\+9;"
                       r" actual 9-row total ([\d.]+)M; fresh sum (\d+); history min (\d+)"
                       r" / median (\d+) / max (\d+) / caps (\d+)/28", text)
        if not (mm and abs(float(mm.group(1)) - a) < 5e-5 and abs(float(mm.group(2)) - b) < 5e-6
                and abs(float(mm.group(3)) * 1e6 - actual_total) < 5e3
                and int(mm.group(4)) == sum(fresh) and int(mm.group(5)) == min(histA)
                and abs(int(mm.group(6)) - qtile_exact(histA, Fraction(1, 2))) <= 1
                and int(mm.group(7)) == max(histA)
                and int(mm.group(8)) == sum(1 for v in histA if v > CAP)):
            errs.append("113th [2] line mismatch")
        mm = re.search(r"\(a\) fourth RNG xorshift64: P5 ([\d.]+)M P95 ([\d.]+)M"
                       r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual ([\d.]+)M (INSIDE|OUTSIDE)", text)
        if not mm:
            errs.append("113th xorshift line missing")
        else:
            if (abs(float(mm.group(1)) - xs_pct(0.05) / 1e6) > 0.055
                    or abs(float(mm.group(2)) - xs_pct(0.95) / 1e6) > 0.055
                    or abs(float(mm.group(3)) - xs_pct(0.005) / 1e6) > 0.055
                    or abs(float(mm.group(4)) - xs_pct(0.995) / 1e6) > 0.055):
                errs.append("113th xorshift64 band mismatch")
        mm = re.search(r"\(b\) MT 5000-trial: P5 ([\d.]+)M P95 ([\d.]+)M"
                       r" \(shift ([\d.]+)M, tail ([\d.]+)M, actual inside: (True|False)\)", text)
        if not mm:
            errs.append("113th MT-5000 line missing")
        else:
            if (abs(float(mm.group(1)) - mt5(0.05) / 1e6) > 0.055
                    or abs(float(mm.group(2)) - mt5(0.95) / 1e6) > 0.055
                    or abs(float(mm.group(3)) - shift) > 5e-3
                    or abs(float(mm.group(4)) - shift_t) > 5e-3
                    or mm.group(5) != "True"):
                errs.append("113th MT-5000 line mismatch")
        mm = re.search(r"exact-Fraction P\(X>=4\) = (\d+)/(\d+) ~= ([\d.]+)", text)
        if not mm:
            errs.append("113th Fraction line missing")
        else:
            if Fraction(int(mm.group(1)), int(mm.group(2))) != tail4_frac:
                errs.append("113th exact Fraction value mismatch")
            if abs(float(mm.group(3)) - float(tail4_frac)) > 5e-7:
                errs.append("113th Fraction decimal mismatch")
        if "FAILURES: 0" not in text:
            errs.append("113th output lacks FAILURES: 0")
        return errs

    def pct_of(tots, q):
        return qtile_exact(tots, Fraction(int(round(q * 1000)), 1000))

    gx = XorShift64(110, 28)
    tots_xs113 = retro_band(gx, histA)
    g5 = MTRand(110, 28)
    tots5 = retro_band(g5, histA, trials=5000)
    shift = max(abs(pct_of(tots5, 0.05) / 1e6 - pct_of(tots_mt, 0.05) / 1e6),
                abs(pct_of(tots5, 0.95) / 1e6 - pct_of(tots_mt, 0.95) / 1e6))
    shift_t = max(abs(pct_of(tots5, 0.005) / 1e6 - pct_of(tots_mt, 0.005) / 1e6),
                  abs(pct_of(tots5, 0.995) / 1e6 - pct_of(tots_mt, 0.995) / 1e6))
    tail4_frac = sum(Fraction(math.comb(9, i)) * p_frac ** i * (1 - p_frac) ** (9 - i)
                     for i in range(4, 10))
    check(tail4_frac == Fraction(22663900625, 377801998336),
          "exact-Fraction tail equals the published rational (computation route: direct sum)")
    check(abs(float(tail4_dec) - float(tail4_frac)) < 1e-12,
          "Decimal tail agrees with the exact Fraction to 1e-12")
    errs113 = verify_113(pubtext, lambda q: qtile_exact(tots_xs113, Fraction(int(round(q * 1000)), 1000)),
                         lambda q: qtile_exact(tots5, Fraction(int(round(q * 1000)), 1000)),
                         shift, shift_t, tail4_frac)
    check(errs113 == [], "113th published output reverified by the eighth variant (%s)" % errs113)
    print("[4] 113th kit-3 published output regex-parsed: sixth-variant [2] line,")
    print("    xorshift64 band, MT 5000-trial line, exact-Fraction tail all match the")
    print("    eighth-variant recomputation (Decimal cross-check to 1e-12)")

    # ---------- [5] new robustness layers ----------
    # (a) FIFTH RNG xoshiro256** retro band
    gq = Xoshiro256pp(110, 28)
    tots_q = retro_band(gq, histA)
    q5, q95 = pct_of(tots_q, 0.05), pct_of(tots_q, 0.95)
    q05, q995 = pct_of(tots_q, 0.005), pct_of(tots_q, 0.995)
    inside_q = q5 <= actual_total <= q95 and q05 <= actual_total <= q995
    check(inside_q, "xoshiro256** retro band also contains the actual")
    print("[5] new layers: (a) fifth RNG xoshiro256**: P5 %.1fM P95 %.1fM P0.5 %.1fM"
          " P99.5 %.1fM -> actual %.2fM %s" % (q5 / 1e6, q95 / 1e6, q05 / 1e6,
          q995 / 1e6, actual_total / 1e6, "INSIDE" if inside_q else "OUTSIDE"))
    # (b) history leave-one-out retro sensitivity (28 refits)
    fails = 0
    lo5s, hi5s = [], []
    for drop in range(28):
        pool = [histA[i] for i in range(28) if i != drop]
        gl = MTRand(110, len(pool))
        tots_l = retro_band(gl, pool)
        l5, h5 = pct_of(tots_l, 0.05), pct_of(tots_l, 0.95)
        lo5s.append(l5 / 1e6)
        hi5s.append(h5 / 1e6)
        if not (l5 <= actual_total <= h5):
            fails += 1
    check(fails == 0, "history-LOO retro sensitivity: the actual stays inside every"
          " refit's P5-P95 (fails %d/28)" % fails)
    print("    (b) history-LOO retro sensitivity: 28 refits, P5 range [%.1fM, %.1fM],"
          " P95 range [%.1fM, %.1fM], actual %.2fM inside all 28 core bands"
          % (min(lo5s), max(lo5s), min(hi5s), max(hi5s), actual_total / 1e6))
    # (c) percentile-rank stability across trial counts
    ranks = []
    for trials in (1000, 2000, 5000, 10000):
        gt = MTRand(110, 28)
        tots_t = retro_band(gt, histA, trials=trials)
        ranks.append(100 * sum(1 for v in tots_t if v < actual_total) / trials)
    check(all(15 <= r <= 30 for r in ranks) and max(ranks) - min(ranks) < 3.0,
          "percentile stability across 1000/2000/5000/10000 trials"
          " (ranks %s, spread %.1f)" % (["%.1f" % r for r in ranks], max(ranks) - min(ranks)))
    print("    (c) percentile-rank stability: actual at percentiles %s of the MT"
          " retro-prediction for trial counts 1000/2000/5000/10000 (spread %.1f)"
          % (["%.1f" % r for r in ranks], max(ranks) - min(ranks)))
    # (d) high-precision Decimal tail
    print("    (d) Decimal tail: P(X>=4) = %s (60-digit context) ~= %.9f,"
          " published float 0.0600, exact Fraction %s" % (tail4_dec, float(tail4_dec), tail4_frac))
    check(abs(float(tail4_dec) - 0.0600) < 5e-5, "Decimal tail reproduces the published 0.0600")

    # ---------- [6] negative controls ----------
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10
    tam_total = sum(fit(t) for t in fresh_t)
    hi = pct_of(tots_mt, 0.995)
    check(tam_total > hi, "control A re-fires (x10 tampered fresh third beyond P99.5)")
    histB = sorted(histA)[:-1]
    gb = MTRand(110, 27)
    tots_b = retro_band(gb, histB)
    check(abs(pct_of(tots_mt, 0.05) - pct_of(tots_b, 0.05)) > 1e5,
          "control B re-fires (dropped history max moves the P5 endpoint)")
    tam_c = pubtext112.replace("actual 9-row model-expected total 47.00M",
                               "actual 9-row model-expected total 48.00M")
    check(tam_c != pubtext112, "control C: 112th actual-total tamper applied (no-op replace guard)")
    mm = re.search(r"actual 9-row model-expected total ([\d.]+)M", tam_c)
    check(mm and abs(float(mm.group(1)) * 1e6 - actual_total) > 5e3,
          "control C fires (112th published 47.00M tampered to 48.00M detected)")
    tam_d = pubtext.replace("fourth RNG xorshift64: P5 36.8M", "fourth RNG xorshift64: P5 46.8M")
    check(tam_d != pubtext, "control D: 113th xorshift P5 tamper applied (no-op replace guard)")
    check(len(verify_113(tam_d, lambda q: qtile_exact(tots_xs113, Fraction(int(round(q * 1000)), 1000)),
                         lambda q: qtile_exact(tots5, Fraction(int(round(q * 1000)), 1000)),
                         shift, shift_t, tail4_frac)) > 0,
          "control D fires (113th published xorshift64 P5 tamper detected)")
    print("[6] negative controls A/B re-fired under the eighth variant; new published-text")
    print("    controls C (112th actual 47.00M->48.00M) and D (113th xorshift P5 36.8M->46.8M)")
    print("    both detected")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 113th kit 3 stands: unchanged re-execution")
    print("byte-identical, every number in both published layers reproduced by an eighth")
    print("structural variant (regex parsing, Kahan covariance OLS, exact-Fraction")
    print("quantile, Decimal tail), and four new robustness layers (xoshiro256** fifth")
    print("RNG, history-LOO retro sensitivity 28/28, percentile-rank stability, Decimal")
    print("cross-check) leave the retro verdicts (actual INSIDE under every generator,")
    print("trial count and history refit) intact.")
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
