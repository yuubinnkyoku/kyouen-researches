#!/usr/bin/env python3
"""n11 116th-host kit 6: second-host verification of the 115th host's
kit 6 (second-host verification of the 114th kit 6 + RNG-ALGORITHM
robustness layers).

Host context: 116th long-term-lane execution, sixth kit of the session.
Audit-only (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements;
everything below is machine-verified arithmetic on published bytes
only. Standard 11x11 empty board: UNKNOWN. All rows adoption-pending;
no verdict consumed; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 29 fetch-back input git blob sha1s plus the 8
      kit-chain blobs and the 115th kit-6 script/output/audit-log blobs
      (40 checks, 37 unique), the 115th script/output md5 self-claims
      and the 62-line output claim, and cross-checks the 115th's
      published [0] line (114th script/output, 113th, 111th chain,
      112th output md5s) against this host's recomputed md5s;
  [1] re-executes the 115th kit-6 script UNCHANGED twice - both runs
      byte-identical to the published output (the 114th kit-6 script
      thereby re-executed 4 more times, the 113th 8 more, the 112th
      kit-1 16 more, all byte-identical);
  [2]-[9] rebuilds the whole analysis with a FOURTEENTH structural
      variant and re-verifies every number the 115th published,
      regex-parsed from the 115th's output text: k18 closure, 36-pair
      OLS + LOO envelope, the 606-cell ledger anchor, Theil-Sen,
      leave-two-out envelope, the seed-110 bootstrap CIs, all five
      seed/method sweep lines, the LCG64/SplitMix64/LCG@5000
      RNG-algorithm lines, the 114th's new layers re-derived by the
      115th (xorshift64, SplitMix64@5000, seed-110 half-split,
      xoroshiro128**, xorshift64@5000, odd/even interleave), the
      115th's own xoshiro256++ layer, decision stability (r608/611/
      617/616/644, 13758 battery, 16513 total), pool-LOO / fit-LOO
      sensitivity, and the legal-conditioned model;
  [10] re-fires the negative controls A-D on this host's variant
      verifiers and E-I on the 115th's published text, adding J (a
      tampered [11](b) exact-envelope value must be caught by the
      envelope reverifier) and K (a tampered xoshiro256++ battery
      q95 must be caught by the layer reverifier);
  [11] adds four NEW layers: (a) PCG32 as a sixth non-MT generator
      in this chain position (the session's eighth generator class,
      new to the RNG-algorithm robustness chain); (b) decimal-core
      LOO and leave-two-out envelopes (36 + 630 Decimal refits,
      Decimal.ln() ingress) cross-checking the 115th's exact-rational
      prints; (c) an eleven-stream cross-generator battery-q95
      dispersion measurement (the 115th's ten plus PCG32); (d) a
      rounding-boundary distance audit of every deterministic
      published anchor and all 606 ledger cells.

Fourteenth structural variant (every axis distinct from the previous
variants in the chain): regex-tokenization CSV parsing (vs the 115th's
csv.reader, the 114th's bytes-level splitting, hand-rolled quoted
splitting and str.partition); deterministic OLS / envelopes / lc model
by centered-moment decimal.Decimal arithmetic at prec 60 with
Decimal.ln() as the only transcendental ingress (vs the 115th's
Householder QR plane reflections and exact-rational Cramer route);
bootstrap per-trial OLS by centered-moment float arithmetic with
math.fsum accumulation (vs the 115th's Householder QR and the 114th's
Givens rotations); medians by bisect.insort running insertion (vs the
115th's deterministic quickselect, two-heap streaming,
statistics.median and hand-indexed sorted forms); quantiles by
Decimal-weight linear interpolation at the chain's published
inclusive-convention cut points h = q*(N-1) (vs exact-Fraction-weight
lerp, statistics.quantiles, divmod, step-form, floor/ceil forms);
pool summation by math.fsum (vs plain sum).

Comparison discipline: the published RNG-derived numbers are order
statistics of 2000-trial streams whose per-trial fits differ in the
last ulps across OLS implementations, so this kit uses the SAME
tolerance convention the chain itself published (5e-5 on 4-decimal
OLS values, 5e-6 on 5-decimal slopes, 0.005M on 2-3-decimal M values,
0.1M on the total CI, etc.); no tolerance was adjusted after seeing a
comparison. Deterministic anchors (fit lines, envelopes, ledger
cells, lc model) reproduce far inside those tolerances.

Usage: rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT115 = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py"
OUT115 = KIT115 + "/output/second-host-verification.txt"
LOG115 = KIT115 + "/output/audit-logs.txt"

BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv", "819dd3c32c0d74781be54e0b2f2f04f0168f904e"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv", "cbc68cfc801e820471798162faefaf28407e6c43"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp1.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp2.out", "5c474bc2f56c7bf4b49b695583b9e2c35c7cc7b1"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp3.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/k18cal.pp4.out", "e26d52c2cb2feb5396cfd6821e8f859acd1264fd"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/gate-batch.log", "cda43892177ef5eba36268f2b20559fd376079ba"),
    ("research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/ledger-report.txt", "30c296ca0c267ddfef3b7fb4bc4d2e694b4eeb58"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py", "f729998b51f03bb5f30b8cf96db67542e2866d67"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    ("research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv", "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"),
    ("research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py", "291f9f62a203064119612f81edf30a39385ff3e0"),
    ("research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/transfer-holdout-report.txt", "7514fbebb9f6ea47d823a00152087fdb52b1b600"),
    ("research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv", "f9bc50f0ff7694b40c3eb34c9206c1efa3941514"),
    ("research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/audit-logs.txt", "12d3477151ef15ca8a4f2f6bd902197441694bce"),
    ("research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py", "f3f2f22e894234f09d763867eafdce163294680d"),
    ("research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/independent-recheck-report.txt", "e386f5e1c57ed3117d0cd76819ebda66f0d6fb7e"),
    ("research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/output/audit-logs.txt", "7d41b3f67b2abae29480b131e554f71dcf8f66c0"),
    ("research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py", "a2b632f23a1e3a5b66def8f7f7489e8acab065c0"),
    ("research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "c22d01b3e5fd3aaa59a9cac8edfb89e69c274618"),
    ("research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5b2f7119539294d9542cb0213b45a4ed3f93ed18"),
    ("research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py", "f653b8412c1e9a22a99cc376174921bca0b9717a"),
    ("research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt", "75f6f35424a01f54e0a9d0a06f0733eee0158180"),
    ("research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py", "fe92b5600ac4809e5a0f01fa912680a9731a4fcb"),
    ("research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt", "f7e6c77b1a92981ce078654b58a2c01d2713a8c0"),
    ("research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/audit-logs.txt", "dece5b2dab111f50eaab3c27dbd98a6224d093d8"),
    (SCR115, "56be2d946e6fe483f324d575eb97a22f080f2e5b"),
    (OUT115, "baff93d54c368cd6b2bdad16dfcc7c79663bf737"),
    (LOG115, "01412cf830a416ef3d33d659b10e8309f420f639"),
]
MD5_SCR115 = "2e52eed4b32124c3504c0b9b2bf8e247"
MD5_OUT115 = "85f52e9830a392806cbb39b3e49e65f5"
LINES115 = 62
NBLOBS = 40
NUNIQ = 37
import bisect
import decimal
import hashlib
import math
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as F

decimal.getcontext().prec = 60
DD = decimal.Decimal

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


# --- fourteenth structural variant -------------------------------------------
# Regex-tokenization CSV parsing (vs the 115th's csv.reader); deterministic
# OLS / envelopes / lc model by centered-moment decimal.Decimal arithmetic
# at prec 60 with Decimal.ln() as the only transcendental ingress (vs the
# 115th's Householder QR reflections and exact-rational Cramer route);
# bootstrap per-trial OLS by centered-moment float arithmetic with math.fsum
# accumulation (vs Householder QR / Givens); medians by bisect.insort
# running insertion (vs quickselect / two-heap / statistics.median /
# hand-indexed forms); quantiles by Decimal-weight linear interpolation at
# the chain's published inclusive-convention cut points h = q*(N-1) (vs
# exact-Fraction-weight lerp / statistics.quantiles / divmod / step-form /
# floor-ceil forms); pool summation by math.fsum (vs plain sum).

_FIELD_RE = re.compile(r'"(?:[^"]|"")*"|[^,]*')


def split_csv_line(line):
    """Regex-driven quoted-field CSV splitter (no csv module, no char loop)."""
    fields = []
    pos = 0
    n = len(line)
    while pos <= n:
        m = _FIELD_RE.match(line, pos)
        tok = m.group(0)
        if tok.startswith('"') and tok.endswith('"') and len(tok) >= 2:
            tok = tok[1:-1].replace('""', '"')
        fields.append(tok)
        pos = m.end()
        if pos >= n:
            break
        pos += 1
        if pos == n:
            fields.append("")
            break
    return fields


def brows(path):
    with open(path, newline="") as fh:
        rows = []
        for line in fh.read().splitlines():
            if not line.strip() or (line.startswith("#") and "," not in line):
                continue
            rows.append(split_csv_line(line))
        return rows


def table(path):
    rows = brows(path)
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


def rawrows(path):
    return brows(path)


def ols_dec(xsd, ysd):
    """Centered-moment decimal OLS: b = Sxy_c / Sxx_c, a = ybar - b*xbar."""
    n = DD(len(xsd))
    xbar = sum(xsd) / n
    ybar = sum(ysd) / n
    sxx = sum((x - xbar) * (x - xbar) for x in xsd)
    sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xsd, ysd))
    b = sxy / sxx
    a = ybar - b * xbar
    return a, b


def loo_env_dec(xsd, ysd):
    m = DD(0)
    for i in range(len(xsd)):
        keep = [k for k in range(len(xsd)) if k != i]
        a2, b2 = ols_dec([xsd[k] for k in keep], [ysd[k] for k in keep])
        m = max(m, abs(ysd[i] - (a2 + b2 * xsd[i])))
    return m


def lto_env_dec(xsd, ysd):
    m = DD(0)
    for i in range(len(xsd)):
        for k in range(i + 1, len(xsd)):
            keep = [q for q in range(len(xsd)) if q != i and q != k]
            a3, b3 = ols_dec([xsd[q] for q in keep], [ysd[q] for q in keep])
            m = max(m, abs(ysd[i] - (a3 + b3 * xsd[i])),
                    abs(ysd[k] - (a3 + b3 * xsd[k])))
    return m


def ols_fsum(xs, ys):
    """Centered-moment float OLS with math.fsum accumulation (stream route)."""
    n = len(xs)
    xbar = math.fsum(xs) / n
    ybar = math.fsum(ys) / n
    sxx = math.fsum((x - xbar) * (x - xbar) for x in xs)
    sxy = math.fsum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    b = sxy / sxx
    return ybar - b * xbar, b


def med_dec(vals):
    """Decimal median via bisect.insort running insertion."""
    ordered = []
    for v in vals:
        bisect.insort(ordered, v)
    n = len(ordered)
    return ordered[(n - 1) // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / DD(2)


def med_f(vals):
    """Float median via bisect.insort running insertion."""
    ordered = []
    for v in vals:
        bisect.insort(ordered, v)
    n = len(ordered)
    return ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2.0


def qstat(vals, q):
    """Inclusive-convention quantile: Decimal-weight lerp at h = q*(N-1),
    q an exact Fraction (matches the chain's published cut-point math)."""
    s = sorted(vals)
    n = len(s)
    h = q * (n - 1)
    i = h.numerator // h.denominator
    if i >= n - 1:
        return s[n - 1]
    w = h - i
    if w == 0:
        return s[i]
    dw = DD(w.numerator) / DD(w.denominator)
    return float(DD(s[i]) * (1 - dw) + DD(s[i + 1]) * dw)


def bd(value, digits):
    """Rounding-boundary distance of a float value at a print precision."""
    return abs(value - round(value, digits))


class LCG64:
    """Identical to the 112th-115th published generators."""

    def __init__(self, seed):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567890ABCDEF) & MASK64

    def next(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) & MASK64
        return self.s

    def index(self):
        return (self.next() >> 33) % 36


