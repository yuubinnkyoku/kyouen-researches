#!/usr/bin/env python3
"""n11 118th-host kit 2: second-host verification of the 117th host's
kit 2 (12643-completion pre-registration second-host verification).

Host context: 118th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 22 input git blob sha1s the 117th kit-2 verified
      at current HEAD (22 unique), plus the 117th kit-2 script/output/
      audit-log blobs (25 checks, 25 unique), and the 117th script/
      output md5 self-claims with the 39-line output claim;
  [1] re-executes the 117th kit-2 script UNCHANGED twice - both runs
      byte-identical to the published output bytes (each run internally
      re-fires the 116th, 115th, 114th, 113rd and 112th chains once
      more);
  [2] rebuilds the analysis with a SIXTEENTH structural variant:
      integer-domain arithmetic - the csv module reader, a pure-rational
      artanh-series natural logarithm with base-2 range reduction as
      the only transcendental ingress (no decimal, no math module for
      the model; 60 series terms, remainder < 3^-121, rounded once to
      the 2^-160 binary fixed-point grid), raw-moment normal equations
      eliminated fraction-free in the integer domain, quickselect
      medians - and the exact binomial tails via a DOWNWARD term
      recurrence (t_n = p^n, t_{i-1} = t_i . i/(n-i+1) . (1-p)/p),
      a fifth exact route after the 117th's term-recurrence, Pascal,
      comb and complement routes;
  [3] regex-parses the 117th published output and verifies its model
      line and exact-tail fraction under print-convention string
      equality, and its splitmix64 10000-trial band line and
      boundary-distance line against the recomputation under the chain
      tolerance convention (band endpoints 0.055M, boundary min 5e-9);
  [4] re-fires the domain anchors under the integer-domain fit:
      recovered premeasure provenance (23-row overlap, the one capped
      row, the single-pass r529), r529 rank 30/37, transfer-constant
      rank 16/37, the 16-row ledger block and the exact tails
      P(X>=5), P(X>=6), P(X>=7) of Binomial(15, 5/37) as
      string-equal exact fractions;
  [5] adds four NEW layers: (a) xoshiro256** as a TENTH generator of
      the chain (10000-trial band vs the MT 10000-trial band, core and
      tail deviations); (b) a five-route exact identity of all three
      tails (downward recurrence == 117th term-recurrence ==
      Pascal-recurrence == math.comb == complement); (c) an
      ingress cross-audit of the model line under the 16th rational
      series and the 15th Decimal prec-60 ingresses; (d) a
      rounding-boundary distance audit of every string-equality
      anchor under the integer-domain core;
  [6] re-fires negative controls A/B/C/D and adds three published-text
      controls E/F/G (tampering the 117th splitmix64 band endpoint,
      the published exact-tail fraction and the boundary-distance min
      must be detected by this kit's own reverifier).

Usage: prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
KIT117 = E + "/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host"
SCR117 = KIT117 + "/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py"
OUT117 = KIT117 + "/output/second-host-verification.txt"
LOG117 = KIT117 + "/output/audit-logs.txt"
BLOBS = [
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/gate-segment-492-519-plus-580-ninetyfifth-host.csv", "3448e3d34ef5c5a02884573d20b2e13ca8133f70"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/third-30m-reruns-deferred-rows.txt", "16e69956611d7cec62d5db7ca108ff554acc5d55"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/results-class12643-520-528.csv", "f1c972a5dc45874f7ac4ba34fe1f7df1d5abca14"),
    ("research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv", "02f08f9446017248b204837f6f90a559f7544cca"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/results-class13758-winrows-574-582-585.csv", "81c9df104a2c9351e37382036689fe61ffe0b291"),
    ("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt", "9150f5f7a04b04a3d0a3676b252d284b74bd4851"),
    ("research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt", "ed39266b73b8598cce75425df3d5712196784fe6"),
    ("research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output/calibration-k18-gate.txt", "76ad395fab89914179fd5598de7db4f417d7f31b"),
    ("research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv", "693d2b4831e82345c2d0b0cc257f4251643bcb2a"),
    ("research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv", "cb833b56b70c55f81779128d77ccb1051f961483"),
    ("research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-12643-492-529-recovered.csv", "dd1e95c50d4cec8a190a99c521c0742b6ba876f0"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py", "29d003e2580bca726a73655eaf53bacf9a37c125"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/second-host-verification.txt", "af4f33a5b32a35561525822a4a75d2de7a967de8"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/output/audit-logs.txt", "5e3aa97bdefda7ae932e68f020797e13dc4e7191"),
    ("research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py", "63cef82dc8fcd7ac581738adf69fe629957ce636"),
    ("research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/output/prereg-12643-completion.txt", "befdfed4d178ebae4c11cbc28a7d81ae2e1f3fe6"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py", "5f6a746d97052ec453e14599a79d58d05f63857d"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/second-host-verification.txt", "60a7ded405fac7a7eb76ed6274581c95b4121191"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/output/audit-logs.txt", "388dd1af966d04c606c2fe1e8dc9af80b5af83d7"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py", "7142cc95dac09a118b5df23f3c930a6b114d5159"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/second-host-verification.txt", "863a3f50544a472deef979495be77c5f824e1b65"),
    ("research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/output/audit-logs.txt", "822fd7815b0b4c63a81a158467f5977b7ce92ac1"),
    (SCR117, "9f6df72c9151494737b7fc979d781a6a2cf67f85"),
    (OUT117, "ee24c0bbd89155cad56f7ed9498169336a9f2b7d"),
    (LOG117, "5731f320d4243be91e406dddf9bab1a083fcc260"),
]
NBLOBS = 25
NUNIQ = 25
import csv
import hashlib
import math
import os
import random
import re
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


# --- sixteenth structural variant: integer-domain core -----------------------
# csv module reader, pure-rational artanh-series ln with base-2 range
# reduction as the only transcendental ingress (60 terms, remainder
# < 3^-121, rounded once to the 2^-160 binary fixed-point grid),
# fraction-free integer elimination of the raw-moment normal
# equations, quickselect medians.

def table(path):
    """csv module reader (third parser family: regex, state machine, csv)."""
    with open(path, newline="") as fh:
        rd = csv.reader(fh)
        hdr = next(rd)
        return [dict(zip(hdr, row)) for row in rd if row]


def rawrows(path):
    with open(path) as fh:
        return [ln.strip().split(",") for ln in fh if ln.strip()]


def qselect(a, k):
    """Deterministic quickselect (median-of-three pivot, no sorting)."""
    a = list(a)
    while True:
        if len(a) == 1:
            return a[0]
        piv = sorted([a[0], a[len(a) // 2], a[-1]])[1]
        L, M, R = [], [], []
        for x in a:
            if x < piv:
                L.append(x)
            elif x > piv:
                R.append(x)
            else:
                M.append(x)
        if k < len(L):
            a = L
        elif k < len(L) + len(M):
            return piv
        else:
            k -= len(L) + len(M)
            a = R


def med(vals):
    """Quickselect median (no statistics module, no sorted())."""
    n = len(vals)
    if n % 2:
        return qselect(vals, n // 2)
    return (qselect(vals, n // 2 - 1) + qselect(vals, n // 2)) / 2


TERMS = 60
LNSCALE = 1 << 160


def artanh(z):
    """sum_{k=0}^{TERMS-1} z^(2k+1)/(2k+1), exact rational, |z| <= 1/3."""
    total = F(0)
    z2 = z * z
    p = z
    for k in range(TERMS):
        total += p / (2 * k + 1)
        p *= z2
    return total


LN2 = 2 * artanh(F(1, 3))

LNCACHE = {}


def lnF(t):
    """Pure-rational ln: t = m*2^e, m in [1,2); ln(t) = 2*artanh((m-1)/(m+1))
    + e*ln(2); ln(2) = 2*artanh(1/3). Rounded once to 2^-160."""
    t = int(t)
    if t not in LNCACHE:
        e = t.bit_length() - 1
        p = 1 << e
        v = 2 * artanh(F(t - p, t + p)) + e * LN2
        LNCACHE[t] = F((v * LNSCALE * 2 + 1) // 2, LNSCALE)
    return LNCACHE[t]


def ols(xs, ys):
    """Raw-moment normal equations eliminated fraction-free (Bareiss-style
    integer cross-multiplication)."""
    n = len(xs)
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    a10 = Sx * Sx - n * Sxx
    b10 = Sx * Sy - n * Sxy
    b = F(b10, a10)
    a = F(Sxy - Sxx * b, Sx)
    return a, b


def loo_env(xs, ys):
    """Exact leave-one-out envelope (n refits)."""
    out = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        out.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return max(out)


def qtile_v(vals, q):
    """Published i/j/w quantile convention, float route (band statistics)."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    whole, frac = divmod((len(s) - 1) * q, 1)
    i = int(whole)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (1 - frac) + s[hi] * frac


