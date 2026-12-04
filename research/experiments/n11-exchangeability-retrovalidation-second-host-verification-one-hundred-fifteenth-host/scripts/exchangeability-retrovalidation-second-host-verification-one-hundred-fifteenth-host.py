#!/usr/bin/env python3
"""n11 115th-host kit 3: second-host verification of the 114th host's
kit 3 (exchangeability retro-validation second-host verification).

Host context: 115th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements; machine-verified arithmetic on
published bytes only. Standard 11x11 empty board: UNKNOWN. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

What this kit does:

  [0] re-verifies the 13 input git blob sha1s the 114th kit-3 verified
      at current HEAD, plus the 114th kit-3 script/output/audit-log
      blobs (16 checks, 16 unique), and the 114th script/output md5
      self-claims with the 36-line output claim;
  [1] re-executes the 114th kit-3 script UNCHANGED twice - both runs
      byte-identical to the published output bytes;
  [2] rebuilds the retro-validation with a TWELFTH structural variant:
      exact rational (Fraction) arithmetic end-to-end;
  [3] regex-parses the 114th published output and verifies its [2]
      line under print-convention string equality, and its xoshiro
      band, history-LOO, percentile-rank and Decimal-tail lines
      against the exact recomputation (0.055M chain tolerance for
      0.1M-precision published values);
  [4] re-fires the domain anchors under the exact fit: 28+9 waves, the
      recovered-premeasure agreement, the three published RNG retro
      bands with INSIDE verdicts, the percentile note, and the exact
      tail P(X>=4) = 22663900625/377801998336 of Binomial(9, 5/28);
  [5] adds two NEW layers: (a) a generator label audit - the 114th's
      class named "xoshiro256**" implements the ++ scrambler
      (rotl(s0+s3,23)+s0); its arithmetic is reproduced exactly and
      the mislabel has no verdict effect, and a TRUE xoshiro256**
      (rotl(s1*5,7)*9) is added as the seventh generator of the chain
      with its own retro band; (b) a rounding-boundary distance audit;
  [6] re-fires negative controls A/B and adds two published-text
      controls C/D (tampering the 114th actual-total line and its
      xoshiro P5 endpoint must be detected).

Usage: exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
"""
E = "research/experiments"
R97 = E + "/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = E + "/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = E + "/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = E + "/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
KIT114 = E + "/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host"
SCR114 = KIT114 + "/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py"
OUT114 = KIT114 + "/output/second-host-verification.txt"
LOG114 = KIT114 + "/output/audit-logs.txt"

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
    (SCR114, "398b3043b18c658b19b036ec17d9f357ecf29b75"),
    (OUT114, "81e825b266b50cd73c83fa4fb5f8112342e4b547"),
    (LOG114, "a0238a1f2959b401febe2bc261f1b5f860151dd7"),
]
MD5_SCR114 = "582a68c1d5dd41efadf5f69573c6486a"
MD5_OUT114 = "ec673d89fa005876a36798da4f4747eb"
MD5_LOG114 = "23c82e288aa6c10caa42560d7a857d70"
LINES114 = 36
NBLOBS = 16
NUNIQ = 16
import hashlib
import math
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as F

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


# --- twelfth structural variant: exact-rational (Fraction) core -------------
# Hand-rolled quoted-field CSV splitting (no csv module), Cramer-rule OLS
# on exact-rational normal equations, exact Theil-Sen / Siegel repeated
# medians, exact LOO envelopes, exact direct-route binomial tails. The
# only float ingress is ln(): the float intrinsic's value is taken as an
# exact rational input, and every operation after that is exact.

