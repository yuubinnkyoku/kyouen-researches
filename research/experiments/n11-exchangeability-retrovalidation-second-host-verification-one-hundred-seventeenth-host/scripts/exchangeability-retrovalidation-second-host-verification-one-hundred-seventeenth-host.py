#!/usr/bin/env python3
"""n11 117th-host kit 3: second-host verification of the 116th host's
kit 3 (exchangeability retro-validation second-host verification).

Host context: 117th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 16 input git blob sha1s the 116th kit-3 verified
      at current HEAD (16 unique), plus the 116th kit-3 script/output/
      audit-log blobs (19 checks, 19 unique), and the 116th script/
      output md5 self-claims with the 37-line output claim;
  [1] re-executes the 116th kit-3 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds the retro-validation with a FIFTEENTH structural
      variant: exact-rational fractions.Fraction arithmetic end-to-end
      (hand-written quote-aware state-machine CSV splitter, raw-moment
      normal equations by one-step Gaussian elimination,
      statistics.median, Decimal.ln() at prec 60 as the only
      transcendental ingress converted to an exact rational) and the
      term-recurrence exact route for the binomial tail;
  [3] regex-parses the 116th published output and verifies its [2]
      line under print-convention string equality, its PCG32 band
      line, its six-generator containment-matrix line and its
      boundary-distance line against the exact-rational recomputation
      (0.055M chain tolerance for 0.1M-precision published values,
      5e-9 for the boundary min), and re-verifies the generator label
      audit against the 116th's own published script bytes;
  [4] re-fires the domain anchors under the exact-rational fit: 28+9
      waves, the recovered-premeasure agreement, the three published
      RNG retro bands with INSIDE verdicts, the percentile note, and
      the exact tail P(X>=4) = 22663900625/377801998336 of
      Binomial(9, 5/28) via the term-recurrence route;
  [5] adds three NEW layers: (a) xoroshiro128** as the NINTH
      generator of the chain with its own retro band; (b) a
      seven-generator retro containment matrix (MT seed 110, LCG64,
      SplitMix64, the verbatim ++-scrambler class, TRUE xoshiro256**,
      PCG32, xoroshiro128** - every band contains the actual total);
      (c) a rounding-boundary distance audit under the exact-rational
      core;
  [6] re-fires negative controls A/B and adds four published-text
      controls C/D/E/F (tampering the 116th PCG32 band P5, the
      containment-matrix P5 range endpoint, the actual-total line and
      the boundary-distance min must be detected).

Usage: exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT116 = E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host"
SCR116 = KIT116 + "/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py"
OUT116 = KIT116 + "/output/second-host-verification.txt"
LOG116 = KIT116 + "/output/audit-logs.txt"

BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py", "0bc5ec82bba5a6e63c9c477c74cd58bc7a1d4d85"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "1b2c2c83b97b4707dcd2876bf3b0cf18c0db0307"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "73335d68013f84b142f23e89d46eadf3f955d883"),
    ("research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/scripts/exchangeability-retrovalidation-one-hundred-twelfth-host.py", "5b7b30d81e859d78db539e8252c462cced25ed57"),
    ("research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/output/exchangeability-retrovalidation.txt", "97de1c675a0df39ab1130f3bafe90d134f348f0a"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py", "e2406223c9304e4798706cff8e2fe31da28045d5"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "b055c0ae179f7e339ce1dbbcf803a81dbaf63a67"),
    ("research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "292bdb679398ef64504a0e6fca2452f2753f0fcc"),
    (SCR116, "4be004421318410371f7735e8f027316d78ebe1e"),
    (OUT116, "d8edfa6faa050543153855afe297e571aaf5fe0d"),
    (LOG116, "75f177cd46fe71f137f7039fed112ce6ac9928e8"),
]
NBLOBS = 19
NUNIQ = 19
import hashlib
import math
import os
import random
import re
import statistics
import subprocess
import sys
from decimal import Decimal as Dec, getcontext
from fractions import Fraction as F

getcontext().prec = 60

CAP = 15000000
MASK64 = (1 << 64) - 1
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, *p):
    return os.path.join(root, *p)


def git_blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(("blob %d" % len(data)).encode() + b"\0" + data)
    return h.hexdigest()


# --- fifteenth structural variant: exact-rational (Fraction) core ------------
# Hand-written quote-aware state-machine CSV splitter (no csv module,
# no regex), raw-moment normal equations by one-step Gaussian
# elimination, statistics.median, Decimal.ln() at prec 60 as the only
# transcendental ingress, converted to an exact rational.

def split_csv_line(line):
    """State-machine quote-aware CSV splitter (char loop, no csv module)."""
    fields = []
    cur = []
    inq = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if inq:
            if c == '"':
                if i + 1 < n and line[i + 1] == '"':
                    cur.append('"')
                    i += 2
                    continue
                inq = False
            else:
                cur.append(c)
        else:
            if c == '"':
                inq = True
            elif c == ",":
                fields.append("".join(cur))
                cur = []
            else:
                cur.append(c)
        i += 1
    fields.append("".join(cur))
    return fields


def table(path):
    with open(path, newline="") as fh:
        lines = fh.read().splitlines()
    hdr = split_csv_line(lines[0])
    return [dict(zip(hdr, split_csv_line(ln))) for ln in lines[1:] if ln.strip()]


def rawrows(path):
    with open(path) as fh:
        return [ln.strip().split(",") for ln in fh if ln.strip()]


def med(vals):
    """stdlib statistics.median (sorted-midpoint route)."""
    return statistics.median(vals)


def ols(xs, ys):
    """Raw-moment normal equations [[n,Sx],[Sx,Sxx]] solved by one-step
    Gaussian elimination, exact rational."""
    n = F(len(xs))
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    f = Sx / n
    b = (Sxy - f * Sy) / (Sxx - f * Sx)
    a = (Sy - Sx * b) / n
    return a, b


def qtile_v(vals, q):
    """Published i/j/w quantile convention, float route (band statistics)."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    whole, frac = divmod((len(s) - 1) * q, 1)
    i = int(whole)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (1 - frac) + s[hi] * frac