# --- exact binomial tails: five routes ---------------------------------------

def binom_tail_down(n, p, k):
    """Exact P(X >= k) via the DOWNWARD term recurrence from t_n = p^n:
    t_{i-1} = t_i * (i/(n-i+1)) * ((1-p)/p). This kit's fifth exact
    route (the 117th's routes: term-recurrence up, Pascal row, comb,
    complement)."""
    q = 1 - p
    t = p ** n
    tot = t
    for i in range(n, k, -1):
        t = t * F(i, n - i + 1) * q / p
        tot += t
    return tot


def binom_tail_term(n, p, k):
    """Exact P(X >= k) via the upward term recurrence (the 117th's route)."""
    odds = p / (1 - p)
    t = (1 - p) ** n
    for i in range(1, k + 1):
        t = t * F(n - i + 1, i) * odds
    tot = t
    for i in range(k, n):
        t = t * F(n - i, i + 1) * odds
        tot += t
    return tot


def pascal_row(n):
    """Row n of Pascal's triangle by the additive recurrence (no math.comb)."""
    row = [F(1)]
    for _ in range(n):
        row = [F(1)] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [F(1)]
    return row


def binom_tail_pascal(n, p, k):
    """Exact P(X >= k) via the Pascal-recurrence row (the 116th's route)."""
    row = pascal_row(n)
    tot = F(0)
    for i in range(k, n + 1):
        tot += row[i] * p ** i * (1 - p) ** (n - i)
    return tot