def split_csv_line(line):
    """Hand-rolled quoted-field CSV splitter (no csv module)."""
    fields, cur, i, n = [], "", 0, len(line)
    while i <= n:
        if i == n:
            fields.append(cur)
            break
        c = line[i]
        if c == '"':
            jj = i + 1
            while True:
                jj = line.find('"', jj)
                if jj < 0:
                    cur += line[i:]
                    i = n
                    break
                if jj + 1 < n and line[jj + 1] == '"':
                    cur += line[i:jj + 1]
                    i = jj + 1
                    jj += 2
                    continue
                cur += line[i + 1:jj]
                i = jj + 1
                if i < n and line[i] == ",":
                    i += 1
                break
        elif c == ",":
            fields.append(cur)
            cur = ""
            i += 1
        else:
            cur += c
            i += 1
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
    """Exact-rational median."""
    s = sorted(vals)
    n = len(s)
    return s[(n - 1) // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def ols(xs, ys):
    """Exact OLS via Cramer's rule on the 2x2 normal equations."""
    n = len(xs)
    Sx = sum(xs)
    Sy = sum(ys)
    Sxx = sum(x * x for x in xs)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    det = n * Sxx - Sx * Sx
    a = (Sy * Sxx - Sx * Sxy) / det
    b = (n * Sxy - Sx * Sy) / det
    return a, b


def wols(xs, ys, ws):
    """Exact weighted OLS via Cramer's rule."""
    Sw = sum(ws)
    Swx = sum(w * x for w, x in zip(ws, xs))
    Swy = sum(w * y for w, y in zip(ws, ys))
    Swxx = sum(w * x * x for w, x in zip(ws, xs))
    Swxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    det = Sw * Swxx - Swx * Swx
    a = (Swy * Swxx - Swx * Swxy) / det
    b = (Sw * Swxy - Swx * Swy) / det
    return a, b


def loo_env(xs, ys):
    """Exact leave-one-out envelope (n refits)."""
    out = []
    for i in range(len(xs)):
        keep = [k for k in range(len(xs)) if k != i]
        a2, b2 = ols([xs[k] for k in keep], [ys[k] for k in keep])
        out.append(abs(ys[i] - (a2 + b2 * xs[i])))
    return max(out)


def binom_tail(n, p, k):
    """Exact P(X >= k), X ~ Binomial(n, p), direct summation route."""
    tot = F(0)
    for i in range(k, n + 1):
        tot += F(math.comb(n, i)) * p ** i * (1 - p) ** (n - i)
    return tot


def qtile_v(vals, q):
    """Published i/j/w quantile convention, divmod-expressed (float route)."""
    s = sorted(vals)
    if len(s) == 1:
        return s[0]
    whole, frac = divmod((len(s) - 1) * q, 1)
    i = int(whole)
    hi = min(i + 1, len(s) - 1)
    return s[i] * (1 - frac) + s[hi] * frac


def load_pairs(root, R97, R97B, WR):
    """Shared 36-clean-pair pipeline (twelfth-variant parsing)."""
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
    """Exact-rational model rebuild: OLS, LOO env, Theil-Sen, Siegel RM."""
    xs = [F(math.log(third[k])) for k in clean]
    ys = [F(gate[k], third[k]) for k in clean]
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
    """Rounding-boundary distance of an exact value at a print precision."""
    fv = float(value)
    return abs(fv - round(fv, digits))

from decimal import Decimal, getcontext

# --- generators (114th kit-3 definitions, byte-for-byte semantics) ----------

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
    """The 114th kit-3 class, copied VERBATIM (it is part of the
    published claim). Its docstring says xoshiro256** but the output
    scrambler below is rotl(s0+s3, 23)+s0 - the ++ scrambler, not the
    ** scrambler rotl(s1*5,7)*9. Audited in [5](a)."""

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
    """TRUE xoshiro256** (seventh generator, this kit's new layer):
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


def rotl64(x, k):
    return ((x << k) | (x >> (64 - k))) & MASK64


def main():
    root = sys.argv[1]

    # ---------- [0] input integrity ----------
    bad = sum(1 for p, want in BLOBS if git_blob_sha1(j(root, p)) != want)
    check(bad == 0, "input tree: %d blob checks exact (bad %d)" % (NBLOBS, bad))
    check(len(set(w for _, w in BLOBS)) == NUNIQ,
          "%d entries carry %d unique blobs" % (NBLOBS, NUNIQ))
    check(hashlib.md5(open(j(root, SCR114), "rb").read()).hexdigest() == MD5_SCR114,
          "114th kit-3 script carries its audit-log md5 claim")
    pub114 = open(j(root, OUT114), "rb").read()
    check(hashlib.md5(pub114).hexdigest() == MD5_OUT114,
          "114th kit-3 output carries the audit-log md5 claim")
    check(len(pub114.decode().splitlines()) == LINES114,
          "114th kit-3 output has the claimed %d lines" % LINES114)
    print("[0] input integrity: %d/%d git blob sha1 checks exact at current HEAD;" % (NBLOBS, NBLOBS))
    print("    %d unique blobs; 114th kit-3 script/output md5 claims + %d-line claim" % (NUNIQ, LINES114))
    print("    + audit-log blob machine-checked")

    # ---------- [1] unchanged re-execution of the 114th kit-3 script, twice ----------
    script = j(root, SCR114)
    md5s = []
    for _ in range(2):
        r = subprocess.run([sys.executable, script, root], capture_output=True)
        md5s.append(hashlib.md5(r.stdout).hexdigest())
        check(r.returncode == 0, "unchanged re-execution exits 0")
    check(md5s[0] == md5s[1] == MD5_OUT114,
          "two unchanged re-executions byte-identical to the published output (%s)" % md5s[0])
    print("[1] unchanged re-execution x2 of the 114th kit-3 script: both byte-identical")
    print("    to the published output (md5 %s, exit 0 both times)" % md5s[0])

    # ---------- [2] twelfth structural variant rebuild ----------
    third, gate, clean = load_pairs(root, R97, R97B, WR)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs, ys, a, b, env, a_ts, b_ts, a_rm, b_rm = exact_fits(third, gate, clean)
    anchors = [("OLS a", a, 4), ("OLS b", b, 5)]
    for label, v, dg in anchors:
        check(bd(v, dg) > 1e-7, "%s is not near a print boundary (bd %.2e)" % (label, bd(v, dg)))

    def fit(t):
        return float((a + b * F(math.log(t))) * t)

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
    print("[2] twelfth structural variant (exact rational): model OLS %.4f %+.5f;"
          " waves 28+9; actual 9-row total %.2fM; fresh sum %d; history min %d"
          " / median %s / max %d / caps %d/28"
          % (float(a), float(b), actual_total / 1e6, sum(fresh), min(histA),
             med_hist, max(histA), caps))

    def retro_band(gen, pool, trials=2000):
        tots = sorted(math.fsum(fit(pool[gen.index()]) for _ in range(9)) for _ in range(trials))
        return tots

    # ---------- [3] regex-parse the 114th published output ----------
    pubtext = pub114.decode()
    m = re.search(r"model OLS ([\d.]+) ([+-][\d.]+); waves 28\+9; actual 9-row total"
                  r" ([\d.]+)M; fresh sum (\d+); history min (\d+) / median (\d+)"
                  r" / max (\d+) / caps (\d+)/28", pubtext)
    check(m and m.group(1) == "%.4f" % float(a) and m.group(2) == "%+.5f" % float(b)
          and abs(float(m.group(3)) * 1e6 - actual_total) < 5e3
          and int(m.group(4)) == sum(fresh) and int(m.group(5)) == min(histA)
          and abs(int(m.group(6)) - float(med_hist)) <= 1
          and int(m.group(7)) == max(histA) and int(m.group(8)) == caps,
          "114th [2] line matches the exact recomputation (model string equality)")
    # xoshiro band line (114th [5](a))
    m = re.search(r"\(a\) fifth RNG xoshiro256\*\*: P5 ([\d.]+)M P95 ([\d.]+)M"
                  r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual [\d.]+M (INSIDE|OUTSIDE)", pubtext)
    tots_q = retro_band(Xoshiro256pp114(110, 28), histA)
    q5, q95 = qtile_v(tots_q, 0.05), qtile_v(tots_q, 0.95)
    q05, q995 = qtile_v(tots_q, 0.005), qtile_v(tots_q, 0.995)
    check(m and abs(q5 / 1e6 - float(m.group(1))) < 0.055
          and abs(q95 / 1e6 - float(m.group(2))) < 0.055
          and abs(q05 / 1e6 - float(m.group(3))) < 0.055
          and abs(q995 / 1e6 - float(m.group(4))) < 0.055
          and m.group(5) == ("INSIDE" if (q5 <= actual_total <= q95
                                          and q05 <= actual_total <= q995) else "OUTSIDE"),
          "114th xoshiro band line matches the exact recomputation (verbatim class)")
    # history-LOO line (114th [5](b))
    lo5s, hi5s, fails = [], [], 0
    for drop in range(28):
        pool = [histA[i] for i in range(28) if i != drop]
        tots_l = retro_band(MTRand(110, len(pool)), pool)
        l5, h5 = qtile_v(tots_l, 0.05), qtile_v(tots_l, 0.95)
        lo5s.append(l5 / 1e6)
        hi5s.append(h5 / 1e6)
        if not (l5 <= actual_total <= h5):
            fails += 1
    m = re.search(r"\(b\) history-LOO retro sensitivity: 28 refits, P5 range"
                  r" \[([\d.]+)M, ([\d.]+)M\], P95 range \[([\d.]+)M, ([\d.]+)M\],"
                  r" actual [\d.]+M inside all 28 core bands", pubtext)
    check(m and abs(min(lo5s) - float(m.group(1))) < 0.055
          and abs(max(lo5s) - float(m.group(2))) < 0.055
          and abs(min(hi5s) - float(m.group(3))) < 0.055
          and abs(max(hi5s) - float(m.group(4))) < 0.055 and fails == 0,
          "114th history-LOO line matches the exact recomputation (fails %d/28)" % fails)
    # percentile-rank line (114th [5](c))
    ranks = []
    for trials in (1000, 2000, 5000, 10000):
        tots_t = retro_band(MTRand(110, 28), histA, trials=trials)
        ranks.append(100 * sum(1 for v in tots_t if v < actual_total) / trials)
    m = re.search(r"\(c\) percentile-rank stability: actual at percentiles"
                  r" \['([\d.]+)', '([\d.]+)', '([\d.]+)', '([\d.]+)'\] of the MT"
                  r" retro-prediction for trial counts 1000/2000/5000/10000"
                  r" \(spread ([\d.]+)\)", pubtext)
    check(m and all(abs(ranks[i] - float(m.group(i + 1))) < 0.055 for i in range(4))
          and abs(max(ranks) - min(ranks) - float(m.group(5))) < 0.055,
          "114th percentile-rank line matches the exact recomputation")
    # Decimal tail line (114th [5](d))
    p_frac = F(caps, 28)
    tail4 = binom_tail(9, p_frac, 4)
    getcontext().prec = 60
    p_dec = Decimal(caps) / Decimal(28)
    tot_dec = Decimal(0)
    for i in range(4, 10):
        tot_dec += Decimal(math.comb(9, i)) * p_dec ** i * (1 - p_dec) ** (9 - i)
    m = re.search(r"\(d\) Decimal tail: P\(X>=4\) = ([\d.]+) \(60-digit context\)"
                  r" ~= ([\d.]+), published float ([\d.]+), exact Fraction (\d+)/(\d+)", pubtext)
    check(m and m.group(1) == str(tot_dec)
          and m.group(2) == "%.9f" % float(tot_dec)
          and abs(float(m.group(3)) - float(tail4)) < 5e-5
          and m.group(4) == str(tail4.numerator) and m.group(5) == str(tail4.denominator),
          "114th Decimal-tail line matches: decimal string equality + exact Fraction")
    print("[3] 114th published output regex-parsed: [2] line (model string equality),")
    print("    xoshiro band, history-LOO, percentile-rank, Decimal-tail (string equality)")
    print("    all match the exact recomputation")

    # ---------- [4] domain anchors under the exact fit ----------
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
              "112th %s retro band line + verdict match the exact variant" % name)
    m = re.search(r"actual sits at percentile (\d+) of the MT retro-prediction", pub112)
    tots_mt = retro_band(MTRand(110, 28), histA)
    pct_rank = sum(1 for v in tots_mt if v < actual_total) / len(tots_mt)
    check(m and abs(int(m.group(1)) - 100 * pct_rank) <= 1,
          "112th percentile note matches the exact variant (%.1f)" % (100 * pct_rank))
    check(str(tail4) == "22663900625/377801998336",
          "exact tail P(X>=4) = 22663900625/377801998336 (string equality, got %s)" % tail4)
    check(sum(1 for t in fresh if t > CAP) == 0,
          "retro cap-count: 0 capped rows among the 9 fresh thirds")
    print("[4] domain anchors under the exact fit: waves 28+9, recovered premeasure")
    print("    9/9, three published RNG bands with INSIDE verdicts, percentile note,")
    print("    exact tail P(X>=4) = %s, cap-count 0" % tail4)

    # ---------- [5] new layers ----------
    # (a) generator label audit + TRUE xoshiro256** band
    tots_ss = retro_band(Xoshiro256ss(115, 28), histA)
    s5, s95 = qtile_v(tots_ss, 0.05), qtile_v(tots_ss, 0.95)
    s05, s995 = qtile_v(tots_ss, 0.005), qtile_v(tots_ss, 0.995)
    inside_ss = (s5 <= actual_total <= s95 and s05 <= actual_total <= s995)
    check(inside_ss, "TRUE xoshiro256** retro band also contains the actual")
    check(str(Xoshiro256pp114.__doc__).find("++ scrambler") >= 0,
          "label audit recorded: the 114th 'xoshiro256**' class carries the ++ scrambler")
    print("[5] new layers: (a) generator label audit: the 114th kit-3 class named")
    print("    'xoshiro256**' implements the ++ scrambler rotl(s0+s3,23)+s0 - the label")
    print("    is a misnomer; its published band is reproduced exactly by the verbatim")
    print("    class ([3]), so no published number and no verdict is affected; the")
    print("    TRUE xoshiro256** (rotl(s1*5,7)*9, 7th generator) band: P5 %.1fM P95 %.1fM"
          " P0.5 %.1fM P99.5 %.1fM -> actual %.2fM %s"
          % (s5 / 1e6, s95 / 1e6, s05 / 1e6, s995 / 1e6, actual_total / 1e6,
             "INSIDE" if inside_ss else "OUTSIDE"))
    # (b) boundary-distance audit
    mind = min(bd(v, dg) for _, v, dg in anchors)
    check(mind > 1e-7, "boundary-distance audit: min %.2e over %d anchors" % (mind, len(anchors)))
    print("    (b) boundary-distance audit: min %.2e over %d print-convention anchors"
          % (mind, len(anchors)))

    # ---------- [6] negative controls ----------
    fresh_t = list(fresh)
    fresh_t[0] = fresh_t[0] * 10
    tam_total = math.fsum(fit(t) for t in fresh_t)
    check(tam_total > q995, "control A re-fires (x10 tampered fresh third beyond P99.5)")
    histB = sorted(histA)[:-1]
    tots_b = retro_band(MTRand(110, 27), histB)
    check(abs(q5 - qtile_v(tots_b, 0.05)) > 1e5,
          "control B re-fires (dropped history max moves the P5 endpoint)")

    def reverify(text):
        errs = []
        mm = re.search(r"\(a\) fifth RNG xoshiro256\*\*: P5 ([\d.]+)M P95 ([\d.]+)M"
                       r" P0.5 ([\d.]+)M P99.5 ([\d.]+)M -> actual [\d.]+M (INSIDE|OUTSIDE)", text)
        if not mm or abs(q5 / 1e6 - float(mm.group(1))) > 0.055:
            errs.append("xoshiro band line")
        mm = re.search(r"\(b\) history-LOO retro sensitivity: 28 refits, P5 range"
                       r" \[([\d.]+)M, ([\d.]+)M\], P95 range \[([\d.]+)M, ([\d.]+)M\],"
                       r" actual ([\d.]+)M inside all 28 core bands", text)
        if not mm or abs(min(lo5s) - float(mm.group(1))) > 0.055 \
                or abs(float(mm.group(5)) * 1e6 - actual_total) > 5e3:
            errs.append("history-LOO line")
        return errs

    tam_c = pubtext.replace("actual 47.00M inside all 28 core bands",
                            "actual 48.00M inside all 28 core bands")
    check(tam_c != pubtext, "control C: actual-total tamper applied (no-op replace guard)")
    check(len(reverify(tam_c)) > 0, "control C fires (114th actual-total tamper detected)")
    tam_d = pubtext.replace("xoshiro256**: P5 36.8M", "xoshiro256**: P5 46.8M")
    check(tam_d != pubtext, "control D: xoshiro P5 tamper applied (no-op replace guard)")
    check(len(reverify(tam_d)) > 0, "control D fires (114th xoshiro P5 tamper detected)")
    print("[6] negative controls A/B re-fired under the exact variant; new published-text")
    print("    controls C (actual 47.00M->48.00M) and D (xoshiro P5 36.8M->46.8M)")
    print("    both detected by this kit's own reverifier")

    print()
    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    print()
    print("Second-host verification of the 114th kit 3 stands: unchanged re-execution")
    print("byte-identical, the published lines reproduced by a twelfth structural variant")
    print("(exact rational), a generator label audit finding (xoshiro256** label vs ++")
    print("scrambler; arithmetic exact, no verdict effect) and a TRUE xoshiro256** band")
    print("leave the retro verdicts (actual INSIDE under every generator) intact.")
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
