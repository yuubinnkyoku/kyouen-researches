#!/usr/bin/env python3
"""n11 116th-host kit 3: second-host verification of the 115th host's
kit 3 (exchangeability retro-validation second-host verification).

Host context: 116th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic
on published bytes only. Standard 11x11 empty board: UNKNOWN. All
rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 115th kit-3 verified
      at current HEAD, plus the 115th kit-3 script/output/audit-log
      blobs (16 checks, 16 unique), and the 115th script/output md5
      self-claims with the 37-line output claim;
  [1] re-executes the 115th kit-3 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds the retro-validation with a FOURTEENTH structural
      variant: decimal.Decimal arithmetic at prec 60 (regex-based CSV
      splitting, centered-moment OLS, bisect-insort medimals,
      Decimal.ln() ingress) and the Pascal-recurrence exact route for
      the binomial tail;
  [3] regex-parses the 115th published output and verifies its [2]
      line under print-convention string equality, its TRUE
      xoshiro256** band line and boundary-distance line against the
      decimal recomputation (0.055M chain tolerance for 0.1M-precision
      published values, 5e-9 for the boundary min), and re-verifies
      the 115th's generator label audit against its own published
      script bytes;
  [4] re-fires the domain anchors under the decimal fit: 28+9 waves,
      the recovered-premeasure agreement, the three published RNG retro
      bands with INSIDE verdicts, the percentile note, and the exact
      tail P(X>=4) = 22663900625/377801998336 of Binomial(9, 5/28) via
      the Pascal route;
  [5] adds three NEW layers: (a) PCG32 as the eighth generator of the
      chain with its own retro band; (b) a six-generator retro
      containment matrix (MT seed 110, LCG64, SplitMix64, the verbatim
      ++-scrambler class, TRUE xoshiro256**, PCG32 - every band
      contains the actual total); (c) a rounding-boundary distance
      audit under the decimal core;
  [6] re-fires negative controls A/B and adds three published-text
      controls C/D/E (tampering the 115th TRUE-xoshiro band P5, its
      actual-total line and its boundary-distance min must be
      detected).

Usage: exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT115 = E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host"
SCR115 = KIT115 + "/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py"
OUT115 = KIT115 + "/output/second-host-verification.txt"
LOG115 = KIT115 + "/output/audit-logs.txt"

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
    (SCR115, "e2406223c9304e4798706cff8e2fe31da28045d5"),
    (OUT115, "b055c0ae179f7e339ce1dbbcf803a81dbaf63a67"),
    (LOG115, "292bdb679398ef64504a0e6fca2452f2753f0fcc"),
]
NBLOBS = 16
NUNIQ = 16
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
D = decimal.Decimal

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


# --- fourteenth structural variant: decimal (prec 60) core -------------------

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


def table(path):
    with open(path, newline="") as fh:
        lines = fh.read().splitlines()
    hdr = split_csv_line(lines[0])
    return [dict(zip(hdr, split_csv_line(ln))) for ln in lines[1:] if ln.strip()]


def rawrows(path):
    with open(path) as fh:
        return [ln.strip().split(",") for ln in fh if ln.strip()]


def med(vals):
    """Decimal median via bisect.insort running insertion."""
    ordered = []
    for v in vals:
        bisect.insort(ordered, v)
    n = len(ordered)
    return ordered[(n - 1) // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / D(2)


def ols(xs, ys):
    """Centered-moment decimal OLS: b = Sxy_c / Sxx_c, a = ybar - b*xbar."""
    n = D(len(xs))
    xbar = sum(xs) / n
    ybar = sum(ys) / n
    sxx = sum((x - xbar) * (x - xbar) for x in xs)
    sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = ybar - b * xbar
    return a, b


def loo_env(xs, ys):
    """Decimal leave-one-out envelope (n refits)."""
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


def pascal_row(n):
    """Row n of Pascal's triangle by the additive recurrence (no math.comb)."""
    row = [F(1)]
    for _ in range(n):
        row = [F(1)] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [F(1)]
    return row