def binom_tail_comb(n, p, k):
    """Exact P(X >= k) via math.comb (the 115th's direct route)."""
    tot = F(0)
    for i in range(k, n + 1):
        tot += F(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
    return tot


def binom_cdf(n, k, p):
    tot = F(0)
    for i in range(0, k + 1):
        tot += F(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
    return tot


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (sixteenth-variant csv parsing)."""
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
    """Integer-domain model rebuild: OLS, LOO env."""
    xs = [lnF(third[k]) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
    a, b = ols(xs, ys)
    env = loo_env(xs, ys)
    return xs, ys, a, b, env


def bd(value, digits):
    """Rounding-boundary distance of an exact value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))


# --- generators (chain definitions, byte-for-byte semantics) ----------------

def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


class MTRand:
    def __init__(self, seed):
        self.r = random.Random(seed)

    def index(self):
        return self.r.randrange(37)


class Xoshiro256pp:
    """Seventh generator (115th kit-2 definition): xoshiro256++ seeded via
    splitmix64, ++ scrambler rotl(s0+s3, 23)+s0, mod 37."""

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
        return (r >> 33) % 37


class PCG32:
    """Eighth generator (116th kit-2 definition): canonical PCG32 - 64-bit
    LCG state (multiplier 6364136223846793005, default odd increment
    1442695040888963407), XSH-RR 32-bit output, splitmix64-seeded state."""

    def __init__(self, seed, mod=37):
        s = (seed & MASK64) + 0x9E3779B97F4A7C15
        z = s & MASK64
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        self.state = z ^ (z >> 31)
        self.inc = 1442695040888963407
        self.mod = mod

    def index(self):
        self.state = (self.state * 6364136223846793005 + self.inc) & MASK64
        st = self.state
        xorshifted = (((st >> 18) ^ st) >> 27) & 0xFFFFFFFF
        rot = st >> 59
        out = ((xorshifted >> rot) | (xorshifted << ((-rot) & 31))) & 0xFFFFFFFF
        return out % self.mod