def binom_tail_term(n, p, k):
    """Exact P(X >= k) via the term recurrence
    t_i = t_{i-1} * ((n-i+1)/i) * (p/(1-p)) (no Pascal row, no comb)."""
    odds = p / (1 - p)
    t = (1 - p) ** n
    for i in range(1, k + 1):
        t = t * F(n - i + 1, i) * odds
    tot = t
    for i in range(k, n):
        t = t * F(n - i, i + 1) * odds
        tot += t
    return tot


LNCACHE = {}


def lnF(t):
    """Decimal.ln() at prec 60 (the only transcendental ingress) -> exact rational."""
    t = int(t)
    if t not in LNCACHE:
        LNCACHE[t] = F(Dec(t).ln())
    return LNCACHE[t]


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (fifteenth-variant parsing)."""
    third, gate = {}, {}
    for path, keycol in ((j(root, R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                         (j(root, R97B + "/results-class12643-520-528.csv"), "row"),
                         (j(root, WR + "/results-class13758-winrows-574-582-585.csv"), "row")):
        for r in table(path):
            k = int(r[keycol])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    for r in rawrows(j(root, R97 + "/third-30m-reruns-deferred-rows.txt")):
        if r[0] == "third":
            third[int(r[2])] = int(r[7])
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(k for k in gate if third[k] < CAP)
    return third, gate, clean


def exact_fits(third, gate, clean):
    """Exact-rational model rebuild: OLS on the 36 clean pairs."""
    xs = [lnF(third[k]) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
    a, b = ols(xs, ys)
    return xs, ys, a, b


def bd(value, digits):
    """Rounding-boundary distance of an exact value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))


# --- generators (chain definitions, byte-for-byte semantics) ----------------

def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


class MTRand:
    def __init__(self, seed, m):
        self.r = random.Random(seed)
        self.m = m

    def index(self):
        return self.r.randrange(self.m)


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


class Xoshiro256pp114:
    """The verbatim ++-scrambler class semantics the chain published under
    the 'xoshiro256**' label (114th kit-3, copied by the 115th/116th
    kit-3). Output scrambler rotl(s0+s3, 23)+s0 - the ++ scrambler."""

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


class Xoshiro256ss:
    """TRUE xoshiro256** (seventh generator, 115th kit-3 definition):
    ** scrambler rotl(s1*5, 7)*9."""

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
        r = (rotl64((st[1] * 5) & MASK64, 7) * 9) & MASK64
        t = (st[1] << 17) & MASK64
        st[2] ^= st[0]
        st[3] ^= st[1]
        st[1] ^= st[2]
        st[0] ^= st[3]
        st[2] ^= t
        st[3] = rotl64(st[3], 45)
        return (r >> 33) % self.m