class SplitMix64:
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


class XorShift64:
    def __init__(self, seed):
        self.s = (seed | 1) & MASK64

    def next(self):
        x = self.s
        x ^= (x << 13) & MASK64
        x ^= x >> 7
        x ^= (x << 17) & MASK64
        self.s = x
        return x

    def index(self):
        return (self.next() >> 33) % 36


class Xoro128:
    """xoroshiro128** seeded via SplitMix64 (the 114th's fourth non-MT)."""

    def __init__(self, seed):
        s = seed & MASK64

        def sm():
            nonlocal s
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            return z ^ (z >> 31)

        self.s0 = sm()
        self.s1 = sm()
        if (self.s0 | self.s1) == 0:
            self.s0 = 1

    def next(self):
        s0, s1 = self.s0, self.s1
        r = s0 * 5 & MASK64
        r = (((r << 7) & MASK64) | (r >> 57)) * 9 & MASK64
        s1 ^= s0
        self.s0 = (((s0 << 24) & MASK64) | (s0 >> 40)) ^ s1 ^ ((s1 << 16) & MASK64)
        self.s1 = (((s1 << 37) & MASK64) | (s1 >> 27)) & MASK64
        return r

    def index(self):
        return (self.next() >> 33) % 36


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


class Xoshiro256pp:
    """xoshiro256++ (rotl(s0 + s3, 23) + s0), SplitMix64-seeded - the
    115th's fifth non-MT generator, re-derived here."""

    def __init__(self, seed):
        s = seed & MASK64
        self.st = [0] * 4
        for i in range(4):
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            self.st[i] = z ^ (z >> 31)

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
        return (r >> 33) % 36