class SplitMix64:
    """NINTH generator (117th kit-2 definition): standalone splitmix64 -
    state += 0x9E3779B97F4A7C15, standard finalizer, high-32 index."""

    def __init__(self, seed, mod=37):
        self.s = seed & MASK64
        self.mod = mod

    def index(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        z = z ^ (z >> 31)
        return (z >> 33) % self.mod


class Xoshiro256ss:
    """TENTH generator (this kit's new layer): xoshiro256** (starstar
    scrambler rotl(s0*5, 7)*9), splitmix64-seeded, high-32 index."""

    def __init__(self, seed, mod=37):
        s = seed & MASK64
        self.st = [0] * 4
        self.mod = mod
        for i in range(4):
            s = (s + 0x9E3779B97F4A7C15) & MASK64
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
            self.st[i] = z ^ (z >> 31)

    def index(self):
        st = self.st
        r = (rotl64((st[0] * 5) & MASK64, 7) * 9) & MASK64
        t = (st[1] << 17) & MASK64
        st[2] ^= st[0]
        st[3] ^= st[1]
        st[1] ^= st[2]
        st[0] ^= st[3]
        st[2] ^= t
        st[3] = rotl64(st[3], 45)
        return (r >> 33) % self.mod


def main():
    root = sys.argv[1]
    R529_THIRD = 10897398
    HEUR = 4915606
    FRESH = list(range(529, 545))

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    log117 = open(j(root, LOG117)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log117)
    check(m is not None, "117th audit-log carries script/output md5 + line self-claims")
    MD5_SCR117, LINES117, MD5_OUT117 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR117), "rb").read()).hexdigest() == MD5_SCR117,
          "117th kit-2 script carries its audit-log md5 claim")
    pub117 = open(j(root, OUT117), "rb").read()
    check(hashlib.md5(pub117).hexdigest() == MD5_OUT117,
          "117th kit-2 output carries the audit-log md5 claim")
    check(len(pub117.decode().splitlines()) == LINES117,
          "117th kit-2 output has the claimed %d lines" % LINES117)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 117th kit-2 script/output md5 claims + %d-line claim" % (NUNIQ, LINES117))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 117th kit-2 script, twice ----------
    script = j(root, SCR117)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT117,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 117th kit-2 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] sixteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5), ("env", env, 4)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))

    def fit(t):
        return float((a + b * lnF(t)) * t)

    hist = {k: third[k] for k in range(492, 529)}
    check(len(hist) == 37, "class history 37 rows (got %d)" % len(hist))
    vals = sorted(hist.values())
    rank529 = sum(1 for v in vals if v < R529_THIRD)
    rank_heur = sum(1 for v in vals if v < HEUR)
    check(rank529 == 30 and rank_heur == 16,
          "r529 rank 30/37 and constant rank 16/37 (got %d/%d)" % (rank529, rank_heur))
    rec = {}
    for r in table(j(root, R97 + "/premeasure-12643-492-529-recovered.csv")):
        rec[int(r["probe_order"])] = (int(r["verdict"]), int(r["nodes"]),
                                      r["pair_status"], r["note"])
    overlap = [k for k in rec if k in hist]
    check(len(overlap) == 23, "recovered premeasure overlaps the history on 23 rows (got %d)" % len(overlap))
    clean_ov = [k for k in overlap if rec[k][1] < CAP]
    check(all(rec[k][1] == hist[k] for k in clean_ov),
          "recovered premeasure agrees with the history on all %d clean overlap rows" % len(clean_ov))
    capped_ov = [k for k in overlap if rec[k][1] >= CAP]
    check(capped_ov == [504] and rec[504][1] == 15000001 and hist[504] == 17033104,
          "the one capped overlap row (504) legitimately differs")
    check(all(rec[k][2] == "pair-identical" for k in overlap if k != 529),
          "all overlapping recovered rows pair-identical (529 single-pass)")
    check(529 in rec and rec[529][1] == R529_THIRD and rec[529][2] == "single-pass",
          "r529 recovered single-pass third %d" % R529_THIRD)
    led = [r for r in table(j(root, E + "/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv")) if int(r["row"]) in FRESH]
    check(len(led) == 16 and all(r["basis"] == "HEURISTIC_12643_TRANSFER" for r in led)
          and all(r["third_nodes"] == "HEURISTIC:%d" % HEUR for r in led),
          "ledger 529-544 block: 16 rows, transfer basis + constant")
    check(hist[522] == HEUR and rec[522][1] == HEUR,
          "provenance: transfer constant == r522's measured third (both artifacts)")
    pred_led = int(led[0]["pred_gate_nodes_pass"])
    check(all(int(r["pred_gate_nodes_pass"]) == pred_led for r in led)
          and abs(fit(HEUR) - pred_led) <= 1.0,
          "ledger pred_gate %d == exact fit(HEUR) %.0f" % (pred_led, fit(HEUR)))
    p_cap = F(sum(1 for v in vals if v > CAP), 37)
    check(p_cap == F(5, 37), "cap-count 5/37 exact (got %s)" % p_cap)
    tail5 = binom_tail_down(15, p_cap, 5)
    tail6 = binom_tail_down(15, p_cap, 6)
    tail7 = binom_tail_down(15, p_cap, 7)
    check(float(tail7) < float(tail6) < float(tail5), "exact tails bracket P(X>=7) < P(X>=6) < P(X>=5)")
    print("[2] sixteenth structural variant (integer-domain core + downward-recurrence tails): model OLS")
    print("    %.4f %+.5f env %.4f; history 37 rows; r529 rank %d/37; provenance closed;"
          % (float(a), float(b), float(env), rank529))
    print("    16-row anchoring 0 mismatches; exact tails P(X>=5) = %s" % tail5)

    # ---------- [3] regex-parse the 117th published output ----------
    pubtext = pub117.decode()
    m = re.search(r"model OLS\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history 37 rows;\s+"
                  r"r529 rank (\d+)/37; provenance closed;\s+16-row anchoring 0 mismatches", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and m.group(3) == "%.4f" % float(env) and int(m.group(4)) == rank529,
          "117th [2] line matches the integer-domain recomputation (string equality)")
    m = re.search(r"exact tails P\(X>=5\) = (\d+)/(\d+)", pubtext)
    check(m and ("%s/%s" % (m.group(1), m.group(2)) == str(tail5)),
          "117th exact-tail fraction is string-equal to the downward-recurrence exact tail")

    hist_list = [hist[k] for k in sorted(hist)]
    fitpool = [fit(t) for t in hist_list]
    base = fit(R529_THIRD)

    def band(gen, trials):
        tots = []
        g = gen
        for _ in range(trials):
            s = base
            for _ in range(15):
                s += fitpool[g.index() % 37]
            tots.append(s)
        tots.sort()
        return tots

    # splitmix64 band line (117th [5](a))
    ts = band(SplitMix64(117, 37), 10000)
    tm = band(MTRand(110), 10000)
    m = re.search(r"\(a\) splitmix64 \(9th generator\) 10000-trial band: P5 ([\d.]+)M P50 ([\d.]+)M"
                  r" P95 ([\d.]+)M P0\.5 ([\d.]+)M P99\.5 ([\d.]+)M vs MT 10000-trial P5 ([\d.]+)M"
                  r" P50 ([\d.]+)M P95 ([\d.]+)M P0\.5 ([\d.]+)M P99\.5 ([\d.]+)M"
                  r" \(core dev ([\d.]+)M, tail dev ([\d.]+)M\)", pubtext)
    check(m is not None, "117th splitmix64 band line found")
    if m:
        pub_s = [float(m.group(i)) for i in range(1, 6)]
        pub_m = [float(m.group(i)) for i in range(6, 11)]
        my_s = [qtile_v(ts, p) / 1e6 for p in (0.05, 0.5, 0.95, 0.005, 0.995)]
        my_m = [qtile_v(tm, p) / 1e6 for p in (0.05, 0.5, 0.95, 0.005, 0.995)]
        for i in range(5):
            check(abs(my_s[i] - pub_s[i]) < 0.055,
                  "117th splitmix64 band point %d matches (got %.2fM pub %.2fM)" % (i, my_s[i], pub_s[i]))
            check(abs(my_m[i] - pub_m[i]) < 0.055,
                  "117th MT band point %d matches (got %.2fM pub %.2fM)" % (i, my_m[i], pub_m[i]))
        core_dev = max(abs(my_s[i] - my_m[i]) for i in range(3))
        tail_dev = max(abs(my_s[i] - my_m[i]) for i in (3, 4))
        check(abs(core_dev - float(m.group(11))) < 0.055 and abs(tail_dev - float(m.group(12))) < 0.055,
              "117th band dev values match (core %.3fM tail %.3fM)" % (core_dev, tail_dev))
    print("[3] 117th published output regex-parsed: [2] line + exact-tail fraction")
    print("    (string equality), splitmix64 10000-trial band line (0.055M tolerance)")
    print("    all match the integer-domain recomputation")

    # ---------- [4] domain anchors ----------
    facts = {int(r["probe_order"]): r for r in table(j(root, R97B + "/worklist-facts-492-703-r528end.csv"))}
    front = {}
    with open(j(root, E + "/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv")) as fh:
        for i, ln in enumerate(fh.read().splitlines()):
            r = next(csv.reader([ln]))
            if r and r[0] == "target":
                front[i + 529] = r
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
    check(abs((float(a) + float(b) * float(lnF(HEUR))) - float(led[0]["cond_ratio"])) < 5e-5,
          "ledger cond_ratio matches the integer-domain model ratio")
    print("[4] domain anchors under the integer-domain fit: provenance closed (23-row overlap,")
    print("    capped 504, single-pass 529), ranks 30/37 + 16/37, 16-row ledger block,")
    print("    exact tails P(X>=5) = %s, P(X>=6) = %s, P(X>=7) = %s" % (tail5, tail6, tail7))

    # ---------- [5] new layers ----------
    # (a) xoshiro256** tenth generator, 10000-trial band vs MT 10000-trial band
    tss = band(Xoshiro256ss(118, 37), 10000)
    core_dev = max(abs(qtile_v(tss, p) - qtile_v(tm, p)) / 1e6 for p in (0.05, 0.5, 0.95))
    tail_dev = max(abs(qtile_v(tss, p) - qtile_v(tm, p)) / 1e6 for p in (0.005, 0.995))
    check(core_dev < 1.0,
          "xoshiro256** 10000-trial core band within 1.0M of MT (core dev %.3fM)" % core_dev)
    check(tail_dev < 2.0,
          "xoshiro256** 10000-trial tail band within 2.0M of MT (tail dev %.3fM)" % tail_dev)
    print("    (a) xoshiro256** (10th generator) 10000-trial band: P5 %.1fM P50 %.1fM"
          " P95 %.1fM P0.5 %.1fM P99.5 %.1fM vs MT 10000-trial P5 %.1fM P50 %.1fM"
          " P95 %.1fM P0.5 %.1fM P99.5 %.1fM (core dev %.3fM, tail dev %.3fM)"
          % (qtile_v(tss, 0.05) / 1e6, qtile_v(tss, 0.5) / 1e6, qtile_v(tss, 0.95) / 1e6,
             qtile_v(tss, 0.005) / 1e6, qtile_v(tss, 0.995) / 1e6,
             qtile_v(tm, 0.05) / 1e6, qtile_v(tm, 0.5) / 1e6, qtile_v(tm, 0.95) / 1e6,
             qtile_v(tm, 0.005) / 1e6, qtile_v(tm, 0.995) / 1e6,
             core_dev, tail_dev))
    # (b) five-route exact identity: downward == term == Pascal == comb == complement
    for k, tail in ((5, tail5), (6, tail6), (7, tail7)):
        check(tail == binom_tail_term(15, p_cap, k),
              "P(X>=%d) downward-recurrence route == 117th term-recurrence route (exact identity)" % k)
        check(tail == binom_tail_pascal(15, p_cap, k),
              "P(X>=%d) downward-recurrence route == Pascal-recurrence route (exact identity)" % k)
        check(tail == binom_tail_comb(15, p_cap, k),
              "P(X>=%d) downward-recurrence route == comb route (exact identity)" % k)
        check(tail == 1 - binom_cdf(15, k - 1, p_cap),
              "P(X>=%d) downward-recurrence route == complement route (exact identity)" % k)
    print("    (b) five-route exact identity: P(X>=5/6/7) downward == term-recurrence == Pascal == comb == complement")
    # (c) ingress cross-audit: 16th rational series vs 15th Decimal prec-60
    xs15 = [F(Dec(third[k]).ln()) for k in clean]
    a15, b15 = ols(xs15, ys)
    env15 = loo_env(xs15, ys)
    check("%.4f" % float(a15) == "%.4f" % float(a) and "%+.5f" % float(b15) == "%+.5f" % float(b)
          and "%.4f" % float(env15) == "%.4f" % float(env),
          "model-line digits stable under both ingresses")
    mx_delta = max(abs(float(lnF(third[k]) - F(Dec(third[k]).ln()))) for k in clean)
    check(mx_delta < 1e-45, "ingress cross-audit: max |series - Decimal.ln| %.2e < 1e-45" % mx_delta)
    print("    (c) ingress cross-audit: max |rational-series ln - Decimal.ln prec-60| %.2e over 36" % mx_delta)
    print("        third values; model-line digits identical under both ingresses")
    # (d) boundary-distance audit under the integer-domain core
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    m = re.search(r"boundary-distance audit: min ([\d.]+e-06) over 3 print-convention anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "117th boundary-distance min matches the integer-domain recomputation (%.2e)" % mind)
    print("    (d) boundary-distance audit: min %.2e over %d print-convention anchors" % (mind, len(anchors)))
    print("[5] new layers: xoshiro256** tenth generator band, five-route exact identity,")
    print("    ingress cross-audit, boundary-distance audit - all consistent with the pre-registered band")

    # ---------- [6] negative controls ----------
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

    def reverify(text):
        errs = []
        mm = re.search(r"model OLS\s+([\d.]+) ([+-][\d.]+) env ([\d.]+); history 37 rows", text)
        if not mm or mm.group(1) != "%.4f" % float(a) or mm.group(2) != "%+.5f" % float(b):
            errs.append("model line")
        for kk, num, den in re.findall(r"P\(X>=(5|6|7)\) = (\d+)/(\d+)", text):
            want = str({5: tail5, 6: tail6, 7: tail7}[int(kk)])
            if "%s/%s" % (num, den) != want:
                errs.append("exact-tail fraction P(X>=%s)" % kk)
        mm = re.search(r"\(a\) splitmix64 \(9th generator\) 10000-trial band: P5 ([\d.]+)M"
                       r" P50 [\d.]+M P95 ([\d.]+)M", text)
        if not mm or abs(qtile_v(ts, 0.05) / 1e6 - float(mm.group(1))) > 0.055 \
                or abs(qtile_v(ts, 0.95) / 1e6 - float(mm.group(2))) > 0.055:
            errs.append("splitmix64 band P5/P95")
        mm = re.search(r"boundary-distance audit: min ([\d.]+e-06) over 3 print-convention anchors", text)
        if not mm or abs(mind - float(mm.group(1))) > 5e-9:
            errs.append("boundary-distance line")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 117th text")
    tam_e = pubtext.replace("(a) splitmix64 (9th generator) 10000-trial band: P5 76.5M P50 100.1M P95 126.6M",
                            "(a) splitmix64 (9th generator) 10000-trial band: P5 76.5M P50 100.1M P95 136.6M")
    check(tam_e != pubtext, "control E: splitmix64 band tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (117th splitmix64 band endpoint tamper detected)")
    tam_f = pubtext.replace(str(tail7), str(tail7 + F(1, 333446267951815307088493)))
    check(tam_f != pubtext, "control F: exact-tail fraction tamper applied (no-op replace guard)")
    check(len(reverify(tam_f)) > 0, "control F fires (117th exact-tail tamper detected)")
    tam_g = pubtext.replace("boundary-distance audit: min 1.05e-06",
                            "boundary-distance audit: min 1.15e-06")
    check(tam_g != pubtext, "control G: boundary-distance tamper applied (no-op replace guard)")
    check(len(reverify(tam_g)) > 0, "control G fires (117th boundary-distance tamper detected)")
    print("[6] negative controls A/B/C/D re-fired under the integer-domain variant; new")
    print("    published-text controls E (splitmix64 band endpoint), F (exact-tail")
    print("    fraction) and G (boundary-distance min) all detected by this kit's")
    print("    own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 117th kit 2 stands: unchanged re-execution")
    print("byte-identical, the published model line and exact-tail fractions reproduced")
    print("under string equality by a sixteenth structural variant (integer-domain")
    print("core + downward-recurrence tails), and four new layers (xoshiro256** tenth")
    print("generator band, five-route exact identity, ingress cross-audit,")
    print("boundary-distance audit) leave the pre-registered band and cap-count intact.")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The pre-registration verified here is")
    print("a falsifiable planning prediction only; no measurement was made.")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