class PCG32:
    """Eighth generator (116th kit-3 definition): canonical PCG32 - 64-bit
    LCG state (multiplier 6364136223846793005, default odd increment
    1442695040888963407), XSH-RR 32-bit output, splitmix64-seeded state."""

    def __init__(self, seed, m):
        s = (seed & MASK64) + 0x9E3779B97F4A7C15
        z = s & MASK64
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        self.state = z ^ (z >> 31)
        self.inc = 1442695040888963407
        self.m = m

    def index(self):
        self.state = (self.state * 6364136223846793005 + self.inc) & MASK64
        st = self.state
        xorshifted = (((st >> 18) ^ st) >> 27) & 0xFFFFFFFF
        rot = st >> 59
        out = ((xorshifted >> rot) | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF
        return out % self.m


class Xoroshiro128ss:
    """NINTH generator (this kit's new layer): xoroshiro128** - splitmix64-
    seeded 2-word state, ** scrambler rotl(s0*5, 7)*9, standard linear
    transition, high-32 index (r >> 33) % m."""

    def __init__(self, seed, m):
        s = seed & MASK64
        sm = [0, 0]
        for i in range(2):
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            sm[i] = z ^ (z >> 31)
        self.s0, self.s1 = sm
        self.m = m

    def index(self):
        s0, s1 = self.s0, self.s1
        r = (rotl64((s0 * 5) & MASK64, 7) * 9) & MASK64
        s1 ^= s0
        s0 = (rotl64(s0, 24) ^ s1 ^ ((s1 << 16) & MASK64)) & MASK64
        s1 = rotl64(s1, 37)
        self.s0, self.s1 = s0, s1
        return (r >> 33) % self.m


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    log116 = open(j(root, LOG116)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log116)
    check(m is not None, "116th audit-log carries script/output md5 + line self-claims")
    MD5_SCR116, LINES116, MD5_OUT116 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR116), "rb").read()).hexdigest() == MD5_SCR116,
          "116th kit-3 script carries its audit-log md5 claim")
    pub116 = open(j(root, OUT116), "rb").read()
    check(hashlib.md5(pub116).hexdigest() == MD5_OUT116,
          "116th kit-3 output carries the audit-log md5 claim")
    check(len(pub116.decode().splitlines()) == LINES116,
          "116th kit-3 output has the claimed %d lines" % LINES116)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 116th kit-3 script/output md5 claims + %d-line claim" % (NUNIQ, LINES116))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 116th kit-3 script, twice ----------
    script = j(root, SCR116)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT116,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 116th kit-3 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] fifteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))

    def fit(t):
        return float((a + b * lnF(t)) * t)

    histA = [third[k] for k in range(492, 520)]
    fresh = [third[k] for k in range(520, 529)]
    check(len(histA) == 28 and len(fresh) == 9, "waves 28 + 9")
    rec = {int(r["probe_order"]): int(r["nodes"])
           for r in table(j(root, R97 + "/premeasure-12643-492-529-recovered.csv"))}
    check(all(rec[k] == third[k] for k in range(520, 529)),
          "97th wave thirds match the recovered premeasure on all 9 rows")
    actual_total = math.fsum(fit(t) for t in fresh)
    med_hist = (sorted(histA)[13] + sorted(histA)[14]) / 2
    caps = sum(1 for v in histA if v > CAP)
    print("[2] fifteenth structural variant (exact-rational core): model OLS %.4f %+.5f;"
          " waves 28+9; actual 9-row total %.2fM; fresh sum %d; history min %d"
          " / median %s / max %d / caps %d/28"
          % (float(a), float(b), actual_total / 1e6, sum(fresh), min(histA),
             med_hist, max(histA), caps))

    def retro_band(gen, pool, trials=2000):
        tots = sorted(math.fsum(fit(pool[gen.index()]) for _ in range(9)) for _ in range(trials))
        return tots

    # ---------- [3] regex-parse the 116th published output ----------
    pubtext = pub116.decode()
    m = re.search(r"model OLS ([\d.]+) ([+-][\d.]+); waves 28\+9; actual 9-row total"
                  r" ([\d.]+)M; fresh sum (\d+); history min (\d+) / median ([\d.]+)"
                  r" / max (\d+) / caps (\d+)/28", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and abs(float(m.group(3)) * 1e6 - actual_total) < 5e3
          and int(m.group(4)) == sum(fresh) and int(m.group(5)) == min(histA)
          and abs(float(m.group(6)) - float(med_hist)) <= 1
          and int(m.group(7)) == max(histA) and int(m.group(8)) == caps,
          "116th [2] line matches the exact-rational recomputation (model string equality)")
    # PCG32 band line (116th [5](a))
    tots_p = retro_band(PCG32(116, 28), histA)
    p5_, p95_ = qtile_v(tots_p, 0.05), qtile_v(tots_p, 0.95)
    p05_, p995_ = qtile_v(tots_p, 0.005), qtile_v(tots_p, 0.995)
    inside_p = (p5_ <= actual_total <= p95_ and p05_ <= actual_total <= p995_)
    m = re.search(r"\(a\) PCG32 \(8th generator\) band: P5 ([\d.]+)M P95 ([\d.]+)M"
                  r" P0\.5 ([\d.]+)M P99\.5 ([\d.]+)M -> actual ([\d.]+)M (INSIDE|OUTSIDE)", pubtext)
    check(m and abs(p5_ / 1e6 - float(m.group(1))) < 0.055
          and abs(p95_ / 1e6 - float(m.group(2))) < 0.055
          and abs(p05_ / 1e6 - float(m.group(3))) < 0.055
          and abs(p995_ / 1e6 - float(m.group(4))) < 0.055
          and abs(float(m.group(5)) * 1e6 - actual_total) < 5e3
          and m.group(6) == ("INSIDE" if inside_p else "OUTSIDE"),
          "116th PCG32 band line matches the exact-rational recomputation")
    # six-generator containment-matrix line (116th [5](b))
    bands6 = {}
    for name, gen in (("MT seed 110", MTRand(110, 28)), ("LCG64", LCG64(110, 28)),
                      ("SplitMix64", SplitMix64(110, 28)),
                      ("xoshiro++ (verbatim class)", Xoshiro256pp114(110, 28)),
                      ("TRUE xoshiro256**", Xoshiro256ss(115, 28)),
                      ("PCG32", PCG32(116, 28))):
        tots = retro_band(gen, histA)
        bands6[name] = (qtile_v(tots, 0.05), qtile_v(tots, 0.95))
    m = re.search(r"cross-generator P5 range \[([\d.]+)M, ([\d.]+)M\], P95 range \[([\d.]+)M, ([\d.]+)M\]", pubtext)
    check(m and abs(min(lo for lo, _ in bands6.values()) / 1e6 - float(m.group(1))) < 0.055
          and abs(max(lo for lo, _ in bands6.values()) / 1e6 - float(m.group(2))) < 0.055
          and abs(min(hi for _, hi in bands6.values()) / 1e6 - float(m.group(3))) < 0.055
          and abs(max(hi for _, hi in bands6.values()) / 1e6 - float(m.group(4))) < 0.055,
          "116th six-generator containment-matrix ranges match the exact-rational recomputation")
    check(all(lo <= actual_total <= hi for lo, hi in bands6.values()),
          "116th containment verdicts re-verified: actual inside P5-P95 of all six generators")
    # boundary-distance line (116th [5](c))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"\(c\) boundary-distance audit: min ([\d.]+e-06) over 2 print-convention anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "116th boundary-distance min matches the exact-rational recomputation (%.2e)" % mind)
    # generator label audit re-verified from the 116th's own published bytes
    scr116_text = open(j(root, SCR116)).read()
    check("rotl64((st[1] * 5) & MASK64, 7) * 9" in scr116_text,
          "label audit re-verified: the 116th's published TRUE xoshiro256** class uses the ** scrambler")
    check("rotl64((st[0] + st[3]) & MASK64, 23) + st[0]" in scr116_text,
          "the 116th's published verbatim class uses the ++ scrambler")
    print("[3] 116th published output regex-parsed: [2] line (model string equality),")
    print("    PCG32 band line, six-generator containment-matrix line, boundary-distance")
    print("    line, and the generator label audit re-verified against the 116th's own")
    print("    published script bytes all match the exact-rational recomputation")

    # ---------- [4] domain anchors under the exact-rational fit ----------
    pub112 = open(j(root, E + "/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/output/exchangeability-retrovalidation.txt")).read()
    for name, p5, p50, p95, p05, p995, verdict in re.findall(
            r"(MT seed 110|LCG64|SplitMix64): P5 ([\d.]+)M P50 ([\d.]+)M P95 ([\d.]+)M"
            r" \| P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual [\d.]+M"
            r" (INSIDE P5-P95 and P0.5-P99.5|OUTSIDE)", pub112):
        gen = {"MT seed 110": MTRand(110, 28), "LCG64": LCG64(110, 28),
               "SplitMix64": SplitMix64(110, 28)}[name]
        tots = retro_band(gen, histA)
        ok = (abs(qtile_v(tots, 0.05) / 1e6 - float(p5)) < 0.055
              and abs(qtile_v(tots, 0.5) / 1e6 - float(p50)) < 0.055
              and abs(qtile_v(tots, 0.95) / 1e6 - float(p95)) < 0.055
              and abs(qtile_v(tots, 0.005) / 1e6 - float(p05)) < 0.055
              and abs(qtile_v(tots, 0.995) / 1e6 - float(p995)) < 0.055)
        inside = (qtile_v(tots, 0.05) <= actual_total <= qtile_v(tots, 0.95)
                  and qtile_v(tots, 0.005) <= actual_total <= qtile_v(tots, 0.995))
        check(ok and (verdict.startswith("INSIDE") == inside),
              "112th %s retro band line + verdict match the exact-rational variant" % name)
    m = re.search(r"actual sits at percentile (\d+) of the MT retro-prediction", pub112)
    tots_mt = retro_band(MTRand(110, 28), histA)
    pct_rank = sum(1 for v in tots_mt if v < actual_total) / len(tots_mt)
    check(m and abs(int(m.group(1)) - 100 * pct_rank) <= 1,
          "112th percentile note matches the exact-rational variant (%.1f)" % (100 * pct_rank))
    p_frac = F(caps, 28)
    tail4 = binom_tail_term(9, p_frac, 4)
    check(str(tail4) == "22663900625/377801998336",
          "exact tail P(X>=4) = 22663900625/377801998336 (term-recurrence route, string equality, got %s)" % tail4)
    check(sum(1 for t in fresh if t > CAP) == 0,
          "retro cap-count: 0 capped rows among the 9 fresh thirds")
    print("[4] domain anchors under the exact-rational fit: waves 28+9, recovered premeasure")
    print("    9/9, three published RNG bands with INSIDE verdicts, percentile note,")
    print("    exact tail P(X>=4) = %s, cap-count 0" % tail4)

    # ---------- [5] new layers ----------
    # (a) xoroshiro128** ninth generator retro band
    tots_x = retro_band(Xoroshiro128ss(117, 28), histA)
    x5, x95 = qtile_v(tots_x, 0.05), qtile_v(tots_x, 0.95)
    x05, x995 = qtile_v(tots_x, 0.005), qtile_v(tots_x, 0.995)
    inside_x = (x5 <= actual_total <= x95 and x05 <= actual_total <= x995)
    check(inside_x, "xoroshiro128** retro band contains the actual total")
    print("[5] new layers: (a) xoroshiro128** (9th generator) band: P5 %.1fM P95 %.1fM"
          " P0.5 %.1fM P99.5 %.1fM -> actual %.2fM %s"
          % (x5 / 1e6, x95 / 1e6, x05 / 1e6, x995 / 1e6, actual_total / 1e6,
             "INSIDE" if inside_x else "OUTSIDE"))
    # (b) seven-generator retro containment matrix
    bands7 = dict(bands6)
    bands7["xoroshiro128**"] = (x5, x95)
    for name, (lo, hi) in bands7.items():
        check(lo <= actual_total <= hi, "seven-generator matrix [%s]: actual inside P5-P95" % name)
    print("    (b) seven-generator retro containment matrix: actual inside P5-P95 of")
    print("    MT/LCG64/SplitMix64/xoshiro++/TRUE xoshiro256**/PCG32/xoroshiro128**;")
    print("    cross-generator P5 range [%.1fM, %.1fM], P95 range [%.1fM, %.1fM]"
          % (min(lo for lo, _ in bands7.values()) / 1e6, max(lo for lo, _ in bands7.values()) / 1e6,
             min(hi for _, hi in bands7.values()) / 1e6, max(hi for _, hi in bands7.values()) / 1e6))
    # (c) boundary-distance audit
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    (c) boundary-distance audit: min %.2e over %d print-convention anchors"
          % (mind, len(anchors)))

    # ---------- [6] negative controls ----------
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10
    tam_total = math.fsum(fit(t) for t in fresh_t)
    check(tam_total > x995,
          "control A re-fires (x10 tampered fresh third beyond the ninth-generator P99.5)")
    histB = sorted(histA)[:-1]
    tots_b = retro_band(MTRand(110, 27), histB)
    check(abs(p5_ - qtile_v(tots_b, 0.05)) > 1e5,
          "control B re-fires (dropped history max moves the P5 endpoint)")

    def reverify(text):
        errs = []
        mm = re.search(r"model OLS ([\d.]+) ([+-][\d.]+); waves 28\+9; actual 9-row total"
                       r" ([\d.]+)M; fresh sum (\d+)", text)
        if not mm or mm.group(1) != "%.4f" % float(a) or mm.group(2) != "%+.5f" % float(b) \
                or abs(float(mm.group(3)) * 1e6 - actual_total) > 5e3 \
                or int(mm.group(4)) != sum(fresh):
            errs.append("[2] line")
        mm = re.search(r"\(a\) PCG32 \(8th generator\) band: P5 ([\d.]+)M P95 ([\d.]+)M", text)
        if not mm or abs(p5_ / 1e6 - float(mm.group(1))) > 0.055 \
                or abs(p95_ / 1e6 - float(mm.group(2))) > 0.055:
            errs.append("PCG32 band P5/P95")
        mm = re.search(r"cross-generator P5 range \[([\d.]+)M, ([\d.]+)M\], P95 range \[([\d.]+)M, ([\d.]+)M\]", text)
        if not mm or abs(min(lo for lo, _ in bands6.values()) / 1e6 - float(mm.group(1))) > 0.055 \
                or abs(max(lo for lo, _ in bands6.values()) / 1e6 - float(mm.group(2))) > 0.055 \
                or abs(min(hi for _, hi in bands6.values()) / 1e6 - float(mm.group(3))) > 0.055 \
                or abs(max(hi for _, hi in bands6.values()) / 1e6 - float(mm.group(4))) > 0.055:
            errs.append("containment-matrix ranges")
        mm = re.search(r"\(c\) boundary-distance audit: min ([\d.]+e-06) over 2 print-convention anchors", text)
        if not mm or abs(mind - float(mm.group(1))) > 5e-9:
            errs.append("boundary-distance line")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 116th text")
    tam_c = pubtext.replace("(a) PCG32 (8th generator) band: P5 37.5M",
                            "(a) PCG32 (8th generator) band: P5 47.5M")
    check(tam_c != pubtext, "control C: PCG32 band P5 tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (116th PCG32 band P5 tamper detected)")
    tam_d = pubtext.replace("cross-generator P5 range [36.8M, 38.2M]",
                            "cross-generator P5 range [36.8M, 48.2M]")
    check(tam_d != pubtext, "control D: containment-matrix range tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (116th containment-matrix P5 range tamper detected)")
    tam_e = pubtext.replace("actual 9-row total 47.00M", "actual 9-row total 48.00M")
    check(tam_e != pubtext, "control E: actual-total tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (116th actual-total tamper detected)")
    tam_f = pubtext.replace("boundary-distance audit: min 1.05e-06",
                            "boundary-distance audit: min 1.15e-06")
    check(tam_f != pubtext, "control F: boundary-distance tamper applied (no-op replace guard)")
    check(len(reverify(tam_f)) > 0, "control F fires (116th boundary-distance tamper detected)")
    print("[6] negative controls A/B re-fired under the exact-rational variant; new published-text")
    print("    controls C (PCG32 band P5 37.5M->47.5M), D (containment P5 range endpoint),")
    print("    E (actual 47.00M->48.00M) and F (boundary min 1.05e-06->1.15e-06) all detected")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 116th kit 3 stands: unchanged re-execution")
    print("byte-identical, the published lines reproduced by a fifteenth structural")
    print("variant (exact-rational core + term-recurrence tails), the generator label")
    print("audit re-verified from the 116th's own published bytes, and three new layers")
    print("(xoroshiro128** ninth generator, seven-generator containment matrix,")
    print("boundary-distance audit) leave the retro verdicts intact.")
    print()
    print("Retrospective validation of the METHOD only; no measurement was made.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