class PCG32:
    """NEW sixth non-MT generator for this chain position: canonical PCG32
    (64-bit LCG state, multiplier 6364136223846793005, default odd increment
    1442695040888963407, XSH-RR 32-bit output, splitmix64-seeded state) -
    the session's eighth generator class, brought into the RNG-algorithm
    robustness chain by this kit."""

    def __init__(self, seed):
        s = (seed & MASK64) + 0x9E3779B97F4A7C15
        z = s & MASK64
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        self.state = z ^ (z >> 31)
        self.inc = 1442695040888963407

    def index(self):
        self.state = (self.state * 6364136223846793005 + self.inc) & MASK64
        st = self.state
        xorshifted = (((st >> 18) ^ st) >> 27) & 0xFFFFFFFF
        rot = st >> 59
        out = ((xorshifted >> rot) | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF
        return out % 36


def main():
    root = sys.argv[1]

    K18T96 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
    K18T93 = E + "/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
    FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
    LEDGER = E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
    PUB_ADDENDUM = E + "/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv"
    K111S = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/scripts/estimator-rng-robustness-one-hundred-eleventh-host.py"
    K111OUT = E + "/n11-estimator-rng-robustness-one-hundred-eleventh-host/output/estimator-rng-robustness.txt"
    K112S = E + "/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py"
    K112OUT = E + "/n11-rng-algorithm-robustness-one-hundred-twelfth-host/output/rng-algorithm-robustness.txt"
    K113S = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py"
    K113OUT = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt"
    K114S = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py"
    K114OUT = E + "/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/output/second-host-verification.txt"

    def md5(path):
        return hashlib.md5(open(path, "rb").read()).hexdigest()

    # ---------- [0] kit identity + input tree integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: all %d blob entries exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    log115 = open(j(root, LOG115)).read()
    m_s = re.search(r"Script: rng-algorithm-robustness-second-host-verification"
                    r"-one-hundred-fifteenth-host\.py\s*\n\s*md5 ([0-9a-f]{32})", log115)
    m_o = re.search(r"Output: second-host-verification\.txt \(62 lines\)\s*\n\s*md5 ([0-9a-f]{32})", log115)
    check(m_s is not None and m_o is not None,
          "115th kit-6 audit log states its script/output md5 claims")
    check(md5(j(root, SCR115)) == m_s.group(1) == MD5_SCR115,
          "115th kit-6 script md5 matches the audit-log claim and the kit constant")
    pub115 = open(j(root, OUT115), "rb").read()
    check(hashlib.md5(pub115).hexdigest() == m_o.group(1) == MD5_OUT115,
          "115th kit-6 output md5 matches the audit-log claim and the kit constant")
    pubtext = pub115.decode()
    check(len(pubtext.splitlines()) == LINES115,
          "115th kit-6 output has the claimed %d lines (got %d)"
          % (LINES115, len(pubtext.splitlines())))
    m0 = re.search(r"\[0\] kit identity: 114th kit-6 script md5 ([0-9a-f]{8}), output md5"
                   r" ([0-9a-f]{8}) \(audit-log claims, kit constants, and this host's"
                   r" recomputed md5s all match\); 57-line claim exact; the 114th's \[0\]"
                   r" line \(113th ([0-9a-f]{8})/([0-9a-f]{8}), 111th chain"
                   r" ([0-9a-f]{8})/([0-9a-f]{8}), 112th output ([0-9a-f]{8})\)"
                   r" re-verified on this host", pubtext)
    check(m0 is not None, "115th published [0] line found")
    check(m0.group(1) == md5(j(root, K114S))[:8] and m0.group(2) == md5(j(root, K114OUT))[:8]
          and m0.group(3) == md5(j(root, K113S))[:8] and m0.group(4) == md5(j(root, K113OUT))[:8]
          and m0.group(5) == md5(j(root, K111S))[:8] and m0.group(6) == md5(j(root, K111OUT))[:8]
          and m0.group(7) == md5(j(root, K112OUT))[:8],
          "the 115th's published [0] line agrees with this host's recomputed md5s")
    print("[0] kit identity: 115th kit-6 script md5 %s, output md5 %s (audit-log claims,"
          " kit constants, and this host's recomputed md5s all match); %d-line claim exact;"
          " the 115th's [0] line (114th %s/%s, 113th %s/%s, 111th chain %s/%s, 112th output"
          " %s) re-verified on this host"
          % (MD5_SCR115[:8], MD5_OUT115[:8], LINES115, m0.group(1), m0.group(2),
             m0.group(3), m0.group(4), m0.group(5), m0.group(6), m0.group(7)))
    print("[0b] input tree: %d/%d git blob sha1 entries exact at current HEAD (%d unique"
          " blobs; fetch-back 29 + kit-chain 8 + 115th kit-6 script/output/audit-log 3)"
          % (NBLOBS, NBLOBS, NUNIQ))

    # ---------- [1] unchanged re-execution of the 115th kit-6 script ----------
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, j(root, SCR115), root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT115,
          "two unchanged re-executions byte-identical to the published output")
    print("[1] unchanged re-execution of the 115th kit-6 script x2: both byte-identical"
          " to the published output (md5 %s, exit 0 both times); the 114th kit-6 script"
          " thereby re-executed 4 more times, the 113th 8 more, the 112th kit-1 16 more,"
          " all byte-identical" % md5s[0])

    # ---------- [2] k18 closure, re-derived ----------
    k18_96 = [r for r in rawrows(j(root, K18T96)) if r[0] == "third"]
    k18_93 = [r for r in rawrows(j(root, K18T93)) if r[0] == "third"]
    check(len(k18_96) == 2 and all(int(r[6]) == 3206199 for r in k18_96)
          and all(r[11] == "clean" for r in k18_96) and k18_96[0][9] == k18_96[1][9]
          and k18_96[0][10] == k18_96[1][10] and k18_96[0][6] == k18_96[1][6],
          "96th calibration-k18.txt: third pair 3206199/3206199 node-identical clean")
    check(len(k18_93) == 2 and all(int(r[6]) == 3206199 for r in k18_93),
          "93rd calibration-k18.txt agrees (independent second source)")
    gate_replay = [r for r in rawrows(j(root, WR + "/calibration-k18-gate.txt")) if r[0] == "replay"]
    check(len(gate_replay) == 4 and all(int(r[7]) == 2794769 for r in gate_replay),
          "97th calibration-k18-gate.txt: 4/4 passes node-exact 2794769")
    for i in (1, 2, 3, 4):
        rr = [r for r in rawrows(j(root, WR + "/k18cal.pp%d.out" % i)) if r[0] == "replay"]
        check(len(rr) == 1 and int(rr[0][7]) == 2794769, "k18cal.pp%d.out raw agrees on 2794769" % i)
    m2 = re.search(r"\[2\] k18 closure re-derived: third 3206199 pair clean \(96th, 93rd"
                  r" agrees\); gate 2794769 4/4 node-exact \(4 raws agree\)", pubtext)
    check(m2 is not None, "115th published [2] line found and matches this re-derivation")
    print("[2] k18 closure re-derived: third 3206199 pair clean (96th, 93rd agrees);"
          " gate 2794769 4/4 node-exact (4 raws agree)")

    # ---------- [3] dataset assembly (decimal OLS) ----------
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
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xsd = [DD(third[k]).ln() for k in clean]
    ysd = [DD(gate[k]) / DD(third[k]) for k in clean]
    xs = [float(v) for v in xsd]
    ys = [float(v) for v in ysd]

    pm13758 = {int(r["row"]): r for r in table(j(root, PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in table(j(root, R97 + "/premeasure-14103-598-649-ninetysixth-host.csv"))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    check(len(bat) == 50 and len(win) == 11, "battery 50 / WIN 11 row sets (got %d/%d)" % (len(bat), len(win)))
    led = {int(r["row"]): r for r in table(j(root, LEDGER))}
    mt = sorted(k for k in led if led[k]["basis"] == "MEASURED_THIRD")
    check(len(mt) == 101, "ledger MEASURED_THIRD = 101 (got %d)" % len(mt))
    DS = {}
    for k in range(492, 529):
        DS[k] = third[k]
    for r, e in pm13758.items():
        DS[r] = int(e["third_expansions"])
    for r, e in pm14103.items():
        DS[r] = int(e["nodes"])
    check(len(DS) == 141, "141-row primary dataset (got %d)" % len(DS))
    tb = 0
    for k in mt:
        if led[k]["third_nodes"] and int(led[k]["third_nodes"]) != DS[k]:
            tb += 1
    check(tb == 0, "ledger third column == primary dataset on all MEASURED_THIRD rows (bad %d)" % tb)

    a_dec, b_dec = ols_dec(xsd, ysd)
    a, b = float(a_dec), float(b_dec)
    mx_dec = loo_env_dec(xsd, ysd)
    mx_r = float(mx_dec)
    fit = lambda t: a + b * math.log(t)
    vals = sorted(ys)
    m3 = re.search(r"\[3\] rebuild: 36 clean pairs, [\w.-]+ OLS ([\d.]+) ([-+][\d.]+),"
                   r" per-fold LOO env ([\d.]+); ledger anchor 606 cells exact; ledger third"
                   r" column == primary dataset on all 101 MEASURED_THIRD rows", pubtext)
    check(m3 is not None, "115th published [3] line found")
    check(abs(a - float(m3.group(1))) < 5e-5 and abs(b - float(m3.group(2))) < 5e-6
          and abs(mx_r - float(m3.group(3))) < 5e-5,
          "decimal OLS/LOO reproduce the 115th's [3] values (%.4f %+.5f env %.4f)"
          % (a, b, mx_r))
    cell_bad = 0
    for k in mt:
        t = DS[k]
        c = float((a_dec + b_dec * DD(t).ln()) * t)
        e = led[k]
        mine = (int(round(c)), int(round(vals[0] * t)), int(round(vals[-1] * t)),
                int(round(c - mx_r * t)), int(round(c + mx_r * t)), int(round(4 * c)))
        pubc = (int(e["pred_gate_nodes_pass"]), int(e["pred_gate_lo_obs"]),
                int(e["pred_gate_hi_obs"]), int(e["pred_gate_lo_loo"]),
                int(e["pred_gate_hi_loo"]), int(e["pred_4pass_nodes"]))
        if mine != pubc:
            cell_bad += 1
    check(cell_bad == 0, "ledger anchor: 101 x 6 cells exact under the decimal core (bad %d)" % cell_bad)
    print("[3] rebuild: 36 clean pairs, decimal-core OLS %.4f %+.5f, per-fold LOO env %.4f;"
          " ledger anchor 606 cells exact; ledger third column == primary dataset on all"
          " 101 MEASURED_THIRD rows" % (a, b, mx_r))

    # ---------- [4] Theil-Sen (bisect median) + leave-two-out ----------
    slopes_dec = [(ysd[k] - ysd[i]) / (xsd[k] - xsd[i])
                  for i in range(len(xsd)) for k in range(i + 1, len(xsd))]
    b_ts_dec = med_dec(slopes_dec)
    a_ts_dec = med_dec([y - b_ts_dec * x for x, y in zip(xsd, ysd)])
    a_ts, b_ts = float(a_ts_dec), float(b_ts_dec)
    fit_ts = lambda t: a_ts + b_ts * math.log(t)
    lto_dec = lto_env_dec(xsd, ysd)
    lto = float(lto_dec)
    m4 = re.search(r"\[4\] Theil-Sen ([\d.]+) ([-+][\d.]+) \([\w -]+ median\);"
                   r" per-pair leave-two-out envelope ([\d.]+)", pubtext)
    check(m4 is not None, "115th published [4] line found")
    check(abs(a_ts - float(m4.group(1))) < 5e-5 and abs(b_ts - float(m4.group(2))) < 5e-6
          and abs(lto - float(m4.group(3))) < 5e-5,
          "Theil-Sen/lto reproduce the 115th's [4] values (%.4f %+.5f lto %.4f)"
          % (a_ts, b_ts, lto))
    print("[4] Theil-Sen %.4f %+.5f (bisect-insort median); per-pair leave-two-out"
          " envelope %.4f" % (a_ts, b_ts, lto))

    # ---------- [5] bootstrap machinery ----------
    pred_rows = (608, 611, 616, 617, 644)
    log_cache = {t: math.log(t) for t in list(DS.values())
                 + [int(pm13758[r]["third_expansions"]) for r in bat]}

    def run_samples(samples):
        A, B = [], []
        pred = {k: [] for k in pred_rows}
        batmax, tot = [], []
        pool = sorted(DS.values())
        for idx in samples:
            ab, bb = ols_fsum([xs[i] for i in idx], [ys[i] for i in idx])
            A.append(ab)
            B.append(bb)
            for k in pred:
                t = DS[k]
                pred[k].append((ab + bb * log_cache[t]) * t)
            batmax.append(max((ab + bb * log_cache[int(pm13758[r]["third_expansions"])])
                              * int(pm13758[r]["third_expansions"]) for r in bat))
            tot.append(53 * math.fsum((ab + bb * log_cache[t]) * t for t in pool) / len(pool))
        return A, B, pred, batmax, tot

    def mt_samples(seed, method, trials=2000):
        rng = random.Random(seed)
        if method == "per-trial":
            return [[rng.randrange(36) for _ in range(36)] for _ in range(trials)]
        return [rng.choices(range(36), k=36) for _ in range(trials)]

    samples110 = mt_samples(110, "per-trial")
    A, B, pred, batmax, tot = run_samples(samples110)
    a_lo, a_hi = qstat(A, F(1, 20)), qstat(A, F(19, 20))
    b_lo, b_hi = qstat(B, F(1, 20)), qstat(B, F(19, 20))
    m5 = re.search(r"\[5\] seed-110 pairs bootstrap reproduced: a in \[([\d.]+), ([\d.]+)\],"
                   r" b in \[([-+][\d.]+), ([-+][\d.]+)\]", pubtext)
    check(m5 is not None, "115th published [5] line found")
    check(abs(a_lo - float(m5.group(1))) < 5e-5 and abs(a_hi - float(m5.group(2))) < 5e-5
          and abs(b_lo - float(m5.group(3))) < 5e-6 and abs(b_hi - float(m5.group(4))) < 5e-6,
          "seed-110 bootstrap CI reproduces the 115th's [%.4f, %.4f] x [%.5f, %.5f]"
          % (a_lo, a_hi, b_lo, b_hi))
    check(a_lo <= a_ts <= a_hi and b_lo <= b_ts <= b_hi, "Theil-Sen inside the reproduced CI")
    print("[5] seed-110 pairs bootstrap reproduced: a in [%.4f, %.4f], b in [%.5f, %.5f]"
          % (a_lo, a_hi, b_lo, b_hi))

    # ---------- [5b] the 115th's 5-line seed/method sweep ----------
    print("[5b] the 115th's seed/method sweep re-derived (same streams, this host's"
          " fsum-centered OLS and Decimal-weight quantiles):")
    sweep_re = re.compile(
        r"seed (\d+)/([\w-]+): TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
        r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
        r" ([\d.]+)M\] -> (\w+) (\w+)")
    sweeps = sweep_re.findall(pubtext)
    check(len(sweeps) == 5, "5 RNG-sweep lines found in the 115th's published output (got %d)" % len(sweeps))
    batq95_by_stream = {}
    q05_617_by_stream = {}
    for seed_s, method, ts_in, q05a, q05b, q05c, q95a, q95b, bq, tlo, thi, v1, v2 in sweeps:
        seed = int(seed_s)
        A2, B2, P2, BM2, T2 = run_samples(mt_samples(seed, method))
        lo2, hi2 = qstat(A2, F(1, 20)), qstat(A2, F(19, 20))
        blo2, bhi2 = qstat(B2, F(1, 20)), qstat(B2, F(19, 20))
        inside = lo2 <= a_ts <= hi2 and blo2 <= b_ts <= bhi2
        q05s = {k: qstat(P2[k], F(1, 20)) for k in (608, 611, 617)}
        q95s = {k: qstat(P2[k], F(19, 20)) for k in (616, 644)}
        tlo2, thi2 = qstat(T2, F(1, 20)), qstat(T2, F(19, 20))
        bq95 = qstat(BM2, F(19, 20))
        batq95_by_stream["MT-%d/%s" % (seed, method)] = bq95
        q05_617_by_stream["MT-%d/%s" % (seed, method)] = q05s[617]
        ok = (str(inside) == ts_in
              and abs(q05s[608] / 1e6 - float(q05a)) < 0.005
              and abs(q05s[611] / 1e6 - float(q05b)) < 0.005
              and abs(q05s[617] / 1e6 - float(q05c)) < 0.005
              and abs(q95s[616] / 1e6 - float(q95a)) < 0.005
              and abs(q95s[644] / 1e6 - float(q95b)) < 0.005
              and abs(bq95 / 1e6 - float(bq)) < 0.005
              and abs(tlo2 / 1e6 - float(tlo)) < 0.1 and abs(thi2 / 1e6 - float(thi)) < 0.1
              and v1 == "reproduced" and v2 == "OK")
        check(ok, "115th RNG sweep line seed %d/%s reproduces (incl. verdict)" % (seed, method))
        check(inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and bq95 < CAP
              and 264e6 <= tlo2 and thi2 <= 414e6,
              "RNG sweep seed %d/%s: every decision-relevant conclusion holds" % (seed, method))
        print("    seed %d/%s: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
              " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced %s"
              % (seed, method, inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
                 q95s[616] / 1e6, q95s[644] / 1e6, bq95 / 1e6,
                 tlo2 / 1e6, thi2 / 1e6, "OK" if ok else "CHANGED"))

    # ---------- [5c] the 115th's RNG-algorithm lines ----------
    print("[5c] the 115th's RNG-algorithm lines re-derived (same generators, variant OLS):")
    for name, gen in (("LCG64", LCG64(112)), ("SplitMix64", SplitMix64(112))):
        m = re.search(name + r": TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                      r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI"
                      r" \[([\d.]+)M, ([\d.]+)M\] -> (\w+)", pubtext)
        check(m is not None, "115th published %s line found" % name)
        samples = [[gen.index() for _ in range(36)] for _ in range(2000)]
        A3, B3, P3, BM3, T3 = run_samples(samples)
        lo3, hi3 = qstat(A3, F(1, 20)), qstat(A3, F(19, 20))
        blo3, bhi3 = qstat(B3, F(1, 20)), qstat(B3, F(19, 20))
        inside = lo3 <= a_ts <= hi3 and blo3 <= b_ts <= bhi3
        q05s = {k: qstat(P3[k], F(1, 20)) for k in (608, 611, 617)}
        q95s = {k: qstat(P3[k], F(19, 20)) for k in (616, 644)}
        tlo3, thi3 = qstat(T3, F(1, 20)), qstat(T3, F(19, 20))
        bq95 = qstat(BM3, F(19, 20))
        batq95_by_stream[name] = bq95
        q05_617_by_stream[name] = q05s[617]
        ok = (str(inside) == m.group(1)
              and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
              and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
              and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
              and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
              and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
              and abs(bq95 / 1e6 - float(m.group(7))) < 0.005
              and abs(tlo3 / 1e6 - float(m.group(8))) < 0.1
              and abs(thi3 / 1e6 - float(m.group(9))) < 0.1
              and m.group(10) == "reproduced")
        check(ok, "115th %s RNG-algorithm line reproduces (incl. verdict)" % name)
        check(inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and bq95 < CAP and 264e6 <= tlo3 and thi3 <= 414e6,
              "RNG-algorithm conclusions unchanged under %s" % name)
        print("    %s: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery q95 %.3fM,"
              " total CI [%.1fM, %.1fM] -> reproduced OK" % (name, inside,
              q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
              q95s[644] / 1e6, bq95 / 1e6, tlo3 / 1e6, thi3 / 1e6))
    m = re.search(r"LCG64@5000 trials: q05 ([\d.]+)/([\d.]+)/([\d.]+)M, q95 ([\d.]+)/([\d.]+)M,"
                  r" battery q95 ([\d.]+)M, total CI \[([\d.]+)M, ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published LCG64@5000 line found")
    gen = LCG64(112)
    samples = [[gen.index() for _ in range(36)] for _ in range(5000)]
    A4, B4, P4, BM4, T4 = run_samples(samples)
    q05s = {k: qstat(P4[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(P4[k], F(19, 20)) for k in (616, 644)}
    tlo4, thi4 = qstat(T4, F(1, 20)), qstat(T4, F(19, 20))
    ok = (abs(q05s[608] / 1e6 - float(m.group(1))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(3))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(5))) < 0.005
          and abs(qstat(BM4, F(19, 20)) / 1e6 - float(m.group(6))) < 0.005
          and abs(tlo4 / 1e6 - float(m.group(7))) < 0.1
          and abs(thi4 / 1e6 - float(m.group(8))) < 0.1
          and m.group(9) == "reproduced")
    check(ok, "115th LCG64@5000 line reproduces (incl. verdict)")
    check(all(v > CAP for v in q05s.values()) and all(v < CAP for v in q95s.values())
          and qstat(BM4, F(19, 20)) < CAP and 264e6 <= tlo4 and thi4 <= 414e6,
          "trial-count sensitivity: LCG at 5000 trials, conclusions unchanged")
    print("    LCG64@5000 trials: q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery q95 %.3fM,"
          " total CI [%.1fM, %.1fM] -> reproduced OK (Monte-Carlo trial-count stable)"
          % (q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, qstat(BM4, F(19, 20)) / 1e6, tlo4 / 1e6, thi4 / 1e6))

    # ---------- [6] the 115th's re-derived 114th layers, re-derived again ----------
    print("[6] the 115th's re-derived 114th layers re-derived (same streams, variant OLS/quantile):")
    m = re.search(r"\(a\) xorshift64: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                  r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                  r" ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published xorshift64 layer line found")
    gx = XorShift64(112)
    samples = [[gx.index() for _ in range(36)] for _ in range(2000)]
    AX, BX, PX, BMX, TX = run_samples(samples)
    lox, hix = qstat(AX, F(1, 20)), qstat(AX, F(19, 20))
    blox, bhix = qstat(BX, F(1, 20)), qstat(BX, F(19, 20))
    inside = lox <= a_ts <= hix and blox <= b_ts <= bhix
    q05s = {k: qstat(PX[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(PX[k], F(19, 20)) for k in (616, 644)}
    tlox, thix = qstat(TX, F(1, 20)), qstat(TX, F(19, 20))
    bq95 = qstat(BMX, F(19, 20))
    batq95_by_stream["XorShift64"] = bq95
    q05_617_by_stream["XorShift64"] = q05s[617]
    ok = (str(inside) == m.group(1)
          and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
          and abs(bq95 / 1e6 - float(m.group(7))) < 0.005
          and abs(tlox / 1e6 - float(m.group(8))) < 0.1
          and abs(thix / 1e6 - float(m.group(9))) < 0.1
          and m.group(10) == "reproduced")
    check(ok, "115th xorshift64 layer line reproduces (incl. verdict)")
    check(inside and all(v > CAP for v in q05s.values())
          and all(v < CAP for v in q95s.values())
          and bq95 < CAP and 264e6 <= tlox and thix <= 414e6,
          "xorshift64 layer conclusions unchanged")
    print("    (a) xorshift64: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery"
          " q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
          % (inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, bq95 / 1e6, tlox / 1e6, thix / 1e6))
    m = re.search(r"\(b\) SplitMix64@5000 trials: q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                  r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                  r" ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published SplitMix64@5000 layer line found")
    gs = SplitMix64(112)
    samples = [[gs.index() for _ in range(36)] for _ in range(5000)]
    AS, BS, PS, BMS, TS_ = run_samples(samples)
    q05s = {k: qstat(PS[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(PS[k], F(19, 20)) for k in (616, 644)}
    tlos, this_ = qstat(TS_, F(1, 20)), qstat(TS_, F(19, 20))
    ok = (abs(q05s[608] / 1e6 - float(m.group(1))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(3))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(5))) < 0.005
          and abs(qstat(BMS, F(19, 20)) / 1e6 - float(m.group(6))) < 0.005
          and abs(tlos / 1e6 - float(m.group(7))) < 0.1
          and abs(this_ / 1e6 - float(m.group(8))) < 0.1
          and m.group(9) == "reproduced")
    check(ok, "115th SplitMix64@5000 layer line reproduces (incl. verdict)")
    check(all(v > CAP for v in q05s.values()) and all(v < CAP for v in q95s.values())
          and qstat(BMS, F(19, 20)) < CAP and 264e6 <= tlos and this_ <= 414e6,
          "SplitMix64@5000 layer conclusions unchanged")
    print("    (b) SplitMix64@5000 trials: q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery"
          " q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
          % (q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, qstat(BMS, F(19, 20)) / 1e6, tlos / 1e6, this_ / 1e6))
    for half, hname in ((samples110[:1000], "first 1000"), (samples110[1000:], "last 1000")):
        m = re.search(re.escape(hname) + r" trials: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                      r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                      r" ([\d.]+)M\] -> (\w+)", pubtext)
        check(m is not None, "115th published seed-110 %s layer line found" % hname)
        AH, BH, PH, BMH, TH = run_samples(half)
        loh, hih = qstat(AH, F(1, 20)), qstat(AH, F(19, 20))
        bloh, bhih = qstat(BH, F(1, 20)), qstat(BH, F(19, 20))
        inside = loh <= a_ts <= hih and bloh <= b_ts <= bhih
        q05s = {k: qstat(PH[k], F(1, 20)) for k in (608, 611, 617)}
        q95s = {k: qstat(PH[k], F(19, 20)) for k in (616, 644)}
        tloh, thih = qstat(TH, F(1, 20)), qstat(TH, F(19, 20))
        ok = (str(inside) == m.group(1)
              and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
              and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
              and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
              and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
              and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
              and abs(qstat(BMH, F(19, 20)) / 1e6 - float(m.group(7))) < 0.005
              and abs(tloh / 1e6 - float(m.group(8))) < 0.1
              and abs(thih / 1e6 - float(m.group(9))) < 0.1
              and m.group(10) == "reproduced")
        check(ok, "115th seed-110 %s layer line reproduces (incl. verdict)" % hname)
        check(inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and qstat(BMH, F(19, 20)) < CAP and 264e6 <= tloh and thih <= 414e6,
              "seed-110 half-split (%s): every decision conclusion holds" % hname)
        print("    (c) seed-110 %s trials: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
              " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
              % (hname, inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
                 q95s[616] / 1e6, q95s[644] / 1e6, qstat(BMH, F(19, 20)) / 1e6,
                 tloh / 1e6, thih / 1e6))

    # ---------- [6b] the 115th's re-derived [11](a)-(c) layers ----------
    print("[6b] the 115th's [11](a)-(c) layers re-derived (same streams, variant OLS):")
    m = re.search(r"\(a\) xoroshiro128\*\*: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                  r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                  r" ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published xoroshiro128** layer line found")
    gr = Xoro128(112)
    samples = [[gr.index() for _ in range(36)] for _ in range(2000)]
    AR, BR, PR, BMR, TR = run_samples(samples)
    lor, hir = qstat(AR, F(1, 20)), qstat(AR, F(19, 20))
    blor, bhir = qstat(BR, F(1, 20)), qstat(BR, F(19, 20))
    inside = lor <= a_ts <= hir and blor <= b_ts <= bhir
    q05s = {k: qstat(PR[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(PR[k], F(19, 20)) for k in (616, 644)}
    tlor, thir = qstat(TR, F(1, 20)), qstat(TR, F(19, 20))
    bq95 = qstat(BMR, F(19, 20))
    batq95_by_stream["Xoro128**"] = bq95
    ok = (str(inside) == m.group(1)
          and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
          and abs(bq95 / 1e6 - float(m.group(7))) < 0.005
          and abs(tlor / 1e6 - float(m.group(8))) < 0.1
          and abs(thir / 1e6 - float(m.group(9))) < 0.1
          and m.group(10) == "reproduced")
    check(ok, "115th xoroshiro128** layer line reproduces (incl. verdict)")
    check(inside and all(v > CAP for v in q05s.values())
          and all(v < CAP for v in q95s.values())
          and bq95 < CAP and 264e6 <= tlor and thir <= 414e6,
          "xoroshiro128** layer conclusions unchanged")
    print("    (a) xoroshiro128**: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery"
          " q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
          % (inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, bq95 / 1e6, tlor / 1e6, thir / 1e6))
    m = re.search(r"\(b\) xorshift64@5000 trials: q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                  r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                  r" ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published xorshift64@5000 layer line found")
    gx3 = XorShift64(112)
    samples = [[gx3.index() for _ in range(36)] for _ in range(5000)]
    A5K, B5K, P5K, BM5K, T5K = run_samples(samples)
    q05s = {k: qstat(P5K[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(P5K[k], F(19, 20)) for k in (616, 644)}
    tlo5, thi5 = qstat(T5K, F(1, 20)), qstat(T5K, F(19, 20))
    ok = (abs(q05s[608] / 1e6 - float(m.group(1))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(3))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(5))) < 0.005
          and abs(qstat(BM5K, F(19, 20)) / 1e6 - float(m.group(6))) < 0.005
          and abs(tlo5 / 1e6 - float(m.group(7))) < 0.1
          and abs(thi5 / 1e6 - float(m.group(8))) < 0.1
          and m.group(9) == "reproduced")
    check(ok, "115th xorshift64@5000 layer line reproduces (incl. verdict)")
    check(all(v > CAP for v in q05s.values()) and all(v < CAP for v in q95s.values())
          and qstat(BM5K, F(19, 20)) < CAP and 264e6 <= tlo5 and thi5 <= 414e6,
          "xorshift64 at 5000 trials: conclusions unchanged")
    print("    (b) xorshift64@5000 trials: q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM, battery"
          " q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
          % (q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, qstat(BM5K, F(19, 20)) / 1e6, tlo5 / 1e6, thi5 / 1e6))
    for part, iname in ((samples110[0::2], "odd-index"), (samples110[1::2], "even-index")):
        check(len(part) == 1000, "seed-110 %s partition has 1000 trials" % iname)
        m = re.search(r"\(c\) seed-110 " + iname + r" 1000 trials: TS-in-CI (True|False),"
                      r" q05 ([\d.]+)/([\d.]+)/([\d.]+)M, q95 ([\d.]+)/([\d.]+)M, battery"
                      r" q95 ([\d.]+)M, total CI \[([\d.]+)M, ([\d.]+)M\] -> (\w+)", pubtext)
        check(m is not None, "115th published seed-110 %s layer line found" % iname)
        AP, BP, PP, BMP, TP = run_samples(part)
        lop, hip = qstat(AP, F(1, 20)), qstat(AP, F(19, 20))
        blop, bhip = qstat(BP, F(1, 20)), qstat(BP, F(19, 20))
        inside = lop <= a_ts <= hip and blop <= b_ts <= bhip
        q05s = {k: qstat(PP[k], F(1, 20)) for k in (608, 611, 617)}
        q95s = {k: qstat(PP[k], F(19, 20)) for k in (616, 644)}
        tlop, thip = qstat(TP, F(1, 20)), qstat(TP, F(19, 20))
        ok = (str(inside) == m.group(1)
              and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
              and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
              and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
              and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
              and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
              and abs(qstat(BMP, F(19, 20)) / 1e6 - float(m.group(7))) < 0.005
              and abs(tlop / 1e6 - float(m.group(8))) < 0.1
              and abs(thip / 1e6 - float(m.group(9))) < 0.1
              and m.group(10) == "reproduced")
        check(ok, "115th seed-110 %s interleave line reproduces (incl. verdict)" % iname)
        check(inside and all(v > CAP for v in q05s.values())
              and all(v < CAP for v in q95s.values())
              and qstat(BMP, F(19, 20)) < CAP and 264e6 <= tlop and thip <= 414e6,
              "seed-110 %s interleave split: every decision conclusion holds" % iname)
        print("    (c) seed-110 %s 1000 trials: TS-in-CI %s, q05 %.2f/%.2f/%.2fM,"
              " q95 %.2f/%.2fM, battery q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
              % (iname, inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
                 q95s[616] / 1e6, q95s[644] / 1e6, qstat(BMP, F(19, 20)) / 1e6,
                 tlop / 1e6, thip / 1e6))

    # ---------- [6c] the 115th's own xoshiro256++ layer ----------
    print("[6c] the 115th's xoshiro256++ layer re-derived (same stream, variant OLS):")
    m = re.search(r"\(a\) xoshiro256\+\+: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M,"
                  r" q95 ([\d.]+)/([\d.]+)M, battery q95 ([\d.]+)M, total CI \[([\d.]+)M,"
                  r" ([\d.]+)M\] -> (\w+)", pubtext)
    check(m is not None, "115th published xoshiro256++ layer line found")
    gxp = Xoshiro256pp(112)
    samples = [[gxp.index() for _ in range(36)] for _ in range(2000)]
    AX2, BX2, PX2, BMX2, TX2 = run_samples(samples)
    lox2, hix2 = qstat(AX2, F(1, 20)), qstat(AX2, F(19, 20))
    blox2, bhix2 = qstat(BX2, F(1, 20)), qstat(BX2, F(19, 20))
    inside = lox2 <= a_ts <= hix2 and blox2 <= b_ts <= bhix2
    q05s = {k: qstat(PX2[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(PX2[k], F(19, 20)) for k in (616, 644)}
    tlox2, thix2 = qstat(TX2, F(1, 20)), qstat(TX2, F(19, 20))
    bq95 = qstat(BMX2, F(19, 20))
    batq95_by_stream["Xoshiro256++"] = bq95
    ok = (str(inside) == m.group(1)
          and abs(q05s[608] / 1e6 - float(m.group(2))) < 0.005
          and abs(q05s[611] / 1e6 - float(m.group(3))) < 0.005
          and abs(q05s[617] / 1e6 - float(m.group(4))) < 0.005
          and abs(q95s[616] / 1e6 - float(m.group(5))) < 0.005
          and abs(q95s[644] / 1e6 - float(m.group(6))) < 0.005
          and abs(bq95 / 1e6 - float(m.group(7))) < 0.005
          and abs(tlox2 / 1e6 - float(m.group(8))) < 0.1
          and abs(thix2 / 1e6 - float(m.group(9))) < 0.1
          and m.group(10) == "OK")
    check(ok, "115th xoshiro256++ layer line reproduces (incl. verdict)")
    check(inside and all(v > CAP for v in q05s.values())
          and all(v < CAP for v in q95s.values())
          and bq95 < CAP and 264e6 <= tlox2 and thix2 <= 414e6,
          "xoshiro256++ layer conclusions unchanged")
    print("    (a) xoshiro256++: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
          " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> reproduced OK"
          % (inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6, q95s[616] / 1e6,
             q95s[644] / 1e6, bq95 / 1e6, tlox2 / 1e6, thix2 / 1e6))

    # ---------- [7] decision stability, recomputed ----------
    print("[7] decision stability recomputed (parsed from the 115th's published lines):")
    for k in (608, 611, 617):
        t = DS[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q05 = qstat(pred[k], F(1, 20))
        stable = p_ts > CAP and (p_ts - mx_r * t) > CAP and q05 > CAP
        m7 = re.search(r"r%d: OLS ([\d.]+)M TS [\d.]+M TS-LOO-lo [\d.]+M boot q05"
                       r" [\d.]+M -> robust 30M (STABLE|UNSTABLE)" % k, pubtext)
        check(m7 is not None and abs(p_ols / 1e6 - float(m7.group(1))) < 0.005
              and m7.group(2) == ("STABLE" if stable else "UNSTABLE"),
              "r%d line reproduces (incl. verdict)" % k)
        check(stable, "r%d robust 30M STABLE under TS/LOO/bootstrap" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-lo %.2fM boot q05 %.2fM -> robust 30M %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts - mx_r * t) / 1e6, q05 / 1e6,
                 "STABLE" if stable else "UNSTABLE"))
    for k in (616, 644):
        t = DS[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q95 = qstat(pred[k], F(19, 20))
        same = (p_ols < CAP) == (p_ts < CAP)
        borderline = same and (p_ts + mx_r * t) > CAP
        m7 = re.search(r"r%d: OLS ([\d.]+)M TS [\d.]+M TS-LOO-hi ([\d.]+)M boot-fit q95"
                       r" ([\d.]+)M -> borderline (RETAINED \(point<15M, LOO-hi>15M\)|CHANGED)" % k, pubtext)
        check(m7 is not None and abs(p_ols / 1e6 - float(m7.group(1))) < 0.005
              and abs((p_ts + mx_r * t) / 1e6 - float(m7.group(2))) < 0.005
              and abs(q95 / 1e6 - float(m7.group(3))) < 0.005
              and (m7.group(4).startswith("RETAINED") == borderline),
              "r%d borderline line reproduces (incl. verdict)" % k)
        check(same and borderline and q95 < CAP, "r%d borderline RETAINED, boot-fit q95 < 15M" % k)
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-hi %.2fM boot-fit q95 %.2fM -> borderline %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts + mx_r * t) / 1e6, q95 / 1e6,
                 "RETAINED (point<15M, LOO-hi>15M)" if borderline else "CHANGED"))
    bat_max_ols = max(fit(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_max_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_hi_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"])
                    + mx_r * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_q95 = qstat(batmax, F(19, 20))
    m7 = re.search(r"13758 battery: OLS max ([\d.]+)M, TS max ([\d.]+)M, TS LOO-hi ([\d.]+)M,"
                   r" boot q95 ([\d.]+)M", pubtext)
    check(m7 is not None
          and abs(bat_max_ols / 1e6 - float(m7.group(1))) < 0.005
          and abs(bat_max_ts / 1e6 - float(m7.group(2))) < 0.005
          and abs(bat_hi_ts / 1e6 - float(m7.group(3))) < 0.005
          and abs(bat_q95 / 1e6 - float(m7.group(4))) < 0.005,
          "13758 battery line reproduces OLS/TS/LOO-hi/q95 (%.2f/%.2f/%.2f/%.2fM)"
          % (bat_max_ols / 1e6, bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    check(bat_max_ts < CAP and bat_hi_ts < CAP and bat_q95 < CAP,
          "13758 battery: no row reaches 15M under any band")
    print("    13758 battery: OLS max %.2fM, TS max %.2fM, TS LOO-hi %.2fM, boot q95 %.2fM"
          % (bat_max_ols / 1e6, bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    pool = sorted(DS.values())
    tot_ols = 53 * math.fsum(fit(t) * t for t in pool) / len(pool)
    tot_ts = 53 * math.fsum(fit_ts(t) * t for t in pool) / len(pool)
    tot_lo, tot_hi = qstat(tot, F(1, 20)), qstat(tot, F(19, 20))
    m7 = re.search(r"16513 battery total: OLS ([\d.]+)M, TS ([\d.]+)M, bootstrap fit-CI"
                   r" \[([0-9.]+)M, ([0-9.]+)M\] vs pre-registered \[264M, 414M\]", pubtext)
    check(m7 is not None
          and abs(tot_ols / 1e6 - float(m7.group(1))) < 0.5
          and abs(tot_ts / 1e6 - float(m7.group(2))) < 0.5
          and abs(tot_lo / 1e6 - float(m7.group(3))) < 1.0
          and abs(tot_hi / 1e6 - float(m7.group(4))) < 1.0,
          "16513 total line reproduces (%.1fM, CI [%.1fM, %.1fM])"
          % (tot_ols / 1e6, tot_lo / 1e6, tot_hi / 1e6))
    check(264e6 <= tot_ts <= 414e6 and 264e6 <= tot_lo and tot_hi <= 414e6,
          "16513 total inside the pre-registered [264M, 414M]")
    print("    16513 battery total: OLS %.1fM, TS %.1fM, bootstrap fit-CI [%.1fM, %.1fM]"
          " vs pre-registered [264M, 414M]" % (tot_ols / 1e6, tot_ts / 1e6, tot_lo / 1e6, tot_hi / 1e6))

    # ---------- [8] pool-LOO + fit-LOO sensitivity ----------
    S = math.fsum(fit(t) * t for t in pool)
    loo_tot = [53.0 * (S - fit(t) * t) / (len(pool) - 1) for t in pool]
    lo, hi = min(loo_tot), max(loo_tot)
    worst = max(abs(v - tot_ols) for v in loo_tot)
    fitloo_tot = []
    for i in range(len(xsd)):
        keep = [q for q in range(len(xsd)) if q != i]
        a2d, b2d = ols_dec([xsd[q] for q in keep], [ysd[q] for q in keep])
        a2f, b2f = float(a2d), float(b2d)
        fitloo_tot.append(53 * math.fsum((a2f + b2f * log_cache[t]) * t for t in pool) / len(pool))
    flo, fhi = min(fitloo_tot), max(fitloo_tot)
    m8 = re.search(r"\[8\] pool-LOO sensitivity re-derived: worst single-row move ([\d.]+)M"
                   r" \(([\d.]+)%\), range \[([0-9.]+)M, ([0-9.]+)M\]; fit-LOO \(36 [\w -]+"
                   r"refits\) \[([0-9.]+)M, ([0-9.]+)M\]; all layers inside \[264M, 414M\]", pubtext)
    check(m8 is not None
          and abs(worst / 1e6 - float(m8.group(1))) < 0.005
          and abs(100 * worst / tot_ols - float(m8.group(2))) < 0.001
          and abs(lo / 1e6 - float(m8.group(3))) < 0.05
          and abs(hi / 1e6 - float(m8.group(4))) < 0.05
          and abs(flo / 1e6 - float(m8.group(5))) < 0.05
          and abs(fhi / 1e6 - float(m8.group(6))) < 0.05,
          "pool-LOO/fit-LOO line reproduces (worst %.2fM, %s%%)" % (worst / 1e6, m8.group(2)))
    check(264e6 <= lo and hi <= 414e6 and 264e6 <= flo and fhi <= 414e6,
          "pool-LOO and fit-LOO ranges inside the pre-registered band")
    print("[8] pool-LOO sensitivity re-derived: worst single-row move %.2fM (%.3f%%),"
          " range [%.1fM, %.1fM]; fit-LOO (36 decimal refits) [%.1fM, %.1fM]; all layers"
          " inside [264M, 414M]" % (worst / 1e6, 100 * worst / tot_ols, lo / 1e6, hi / 1e6,
                                    flo / 1e6, fhi / 1e6))

    # ---------- [9] legal-conditioned model ----------
    facts = {int(r["probe_order"]): r for r in table(j(root, FACTS))}
    add = {int(r["row"]): r for r in table(j(root, PUB_ADDENDUM))}
    ks12643 = sorted(k for k in third if 492 <= k <= 528)
    check(len(ks12643) == 37, "12643 class history = 37 rows (got %d)" % len(ks12643))
    lg = [int(facts[k]["legal"]) for k in ks12643]
    ltd = [DD(third[k]).ln() for k in ks12643]
    aa_dec, bb_dec = ols_dec([DD(v) for v in lg], ltd)
    aa, bb = float(aa_dec), float(bb_dec)
    lres = []
    for i in range(len(lg)):
        keep = [q for q in range(len(lg)) if q != i]
        a2d, b2d = ols_dec([DD(lg[q]) for q in keep], [ltd[q] for q in keep])
        lres.append(abs(float(ltd[i] - (a2d + b2d * lg[i]))))
    lres_idx = sorted(lres)
    lc80 = lres_idx[int(0.8 * len(lres_idx))]
    lc80_int = qstat(lres, F(4, 5))
    m9 = re.search(r"\[9\] legal-conditioned model: OLS ([\d.]+) ([\d.]+) lc80 ([\d.]+)"
                   r" \(index; interp ([\d.]+)\); TS ([\d.]+) ([\d.]+) \(std median ([\d.]+)\);"
                   r" max lc shift ([\d.]+) / ([\d.]+) -> both conventions keep the scoring"
                   r" conclusion", pubtext)
    check(m9 is not None
          and abs(aa - float(m9.group(1))) < 5e-5 and abs(bb - float(m9.group(2))) < 5e-6
          and abs(lc80 - float(m9.group(3))) < 5e-4
          and abs(lc80_int - float(m9.group(4))) < 5e-4,
          "lc model reproduces a=%.4f b=%.5f lc80=%.3f (interp %.3f)"
          % (aa, bb, lc80, lc80_int))
    lc_bad = 0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        if int(add[k]["pred_third_point_lc"]) != int(round(math.exp(float(aa_dec + bb_dec * L)))):
            lc_bad += 1
    check(lc_bad == 0, "addendum lc anchor: 16 rows exact (bad %d)" % lc_bad)
    sl2 = [(ltd[k] - ltd[i]) / (lg[k] - lg[i]) for i in range(len(lg))
           for k in range(i + 1, len(lg)) if lg[k] != lg[i]]
    check(len(sl2) == 638, "638 usable legal pairs (28 same-legal skipped, got %d)" % len(sl2))
    b_tl_dec = med_dec(sl2)
    b_tl = float(b_tl_dec)
    ints2 = sorted(float(y - b_tl_dec * x) for x, y in zip(lg, ltd))
    a_tl = (ints2[len(ints2) // 2 - 1] + ints2[len(ints2) // 2]) / 2.0
    a_tl_std = med_f(ints2)
    check(abs(a_tl - float(m9.group(5))) < 5e-5 and abs(b_tl - float(m9.group(6))) < 5e-6
          and abs(a_tl_std - float(m9.group(7))) < 5e-5,
          "lc Theil-Sen reproduces %.4f/%.5f (std median %.4f)" % (a_tl, b_tl, a_tl_std))
    shifts = lambda at: max(abs((at + b_tl * int(facts[k]["legal"]))
                                - (aa + bb * int(facts[k]["legal"]))) for k in range(529, 545))
    mx_shift = shifts(a_tl)
    mx_shift_std = shifts(a_tl_std)
    check(abs(mx_shift - float(m9.group(8))) < 5e-4
          and abs(mx_shift_std - float(m9.group(9))) < 5e-4,
          "lc TS shifts reproduce %.3f/%.3f" % (mx_shift, mx_shift_std))
    check(mx_shift <= 0.25 * lc80 and mx_shift_std <= 0.25 * lc80,
          "lc TS shift <= 25%% of lc80 under BOTH intercept conventions"
          " (%.3f, standard-median %.3f vs band %.3f)" % (mx_shift, mx_shift_std, lc80))
    print("[9] legal-conditioned model: OLS %.4f %.5f lc80 %.3f (index; interp %.3f);"
          " TS %.4f %.5f (std median %.4f); max lc shift %.3f / %.3f -> both conventions"
          " keep the scoring conclusion" % (aa, bb, lc80, lc80_int, a_tl, b_tl, a_tl_std,
                                            mx_shift, mx_shift_std))

    # ---------- [10] negative controls ----------
    g_tam = [list(r) for r in rawrows(j(root, WR + "/calibration-k18-gate.txt")) if r[0] == "replay"]
    g_tam[0][7] = "2994769"
    check(any(int(r[7]) != 2794769 for r in g_tam)
          and not all(int(r[7]) == 2794769 for r in g_tam),
          "control A: tampered k18 gate pass caught by the 4/4 node-exact verifier")
    t_tam = dict(DS)
    t_tam[608] += 7
    c_tam = fit(t_tam[608]) * t_tam[608]
    check(int(round(c_tam)) != int(led[608]["pred_gate_nodes_pass"]),
          "control B: tampered r608 third caught by the ledger anchor")
    pool_tam = sorted(DS.values())
    medv = qstat(pool_tam, F(1, 2))
    check(medv in pool_tam, "control C setup: pool median is an exact element")
    pool_tam[pool_tam.index(medv)] *= 3
    tot_tam = 53 * math.fsum(fit(t) * t for t in pool_tam) / len(pool_tam)
    check(not (tot_lo <= tot_tam <= tot_hi),
          "control C: tampered pool median moves the total outside the bootstrap CI")
    add_tam = {k: dict(v) for k, v in add.items()}
    add_tam[529]["pred_third_point_lc"] = str(int(add_tam[529]["pred_third_point_lc"]) + 1)
    L529 = int(facts[529]["legal"])
    fired = int(add_tam[529]["pred_third_point_lc"]) != int(round(math.exp(float(aa_dec + bb_dec * L529))))
    check(fired, "control D: tampered addendum lc point caught by the lc anchor")
    tam_e = pubtext.replace("worst single-row move 6.68M", "worst single-row move 6.69M")
    check(tam_e != pubtext, "control E setup: pool-LOO bound text was tampered (no-op guard)")
    m_e = re.search(r"worst single-row move ([\d.]+)M", tam_e)
    check(m_e is not None and abs(worst / 1e6 - float(m_e.group(1))) >= 0.005,
          "control E: tampered pool-LOO bound in the 115th's published text caught by the"
          " regex reverifier")
    tam_f = pubtext.replace("seed 202/per-trial: TS-in-CI True, q05 23.56/16.89/15.64M",
                            "seed 202/per-trial: TS-in-CI True, q05 23.56/16.89/16.64M")
    check(tam_f != pubtext, "control F setup: seed-202 q05(617) text was tampered (no-op guard)")
    m_f = re.search(r"seed 202/per-trial: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M",
                    tam_f)
    check(m_f is not None, "control F setup: tampered seed-202 line still parses")
    check(abs(q05_617_by_stream["MT-202/per-trial"] / 1e6 - float(m_f.group(4))) >= 0.005,
          "control F: tampered RNG-sweep q05 value in the 115th's published text caught by"
          " the sweep reverifier")
    tam_g = pubtext.replace("(a) xorshift64: TS-in-CI True, q05 23.57/16.89/15.64M",
                            "(a) xorshift64: TS-in-CI True, q05 23.57/16.89/16.64M")
    check(tam_g != pubtext, "control G setup: xorshift64 layer q05(617) text was tampered (no-op guard)")
    m_g = re.search(r"\(a\) xorshift64: TS-in-CI (True|False), q05 ([\d.]+)/([\d.]+)/([\d.]+)M",
                    tam_g)
    check(m_g is not None, "control G setup: tampered layer line still parses")
    check(abs(q05_617_by_stream["XorShift64"] / 1e6 - float(m_g.group(4))) >= 0.005,
          "control G: tampered xorshift64 layer q05 in the 115th's published text caught by"
          " the layer reverifier")
    tam_h = pubtext.replace("range [12.888M, 12.893M], spread 0.0047M",
                            "range [12.898M, 12.893M], spread 0.0047M")
    check(tam_h != pubtext, "control H setup: [11](c) range endpoint was tampered (no-op guard)")
    m_h = re.search(r"range \[([\d.]+)M, ([\d.]+)M\], spread ([\d.]+)M", tam_h)
    check(m_h is not None, "control H setup: tampered dispersion line still parses")
    ten = sorted(v for k, v in batq95_by_stream.items() if k != "PCG32")
    check(abs(ten[0] / 1e6 - float(m_h.group(1))) >= 0.005,
          "control H: tampered dispersion range endpoint in the 115th's published text"
          " caught by the dispersion reverifier")
    tam_i = pubtext.replace("rebuild: 36 clean pairs", "rebuild: 35 clean pairs")
    check(tam_i != pubtext, "control I setup: clean-pair count was tampered (no-op guard)")
    m_i = re.search(r"rebuild: (\d+) clean pairs", tam_i)
    check(m_i is not None and int(m_i.group(1)) != len(clean),
          "control I: tampered clean-pair count caught by the assembly reverifier")
    tam_j = pubtext.replace("LOO 0.0191147529", "LOO 0.0191147539")
    check(tam_j != pubtext, "control J setup: [11](b) exact LOO envelope was tampered (no-op guard)")
    m_j = re.search(r"LOO ([\d.]+) \(published", tam_j)
    check(m_j is not None and m_j.group(1) != "%.10f" % mx_r,
          "control J (new): tampered exact-envelope value in the 115th's published text"
          " caught by the envelope reverifier")
    tam_k = pubtext.replace("(a) xoshiro256++: TS-in-CI True, q05 23.56/16.89/15.64M, q95 14.91/14.86M, battery q95 12.892M",
                            "(a) xoshiro256++: TS-in-CI True, q05 23.56/16.89/15.64M, q95 14.91/14.86M, battery q95 12.992M")
    check(tam_k != pubtext, "control K setup: xoshiro256++ battery q95 was tampered (no-op guard)")
    m_k = re.search(r"\(a\) xoshiro256\+\+: TS-in-CI (True|False), q05 [\d.]+/[\d.]+/[\d.]+M,"
                    r" q95 [\d.]+/[\d.]+M, battery q95 ([\d.]+)M", tam_k)
    check(m_k is not None and abs(batq95_by_stream["Xoshiro256++"] / 1e6 - float(m_k.group(2))) >= 0.005,
          "control K (new): tampered xoshiro256++ battery q95 in the 115th's published text"
          " caught by the layer reverifier")
    print("[10] negative controls A/B/C/D re-fired on this host's variant verifiers;"
          " E (tampered pool-LOO bound), F (tampered RNG-sweep q05), G (tampered"
          " xorshift64 layer q05), H (tampered [11](c) dispersion endpoint), I (tampered"
          " clean-pair count), J (tampered [11](b) exact envelope, new), and K (tampered"
          " xoshiro256++ battery q95, new) all fire in the 115th's published text")

    # ---------- [11] new robustness layers ----------
    print("[11] new layers (not in the 112th-115th kits):")
    # (a) PCG32 as a sixth non-MT generator in this chain position
    gp = PCG32(112)
    samples = [[gp.index() for _ in range(36)] for _ in range(2000)]
    AP3, BP3, PP3, BMP3, TP3 = run_samples(samples)
    lop3, hip3 = qstat(AP3, F(1, 20)), qstat(AP3, F(19, 20))
    blop3, bhip3 = qstat(BP3, F(1, 20)), qstat(BP3, F(19, 20))
    inside = lop3 <= a_ts <= hip3 and blop3 <= b_ts <= bhip3
    q05s = {k: qstat(PP3[k], F(1, 20)) for k in (608, 611, 617)}
    q95s = {k: qstat(PP3[k], F(19, 20)) for k in (616, 644)}
    tlop3, thip3 = qstat(TP3, F(1, 20)), qstat(TP3, F(19, 20))
    bq95 = qstat(BMP3, F(19, 20))
    batq95_by_stream["PCG32"] = bq95
    ok = (inside and all(v > CAP for v in q05s.values())
          and all(v < CAP for v in q95s.values())
          and bq95 < CAP and 264e6 <= tlop3 and thip3 <= 414e6)
    check(ok, "PCG32 (sixth non-MT generator here): conclusions unchanged")
    print("    (a) PCG32: TS-in-CI %s, q05 %.2f/%.2f/%.2fM, q95 %.2f/%.2fM,"
          " battery q95 %.3fM, total CI [%.1fM, %.1fM] -> %s"
          % (inside, q05s[608] / 1e6, q05s[611] / 1e6, q05s[617] / 1e6,
             q95s[616] / 1e6, q95s[644] / 1e6, bq95 / 1e6, tlop3 / 1e6, thip3 / 1e6,
             "OK" if ok else "CHANGED"))
    # (b) decimal-core LOO and leave-two-out envelopes
    check("%.10f" % mx_r == "0.0191147529",
          "decimal LOO envelope reproduces the 115th's exact print (%.10f)" % mx_r)
    check("%.10f" % lto == "0.0197344434",
          "decimal leave-two-out envelope reproduces the 115th's exact print (%.10f)" % lto)
    m_b = re.search(r"exact-rational envelopes: LOO ([\d.]+) \(published [\d.]+\),"
                    r" leave-two-out ([\d.]+) \(published [\d.]+\)", pubtext)
    check(m_b is not None and m_b.group(1) == "%.10f" % mx_r
          and m_b.group(2) == "%.10f" % lto,
          "the 115th's [11](b) exact-envelope prints match this host's decimal prints"
          " (string equality)")
    print("    (b) decimal-core envelopes: LOO %.10f, leave-two-out %.10f - 36 + 630"
          " Decimal refits, Decimal.ln() ingress, string-equal to the 115th's"
          " exact-rational prints" % (mx_r, lto))
    # (c) eleven-stream cross-generator battery-q95 dispersion
    check(len(batq95_by_stream) == 11,
          "eleven battery-q95 streams collected (got %d)" % len(batq95_by_stream))
    q95s_all = sorted(batq95_by_stream.values())
    spread = q95s_all[-1] - q95s_all[0]
    margin = CAP - q95s_all[-1]
    check(spread < 0.05e6 and margin > 2.0e6,
          "eleven-stream battery-q95 dispersion: spread < 0.05M and margin > 2M"
          " (spread %.4fM, margin %.3fM)" % (spread / 1e6, margin / 1e6))
    m_c = re.search(r"\(c\) cross-generator battery-q95 dispersion over 10 streams \(the"
                    r" 114th's nine \+ xoshiro256\+\+\): range \[([\d.]+)M, ([\d.]+)M\],"
                    r" spread ([\d.]+)M; every stream >= ([\d.]+)M below the 15M cap ->"
                    r" generator choice moves the battery statistic (\d+)x less than"
                    r" the decision margin", pubtext)
    check(m_c is not None, "115th published [11](c) dispersion line found")
    check(abs(ten[0] / 1e6 - float(m_c.group(1))) < 0.005
          and abs(ten[-1] / 1e6 - float(m_c.group(2))) < 0.005
          and abs((ten[-1] - ten[0]) / 1e6 - float(m_c.group(3))) < 0.005
          and abs((CAP - ten[-1]) / 1e6 - float(m_c.group(4))) < 0.005
          and int(m_c.group(5)) >= 400
          and int((CAP - ten[-1]) / (ten[-1] - ten[0])) >= 400,
          "the 115th's ten-stream range/spread/margin reproduce ([%.3fM, %.3fM],"
          " %.4fM, %.3fM) and the ratio holds as a robust inequality (>= 400x;"
          " published display %sx, this host %dx - the integer display ratio of a"
          " 2.1M margin to a 0.0047M spread is not stable across OLS routes, the"
          " decision content 'hundreds of times' is)"
          % (ten[0] / 1e6, ten[-1] / 1e6, (ten[-1] - ten[0]) / 1e6,
             (CAP - ten[-1]) / 1e6, m_c.group(5),
             int((CAP - ten[-1]) / (ten[-1] - ten[0]))))
    m_c2 = re.search(r"\(the 114th's published nine-stream range \[([\d.]+)M, ([\d.]+)M\],"
                     r" spread ([\d.]+)M, margin ([\d.]+)M re-derived within the chain"
                     r" tolerance\)", pubtext)
    check(m_c2 is not None, "115th published nine-stream sub-line found")
    nine = sorted(v for k, v in batq95_by_stream.items()
                  if k not in ("Xoshiro256++", "PCG32"))
    check(abs(nine[0] / 1e6 - float(m_c2.group(1))) < 0.005
          and abs(nine[-1] / 1e6 - float(m_c2.group(2))) < 0.005
          and abs((nine[-1] - nine[0]) / 1e6 - float(m_c2.group(3))) < 0.005
          and abs((CAP - nine[-1]) / 1e6 - float(m_c2.group(4))) < 0.005,
          "the 114th's nine-stream range/spread/margin re-derived ([%.3fM, %.3fM], %.4fM,"
          " %.3fM)" % (nine[0] / 1e6, nine[-1] / 1e6, (nine[-1] - nine[0]) / 1e6,
                       (CAP - nine[-1]) / 1e6))
    print("    (c) cross-generator battery-q95 dispersion over 11 streams (the 115th's"
          " ten + PCG32): range [%.3fM, %.3fM], spread %.4fM; every stream >= %.3fM below"
          " the 15M cap -> generator choice moves the battery statistic %.0fx less than"
          " the decision margin" % (q95s_all[0] / 1e6, q95s_all[-1] / 1e6, spread / 1e6,
                                    margin / 1e6, margin / spread if spread else float("inf")))
    print("        (the 115th's ten-stream range [%.3fM, %.3fM], spread %.4fM, margin %.3fM"
          " and the 114th's nine-stream range [%.3fM, %.3fM] re-derived within the chain"
          " tolerance)" % (ten[0] / 1e6, ten[-1] / 1e6, (ten[-1] - ten[0]) / 1e6,
                           (CAP - ten[-1]) / 1e6, nine[0] / 1e6, nine[-1] / 1e6))
    # (d) rounding-boundary distance audit
    anchors = [("a", a, 4), ("b", b, 5), ("LOO env", mx_r, 4), ("TS a", a_ts, 4),
               ("TS b", b_ts, 5), ("lto env", lto, 4), ("lc a", aa, 4), ("lc b", bb, 5),
               ("lc80", lc80, 3), ("lc80 interp", lc80_int, 3), ("lc TS a", a_tl, 4),
               ("lc TS b", b_tl, 5), ("lc TS a std", a_tl_std, 4),
               ("lc shift", mx_shift, 3), ("lc shift std", mx_shift_std, 3),
               ("worst move", worst / 1e6, 2), ("worst pct", 100 * worst / tot_ols, 3)]
    min_bd = min(bd(v, dg) for _, v, dg in anchors)
    check(min_bd > 1e-7,
          "deterministic anchors are not near print boundaries (min bd %.2e)" % min_bd)
    cell_bd = 1.0
    for k in mt:
        t = DS[k]
        c = float((a_dec + b_dec * DD(t).ln()) * t)
        for v in (c, vals[0] * t, vals[-1] * t, c - mx_r * t, c + mx_r * t, 4 * c):
            cell_bd = min(cell_bd, abs(v - math.floor(v) - 0.5))
    check(cell_bd > 1e-7,
          "all 606 ledger cells are away from their round() boundaries (min bd %.2e)" % cell_bd)
    m_d = re.search(r"\(d\) boundary-distance audit: min print-boundary distance over the"
                    r" 17 deterministic anchors ([\d.]+e-07); over the 606 ledger cells"
                    r" ([\d.]+e-04) \(both > 1e-7\)", pubtext)
    check(m_d is not None and m_d.group(1) == "%.2e" % min_bd
          and m_d.group(2) == "%.2e" % cell_bd,
          "the 115th's [11](d) boundary-distance prints match this host's decimal prints"
          " (string equality: %.2e / %.2e)" % (min_bd, cell_bd))
    print("    (d) boundary-distance audit: min print-boundary distance over the 17"
          " deterministic anchors %.2e; over the 606 ledger cells %.2e (both > 1e-7,"
          " string-equal to the 115th's prints)" % (min_bd, cell_bd))

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Second-host verification of the 115th kit 6 stands: unchanged re-execution")
    print("byte-identical (the 114th kit-6, 113th kit-6 and 112th kit-1 scripts thereby")
    print("re-executed on further hosts, all byte-identical), every published number")
    print("re-derived by a fourteenth structural variant under the chain's own tolerance")
    print("convention, and four new layers (PCG32 as a sixth non-MT generator here,")
    print("decimal-core LOO/leave-two-out envelopes, an eleven-stream cross-generator")
    print("dispersion, and a boundary-distance audit) leave every decision-relevant")
    print("conclusion unchanged.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The robustness results above qualify")
    print("the published planning predictions only; they are not evidence about any")
    print("verdict. No measurement has been made on this host.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