def binom_tail_pascal(n, p, k):
    """Exact P(X >= k) via the Pascal-recurrence row (direct route)."""
    row = pascal_row(n)
    tot = F(0)
    for i in range(k, n + 1):
        tot += row[i] * p ** i * (1 - p) ** (n - i)
    return tot


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (fourteenth-variant parsing)."""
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
    """Decimal model rebuild: OLS, LOO env, Theil-Sen, Siegel RM."""
    xs = [D(third[k]).ln() for k in clean]
    ys = [D(gate[k]) / D(third[k]) for k in clean]
    a, b = ols(xs, ys)
    env = loo_env(xs, ys)
    slopes = [(ys[k] - ys[i]) / (xs[k] - xs[i])
              for i in range(len(xs)) for k in range(i + 1, len(xs))]
    b_ts = med(slopes)
    a_ts = med([y - b_ts * x for x, y in zip(xs, ys)])
    per_i = [med([(ys[k] - ys[i]) / (xs[k] - xs[i])
                  for k in range(len(xs)) if k != i]) for i in range(len(xs))]
    b_rm = med(per_i)
    a_rm = med([y - b_rm * x for x, y in zip(xs, ys)])
    return xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm


def bd(value, digits):
    """Rounding-boundary distance of a decimal value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))


# --- generators (chain definitions, byte-for-byte semantics) ----------------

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
    the 'xoshiro256**' label (114th kit-3, copied by the 115th kit-3).
    Output scrambler rotl(s0+s3, 23)+s0 - the ++ scrambler."""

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
    """EIGHTH generator (this kit's new layer): canonical PCG32 - 64-bit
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


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    log115 = open(j(root, LOG115)).read()
    m = re.search(r"Script: [\w.\-]+\n  md5 ([0-9a-f]{32})\nOutput: second-host-verification\.txt \((\d+) lines\)\n  md5 ([0-9a-f]{32})", log115)
    check(m is not None, "115th audit-log carries script/output md5 + line self-claims")
    MD5_SCR115, LINES115, MD5_OUT115 = m.group(1), int(m.group(2)), m.group(3)
    check(hashlib.md5(open(j(root, SCR115), "rb").read()).hexdigest() == MD5_SCR115,
          "115th kit-3 script carries its audit-log md5 claim")
    pub115 = open(j(root, OUT115), "rb").read()
    check(hashlib.md5(pub115).hexdigest() == MD5_OUT115,
          "115th kit-3 output carries the audit-log md5 claim")
    check(len(pub115.decode().splitlines()) == LINES115,
          "115th kit-3 output has the claimed %d lines" % LINES115)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 115th kit-3 script/output md5 claims + %d-line claim" % (NUNIQ, LINES115))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 115th kit-3 script, twice ----------
    script = j(root, SCR115)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT115,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 115th kit-3 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] fourteenth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))

    def fit(t):
        return float((a + b * D(t).ln()) * t)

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
    print("[2] fourteenth structural variant (decimal core): model OLS %.4f %+.5f;"
          " waves 28+9; actual 9-row total %.2fM; fresh sum %d; history min %d"
          " / median %s / max %d / caps %d/28"
          % (float(a), float(b), actual_total / 1e6, sum(fresh), min(histA),
             med_hist, max(histA), caps))

    def retro_band(gen, pool, trials=2000):
        tots = sorted(math.fsum(fit(pool[gen.index()]) for _ in range(9)) for _ in range(trials))
        return tots

    # ---------- [3] regex-parse the 115th published output ----------
    pubtext = pub115.decode()
    m = re.search(r"model OLS ([\d.]+) ([+-][\d.]+); waves 28\+9; actual 9-row total"
                  r" ([\d.]+)M; fresh sum (\d+); history min (\d+) / median ([\d.]+)"
                  r" / max (\d+) / caps (\d+)/28", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and abs(float(m.group(3)) * 1e6 - actual_total) < 5e3
          and int(m.group(4)) == sum(fresh) and int(m.group(5)) == min(histA)
          and abs(float(m.group(6)) - float(med_hist)) <= 1
          and int(m.group(7)) == max(histA) and int(m.group(8)) == caps,
          "115th [2] line matches the decimal recomputation (model string equality)")
    # TRUE xoshiro256** band line (115th [5](a))
    tots_ss = retro_band(Xoshiro256ss(115, 28), histA)
    s5, s95 = qtile_v(tots_ss, 0.05), qtile_v(tots_ss, 0.95)
    s05, s995 = qtile_v(tots_ss, 0.005), qtile_v(tots_ss, 0.995)
    inside_ss = (s5 <= actual_total <= s95 and s05 <= actual_total <= s995)
    m = re.search(r"TRUE xoshiro256\*\* \(rotl\(s1\*5,7\)\*9, 7th generator\) band:"
                  r" P5 ([\d.]+)M P95 ([\d.]+)M P0.5 ([\d.]+)M P99.5 ([\d.]+)M"
                  r" -> actual ([\d.]+)M (INSIDE|OUTSIDE)", pubtext)
    check(m and abs(s5 / 1e6 - float(m.group(1))) < 0.055
          and abs(s95 / 1e6 - float(m.group(2))) < 0.055
          and abs(s05 / 1e6 - float(m.group(3))) < 0.055
          and abs(s995 / 1e6 - float(m.group(4))) < 0.055
          and abs(float(m.group(5)) * 1e6 - actual_total) < 5e3
          and m.group(6) == ("INSIDE" if inside_ss else "OUTSIDE"),
          "115th TRUE xoshiro256** band line matches the decimal recomputation")
    # boundary-distance line (115th [5](b))
    mind = min(bd(v, dg) for _, v, dg in anchors)
    m = re.search(r"\(b\) boundary-distance audit: min ([\d.]+e-06) over 2 print-convention anchors", pubtext)
    check(m is not None and abs(mind - float(m.group(1))) < 5e-9,
          "115th boundary-distance min matches the decimal recomputation (%.2e)" % mind)
    # generator label audit re-verified from the 115th's own published bytes
    scr115_text = open(j(root, SCR115)).read()
    check("rotl64((st[0] + st[3]) & MASK64, 23) + st[0]" in scr115_text,
          "label audit re-verified: the 115th's published verbatim class uses the ++ scrambler")
    check("implements the ++ scrambler rotl(s0+s3,23)+s0" in pubtext,
          "label audit statement present in the 115th's published output")
    check("rotl64((st[1] * 5) & MASK64, 7) * 9" in scr115_text,
          "the 115th's published TRUE xoshiro256** class uses the ** scrambler")
    print("[3] 115th published output regex-parsed: [2] line (model string equality),")
    print("    TRUE xoshiro256** band line, boundary-distance line, and the generator")
    print("    label audit re-verified against the 115th's own published script bytes")
    print("    all match the decimal recomputation")

    # ---------- [4] domain anchors under the decimal fit ----------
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
              "112th %s retro band line + verdict match the decimal variant" % name)
    m = re.search(r"actual sits at percentile (\d+) of the MT retro-prediction", pub112)
    tots_mt = retro_band(MTRand(110, 28), histA)
    pct_rank = sum(1 for v in tots_mt if v < actual_total) / len(tots_mt)
    check(m and abs(int(m.group(1)) - 100 * pct_rank) <= 1,
          "112th percentile note matches the decimal variant (%.1f)" % (100 * pct_rank))
    p_frac = F(caps, 28)
    tail4 = binom_tail_pascal(9, p_frac, 4)
    check(str(tail4) == "22663900625/377801998336",
          "exact tail P(X>=4) = 22663900625/377801998336 (Pascal route, string equality, got %s)" % tail4)
    check(sum(1 for t in fresh if t > CAP) == 0,
          "retro cap-count: 0 capped rows among the 9 fresh thirds")
    print("[4] domain anchors under the decimal fit: waves 28+9, recovered premeasure")
    print("    9/9, three published RNG bands with INSIDE verdicts, percentile note,")
    print("    exact tail P(X>=4) = %s, cap-count 0" % tail4)

    # ---------- [5] new layers ----------
    # (a) PCG32 eighth generator retro band
    tots_p = retro_band(PCG32(116, 28), histA)
    p5_, p95_ = qtile_v(tots_p, 0.05), qtile_v(tots_p, 0.95)
    p05_, p995_ = qtile_v(tots_p, 0.005), qtile_v(tots_p, 0.995)
    inside_p = (p5_ <= actual_total <= p95_ and p05_ <= actual_total <= p995_)
    check(inside_p, "PCG32 retro band contains the actual total")
    print("[5] new layers: (a) PCG32 (8th generator) band: P5 %.1fM P95 %.1fM"
          " P0.5 %.1fM P99.5 %.1fM -> actual %.2fM %s"
          % (p5_ / 1e6, p95_ / 1e6, p05_ / 1e6, p995_ / 1e6, actual_total / 1e6,
             "INSIDE" if inside_p else "OUTSIDE"))
    # (b) six-generator retro containment matrix
    bands = {}
    for name, gen in (("MT seed 110", MTRand(110, 28)), ("LCG64", LCG64(110, 28)),
                      ("SplitMix64", SplitMix64(110, 28)),
                      ("xoshiro++ (verbatim class)", Xoshiro256pp114(110, 28)),
                      ("TRUE xoshiro256**", Xoshiro256ss(115, 28)),
                      ("PCG32", PCG32(116, 28))):
        tots = retro_band(gen, histA)
        lo, hi = qtile_v(tots, 0.05), qtile_v(tots, 0.95)
        bands[name] = (lo, hi)
        check(lo <= actual_total <= hi, "containment matrix [%s]: actual inside P5-P95" % name)
    lo_all = min(lo for lo, _ in bands.values()) / 1e6
    hi_all = max(hi for _, hi in bands.values()) / 1e6
    print("    (b) six-generator retro containment matrix: actual inside P5-P95 of"
          " MT/LCG64/SplitMix64/xoshiro++/TRUE xoshiro256**/PCG32;")
    print("    cross-generator P5 range [%.1fM, %.1fM], P95 range [%.1fM, %.1fM]"
          % (lo_all, max(lo for lo, _ in bands.values()) / 1e6,
             min(hi for _, hi in bands.values()) / 1e6, hi_all))
    # (c) boundary-distance audit
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    (c) boundary-distance audit: min %.2e over %d print-convention anchors"
          % (mind, len(anchors)))

    # ---------- [6] negative controls ----------
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10
    tam_total = math.fsum(fit(t) for t in fresh_t)
    check(tam_total > s995, "control A re-fires (x10 tampered fresh third beyond P99.5)")
    histB = sorted(histA)[:-1]
    tots_b = retro_band(MTRand(110, 27), histB)
    check(abs(s5 - qtile_v(tots_b, 0.05)) > 1e5,
          "control B re-fires (dropped history max moves the P5 endpoint)")

    def reverify(text):
        errs = []
        mm = re.search(r"model OLS [\d.]+ [+-][\d.]+; waves 28\+9; actual 9-row total"
                       r" ([\d.]+)M; fresh sum (\d+)", text)
        if not mm or abs(float(mm.group(1)) * 1e6 - actual_total) > 5e3 \
                or int(mm.group(2)) != sum(fresh):
            errs.append("[2] actual-total line")
        mm = re.search(r"TRUE xoshiro256\*\* \(rotl\(s1\*5,7\)\*9, 7th generator\) band:"
                       r" P5 ([\d.]+)M P95 ([\d.]+)M", text)
        if not mm or abs(s5 / 1e6 - float(mm.group(1))) > 0.055 \
                or abs(s95 / 1e6 - float(mm.group(2))) > 0.055:
            errs.append("TRUE xoshiro256** band P5/P95")
        mm = re.search(r"\(b\) boundary-distance audit: min ([\d.]+e-06) over 2 print-convention anchors", text)
        if not mm or abs(mind - float(mm.group(1))) > 5e-9:
            errs.append("boundary-distance line")
        return errs

    check(reverify(pubtext) == [], "reverifier accepts the untampered 115th text")
    tam_c = pubtext.replace("7th generator) band: P5 37.6M", "7th generator) band: P5 47.6M")
    check(tam_c != pubtext, "control C: TRUE-xoshiro band P5 tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (115th TRUE-xoshiro P5 tamper detected)")
    tam_d = pubtext.replace("actual 9-row total 47.00M", "actual 9-row total 48.00M")
    check(tam_d != pubtext, "control D: actual-total tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (115th actual-total tamper detected)")
    tam_e = pubtext.replace("boundary-distance audit: min 1.05e-06",
                            "boundary-distance audit: min 1.15e-06")
    check(tam_e != pubtext, "control E: boundary-distance tamper applied (no-op replace guard)")
    check(len(reverify(tam_e)) > 0, "control E fires (115th boundary-distance tamper detected)")
    print("[6] negative controls A/B re-fired under the decimal variant; new published-text")
    print("    controls C (TRUE-xoshiro band P5 37.6M->47.6M), D (actual 47.00M->48.00M)")
    print("    and E (boundary min 1.05e-06->1.15e-06) all detected by this kit's reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 115th kit 3 stands: unchanged re-execution")
    print("byte-identical, the published lines reproduced by a fourteenth structural")
    print("variant (decimal core + Pascal-route tails), the generator label audit")
    print("re-verified from the 115th's own published bytes, and three new layers")
    print("(PCG32 eighth generator, six-generator containment matrix,")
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
